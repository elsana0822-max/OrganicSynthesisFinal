"""Synthetic parser fixtures only; all run artifacts live in TemporaryDirectory."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from project import ValidationError, read_json, sha256_bytes, validate_results, write_json
from model_io import (import_conditions, import_yield_review, parse_askcos_v2,
                      parse_parrot_csv, prepare, record_limitation,
                      validate_yield_review)

HEADER = "rxn_smiles,top-k,catalyst1,solvent1,solvent2,reagent1,reagent2,scores\n"
PARROT = HEADER + "CCO>>CC=O,top-1,,O,,X,,-1.25\n,top-2,,O,,,,-2.50\n,top-3,Y,,,,,\n,top-4,Z,,,,,-4\n"


class ParserTests(unittest.TestCase):
    def test_parrot_preserves_missing_and_negative_score(self):
        candidates, notes = parse_parrot_csv(PARROT)
        self.assertEqual(len(candidates), 3)
        self.assertEqual(candidates[0]["score"], -1.25)
        self.assertIsNone(candidates[2]["score"])
        self.assertIsNone(candidates[0]["temperature_original"])
        self.assertEqual(notes["raw_candidate_count"], 4)

    def test_parrot_temperature_does_not_spread_to_other_candidates(self):
        data = HEADER.replace(",scores", ",temperatures,scores") + "CCO>>CC=O,top-1,,O,,,,25,-1\n,top-2,,O,,,,,-2\n"
        candidates, _ = parse_parrot_csv(data)
        self.assertEqual(candidates[0]["temperature_original"], 25)
        self.assertIsNone(candidates[0]["temperature_unit"])
        self.assertIsNone(candidates[1]["temperature_original"])

    def test_parrot_rejects_multiple_input_groups(self):
        with self.assertRaises(ValidationError):
            parse_parrot_csv(PARROT + "CO>>C=O,top-1,,O,,,,0\n")

    def test_parrot_rejects_nonfinite_and_duplicate_ranks(self):
        for data in (PARROT.replace("-1.25", "NaN"), PARROT.replace("top-2", "top-1")):
            with self.subTest(data=data), self.assertRaises(ValidationError):
                parse_parrot_csv(data)

    def test_parrot_rejects_empty_and_unknown_schema(self):
        for data in (HEADER, "reaction,score\nCCO>>CC=O,0.4\n", HEADER.replace("scores", "scores,scores")):
            with self.subTest(data=data), self.assertRaises(ValidationError):
                parse_parrot_csv(data)

    def test_askcos_preserves_unknown_roles_kelvin_and_amount_units(self):
        raw = [{"agents": [{"smi_or_name": "CCO", "role": "REACTANT", "amt": 1},
                           {"smi_or_name": "O", "amt": 23}],
                "temperature": 298.15, "score": None}]
        candidates, _ = parse_askcos_v2(json.dumps(raw))
        candidate = candidates[0]
        self.assertEqual(candidate["temperature_unit"], "K")
        self.assertEqual(candidate["temperature_original"], 298.15)
        self.assertEqual(candidate["unassigned_agents"], ["O"])
        self.assertEqual(candidate["solvents"], [])
        self.assertIsNone(candidate["agents"][1]["amt_unit"])
        self.assertIsNone(candidate["score"])

    def test_askcos_raw_predict_and_missing_temperature(self):
        raw = [{"reactants": {"CCO": 1}, "reagents": {"O": 12.5},
                "temperature": None, "reagents_score": 0}]
        candidates, _ = parse_askcos_v2(json.dumps(raw), raw_predict=True)
        self.assertEqual(candidates[0]["score"], 0)
        self.assertIsNone(candidates[0]["temperature_unit"])
        self.assertIsNone(candidates[0]["agents"][1]["amt_unit"])

    def test_askcos_rejects_gateway_and_v1_and_unknown_role(self):
        for raw in ({"result": []}, [[25, "O", "", ""]],
                    [{"agents": [{"smi_or_name": "O", "role": "solvent"}], "temperature": 298, "score": 0.2}]):
            with self.subTest(raw=raw), self.assertRaises(ValidationError):
                parse_askcos_v2(json.dumps(raw))


class RunTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="synthetic_model_io_test_")
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.run = self.repo / "runs" / "synthetic-only"
        (self.run / "raw").mkdir(parents=True)
        self.target = {"target_id": "synthetic-only", "smiles": "CC(=O)O"}
        write_json(self.run / "target.json", self.target)
        self.config = {"conditions": {"top_k_per_model_per_step": 3,
                                      "primary_model": "askcos_context_recommender", "comparison_model": "parrot"},
                       "yields": {"model_ids": ["rxn_yields", "drfp_regressor"]}}
        write_json(self.run / "config.json", self.config)
        (self.run / "raw" / "route.json").write_text('{"fixture":"SYNTHETIC TEST ONLY"}', encoding="utf-8")
        self.results = {"schema_version": 1, "target_id": "synthetic-only", "target_smiles": self.target["smiles"],
                        "stage_status": {"routes": "ok", "conditions": "not_run", "yields": "not_run"},
                        "routes": [{"route_id": "R01", "model_id": "aizynthfinder", "status": "ok",
                                    "raw_path": "raw/route.json", "steps": [
                                        {"step_id": "S01", "reaction_smiles": "CCO>>CC=O", "reactants": ["CCO"], "product_smiles": "CC=O"},
                                        {"step_id": "S02", "reaction_smiles": "CC=O>>CC(=O)O", "reactants": ["CC=O"], "product_smiles": "CC(=O)O"}]}],
                        "conditions": [], "yields": [], "failures": [], "models": [], "literature": []}
        write_json(self.run / "results.json", self.results)

    def prepared(self):
        return prepare(self.run, "R01", "Synthetic test selection only", self.repo)

    def execution(self, model, step, response):
        manifest = read_json(self.run / "inputs/conditions/R01/manifest.json")
        entry = next(s for s in manifest["steps"] if s["step_id"] == step)
        data = {"format": "project-model-execution-v1", "model_id": model,
                "executed": True, "exit_code": 0, "source_revision": "SYNTHETIC_TEST_ONLY",
                "checkpoint_identity": "SYNTHETIC_TEST_ONLY", "checkpoint_sha256": "a" * 64,
                "started_utc": "2026-01-01T00:00:00Z", "finished_utc": "2026-01-01T00:00:01Z",
                "argv": ["SYNTHETIC_TEST_ONLY"], "input_sha256": entry["inputs"][model]["sha256"],
                "response_sha256": sha256_bytes(response.read_bytes())}
        path = self.repo / "execution.json"
        write_json(path, data)
        return path

    def review(self, model="rxn_yields", applicability="out_of_domain"):
        return {"format": "project-yield-review-v1", "model_id": model, "route_id": "R01", "step_id": "S01",
                "reaction_smiles": "CCO>>CC=O", "reaction_family": "SYNTHETIC TEST ONLY",
                "training_reaction_family": "SYNTHETIC TEST ONLY", "training_substrate_scope": "SYNTHETIC TEST ONLY",
                "training_condition_scope": "SYNTHETIC TEST ONLY", "checkpoint_identity": "SYNTHETIC TEST ONLY",
                "checkpoint_sha256": "b" * 64, "training_sources": ["https://example.invalid/synthetic-only"],
                "reason": "SYNTHETIC TEST ONLY; not an actual chemical domain judgment.",
                "assessment": {"reaction_family_match": applicability == "in_domain",
                               "substrate_scope_match": applicability == "in_domain", "condition_scope_match": applicability == "in_domain"},
                "applicability": applicability, "prediction": None}

    def prediction(self, value=0):
        (self.run / "raw/prediction.txt").write_text(f"SYNTHETIC TEST ONLY: {value}", encoding="utf-8")
        (self.run / "raw/execution.log").write_text("SYNTHETIC TEST ONLY", encoding="utf-8")
        return {"format": "project-recorded-yield-output-v1", "scale": "percent", "raw_value": value,
                "value_percent": value, "raw_path": "raw/prediction.txt", "execution_log_path": "raw/execution.log",
                "extraction": "SYNTHETIC TEST ONLY", "executed_input": "CCO>>CC=O",
                "scale_conversion": {"kind": "identity_percent", "source": "SYNTHETIC TEST ONLY"}}

    def test_prepare_official_txt_json_and_id_map_no_execution(self):
        output = self.prepared()
        self.assertEqual((output / "S01.parrot.txt").read_text(), "CCO>>CC=O\n")
        self.assertEqual(read_json(output / "S01.askcos.json"), {"smiles": "CCO>>CC=O", "n_conditions": 3})
        results = read_json(self.run / "results.json")
        self.assertEqual(results["selected_route_id"], "R01")
        self.assertEqual(results["stage_status"]["conditions"], "not_run")
        self.assertEqual(results["conditions"], [])
        self.assertIn("S01", (output / "step_mapping.csv").read_text())
        manifest = read_json(output / "manifest.json")
        for step in manifest["steps"]:
            for model_id, item in step["inputs"].items():
                template = read_json(self.run / item["execution_template_path"])
                self.assertEqual(template["format"], "project-model-execution-v1")
                self.assertEqual(template["model_id"], model_id)
                self.assertIs(template["executed"], False)
                self.assertEqual(template["input_sha256"], sha256_bytes((self.run / item["path"]).read_bytes()))
                self.assertIsNone(template["response_sha256"])
                self.assertEqual(template["argv"], [])

    def test_prepare_refuses_reselection_or_literature_route(self):
        self.results["routes"][0]["model_id"] = "literature"
        write_json(self.run / "results.json", self.results)
        with self.assertRaises(ValidationError):
            self.prepared()
        self.results["routes"][0]["model_id"] = "aizynthfinder"
        write_json(self.run / "results.json", self.results)
        self.prepared()
        with self.assertRaises(ValidationError):
            self.prepared()

    def test_prepare_refuses_initial_not_run_and_actual_no_route(self):
        for status in ("not_run", "no_route"):
            data = copy.deepcopy(self.results)
            data["routes"] = []
            data["stage_status"]["routes"] = status
            if status == "no_route":
                data["failures"] = [{"stage": "routes", "model_id": "aizynthfinder", "status": "no_route",
                                     "reason": "SYNTHETIC TEST ONLY", "raw_path": "raw/route.json"}]
            write_json(self.run / "results.json", data)
            with self.subTest(status=status), self.assertRaises(ValidationError):
                self.prepared()
            self.assertFalse((self.run / "inputs").exists())
            self.assertEqual(read_json(self.run / "results.json"), data)

    def test_partial_coverage_never_becomes_ok_early(self):
        self.prepared()
        for step in ("S01", "S02"):
            for model in ("parrot", "askcos_context_recommender"):
                response = self.repo / ("response.csv" if model == "parrot" else "response.json")
                if model == "parrot":
                    response.write_text(PARROT if step == "S01" else PARROT.replace("CCO>>CC=O", "CC=O>>CC(=O)O"))
                else:
                    response.write_text(json.dumps([{"agents": [], "temperature": None, "score": None}]))
                raw = response.read_bytes()
                execution = self.execution(model, step, response)
                record = import_conditions(self.run, "R01", step, model, response, execution, repo_root=self.repo)
                self.assertEqual((self.run / record["raw_path"]).read_bytes(), raw)
                results = read_json(self.run / "results.json")
                provenance = read_json(self.run / results["models"][-1]["raw_path"])
                snapshot = provenance["parser_sources"]
                shipped_sources = Path(__file__).resolve().parents[1] / "config/model_sources.json"
                self.assertEqual(snapshot["sha256"], sha256_bytes(shipped_sources.read_bytes()))
                self.assertEqual(snapshot["model"]["model_id"], model)
                self.assertTrue(snapshot["model"]["files"])
                self.assertNotEqual(snapshot["model"]["inspected_commit"], provenance["source_revision"])
                expected = "ok" if (step, model) == ("S02", "askcos_context_recommender") else "partial"
                self.assertEqual(results["stage_status"]["conditions"], expected)
                validate_results(results, self.target, self.run)

    def test_mutated_input_and_wrong_output_hash_are_refused(self):
        output = self.prepared()
        response = self.repo / "output.csv"
        response.write_text(PARROT)
        execution = self.execution("parrot", "S01", response)
        response.write_text(PARROT + "\n")
        with self.assertRaises(ValidationError):
            import_conditions(self.run, "R01", "S01", "parrot", response, execution, repo_root=self.repo)
        (output / "S01.parrot.txt").write_text("CO>>C=O\n")
        with self.assertRaises(ValidationError):
            import_conditions(self.run, "R01", "S01", "parrot", response, execution, repo_root=self.repo)
        self.assertEqual(read_json(self.run / "results.json")["conditions"], [])

    def test_duplicate_import_does_not_overwrite(self):
        self.prepared()
        response = self.repo / "output.csv"
        response.write_text(PARROT)
        execution = self.execution("parrot", "S01", response)
        record = import_conditions(self.run, "R01", "S01", "parrot", response, execution, repo_root=self.repo)
        before = (self.run / record["raw_path"]).read_bytes()
        with self.assertRaises(ValidationError):
            import_conditions(self.run, "R01", "S01", "parrot", response, execution, repo_root=self.repo)
        self.assertEqual((self.run / record["raw_path"]).read_bytes(), before)

    def test_out_of_domain_is_null_not_zero(self):
        self.prepared()
        review = self.repo / "review.json"
        write_json(review, self.review())
        record = import_yield_review(self.run, "R01", "S01", review, self.repo)
        self.assertEqual(record["status"], "not_applicable")
        self.assertIsNone(record["value_percent"])
        self.assertFalse(record["applicable_as_yield_prediction"])

    def test_yield_numeric_rejected_for_out_of_domain_or_unknown(self):
        self.prepared()
        for applicability in ("out_of_domain", "unknown"):
            review = self.review(applicability=applicability)
            review["prediction"] = self.prediction(55)
            with self.subTest(applicability=applicability), self.assertRaises(ValidationError):
                validate_yield_review(review, {"reaction_smiles": "CCO>>CC=O"}, "R01", "S01")

    def test_actual_zero_preserved_with_in_domain_evidence(self):
        self.prepared()
        data = self.review(applicability="in_domain")
        data["prediction"] = self.prediction(0)
        path = self.repo / "review.json"
        write_json(path, data)
        record = import_yield_review(self.run, "R01", "S01", path, self.repo)
        self.assertEqual(record["value_percent"], 0)
        self.assertEqual(record["status"], "ok")

    def test_numeric_yield_raw_and_execution_contents_are_bundled(self):
        self.prepared()
        data = self.review(applicability="in_domain")
        data["prediction"] = self.prediction(55)
        output_bytes = (self.run / data["prediction"]["raw_path"]).read_bytes()
        log_bytes = (self.run / data["prediction"]["execution_log_path"]).read_bytes()
        path = self.repo / "review.json"
        write_json(path, data)
        import_yield_review(self.run, "R01", "S01", path, self.repo)
        results = read_json(self.run / "results.json")
        # build_bundle obtains its evidence through this exact validator. Test
        # the emitted bundle entry, not just the unused source file on disk.
        evidence = validate_results(results, self.target, self.run)
        provenance_path = results["models"][-1]["raw_path"]
        bundled = next(entry for entry in evidence if entry["path"] == provenance_path)
        provenance = json.loads(bundled["content"])
        self.assertEqual(provenance["raw_path"]["content"].encode(), output_bytes)
        self.assertEqual(provenance["raw_path"]["sha256"], sha256_bytes(output_bytes))
        self.assertEqual(provenance["execution_log_path"]["content"].encode(), log_bytes)
        self.assertEqual(provenance["execution_log_path"]["sha256"], sha256_bytes(log_bytes))

    def test_in_domain_review_without_inference_does_not_require_checkpoint_hash(self):
        self.prepared()
        for model in ("rxn_yields", "drfp_regressor"):
            data = self.review(model=model, applicability="in_domain")
            data["checkpoint_sha256"] = None
            path = self.repo / "review.json"
            write_json(path, data)
            record = import_yield_review(self.run, "R01", "S01", path, self.repo)
            self.assertEqual(record["status"], "blocked")
            self.assertIsNone(record["value_percent"])
            self.assertFalse(record["applicable_as_yield_prediction"])

    def test_literature_source_path_or_label_cannot_be_wrapped_as_yield(self):
        self.prepared()
        for field in ("raw_path", "execution_log_path"):
            for source_kind in ("path", "json_label", "nested_json_label", "csv_label"):
                data = self.review(applicability="in_domain")
                data["prediction"] = self.prediction(55)
                if source_kind == "path":
                    relative = "raw/Literature/source.txt"
                    content = "SYNTHETIC LITERATURE TEST ONLY"
                elif source_kind == "json_label":
                    relative = "raw/neutral_name.json"
                    content = json.dumps({"evidence_type": "literature", "value": 55})
                elif source_kind == "nested_json_label":
                    relative = "raw/neutral_name.log"
                    content = json.dumps({"original": [{"evidence_type": "literature", "value": 55}]})
                else:
                    relative = "raw/neutral_name.csv"
                    content = "evidence_type,value\nliterature,55\n"
                source = self.run / relative
                source.parent.mkdir(parents=True, exist_ok=True)
                source.write_text(content, encoding="utf-8")
                data["prediction"][field] = relative
                path = self.repo / "review.json"
                write_json(path, data)
                with self.subTest(field=field, source_kind=source_kind), self.assertRaises(ValidationError):
                    import_yield_review(self.run, "R01", "S01", path, self.repo)
                self.assertEqual(read_json(self.run / "results.json")["yields"], [])
                self.assertFalse((self.run / "raw/yields").exists())

    def test_known_literature_snapshot_and_renamed_copy_are_rejected(self):
        self.prepared()
        original = self.run / "raw/source.txt"
        original.write_text("SYNTHETIC LITERATURE SNAPSHOT WITHOUT JSON LABEL", encoding="utf-8")
        copy_path = self.run / "raw/renamed_source.txt"
        copy_path.write_bytes(original.read_bytes())
        results = read_json(self.run / "results.json")
        results["literature"].append({"source_id": "synthetic-literature", "evidence_type": "literature",
                                      "ai_inference_executed": False, "url": "https://example.invalid/literature",
                                      "target_id": self.target["target_id"], "raw_path": "raw/source.txt",
                                      "sha256": sha256_bytes(original.read_bytes())})
        write_json(self.run / "results.json", results)
        for field in ("raw_path", "execution_log_path"):
            for relative in ("raw/source.txt", "raw/renamed_source.txt"):
                data = self.review(applicability="in_domain")
                data["prediction"] = self.prediction(55)
                data["prediction"][field] = relative
                path = self.repo / "review.json"
                write_json(path, data)
                with self.subTest(field=field, source=relative), self.assertRaises(ValidationError):
                    import_yield_review(self.run, "R01", "S01", path, self.repo)
        self.assertEqual(read_json(self.run / "results.json")["yields"], [])

    def test_unverified_checkpoint_or_drfp_alone_cannot_supply_yield(self):
        for model in ("drfp", "drfp_regressor", "rxn_yields"):
            data = self.review(model=model, applicability="in_domain")
            data["prediction"] = self.prediction(55)
            if model == "rxn_yields":
                data["checkpoint_sha256"] = None
            with self.subTest(model=model), self.assertRaises(ValidationError):
                validate_yield_review(data, {"reaction_smiles": "CCO>>CC=O"}, "R01", "S01")

    def test_yield_standardization_checked_and_no_clipping(self):
        data = self.review(applicability="in_domain")
        data["prediction"] = self.prediction(55)
        data["prediction"].update(raw_value=0.5, scale_conversion={"kind": "standardized_to_percent",
                                           "training_mean": 45, "training_std": 20, "source": "SYNTHETIC TEST ONLY"})
        status, value = validate_yield_review(data, {"reaction_smiles": "CCO>>CC=O"}, "R01", "S01")
        self.assertEqual((status, value), ("ok", 55))
        data["prediction"]["value_percent"] = 100
        with self.assertRaises(ValidationError):
            validate_yield_review(data, {"reaction_smiles": "CCO>>CC=O"}, "R01", "S01")
        data["prediction"] = self.prediction(125)
        with self.assertRaises(ValidationError):
            validate_yield_review(data, {"reaction_smiles": "CCO>>CC=O"}, "R01", "S01")

    def test_failure_requires_real_log_and_never_fills_candidates(self):
        self.prepared()
        with self.assertRaises(ValidationError):
            record_limitation(self.run, "R01", "S01", "conditions", "parrot", "failed_execution", "Synthetic failure", repo_root=self.repo)
        log = self.repo / "original.log"
        log.write_text("SYNTHETIC TEST ONLY: process failed", encoding="utf-8")
        record = record_limitation(self.run, "R01", "S01", "conditions", "parrot", "failed_execution",
                                   "SYNTHETIC TEST ONLY", log, self.repo)
        self.assertEqual(record["candidates"], [])
        self.assertEqual(record["status"], "failed_execution")
        validate_results(read_json(self.run / "results.json"), self.target, self.run)


if __name__ == "__main__":
    unittest.main()
