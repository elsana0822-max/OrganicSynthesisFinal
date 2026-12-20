import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from docx import Document

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import report_content_gate as gate
import report_semantic_checks as semantics

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local"


class ReportContentGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "evidence.json").write_text("{}", encoding="utf-8")
        source_figures = {
            "route.png": RUN / "analysis/experiment08/figures/celecoxib_full_two_step_route.png",
            "holdout.png": RUN / "analysis/experiment05/drfp_holdout_vs_baseline.png",
            "domain.png": RUN / "analysis/experiment05/drfp_domain_support.png",
            "epi.png": RUN / "analysis/experiment08/figures/askcos_temperature_epi_mp_comparison.png",
            "ds.png": RUN / "analysis/experiment06/figures/discovery_studio_celecoxib_figure.png",
            "rdkit.png": RUN / "analysis/experiment07/figures/reaction_center_approach_vectors_3d.png",
        }
        figure_bytes = {}
        for name, source in source_figures.items():
            data = source.read_bytes()
            figure_bytes[name] = data
            (self.root / name).write_bytes(data)
        self.report = self.root / "report.md"
        self.review = self.root / "review.json"
        self.bundle = self.root / "bundle.json"
        self.output = self.root / "gate.json"
        text = """## Synthesis route and mechanism
Celecoxib pyrazole N1, C3, C5 substitution and sulfonamide connectivity, Claisen condensation and ring formation are described with structures and chemistry.

## S01 conditions and S02 conditions ASKCOS temperature
AIZ-R01-S01 and AIZ-R01-S02 ASKCOS and Parrot condition candidates, Kelvin and Celsius values are compared.

## Yield and DRFP
DRFP MAE 19.9857, RMSE 23.8306, R2 0.0782 and baseline are reported; AI yield remains unavailable; AI yield is null and \uBBF8\uC0B0\uCD9C.

## MOPAC electronic structure
MOPAC GNORM, HOMO, LUMO and gap are compared by attempt, with optimization convergence limitations and \uBBF8\uC218\uB834.

## Physical properties, structure visualization and accessibility
MPBPWIN, WSKOWWIN, Discovery Studio, RDKit and B\u00FCrgi-Dunitz accessibility are reported.

## Integrated discussion and conclusion
Literature yields 100% and 90% are distinguished from AI yield and stage-specific decisions; \uBB38\uD5CC \uC218\uC728 and \uC6B0\uC120 \uAC80\uD1A0.

## References and sources
DOI 10.1039/D0RE00346H, revision and source verification status \uCD9C\uCC98 and \uBBF8\uC2E4\uD589 are stated. RDKit 0-based and MOPAC 1-based atom indices are distinguished. S02 loses water by dehydration.
S01 literature conditions and AI yield null were assessed together. S02 literature conditions and AI yield null were assessed together.
The primary source is Chantal Scholtz and Darren L. Riley, Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib, Reaction Chemistry & Engineering, 2021, volume 6, pages 138-146, DOI 10.1039/D0RE00346H.
The EPI Suite Celecoxib WSKOWWIN estimate is 4.341 mg/L and log S is -4.944; this is an estimate, not a measurement."""
        rows = [
            ["S02", "terminal NH2-derived N2", "bonds to", "CF3-side carbonyl-derived C3"],
            ["S02", "aryl-bound N1", "bonds to", "aryl-side carbonyl-derived C5"],
            ["S02", "beta-diketone aryl-side carbonyl C5", "probe distance Å", "1.781 / 3.297", "RDKit 0-based"],
            ["S02", "beta-diketone CF3-side carbonyl C8", "probe distance Å", "2.666 / 2.666", "RDKit 0-based"],
            ["S01", "4-methylacetophenone", "temperature °C", "-5.03 to -2.42", "estimated MP °C", "7.85", "pure solid"],
            ["EPI", "4-methylacetophenone", "MP °C", "7.85", "BP °C", "209.72"],
            ["EPI", "ethyl trifluoroacetate", "MP °C", "-85.17", "BP °C", "60.16"],
            ["EPI", "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione", "MP °C", "56.47", "BP °C", "268.17"],
            ["EPI", "4-sulfamidophenylhydrazine free base", "MP °C", "131.93", "BP °C", "351.92"],
            ["EPI", "Celecoxib", "MP °C", "212.62", "BP °C", "500.04"],
            ["Experiment05 DRFP Random Forest", "jablonkagroup/uspto_yield", "revision 6dc5f59536eb7fa882bce73f3e3361452a2d2da0", "36564 rows; 11955 accepted; 9564/2391", "DRFP 2048 radius=3 min_radius=0 rings=true", "120 trees max depth 20 min leaf 3 sqrt; MAE 19.9857 RMSE 23.8306 R² 0.0782; baseline 20.9479 24.8301 -0.0007"],
            ["Buchwald-Hartwig Yield-BERT", "XGBoost", "separate model family"],
            ["MOPAC", "Celecoxib", "E02", "-173.31626 / -9.477 / -1.319 / 8.158 / 6.35967", "E03", "-173.21660 / -9.488 / -1.318 / 8.170 / 0.59832"],
            ["MOPAC", "4-methylacetophenone", "E02", "-37.40077 / -9.810 / -0.720 / 9.090 / 0.30596", "E03", "-37.32308 / -9.808 / -0.717 / 9.091 / 0.24989"],
            ["MOPAC", "ethyl trifluoroacetate", "E02", "-250.89123 / -11.948 / -0.610 / 11.338 / 0.88204", "E03", "-250.89355 / -11.947 / -0.610 / 11.337 / 0.41486"],
            ["MOPAC", "diketone", "E02", "-220.72638 / -9.945 / -1.157 / 8.788 / 1.26959", "E03", "-221.68246 / -9.953 / -1.133 / 8.820 / 0.50798"],
            ["MOPAC", "hydrazine free base", "E02", "-60.33245 / -8.858 / -0.546 / 8.312 / 9.28653", "E03", "-60.62200 / -8.839 / -0.583 / 8.256 / 1.34845"],
            ["MOPAC", "HCl", "E02", "-36.23526 / -11.744 / 2.561 / 14.305 / 1.80826", "E03-best (E02 retained)", "-36.23526 / -11.744 / 2.561 / 14.305 / 1.80826"],
            ["Celecoxib", "pyrazole N1", "4-sulfamoylphenyl", "C3", "CF3", "C5", "p-tolyl"],
            ["S01 literature", "sodium ethoxide", "sodium 1.4 equivalents", "stoichiometric base, not catalyst"],
            ["EPI WSKOWWIN", "Celecoxib", "4.341 mg/L", "log S -4.944", "estimated"],
            ["MOPAC E03 partial charge", "4-methylacetophenone", "MOPAC atom 1 alpha carbon", "-0.659809 e"],
            ["MOPAC E03 partial charge", "4-methylacetophenone", "MOPAC atom 2 carbonyl carbon", "+0.658777 e"],
            ["MOPAC E03 partial charge", "ethyl trifluoroacetate", "MOPAC atom 4 carbonyl carbon", "+0.587136 e"],
            ["MOPAC E03 partial charge", "diketone", "MOPAC atom 6 aryl-side carbonyl", "+0.652541 e"],
            ["MOPAC E03 partial charge", "diketone", "MOPAC atom 9 CF3-side carbonyl", "+0.560169 e"],
            ["MOPAC E03 partial charge", "hydrazine", "MOPAC atom 1 terminal nitrogen", "-0.430976 e"],
            ["MOPAC E03 partial charge", "hydrazine", "MOPAC atom 2 aryl-bound nitrogen", "-0.324624 e"],
        ]
        body = text + "\n\n" + "\n".join("| " + " | ".join(row) + " |" for row in rows) + "\n"
        refs = {"route.png": "Figure 1", "holdout.png": "Figure 2", "domain.png": "Figure 3",
                "epi.png": "Figure 4", "ds.png": "Figure 5", "rdkit.png": "Figure 6"}
        body += "\n".join(f"{label}: ![{label}]({name})" for name, label in refs.items())
        self.report.write_text(body + "\n", encoding="utf-8")
        criteria = []
        for key in gate.EXPECTED:
            criteria.append({
                "id": key, "status": "PASS", "report_location": "## " + key,
                "body_excerpt": text, "evidence_paths": ["evidence.json"],
                "numeric_check": {"status": "PASS", "method": "fixture comparison", "notes": "test only"},
                "figure_refs": (["Figure 1"] if key == "structure_mechanism" else
                                ["Figure 2", "Figure 3"] if key == "yields_drfp" else
                                ["Figure 4", "Figure 5", "Figure 6"] if key == "epi_ds_rdkit" else []),
                "figure_paths": (["route.png"] if key == "structure_mechanism" else
                                 ["holdout.png", "domain.png"] if key == "yields_drfp" else
                                 ["epi.png", "ds.png", "rdkit.png"] if key == "epi_ds_rdkit" else []),
                "reviewer_notes": "fixture only",
            })
        semantic_ids = gate.SEMANTIC_CHECK_IDS
        semantic_checks = []
        for check_id in semantic_ids:
            semantic_checks.append({
                "id": check_id, "status": "PASS", "manually_verified": True,
                "reviewer_id": "test-reviewer", "review_method": "Compared the row and prose with the fixture source record.",
                "report_excerpt": text,
                "evidence_paths": (["evidence.json", "ds.png"] if check_id == "figure_axis_caption_review"
                                   else ["evidence.json", "holdout.png", "domain.png"] if check_id == "drfp_visual_review"
                                   else ["evidence.json"]),
                "reviewer_notes": "Fixture review: checked the cited row relationships against source evidence.",
                **({"visual_inspection": {"reviewer_id": "test-reviewer", "axes_checked": True,
                                           "legend_checked": True, "caption_checked": True,
                                           "figure_path": "ds.png", "caption_excerpt": "Figure 5: ![Figure 5](ds.png)"}}
                   if check_id == "figure_axis_caption_review" else
                   {"visual_inspection": {"reviewer_id": "test-reviewer",
                                           "figure_paths": ["holdout.png", "domain.png"],
                                           "axes_checked": True, "legend_checked": True,
                                           "captions_checked": True}}
                   if check_id == "drfp_visual_review" else {}),
            })
        self.review.write_text(json.dumps({"schema_version": 3, "content_review": {"criteria": criteria},
                                           "semantic_review": {"schema_version": 1, "target_id": "celecoxib",
                                                               "checks": semantic_checks}},
                                          ensure_ascii=False), encoding="utf-8")
        self.bundle.write_text(json.dumps({
            "evidence": [{"path": "evidence.json"}],
            "target_evidence": [{"path": "evidence.json", "target_id": "celecoxib"}],
            "figures": [{"id": {"holdout.png": "drfp_performance", "domain.png": "drfp_domain"}.get(name, name),
                         "path": name, "sha256": gate.digest(data)} for name, data in figure_bytes.items()],
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_complete_body_and_review_pass(self):
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "PASS", result["failures"])

    def test_short_comparison_report_with_omitted_material_fails_completeness(self):
        facts = json.loads((RUN / "opencode/current/report_facts.json").read_text(encoding="utf-8"))
        short_text = (ROOT / "tests/fixtures/short_comparison_report.md").read_text(encoding="utf-8")
        failures = semantics.check_report_completeness(short_text, [], facts)
        self.assertTrue(any("route_completeness" in x for x in failures), failures)
        self.assertTrue(any("forward_reaction_smiles" in x for x in failures), failures)
        self.assertTrue(any("condition_candidate_completeness" in x for x in failures), failures)
        self.assertTrue(any("drfp_completeness" in x for x in failures), failures)

    def test_candidate_coverage_requires_all_twelve_row_bound_predictions(self):
        facts = json.loads((RUN / "opencode/current/report_facts.json").read_text(encoding="utf-8"))
        text = " ".join(step["step_id"] + " " + step["reaction_smiles"]
                         for step in facts["route"]["route_interpretation"]["expanded_forward_steps"])
        rows = [["AIz-R01", "β-diketone", "stock", "hydrazine"],
                ["AIz-R02", "enol", "tautomer", "diketone"],
                ["AIz-R03", "compressed", "one-step", "acetophenone"],
                ["AIz-R04", "fluoro", "N-arylation"],
                ["AIz-R05", "bromo", "N-arylation"]]
        for group in facts["conditions"]:
            for candidate in group["candidates"]:
                row = [group["step_id"], group["model_id"], f"rank {candidate['rank']}",
                       f"{candidate['score_name']} {candidate['score']:.8f}"]
                if candidate.get("temperature_original") is not None:
                    temp = candidate["temperature_original"]
                    row.extend([f"{temp:.5f} K", f"{temp - 273.15:.5f} °C"])
                    amounts = [agent["amt"] for agent in candidate.get("agents", [])
                               if agent.get("amt") is not None]
                    row.append(f"amt {amounts[0]:.8f}")
                rows.append(row)
        rows += [["MOPAC table", "heat of formation ΔHf (kcal/mol)", "HOMO (eV)", "LUMO (eV)", "gap (eV)", "GNORM"],
                 ["HCl", "E02 result retained", "not retried"],
                 ["Celecoxib", "KOWWIN", "log Kow", "3.47"],
                 ["Celecoxib", "vapor pressure 25 °C", "1.19e-09", "mm Hg"]]
        text += " HCl E02 result retained, not retried. Official split duplicated with identical records and leakage; internal holdout used. 36564 12188 11955 9564 2391 95 14 0.274194 0.386207 19.9857 23.8306 0.0782 20.9479 24.8301 -0.0007"
        self.assertEqual(semantics.check_report_completeness(text, rows, facts), [])
        incomplete_rows=rows[:]
        del incomplete_rows[5]
        failures = semantics.check_report_completeness(text, incomplete_rows, facts)
        self.assertTrue(any("condition_candidate_completeness" in x for x in failures), failures)

    def test_route_comparison_rows_require_five_distinct_disconnections(self):
        facts = json.loads((RUN / "opencode/current/report_facts.json").read_text(encoding="utf-8"))
        rows = [["AIz-R01", "β-diketone", "stock", "hydrazine"],
                ["AIz-R02", "enol", "tautomer", "diketone"],
                ["AIz-R03", "compressed", "one-step", "acetophenone"],
                ["AIz-R04", "fluoro", "N-arylation"],
                ["AIz-R05", "bromo", "N-arylation"]]
        self.assertFalse(any("route_completeness" in x
                             for x in semantics.check_report_completeness("", rows, facts)))
        failures = semantics.check_report_completeness("", rows[:-1], facts)
        self.assertTrue(any("AIz-R05" in x for x in failures), failures)

    def test_canonical_facts_must_match_active_handoff_hash(self):
        current=self.root/"runs/test-run/opencode/current"
        current.mkdir(parents=True)
        fact_data=b'{"target_id":"celecoxib"}\n'
        (current/"report_facts.json").write_bytes(fact_data)
        expected=gate.digest(fact_data)
        (current/"handoff_manifest.json").write_text(json.dumps({"run_id":"test-run",
            "authoring_materials":{"facts":expected}}),encoding="utf-8")
        bundle={"run_id":"test-run","target_evidence":[{"target_id":"celecoxib"}]}
        loaded,path,sha=gate.load_current_facts(self.root,self.root/"runs/test-run/opencode/current/report_bundle.json",bundle)
        self.assertEqual(loaded["target_id"],"celecoxib")
        self.assertEqual(path,"runs/test-run/opencode/current/report_facts.json")
        self.assertEqual(sha,expected)
        (current/"report_facts.json").write_text('{"target_id":"celecoxib","changed":true}\n',encoding="utf-8")
        with self.assertRaisesRegex(gate.GateError,"hash"):
            gate.load_current_facts(self.root,self.root/"runs/test-run/opencode/current/report_bundle.json",bundle)

    def test_review_template_cannot_make_missing_body_pass(self):
        self.report.write_text("A report with none of the required evidence.", encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("automatically extracted section excerpt" in error for error in result["failures"]))
        self.assertEqual(len(result["failures"]), len(set(result["failures"])))
        self.assertIn("report_content_or_completeness", result["failure_groups"])
        self.assertEqual(sum(len(rows) for rows in result["failure_groups"].values()), len(result["failures"]))
        self.assertEqual(result["max_author_revision_attempts"], 2)

    def test_missing_source_and_figure_are_rejected(self):
        bundle = json.loads(self.bundle.read_text(encoding="utf-8"))
        bundle["evidence"][0]["path"] = "missing-source.json"
        self.bundle.write_text(json.dumps(bundle), encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("Evidence file not found" in error or "source" in error.casefold()
                            for error in result["failures"]))

    def semantic_failures(self, edit):
        rows = [line.strip().strip("|").split("|") for line in self.report.read_text(encoding="utf-8").splitlines()
                if line.strip().startswith("|")]
        rows = [[cell.strip() for cell in row] for row in rows]
        text = self.report.read_text(encoding="utf-8")
        text, rows = edit(text, rows)
        return semantics.check_celecoxib_report(text, rows)

    def test_reversed_pyrazole_nitrogen_mapping_is_rejected_but_correct_rows_pass(self):
        failures = self.semantic_failures(lambda text, rows: (text, [r for r in rows if not (r[0] == "S02" and "N2" in " ".join(r))] + [
            ["S02", "terminal NH2-derived N2", "aryl-side C5"], ["S02", "aryl-bound N1", "CF3-side C3"]]))
        self.assertTrue(any("s02_connectivity" in failure for failure in failures))
        self.assertFalse(any("s02_connectivity" in failure for failure in semantics.check_celecoxib_report(
            self.report.read_text(encoding="utf-8"), [[c.strip() for c in line.strip().strip("|").split("|")]
                                                     for line in self.report.read_text(encoding="utf-8").splitlines()
                                                     if line.strip().startswith("|")])))

    def test_s02_dealkoxylation_claim_is_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (text + " S02 pyrazole formation eliminates ethoxide by dealkoxylation.", rows))
        self.assertTrue(any("s02_mechanism" in failure for failure in failures))

    def test_explicit_correction_of_wrong_mechanism_is_not_false_blocked(self):
        text = self.report.read_text(encoding="utf-8") + " S02 dealkoxylation is an incorrect description; this step is dehydration."
        failures = self.semantic_failures(lambda original, rows: (text, rows))
        self.assertFalse(any("S02 alcohol/ethoxide" in failure for failure in failures))

    def test_s01_probe_values_cannot_be_bound_to_acetophenone(self):
        def edit(text, rows):
            rows = [r for r in rows if "1.781" not in " ".join(r) and "2.666" not in " ".join(r)]
            rows += [["S01", "4-methylacetophenone", "probe distances", "1.781 / 3.297 / 2.666"]]
            return text, rows
        self.assertTrue(any("s01_accessibility_scope" in failure for failure in self.semantic_failures(edit)))

    def test_rdkit_and_mopac_index_bases_are_not_interchanged(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["RDKit 0-based atom 6 maps to aryl-side carbonyl C5"]]))
        self.assertTrue(any("atom_index_convention" in failure for failure in failures))

    def test_liquid_claim_below_melting_point_is_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["S01", "4-methylacetophenone", "-5.03 to -2.42", "MP 7.85", "liquid"]]))
        self.assertTrue(any("labeled liquid" in failure for failure in failures))

    def test_explicitly_unclaimed_liquid_state_is_not_false_blocked(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["S01", "4-methylacetophenone", "-5.03 to -2.42", "MP 7.85", "liquid assignment is not justified"]]))
        self.assertFalse(any("labeled liquid" in failure for failure in failures))

    def test_solution_liquid_state_is_not_mistaken_for_neat_reactant_state(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["S01", "4-methylacetophenone", "-5.03 to -2.42", "MP 7.85", "solution mixture is liquid"]]))
        self.assertFalse(any("labeled liquid" in failure for failure in failures))

    def test_askcos_amount_is_not_promoted_to_equivalents(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["ASKCOS", "amount 1.0", "1.0 eq"]]))
        self.assertTrue(any("experimental equivalent" in failure for failure in failures))

    def test_explicit_askcos_amount_caveat_is_not_false_blocked(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["ASKCOS", "amount 1.0", "not validated as experimental equivalents"]]))
        self.assertFalse(any("experimental equivalent" in failure for failure in failures))

    def test_species_smiles_name_mismatch_is_rejected_and_correct_pair_is_allowed(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [["ASKCOS", "solvent", "CO", "diethyl ether"]]))
        self.assertTrue(any("chemical_species_identity" in failure for failure in failures))
        corrected = self.semantic_failures(lambda text, rows: (text, rows + [["ASKCOS", "solvent", "CO", "methanol"]]))
        self.assertFalse(any("chemical_species_identity" in failure for failure in corrected))

    def test_wrong_epi_solubility_and_hydrazine_salt_assignment_are_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [
            ["EPI WSKOWWIN", "Celecoxib solubility", "8063 mg/L"],
            ["EPI MPBPWIN", "4-sulfamidophenylhydrazine hydrochloride", "MP 131.93 C", "BP 351.92 C"],
        ]))
        self.assertTrue(any("unverified solubility" in failure for failure in failures))
        self.assertTrue(any("assigned to hydrochloride" in failure for failure in failures))

    def test_rdkit_distance_direction_and_cross_solvent_pka_claims_are_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (
            text + " A shorter nearest-neighbor distance means easier access. Water pKa is higher than DMSO pKa.", rows))
        self.assertTrue(any("rdkit_distance_interpretation" in failure for failure in failures))
        self.assertTrue(any("pka_solvent_scope" in failure for failure in failures))
        corrected = self.semantic_failures(lambda text, rows: (
            text + " A shorter nearest-neighbor distance indicates crowding, not easier access. Water and DMSO pKa values are not directly comparable.", rows))
        self.assertFalse(any("rdkit_distance_interpretation" in failure or "pka_solvent_scope" in failure for failure in corrected))

    def test_mopac_reactive_charge_error_is_rejected_but_source_value_passes(self):
        def replace_charge(text, rows):
            rows = [r for r in rows if "MOPAC E03 partial charge" not in " ".join(r)]
            rows.append(["MOPAC E03 partial charge", "4-methylacetophenone", "MOPAC atom 1 alpha carbon", "-0.265 e"])
            return text, rows
        failures = self.semantic_failures(replace_charge)
        self.assertTrue(any("mopac_reactive_charges" in failure for failure in failures))
        baseline = self.semantic_failures(lambda text, rows: (text, rows))
        self.assertFalse(any("mopac_reactive_charges" in failure for failure in baseline))

    def test_celecoxib_para_cf3_structure_assignment_is_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (
            text + " Celecoxib contains a para-CF3-phenyl substituent on the product.", rows))
        self.assertTrue(any("structure_substitution" in failure for failure in failures))
        correction = self.semantic_failures(lambda text, rows: (
            text + " Celecoxib is not a para-CF3-phenyl compound; CF3 is at pyrazole C3.", rows))
        self.assertFalse(any("assigned to para-CF3-phenyl" in failure for failure in correction))

    def test_s02_rdkit_c5_c8_side_swap_is_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [
            ["S02 diketone", "RDKit 0-based C5", "CF3-side carbonyl"],
            ["S02 diketone", "RDKit 0-based C8", "aryl-side carbonyl"],
        ]))
        self.assertTrue(any("aryl-side/C5 and CF3-side/C8 assignments are reversed" in failure
                            for failure in failures))

    def test_hcl_neutral_species_and_chloride_anion_are_not_conflated(self):
        failures = self.semantic_failures(lambda text, rows: (text, rows + [
            ["ASKCOS agent", "[Cl-]", "HCl", "chloride"],
        ]))
        self.assertTrue(any("chloride anion is conflated" in failure for failure in failures))
        corrected = self.semantic_failures(lambda text, rows: (text, rows + [
            ["SMILES [ClH] is neutral HCl, not chloride ion"],
        ]))
        self.assertFalse(any("chemical_species_identity" in failure for failure in corrected))

    def test_catalyst_label_and_bad_value_in_conclusion_are_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (
            text + " S01 uses 1.4 equivalents of sodium ethoxide as a simple catalyst.\n"
                   "## 결론\nCelecoxib water solubility is 8063 mg/L.", rows))
        self.assertTrue(any("stoichiometric_base" in failure and "simple catalyst" in failure
                            for failure in failures))
        self.assertTrue(any("integrated_conclusion_consistency" in failure for failure in failures))

    def test_stoichiometric_base_claim_not_keyword(self):
        from report_semantic_checks import misstates_stoichiometric_base
        for correct in (
            "S01 NaOEt는 단순 촉매로 사용하지 않았다.",
            "S01 NaOEt는 촉매량으로 사용된 것이 아니다.",
            "S01 NaOEt를 단순 촉매로 사용한 것은 아니다.",
            "S01 NaOEt를 단순 촉매로 사용했다고 볼 수 없다.",
            "S01 NaOEt는 촉매가 아닌 화학량론적 염기이다.",
            "S01 NaOEt는 촉매로 보기 어렵고 화학량론적 염기로 투입되었다.",
            "S01 sodium ethoxide was not used as a catalyst.",
            "S01 sodium ethoxide is not a simple catalyst.",
            "S01 NaOEt는 화학량론적 염기이며 다른 촉매의 역할은 확인하지 않았다.",
        ):
            self.assertFalse(misstates_stoichiometric_base(correct), correct)
        for wrong in (
            "S01 NaOEt는 단순 촉매로 사용되었다.",
            "S01 NaOEt는 촉매량으로 투입되었다.",
            "S01 NaOEt는 화학량론적 염기라고 했지만 단순 촉매로 작용했다.",
            "S01 uses 1.4 equivalents of sodium ethoxide as a simple catalyst.",
            "S01 sodium ethoxide was used in a catalytic amount.",
        ):
            self.assertTrue(misstates_stoichiometric_base(wrong), wrong)

    def test_fragmented_or_incorrect_primary_citation_does_not_satisfy_citation_gate(self):
        def fragment(text, rows):
            text = text.replace(
                "The primary source is Chantal Scholtz and Darren L. Riley, Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib, Reaction Chemistry & Engineering, 2021, volume 6, pages 138-146, DOI 10.1039/D0RE00346H.",
                "The primary source is Scholtz and Riley.\nImproved batch and flow syntheses appeared in Reaction Chemistry & Engineering in 2021.\nVolume 6 pages 138-146.\nDOI 10.1039/D0RE00346H.")
            return text, rows
        failures = self.semantic_failures(fragment)
        self.assertTrue(any("reference_metadata" in failure for failure in failures))

    def test_all_five_epi_species_require_paired_mp_bp_rows(self):
        def edit(text, rows):
            return text, [r for r in rows if "hydrazine" not in " ".join(r).casefold()]
        self.assertTrue(any("4-sulfamidophenylhydrazine" in failure for failure in self.semantic_failures(edit)))

    def test_drfp_rf_settings_and_xgboost_family_are_separate(self):
        def edit(text, rows):
            rows = [r for r in rows if "random forest" not in " ".join(r).casefold()]
            rows.append(["Experiment05 XGBoost", "120", "20", "3", "sqrt"])
            text = text.replace("Experiment05 DRFP Random Forest", "Experiment05 DRFP XGBoost")
            return text, rows
        self.assertTrue(any("drfp_model_and_rf_settings" in failure for failure in self.semantic_failures(edit)))

    def test_mopac_attempt_values_must_share_material_row(self):
        def edit(text, rows):
            rows = [r for r in rows if "celecoxib" not in " ".join(r).casefold()]
            rows += [["MOPAC", "Celecoxib", "E02", "-173.21660 / -9.488 / -1.318 / 8.170 / 0.59832", "E03", "-173.31626 / -9.477 / -1.319 / 8.158 / 6.35967"]]
            return text, rows
        self.assertTrue(any("celecoxib E02/E03" in failure for failure in self.semantic_failures(edit)))

    def test_missing_stage_level_integration_is_rejected(self):
        failures = self.semantic_failures(lambda text, rows: (text.replace("S02 literature conditions and AI yield null were assessed together.", "S02 conditions remain under discussion."), rows))
        self.assertTrue(any("S02 needs a same-step" in failure for failure in failures))

    def test_visual_axis_caption_review_requires_actual_attestation(self):
        review = json.loads(self.review.read_text(encoding="utf-8"))
        visual = next(row for row in review["semantic_review"]["checks"] if row["id"] == "figure_axis_caption_review")
        visual["visual_inspection"]["axes_checked"] = False
        self.review.write_text(json.dumps(review, ensure_ascii=False), encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("actual visual inspection" in failure for failure in result["failures"]))

    def test_drfp_visual_review_requires_both_real_figure_assets(self):
        review = json.loads(self.review.read_text(encoding="utf-8"))
        visual = next(row for row in review["semantic_review"]["checks"] if row["id"] == "drfp_visual_review")
        visual["visual_inspection"]["figure_paths"] = ["holdout.png"]
        self.review.write_text(json.dumps(review, ensure_ascii=False), encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("both indexed DRFP" in failure for failure in result["failures"]))

    def test_cli_json_output_is_safe_for_legacy_cp949_windows_console(self):
        import io
        from contextlib import redirect_stdout

        class Cp949StrictWriter:
            def __init__(self):
                self.data = bytearray()
            def write(self, text):
                encoded = text.encode("cp949", errors="strict")
                self.data.extend(encoded)
                return len(text)
            def flush(self):
                return None

        output = self.root / "cp949-gate.json"
        writer = Cp949StrictWriter()
        result = {"schema_version": 1, "status": "FAIL", "note": "— Unicode report gate"}
        with patch.object(gate, "run_gate", return_value=result), redirect_stdout(writer):
            code = gate.main(["--report", "unused.docx", "--review", "unused.json",
                              "--bundle", "unused-bundle.json", "--output", str(output)])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(output.read_text(encoding="utf-8")), result)
        self.assertIn(b"\\u2014", bytes(writer.data))

    def test_unreviewed_semantic_check_cannot_be_marked_complete_by_content_checklist(self):
        review = json.loads(self.review.read_text(encoding="utf-8"))
        review["semantic_review"]["checks"][0]["manually_verified"] = False
        self.review.write_text(json.dumps(review, ensure_ascii=False), encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("actual semantic review" in failure for failure in result["failures"]))

    def test_docx_pass_requires_actual_indexed_figure_bytes(self):
        report = self.root / "report.docx"
        body = Document()
        body.add_heading("## 검수 section", level=1)
        markdown_lines = self.report.read_text(encoding="utf-8").splitlines()
        body.add_paragraph(self.report.read_text(encoding="utf-8"))
        table_rows = []
        for line in markdown_lines:
            if line.strip().startswith("|") and line.strip().endswith("|"):
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if not all(cell.replace(":", "").replace("-", "") == "" for cell in cells):
                    table_rows.append(cells)
                continue
            if line.startswith("## "):
                body.add_heading(line[3:], level=2)
            elif line.startswith("Figure"):
                body.add_paragraph(line)
            elif line and not line.startswith("!["):
                body.add_paragraph(line)
        for rowdata in table_rows:
            table = body.add_table(rows=1, cols=len(rowdata))
            for cell, value in zip(table.rows[0].cells, rowdata):
                cell.text = value
        for index, name in enumerate(("route.png", "holdout.png", "domain.png", "epi.png", "ds.png", "rdkit.png"), 1):
            body.add_paragraph(f"Figure {index}")
            body.add_picture(str(self.root / name), width=None)
        body.save(report)
        review = json.loads(self.review.read_text(encoding="utf-8"))
        result = gate.run_gate(report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "PASS", result["failures"])
        # A reviewer checklist cannot claim an indexed figure is in a DOCX when its bytes are absent.
        empty_docx = Document()
        empty_docx.add_paragraph(self.report.read_text(encoding="utf-8"))
        empty_docx.save(report)
        result = gate.run_gate(report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("not embedded in DOCX" in error for error in result["failures"]))


if __name__ == "__main__":
    unittest.main()
