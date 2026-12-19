"""Regression: even a prose-only author cannot omit the source facts."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from report_fact_contract import fact_cards
from report_evidence_tables import HEADINGS, assemble, exhibits, verify_rendered

FACTS=json.loads(next(ROOT.glob("runs/*/opencode/current/report_facts.json")).read_text(encoding="utf-8-sig"))

class FactContractTests(unittest.TestCase):
    def test_source_values_and_scope(self):
        cards={c["id"]:c for c in fact_cards(FACTS,ROOT)}
        for id, tokens in {
            "HARNESS":("0회","help","0.5.83"),
            "R03":("p-methylacetophenone",),
            "TEMP_S01":("-5.033","-2.418","온도를 출력하지 않았다"),
            "TEMP_S02":("25.489","28.660"),
            "YIELD_SCOPE":("Buchwald","scaler","null"),
            "DRFP_DATA":("699","min_radius=0","radius=3","rings=true","CC BY-NC-SA"),
            "ACIDITY":("25.2","29.0","DMSO","계산하지 않았다"),
            "CHARGE_LIMIT":("+0.652541","+0.560169","지지한다고 볼 수 없다"),
            "RDKIT_METHOD":("40개","1/3/10/3","1.5/2/2.5/3/4","107°"),
            "S01_GEOMETRY":("4.758","3.052","3.053"),
            "DS_SCOPE":("25.1.0.24284","viewport"),
        }.items():
            for token in tokens:self.assertIn(token,cards[id]["text"])
        self.assertTrue(all(c["sources"] and c["interpretation"] for c in cards.values()))

    def test_missing_or_changed_fact_is_a_coverage_failure(self):
        draft="# 시험\n\n"+"\n\n".join("## "+h+"\n\n시험 문장." for h in HEADINGS)
        text,tables,literals=assemble(draft,FACTS,ROOT)
        rows=[r for t in tables for r in t["rows"]]
        for c in fact_cards(FACTS,ROOT):
            self.assertIn(c["text"],literals)
            self.assertIn(c["text"],text)
            self.assertTrue(verify_rendered(text.replace(c["text"],""),rows,FACTS,ROOT),c["id"])
        self.assertEqual(14,len(tables))

    def test_changed_source_blocks_fact_generation(self):
        import report_evidence_tables
        real=report_evidence_tables.linked
        def changed(root,path,digest):
            if str(path).endswith("EXPERIMENT07_REPORT.md"):
                raise ValueError("Evidence hash mismatch")
            return real(root,path,digest)
        with patch.object(report_evidence_tables,"linked",side_effect=changed):
            with self.assertRaisesRegex(ValueError,"hash mismatch"):
                fact_cards(FACTS,ROOT)
