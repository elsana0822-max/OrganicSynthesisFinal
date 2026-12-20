"""Regression for length diagnosis and lossless source-bound deduplication."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from report_budget import diagnose, plan
from report_evidence_tables import HEADINGS, assemble, exhibits, display_card_text, verify_rendered
from report_fact_contract import fact_cards
from report_prose_checks import check_author_prose
from finalize_report import preview_draft
from project import ValidationError

CURRENT = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"
FACTS = json.loads((CURRENT / "report_facts.json").read_text(encoding="utf-8-sig"))

def draft(parts):
    return "# 연구\n\n" + "\n\n".join("## "+h+"\n\n"+parts.get(h,"연구 검토 문장.") for h in HEADINGS)

class BudgetTests(unittest.TestCase):
    def test_protected_yield_facts_are_mandatory(self):
        _,_,literals = exhibits(FACTS, ROOT)
        text = "\n".join(literals)
        for s in ("USPTO milligram random split", "CalculatedYield", "TextMinedYield", "산술평균", "0–100% 범위 밖 label", "특허 추출"):
            self.assertIn(s,text)
        self.assertEqual(len(fact_cards(FACTS, ROOT)),21)

    def test_exact_duplicate_card_only_and_no_author_removal(self):
        _,tables,_=exhibits(FACTS,ROOT)
        card=next(c for c in fact_cards(FACTS,ROOT) if c["id"]=="HARNESS")
        literal=display_card_text(card,tables)
        source=draft({card["section"]:literal+"\n\n실제 비교는 추가 검증이 필요하다."})
        assembled,tables,literals=assemble(source,FACTS,ROOT)
        self.assertEqual(assembled.count(literal),1)
        self.assertIn(literal,literals)
        self.assertIn("실제 비교는 추가 검증이 필요하다.",assembled)
        rows=[r for t in tables for r in t["rows"]]
        self.assertFalse(verify_rendered(assembled,rows,FACTS,ROOT))
        self.assertTrue(verify_rendered(assembled.replace(literal,""),rows,FACTS,ROOT))
        altered=literal.replace("0회","미실행")
        combined,_,_=assemble(draft({card["section"]:altered}),FACTS,ROOT)
        self.assertIn(altered,combined)
        self.assertIn(literal,combined)

    def test_budget_no_absolute_char_gate_and_rounded_lists(self):
        self.assertEqual(sum(plan()["section_targets"].values()),13500)
        long="학술적인 문단 내용 "*1600
        self.assertFalse(diagnose(draft({HEADINGS[0]:long}),FACTS,ROOT)["substantial_over_budget_with_repetition"])
        numbers="-173.32 -9.48 -1.32 8.16 6.36 -173.22 -9.49 8.17 0.60"
        s=draft({HEADINGS[0]:long, HEADINGS[6]:numbers+"\n"+numbers+" 해석."})
        out=diagnose(s,FACTS,ROOT)
        self.assertTrue(out["substantial_over_budget_with_repetition"])
        self.assertEqual(len([c for c in out["redundancy_candidates"] if c["kind"]=="TABLE_NUMBER_LIST"]),2)
        self.assertTrue(out["protected_review"])

    def test_preflight_does_not_consume_preview_attempt(self):
        import finalize_report as finalizer
        finalizer.STAGING.mkdir(parents=True,exist_ok=True)
        numbers="-173.32 -9.48 -1.32 8.16 6.36 -173.22 -9.49 8.17 0.60"
        source=draft({HEADINGS[0]:"연구 설명 "*3000,HEADINGS[6]:numbers+"\n"+numbers+" 해석."})
        selected={"path":CURRENT.relative_to(ROOT).as_posix()}
        with tempfile.TemporaryDirectory(prefix="budget_test_",dir=finalizer.STAGING) as tmp:
            p=Path(tmp)/"report.md"
            p.write_text(source,encoding="utf-8")
            with patch.object(finalizer,"select_latest_verified_handoff",return_value=selected), patch.object(finalizer,"render") as render:
                with self.assertRaisesRegex(ValidationError,"REVISE_DUPLICATION_FIRST"):
                    preview_draft(p)
                render.assert_not_called()
                self.assertFalse((p.parent/"previews").exists())
                self.assertEqual(json.loads((p.parent/"prose_budget.json").read_text())["status"],"REVISE_DUPLICATION_FIRST")

    def test_new_explicit_errors(self):
        s=draft({
            HEADINGS[5]:"문헌 S02 수율 90%와 20시간 반응이 보고되었다.",
            HEADINGS[7]:"아릴 결합 N이 말단 N보다 반응 중심에 더 가까이 위치한다. probe 거리 1.5/2/2.0/2.5/3/4 Å.",
            HEADINGS[-1]:"Wang et al. Anonymous spatio-temporal statistical model. DOI 10.1021/acs.jcim.0c00025.\nWang X. Parrot: a transformer-based approach. DOI 10.34133/research.0231.",
        })
        errs=[x["code"] for x in check_author_prose(s,FACTS,ROOT) if x["severity"]=="ERROR"]
        self.assertCountEqual(errs,["S02_DURATION","RDKIT_PROBE_MEANING","RDKIT_PROBE_GRID","REFERENCE_TITLE","REFERENCE_TITLE"])

if __name__=="__main__":
    unittest.main()
