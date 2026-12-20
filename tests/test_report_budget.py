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

    def test_paraphrase_across_sections_and_oversize_without_exact_repeat(self):
        source=draft({
            HEADINGS[1]:"Yield-BERT는 일치하는 scaler를 확보하지 못했다.",
            HEADINGS[5]:"Yield-BERT의 평균 및 표준편차가 부재하여 역변환이 불가능하다.",
            HEADINGS[8]:"Yield-BERT에서 scaler 미확인으로 수율 환산이 제한된다. 새로운 문헌 비교는 유지한다.",
        })
        out=diagnose(source,FACTS,ROOT)
        candidates=[x for x in out["redundancy_candidates"] if x["kind"]=="CROSS_SECTION_TOPIC"]
        self.assertTrue(candidates)
        self.assertTrue(all(x["preferred_section"]==HEADINGS[5] for x in candidates))
        self.assertTrue(diagnose(draft({HEADINGS[0]:"연구 설명 "*3000}),FACTS,ROOT)["substantial_over_budget"])

    def test_current_report_science_regressions(self):
        source=draft({
            HEADINGS[0]:"Celecoxib은 1,5-이치환 pyrazole 골격이다.",
            HEADINGS[2]:"R01은 pyrrole 유사 고리 열림이다. S01의 반응 메커니즘은 전형적인 염기 촉매 Claisen 축합이다.",
            HEADINGS[3]:"ASKCOS 상위 온도는 영하 수십 °C 범위이다.",
            HEADINGS[5]:"Yield-BERT의 표준화 출력 null이다.",
            HEADINGS[7]:"MOPAC의 원자 6, 9와 RDKit의 C5, C8은 동일 탄소가 아니다.",
        })
        codes={x["code"] for x in check_author_prose(source,FACTS,ROOT) if x["severity"]=="ERROR"}
        self.assertTrue({"CELECOXIB_SUBSTITUTION","R01_WRONG_RING","S01_CLAISEN_CATALYTIC","S01_TEMP_RANGE","YIELDBERT_RAW_NULL","RDKIT_ATOM_MAPPING"} <= codes, codes)
        corrected=draft({
            HEADINGS[0]:"Celecoxib은 1,3,5-삼치환 pyrazole 골격이다.",
            HEADINGS[2]:"S01은 염기 매개 Claisen 축합이며 염기가 소비된다.",
            HEADINGS[5]:"Yield-BERT의 표준화 출력은 null이 아니며 채택 % 수율만 null이다.",
            HEADINGS[7]:"MOPAC 원자 6, 9와 RDKit C5, C8은 동일 탄소이다.",
        })
        self.assertFalse([x for x in check_author_prose(corrected,FACTS,ROOT) if x["severity"]=="ERROR"])

    def test_latest_report_claim_conflicts(self):
        source=draft({
            HEADINGS[2]:"R01의 역합성 편집은 피라졸 고리를 알데하이드와 하이드라진 조각으로 분해한다.",
            HEADINGS[4]:"ASKCOS와 Parrot 모두 에탄올을 1순위 용매로 제안했다. Parrot의 Cl 표현과 ASKCOS의 [ClH] 표현은 원문 구조가 다르다.",
            HEADINGS[8]:"diketone 추정 MP는 ASKCOS 후보 온도와 문헌 80°C보다 낮다. 이는 aryl-side 카보닐이 더 개방되고 친전자적일 가능성을 시사한다.",
            HEADINGS[-1]:"github.com/rxn4chemistry/rxnyields.",
        })
        codes={x["code"] for x in check_author_prose(source,FACTS,ROOT) if x["severity"]=="ERROR"}
        self.assertTrue({"R01_ALDEHYDE","S02_MP_DIRECTION","RDKIT_ARYL_OPENNESS","ASKCOS_ETHANOL_SLOT","HCL_GRAPH_EQUIVALENCE","YIELDBERT_REPO_URL"} <= codes,codes)
        correct=draft({
            HEADINGS[2]:"R01 전구체는 β-diketone이며 알데하이드가 아니다.",
            HEADINGS[4]:"ASKCOS ethanol은 UNKNOWN이고 Parrot ethanol은 용매 슬롯이다. Cl과 [ClH]는 동일 중성 HCl 구조이다.",
            HEADINGS[8]:"diketone MP는 ASKCOS 후보보다 높고 문헌 80°C보다 낮다. aryl-side가 전체적으로 더 개방되었다고 단정할 수 없다.",
            HEADINGS[-1]:"github.com/rxn4chemistry/rxn_yields.",
        })
        self.assertFalse([x for x in check_author_prose(correct,FACTS,ROOT) if x["severity"]=="ERROR"])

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
