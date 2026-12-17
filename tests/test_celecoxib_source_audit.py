import csv
import json
import hashlib
import sys
import unittest
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import rdMolDescriptors
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from report_semantic_checks import EPI_ROWS, MOPAC_TUPLES

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


class CelecoxibOriginalEvidenceAuditTests(unittest.TestCase):
    def test_product_identity_and_pyrazole_substituent_positions(self):
        target = read_json(RUN / "target.json")
        mol = Chem.MolFromSmiles(target["smiles"])
        self.assertIsNotNone(mol)
        self.assertEqual(rdMolDescriptors.CalcMolFormula(mol), target["molecular_formula"])
        self.assertEqual(Chem.MolToInchiKey(mol), target["inchikey"])
        self.assertEqual(target["molecular_formula"], "C17H14F3N3O2S")
        query = Chem.MolFromSmarts("Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1")
        self.assertTrue(mol.HasSubstructMatch(query))
        match = mol.GetSubstructMatch(query)
        self.assertEqual(mol.GetAtomWithIdx(match[5]).GetSymbol(), "C")  # C5 bearing p-tolyl
        self.assertEqual(mol.GetAtomWithIdx(match[7]).GetSymbol(), "C")  # C3 bearing CF3
        self.assertEqual(mol.GetAtomWithIdx(match[13]).GetSymbol(), "N")  # N1 bearing sulfamoylphenyl
        self.assertEqual(mol.GetAtomWithIdx(match[12]).GetSymbol(), "N")  # adjacent N2
        self.assertEqual(mol.GetAtomWithIdx(match[6]).GetSymbol(), "C")  # C4-H

    def test_chlorine_smiles_graph_semantics(self):
        cases = {"Cl": (0, "HCl"), "[ClH]": (0, "HCl"), "[Cl-]": (-1, "Cl-"), "[Cl]": (0, "Cl")}
        for smiles, (charge, formula) in cases.items():
            with self.subTest(smiles=smiles):
                mol = Chem.MolFromSmiles(smiles)
                atom = mol.GetAtomWithIdx(0)
                self.assertEqual(atom.GetFormalCharge(), charge)
                self.assertEqual(rdMolDescriptors.CalcMolFormula(mol), formula)
                self.assertEqual(atom.GetNumRadicalElectrons(), 1 if smiles == "[Cl]" else 0)

    def test_askcos_top_three_raw_fields_and_kelvin_conversion(self):
        expected = {
            "S01": [270.73196086585517, 269.9738682568073, 268.1166935920715],
            "S02": [301.81007832884785, 299.1054120361805, 298.6392867565155],
        }
        base = RUN / "raw/conditions/askcos_context_recommender/AIz-R01-LITEXP"
        for step, temperatures in expected.items():
            with self.subTest(step=step):
                rows = read_json(base / f"AIZ-R01-{step}/response.json")
                self.assertEqual(len(rows), 3)
                for row, temp in zip(rows, temperatures):
                    self.assertAlmostEqual(row["temperature"], temp, places=12)
                    self.assertAlmostEqual(row["temperature"] - 273.15,
                                           temp - 273.15, places=12)
                    self.assertIn("score", row)
        s01 = read_json(base / "AIZ-R01-S01/response.json")
        self.assertFalse(any(a["smi_or_name"] == "CO" for a in s01[0]["agents"]))
        self.assertTrue(any(a["smi_or_name"] == "CO" for a in s01[1]["agents"]))
        self.assertFalse(any(a["smi_or_name"] == "Cl" for a in s01[2]["agents"]))

    def test_parrot_scores_and_no_temperature_field(self):
        expected = {"S01": [-2.2676, -2.5014, -2.9515], "S02": [-1.2558, -2.1196, -2.5905]}
        for step, scores in expected.items():
            path = RUN / f"raw/parrot/AIZ-R01-{step}.top3.csv"
            with path.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual([r["top-k"] for r in rows], ["top-1", "top-2", "top-3"])
            self.assertEqual([float(r["scores"]) for r in rows], scores)
            self.assertTrue(all("temperature" not in r for r in rows))

    def test_mopac_gap_and_best_attempt_values_are_bound_to_raw_records(self):
        e02 = read_json(RUN / "analysis/experiment02/mopac/parsed/mopac_results.json")["results"]
        e03 = read_json(RUN / "analysis/experiment03/mopac_best_results.json")["structures"]
        self.assertEqual(len(e02), 6)
        self.assertEqual(len(e03), 6)
        for old in e02:
            new = next(x for x in e03 if x["structure_id"] == old["structure_id"])
            self.assertAlmostEqual(old["homo_lumo_gap_eV"], old["lumo_eV"] - old["homo_eV"], places=9)
            best = next(x for x in new["attempts"] if x["attempt_label"] == new["best_attempt"])
            self.assertAlmostEqual(best["homo_lumo_gap_eV"], best["lumo_eV"] - best["homo_eV"], places=9)
            self.assertAlmostEqual(best["gradient_norm_kcal_mol_A"], new["best_gradient_norm_kcal_mol_A"], places=9)
            self.assertFalse(new["gnorm_target_met"])

    def test_content_gate_mopac_tuples_match_same_attempt_raw_records(self):
        e02 = read_json(RUN / "analysis/experiment02/mopac/parsed/mopac_results.json")["results"]
        e03 = read_json(RUN / "analysis/experiment03/mopac_best_results.json")["structures"]
        aliases = {"4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione": "diketone",
                   "4-sulfamidophenylhydrazine": "hydrazine", "hydrogen chloride": "hcl"}
        for old in e02:
            identity = old["structure_id"]
            expected_old, expected_new = MOPAC_TUPLES[aliases.get(identity, identity)]
            values_old = (old["heat_of_formation_kcal_mol"], old["homo_eV"], old["lumo_eV"],
                          old["homo_lumo_gap_eV"], old["gradient_norm_kcal_mol_A"])
            for actual, expected in zip(values_old, expected_old):
                self.assertAlmostEqual(actual, float(expected), places=5)
            new = next(item for item in e03 if item["structure_id"] == identity)
            best = next(item for item in new["attempts"] if item["attempt_label"] == new["best_attempt"])
            values_new = (best["heat_of_formation_kcal_mol"], best["homo_eV"], best["lumo_eV"],
                          best["homo_lumo_gap_eV"], best["gradient_norm_kcal_mol_A"])
            for actual, expected in zip(values_new, expected_new):
                self.assertAlmostEqual(actual, float(expected), places=5)

    def test_mopac_reaction_center_charge_indices_match_sdf_atom_order(self):
        start_dir = RUN / "analysis/experiment02/mopac/preparation_v4/starting_structures_mmff94"
        best_sdf = RUN / "analysis/experiment03/mopac_best_arc_geometries_partial.sdf"
        best = {m.GetProp("structure_id"): m for m in Chem.SDMolSupplier(str(best_sdf), removeHs=False) if m}
        pairs = {
            "4-methylacetophenone": ("02_4_methylacetophenone.sdf", {1, 2}),
            "ethyl trifluoroacetate": ("03_ethyl_trifluoroacetate.sdf", {4}),
            "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione":
                ("04_4_4_4_trifluoro_1__4_methylphenyl_butane_1_3_dione.sdf", {6, 9}),
            "4-sulfamidophenylhydrazine": ("05_4_sulfamidophenylhydrazine.sdf", {1, 2}),
        }
        charges = {}
        with (RUN / "analysis/experiment03/mopac_best_atomic_charges.csv").open(
                encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                charges[(row["structure_id"], int(row["atom_index_1based"]))] = float(row["net_charge_e"])
        for structure_id, (filename, atom_ids) in pairs.items():
            start = Chem.SDMolSupplier(str(start_dir / filename), removeHs=False)[0]
            output = best[structure_id]
            self.assertEqual([a.GetSymbol() for a in start.GetAtoms()],
                             [a.GetSymbol() for a in output.GetAtoms()])
            self.assertEqual([a.GetIdx() + 1 for a in start.GetAtoms() if a.GetSymbol() in {"C", "N", "O"}],
                             [a.GetIdx() + 1 for a in output.GetAtoms() if a.GetSymbol() in {"C", "N", "O"}])
            for atom_id in atom_ids:
                self.assertIn((structure_id, atom_id), charges)

    def test_drfp_metrics_and_required_existing_figures(self):
        metrics = read_json(RUN / "analysis/experiment05/drfp_rf_metrics.json")
        audit = read_json(RUN / "analysis/experiment05/uspto_yield_audit.json")
        self.assertEqual(metrics["rows"], {"train": 9564, "test": 2391})
        self.assertEqual(metrics["seed"], 42)
        self.assertEqual(metrics["model"], "scikit-learn RandomForestRegressor")
        self.assertEqual(metrics["settings"], {"n_estimators": 120, "max_depth": 20,
                                               "min_samples_leaf": 3, "max_features": "sqrt",
                                               "n_jobs": 2, "random_state": 42})
        self.assertEqual(metrics["fingerprint"], "DRFP 2048-bit, default min_radius=0 radius=3 rings=true")
        self.assertAlmostEqual(metrics["test"]["MAE_percentage_points"], 19.985710208757766)
        self.assertAlmostEqual(metrics["test"]["RMSE_percentage_points"], 23.830592820675115)
        self.assertAlmostEqual(metrics["test"]["R2"], 0.0782459018197108)
        self.assertAlmostEqual(metrics["baseline_test"]["MAE_percentage_points"], 20.947925567626953)
        self.assertAlmostEqual(metrics["baseline_test"]["RMSE_percentage_points"], 24.830064528554644)
        self.assertAlmostEqual(metrics["baseline_test"]["R2"], -0.0006935596466064453)
        self.assertEqual(audit["rows"], 36564)
        self.assertEqual(set(audit["cross_split_overlap_unique_reactions"].values()), {12188})
        self.assertEqual(audit["class_screens"]["claisen"]["train"], 95)
        self.assertEqual(audit["class_screens"]["pyrazole_cyclocondensation"]["train"], 14)
        for name in ("drfp_holdout_vs_baseline.png", "drfp_domain_support.png"):
            self.assertTrue((RUN / "analysis/experiment05" / name).is_file())

    def test_epi_ds_and_rdkit_results_keep_original_scope_and_figures(self):
        e06 = read_json(RUN / "analysis/experiment06/experiment06_results.json")
        e08 = read_json(RUN / "analysis/experiment08/experiment08_results.json")
        sol = e06["epi_suite"]["predicted_properties"]["water_solubility"]
        self.assertEqual((sol["value"], sol["unit"], sol["method"]),
                         (4.341, "mg/L at 25 deg C", "WSKOW v1.42"))
        self.assertEqual(sol["previously_not_run"], True)
        compounds = e08["epi_suite"]["additional_molecules"]
        self.assertEqual(len(compounds), 3)
        hydrazine = next(x for x in compounds if "hydrazine" in x["name"].lower())
        self.assertIn("free base", hydrazine["name"])
        self.assertEqual(hydrazine["input_smiles"], "NNc1ccc(S(N)(=O)=O)cc1")
        for item in compounds:
            raw = RUN / item["raw_summary"]
            self.assertTrue(raw.is_file())
            self.assertEqual(hashlib.sha256(raw.read_bytes()).hexdigest(), item["raw_summary_sha256"])
        ds = e06["discovery_studio_followup"]
        self.assertEqual(len(ds["images"]), 3)
        for image in ds["images"]:
            self.assertTrue((RUN / image["path"]).is_file())
        self.assertEqual(e08["discovery_studio_and_geometry"]["latest_gui_retry"]["status"],
                         "FAILED_RENDER_BLACK_GRAPHICS_VIEW")
        self.assertTrue((RUN / "analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png").is_file())
        self.assertTrue((RUN / "analysis/experiment08/figures/reaction_center_atom_mapping.png").is_file())

    def test_content_gate_epi_mp_bp_facts_match_experiment_records(self):
        e07 = read_json(RUN / "analysis/experiment07/experiment07_results.json")["episuite"]["tested_compound"]
        predictions = e07["predictions"]
        self.assertEqual(EPI_ROWS["4-methylacetophenone"],
                         (f"{predictions['selected_mp_c']:.2f}", f"{predictions['bp_c']:.2f}"))
        e08 = read_json(RUN / "analysis/experiment08/experiment08_results.json")["epi_suite"]["additional_molecules"]
        mapping = {item["name"].casefold(): item for item in e08}
        expected = {
            "ethyl trifluoroacetate": "Ethyl trifluoroacetate",
            "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione": "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione",
            "4-sulfamidophenylhydrazine": "4-sulfamidophenylhydrazine free base",
        }
        for contract_name, source_name in expected.items():
            item = mapping[source_name.casefold()]
            self.assertEqual(EPI_ROWS[contract_name],
                             (f"{item['predicted_mp_c']:.2f}", f"{item['predicted_bp_c']:.2f}"))
        e06 = read_json(RUN / "analysis/experiment06/experiment06_results.json")
        celecoxib = e06["epi_suite"]["predicted_properties"]
        self.assertEqual(EPI_ROWS["celecoxib"],
                         (f"{celecoxib['melting_point']['value']:.2f}", f"{celecoxib['boiling_point']['value']:.2f}"))


if __name__ == "__main__":
    unittest.main()
