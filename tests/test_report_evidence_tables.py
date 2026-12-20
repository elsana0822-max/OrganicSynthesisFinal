"""Regression checks using the retained actual source data, without model calls."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from report_evidence_tables import HEADINGS, assemble, exhibits, verify_rendered
from render_report import render
from report_content_gate import extract_report
from finalize_report import verify_docx_package
from report_semantic_checks import check_automatic_report, analysis_review_findings

CURRENT=ROOT/"runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"

class AutomaticEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.facts=json.loads((CURRENT/"report_facts.json").read_text(encoding="utf-8-sig"))
        self.draft="# Test\n\n"+"\n\n".join("## "+h+"\n\n검증용 문장입니다." for h in HEADINGS)

    def test_actual_source_coverage(self):
        _,tables,literals=exhibits(self.facts,ROOT)
        self.assertEqual(len(tables),14)
        self.assertEqual(sum(len(t["rows"])-1 for t in tables),71)
        self.assertEqual(sum(">>" in s for s in literals),2)
        self.assertEqual(sum(len(t["rows"])-1 for t in tables if "모델별 조건 후보" in t["title"]),12)
        self.assertTrue(any("-0.659809" in r for t in tables for r in t["rows"]))
        self.assertTrue(any("4.341" in c and "-4.944" in c for t in tables for r in t["rows"] for c in r))
        epi=next(t for t in tables if "MPBPWIN 및 WSKOWWIN" in t["title"])
        self.assertEqual(next(r for r in epi["rows"] if r[0]=="Celecoxib")[-1], "추가 물성 표 참조")
        self.assertEqual(next(r for r in epi["rows"] if r[0]=="4-MAP")[-1], "미확인")

    def test_prose_contract(self):
        with self.assertRaises(ValueError):
            assemble(self.draft+"\n| a | b |",self.facts,ROOT)
        with self.assertRaises(ValueError):
            assemble(self.draft.replace(HEADINGS[0],"different"),self.facts,ROOT)
        self.assertTrue(analysis_review_findings(self.draft))

    def test_render_exact_original_figures_and_detect_tampering(self):
        text,tables,_=assemble(self.draft,self.facts,ROOT)
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"assembled.md";p.write_text(text,encoding="utf-8")
            docx=p.with_suffix(".docx")
            render(p,docx,CURRENT,CURRENT/"required_figures.json")
            body,_,rows=extract_report(docx)
            self.assertEqual(check_automatic_report(body,rows,self.facts,ROOT),[])
            self.assertEqual(verify_docx_package(docx,CURRENT/"required_figures.json")["embedded_images"],10)
            row=next(r for r in rows if r[0]=="RF")
            row[1]="99.999"
            self.assertTrue(verify_rendered(body,rows,self.facts,ROOT))

if __name__=="__main__":
    unittest.main()
