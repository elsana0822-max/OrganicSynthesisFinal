import json
import sys
import tempfile
import unittest
from pathlib import Path
from docx import Document

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import report_content_gate as gate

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
        source = "## 검수 section"
        text = ("이 보고서는 Celecoxib의 pyrazole N1, C3, C5 치환기와 sulfonamide를 설명한다. "
                "Claisen 단계와 pyrazole 생성 반응을 정방향 그림으로 제시한다. "
                "## 조건 검토 AIZ-R01-S01 AIZ-R01-S02 ASKCOS Parrot Kelvin °C 후보를 검토했다. "
                "## 수율 검토 DRFP MAE 19.9857 RMSE 23.8306 R2 0.0782 baseline 미산출. "
                "## MOPAC GNORM HOMO LUMO gap 미수렴을 함께 대조했다. "
                "## 물성 분석 MPBPWIN WSKOWWIN Discovery Studio RDKit Bürgi-Dunitz. "
                "## 종합 판단 문헌 100% 90% AI 우선 검토. "
                "## 참고문헌 DOI 10.1039/D0RE00346H revision 출처 미실행.")
        body = source + "\n\n" + text + "\n"
        refs = {"route.png": "Figure 1", "holdout.png": "Figure 2", "domain.png": "Figure 3",
                "epi.png": "Figure 4", "ds.png": "Figure 5", "rdkit.png": "Figure 6"}
        body += "\n".join(f"{label}: ![{label}]({name})" for name, label in refs.items())
        self.report.write_text(body + "\n", encoding="utf-8")
        criteria = []
        for key in gate.EXPECTED:
            criteria.append({
                "id": key, "status": "PASS", "report_location": source.splitlines()[0],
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
        self.review.write_text(json.dumps({"schema_version": 2, "content_review": {"criteria": criteria}},
                                          ensure_ascii=False), encoding="utf-8")
        self.bundle.write_text(json.dumps({
            "evidence": [{"path": "evidence.json"}],
            "figures": [{"path": name, "sha256": gate.digest(data)} for name, data in figure_bytes.items()],
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_complete_body_and_review_pass(self):
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "PASS", result["failures"])

    def test_review_template_cannot_make_missing_body_pass(self):
        self.report.write_text("A report with none of the required evidence.", encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("section-specific body excerpt" in error for error in result["failures"]))

    def test_missing_source_and_figure_are_rejected(self):
        review = json.loads(self.review.read_text(encoding="utf-8"))
        review["content_review"]["criteria"][0]["evidence_paths"] = ["../outside.json"]
        review["content_review"]["criteria"][0]["figure_paths"] = ["missing.png"]
        self.review.write_text(json.dumps(review), encoding="utf-8")
        result = gate.run_gate(self.report, self.review, self.bundle, self.root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("Path must be repository relative" in error or "not linked in bundle" in error
                            for error in result["failures"]))

    def test_docx_pass_requires_actual_indexed_figure_bytes(self):
        report = self.root / "report.docx"
        body = Document()
        body.add_heading("## 검수 section", level=1)
        body.add_paragraph(self.report.read_text(encoding="utf-8"))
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
