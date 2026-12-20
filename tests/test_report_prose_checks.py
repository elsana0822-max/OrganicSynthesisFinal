"""Regression tests against the real, immutable Celecoxib evidence."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from report_evidence_tables import HEADINGS
from report_prose_checks import check_author_prose

FACTS = json.loads((ROOT / "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/report_facts.json").read_text(encoding="utf-8-sig"))


class ProseChecksTests(unittest.TestCase):
    def check(self, statements, subtitle=""):
        source = "# 제목\n" + subtitle + "\n" + "\n".join("## " + h + "\n" + (statements if i == 3 else "검토 문장.") for i,h in enumerate(HEADINGS))
        return [x["code"] for x in check_author_prose(source, FACTS, ROOT) if x["severity"] == "ERROR"]

    def test_report_regressions(self):
        codes = self.check("\n".join((
            "S01과 S02 각각의 raw 표준화 출력은 0.0080과 0.0077이다.",
            "R01 tree에서 S01의 문헌 확장은 retrosynthetic edit을 통해 도출되었다.",
            "ASKCOS와 Parrot 두 경우 모두 저온이라는 공통점이 있다.",
            "ASKCOS와 Parrot 모두 NaOMe를 제안하였으나, 제안 온도는 −5~−2 °C이다.",
            "문헌 80°C 조건에서는 MP보다 높아 용액 상태 가능성이 높다.",
            "BH(Bristol-Myers Squibb) 전용 XGBoost이다.",
            "Hydrazine N0의 2.5 Å probe 중앙값은 3.487 Å, N1은 중앙값 3.486 Å이다.",
        )), "## 부제")
        self.assertCountEqual(codes, ["OUTLINE", "YIELDBERT_RAW", "R01_SCOPE",
            "PARROT_TEMPERATURE", "PARROT_TEMPERATURE", "MELTING_NOT_DISSOLUTION",
            "BH_IDENTITY", "RDKIT_N_MEDIAN", "RDKIT_N_MEDIAN"])

    def test_corrected_prose_and_rounding(self):
        self.assertEqual(self.check("\n".join((
            "S01과 S02 raw 표준화 출력은 0.0080과 0.0067이다.",
            "R01 tree에서 S01은 retrosynthetic edit으로 도출된 것이 아니라 문헌 확장이다.",
            "ASKCOS는 저온을 제안했고 Parrot은 온도를 제공하지 않았다.",
            "ASKCOS와 Parrot 모두 용매를 제안했으나 온도는 Parrot 미제공이다.",
            "MP보다 높아도 용액 상태라고 단정할 수 없다.",
            "BH(Buchwald–Hartwig) C–N coupling 전용 모델이다.",
            "Hydrazine N0의 2.5 Å 중앙값 4.741 Å, N1의 중앙값 3.487 Å이다.",
        )), "**부제**"), [])

    def test_latest_explicit_contradictions_and_instruction_leak(self):
        codes = self.check("\n".join((
            "ASKCOS와 Parrot의 온도 범위 25~29°C는 녹는점보다 낮다.",
            "ASKCOS와 Parrot이 제시한 저온 조건은 문헌과 다르다.",
            "3순위에는 O가 포함되나 산소 원자(O)이지 오존(O2)이 아니다.",
            "Discovery Studio 2025 Client v25.1.0.25284.",
            "RDKit 전체 2D 반응식은 공식 코드가 삽입한다.",
        )))
        self.assertCountEqual(codes, ["PARROT_TEMPERATURE", "PARROT_TEMPERATURE",
                                    "WATER_SPECIES", "DS_VERSION", "INSTRUCTION_LEAK"])
        self.assertEqual(self.check("ASKCOS와 Parrot을 비교하였다. Parrot은 온도를 제공하지 않았다. O는 물이다. Discovery Studio v25.1.0.24284."), [])

    def test_other_report_errors(self):
        codes = self.check("\n".join((
            "R03은 acetophenone을 전구체로 사용한다.",
            "말단 N의 CF3 공격은 전하 분포와 정성적으로 정합한다.",
            "checkpoint scaler가 일치하지 않아 환산하지 않았다.",
        )))
        self.assertCountEqual(codes, ["R03_PRECURSOR","CHARGE_INFERENCE","YIELDBERT_SCALER"])
        self.assertEqual(self.check("R03은 p-methylacetophenone이다. 말단 N의 CF3 공격을 전하만으로 지지할 수 없다. 일치하는 scaler를 확보하지 못했다."), [])

    def test_site_subjects_not_parenthetical_mapping(self):
        original = "Hydrazine 부분의 두 질소(N0 말단, N1 aryl-bound)에서는 N outward 방향의 2.5 Å probe에 대해 말단 질소의 거리 중앙값 4.741 Å, 최소값 4.682 Å, aryl-bound 질소의 중앙값 3.487 Å, 최소값 3.486 Å이 기록되었다."
        self.assertEqual(self.check(original), [])
        self.assertCountEqual(self.check(original.replace("4.741", "3.487",1)), ["RDKIT_N_MEDIAN"])

    def test_recent_chemistry_errors(self):
        self.assertCountEqual(self.check("\n".join((
            "R05는 p-bromobenzenesulfonamide와 다른 pyrazole 유도체를 제안한다.",
            "Sodium methoxide(NaOMe)는 약염기이자 친핵체이다.",
            "Hydrazine 유도체의 산 활성화(hydrazinium 형성)와 친핵성을 고려한다.",
        ))), ["R45_PRECURSOR", "METHOXIDE_BASE", "ACID_ACTIVATION"])
        self.assertEqual(self.check("R05는 R04와 동일한 pyrazole을 사용한다. NaOMe는 강염기이다. carbonyl 산 활성화와 hydrazine 양성자화는 구분한다."), [])

    def test_no_forced_duplication(self):
        self.assertEqual(self.check("자동 표의 근거를 비교해 해석한다."), [])


if __name__ == "__main__":
    unittest.main()
