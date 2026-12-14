"""Parser and execution-guard tests; synthetic fixtures are not predictions."""
import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from run_aizynth import bounded_config, bounded_limit, main, normalize_trees, read_json
from draw_structures import main as draw_main


def molecule(smiles, children=None, in_stock=True):
    value = {"type": "mol", "smiles": smiles, "in_stock": in_stock}
    if children:
        value["children"] = [{"type": "reaction", "smiles": "source-retro-smiles", "children": children}]
    return value


def make_run(folder):
    (folder / "target.json").write_text(json.dumps({"target_id": "parser-fixture", "smiles": "CCO"}), encoding="utf-8")
    (folder / "config.json").write_text(json.dumps({"route_search": {}}), encoding="utf-8")
    (folder / "results.json").write_text(json.dumps({
        "stage_status": {"routes": "not_run", "conditions": "not_run", "yields": "not_run"},
        "routes": [], "models": [], "failures": [], "conditions": [], "yields": []}), encoding="utf-8")


class RouteImportTests(unittest.TestCase):
    def test_branched_route_is_forward_dependency_order(self):
        # This artificial graph tests serialization only, not chemical plausibility.
        left = molecule("CCO", [molecule("CC"), molecule("O")], False)
        right = molecule("CC", [molecule("C"), molecule("C")], False)
        tree = molecule("CCOCC", [left, right], False)
        tree["metadata"] = {"is_solved": True}
        tree["scores"] = {"state score": 0.9}
        original = copy.deepcopy(tree)
        route = normalize_trees([tree])[0]
        self.assertEqual([step["product_smiles"] for step in route["steps"]], ["CCO", "CC", "CCOCC"])
        self.assertEqual(route["steps"][-1]["depends_on"], ["S01", "S02"])
        self.assertEqual(route["steps"][-1]["reaction_smiles"], "CCO.CC>>CCOCC")
        self.assertEqual(route["status"], "ok")
        self.assertNotIn("yield", route)
        self.assertEqual(tree, original)

    def test_unsolved_leaf_is_partial_and_stock_conflict_rejected(self):
        tree = molecule("CCO", [molecule("CC", in_stock=False), molecule("O")], False)
        self.assertEqual(normalize_trees([tree])[0]["status"], "partial")
        tree["metadata"] = {"is_solved": True}
        with self.assertRaises(ValueError):
            normalize_trees([tree])

    def test_missing_or_invalid_raw_is_not_no_route(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trees.json"
            with self.assertRaises(FileNotFoundError):
                read_json(path)
            path.write_text("{truncated", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                read_json(path)
        with self.assertRaises(ValueError):
            normalize_trees({"trees": []})
        with self.assertRaises(ValueError):
            normalize_trees([{"type": "unknown"}])
        self.assertEqual(normalize_trees([]), [])
        self.assertEqual(normalize_trees([molecule("CCO", in_stock=False)]), [])

    def test_config_paths_resolve_and_budget_is_bounded(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for filename in ("weights.onnx", "templates.csv", "stock.txt"):
                (folder / filename).write_text("fixture", encoding="utf-8")
            original = {"expansion": {"policy": ["weights.onnx", "templates.csv"]},
                        "stock": {"local": "stock.txt"}, "search": {"time_limit": 99999}}
            config = bounded_config(original, folder, {})
            self.assertEqual(config["search"]["time_limit"], 120)
            self.assertEqual(config["expansion"]["policy"][0], str(folder / "weights.onnx"))
            self.assertEqual(original["expansion"]["policy"][0], "weights.onnx")
            smaller = bounded_config(original, folder, {"max_transforms": 2, "iteration_limit": 5,
                                                       "time_limit_seconds": 10, "report_routes": 2})
            self.assertEqual(smaller["search"]["max_transforms"], 2)
            self.assertEqual(smaller["search"]["iteration_limit"], 5)
            self.assertEqual(smaller["search"]["time_limit"], 10)
            self.assertEqual(smaller["post_processing"]["max_routes"], 2)
            with self.assertRaises(ValueError):
                bounded_config(original, folder, {"iteration_limit": 101})
            for key, value in (("time_limit_seconds", 121), ("report_routes", 4)):
                with self.assertRaises(ValueError):
                    bounded_config(original, folder, {key: value})
            with self.assertRaises(ValueError):
                bounded_limit({"outer_timeout_seconds": 601}, "outer_timeout_seconds", 600)
            original["stock"]["local"] = "missing.txt"
            with self.assertRaises(ValueError):
                bounded_config(original, folder, {})

    def test_default_local_mode_checks_inputs_and_preserves_existing_attempt(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stderr(io.StringIO()):
            folder = Path(tmp)
            argv = ["--run-dir", str(folder), "--config", "missing.yml"]
            with mock.patch("run_aizynth.subprocess.run") as execute:
                with self.assertRaises(SystemExit):
                    main(argv)
                self.assertEqual(list(folder.iterdir()), [])
                raw = folder / "raw" / "aizynthfinder"
                raw.mkdir(parents=True)
                marker = raw / "execution.json"
                marker.write_text("preserve me", encoding="utf-8")
                with self.assertRaises(SystemExit):
                    main(argv + ["--school"])
                self.assertEqual(marker.read_text(), "preserve me")
                execute.assert_not_called()
            with self.assertRaises(SystemExit):
                draw_main(["--run-dir", str(folder)])
            self.assertFalse((folder / "figures").exists())

    def test_blocked_dependency_is_recorded_without_fabricated_routes(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            folder = Path(tmp)
            make_run(folder)
            with mock.patch.dict(sys.modules, {"yaml": None}):
                status = main(["--run-dir", str(folder), "--config", "missing.yml", "--school"])
            self.assertEqual(status, 2)
            result = read_json(folder / "results.json")
            self.assertEqual(result["stage_status"]["routes"], "blocked")
            self.assertEqual(result["stage_status"]["conditions"], "not_run")
            self.assertEqual(result["routes"], [])
            self.assertIsInstance(result["models"], list)
            self.assertTrue((folder / "raw/aizynthfinder/traceback.txt").is_file())

    def test_zero_exit_without_raw_is_failed_execution(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            folder = Path(tmp)
            make_run(folder)
            (folder / "config.json").write_text(json.dumps({"route_search": {"outer_timeout_seconds": 8}}), encoding="utf-8")
            for filename in ("model", "template", "stock"):
                (folder / filename).write_text("fixture", encoding="utf-8")
            config = {"expansion": {"test": ["model", "template"]}, "stock": {"test": "stock"}}
            config_path = folder / "test.yml"
            config_path.write_text(json.dumps(config), encoding="utf-8")
            fake_yaml = SimpleNamespace(safe_load=json.loads, safe_dump=lambda obj, **kwargs: json.dumps(obj))
            fake_rdkit = SimpleNamespace(Chem=SimpleNamespace(MolFromSmiles=lambda value: object(), MolToInchiKey=lambda value: "fixture"))
            with mock.patch.dict(sys.modules, {"yaml": fake_yaml, "rdkit": fake_rdkit}), \
                    mock.patch("run_aizynth.shutil.which", return_value="fixture-aizynthcli"), \
                    mock.patch("run_aizynth.importlib.metadata.version", return_value="test-fixture"), \
                    mock.patch("run_aizynth.subprocess.run", return_value=SimpleNamespace(returncode=0)) as execute:
                status = main(["--run-dir", str(folder), "--config", str(config_path), "--school"])
            self.assertEqual(status, 3)
            execute.assert_called_once()
            self.assertEqual(execute.call_args.kwargs["timeout"], 8)
            execution = read_json(folder / "raw/aizynthfinder/execution.json")
            self.assertEqual(execution["outer_timeout_seconds"], 8)
            result = read_json(folder / "results.json")
            self.assertEqual(result["stage_status"]["routes"], "failed_execution")
            self.assertIn("no trees.json", result["failures"][0]["reason"])


if __name__ == "__main__":
    unittest.main()
