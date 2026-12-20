"""Regression tests against the real, immutable Celecoxib evidence."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from report_evidence_tables import HEADINGS
from report_prose_checks import check_author_prose, figure_numbers, figure_reference_conflicts
from report_fact_contract import fact_cards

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

    def test_dec20_v2_execution_claims_and_leaks(self):
        self.assertCountEqual(self.check("\n".join((
            "HCl은 재시도 없이 E02 값을 그대로 사용한다.",
            "KOWWIN v1.68으로 Celecoxib의 log Kow 3.47을 사용자 입력하였고, MPBPWIN으로 추정하였다.",
            "전하 값은 해당 계산 시도의 ID와 원자 번호를 명시하여 보고해야 한다.",
            "O–H 방식 기반 pKa 개념을 C–H나 N–H에 그대로 적용하는 것은 금지된다.",
            "S01과 S02를 별도의 단락으로 논의한 뒤 종합한다.",
        ))), ["MOPAC_HCL_RETRY", "EPI_KOWWIN_INPUT", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK"])
        self.assertEqual(self.check("HCl은 재시도 결과 GNORM이 악화되어 E02 값을 유지하였다. KOWWIN log Kow 3.47을 WSKOWWIN에 사용자 입력하였다. 원자 번호와 pKa 해석에는 한계가 있다."), [])

    def test_v2_candidate_role_labels_and_omission_review(self):
        from report_claim_checks import source_conditions, condition_claims
        records = source_conditions(FACTS, ROOT)
        bad = "ASKCOS 1순위는 MTBE (role=SOLVENT), NaOMe (role=BASE)이다."
        good = "ASKCOS 1순위는 MTBE (UNKNOWN), NaOMe (UNKNOWN)이다."
        self.assertEqual([c for c,_ in condition_claims(bad, "S01 조건 및 물성 검토", records)], ["CONDITION_ROLE"]*2)
        self.assertEqual(list(condition_claims(good, "S01 조건 및 물성 검토", records)), [])
        source = "\n".join("## " + h + "\n" + ("ASKCOS 상위 3개 후보는 다음과 같다. 2순위는 점수 0.0301, 용매 MTBE, methanol, NaOMe이다." if i==3 else "검토 문장.") for i,h in enumerate(HEADINGS))
        findings = check_author_prose(source, FACTS, ROOT)
        self.assertIn(("ASKCOS_ROLE_REVIEW", "REVIEW"), [(f["code"], f["severity"]) for f in findings])
        self.assertIn(("S01_RANK2_REVIEW", "REVIEW"), [(f["code"], f["severity"]) for f in findings])
        self.assertFalse(any(f["severity"] == "ERROR" for f in findings))

    def test_no_forced_duplication(self):
        self.assertEqual(self.check("자동 표의 근거를 비교해 해석한다."), [])

    def test_new_report_condition_and_instruction_regressions(self):
        self.assertCountEqual(self.check("\n".join((
            "S02 ASKCOS 1순위는 에탄올(CCO), 2순위는 에탄올+Cl, 3순위는 에탄올+물(O) 조합이다.",
            "S01과 S02를 각각 별도의 단락으로 종합한다.",
            "DS가 정량 계산을 수행했다고 쓰지 않는다.",
            "ETFA 카르보닐 탄소는 원자 번호와 함께 서술하고, α-탄소와 혼동하지 않는다.",
            "실제 확인한 모델 원논문·데이터셋 revision·license 불확실성·EPI·산성도 출처만 본문에 인용하고, 확인하지 않은 성능·서지는 만들지 않는다.",
            "Discovery Studio는 계산·접근성 분석 도구가 아니며, 이후 RDKit을 사용했다.",
        ))), ["S02_ASKCOS_RANK2", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK", "DS_SCOPE"])
        self.assertEqual(self.check("S02 ASKCOS 2순위는 에탄올+ethyl acetate이며 [ClH]는 모든 후보 반응물이다. Parrot 2순위는 에탄올+Cl이다. 이번 Discovery Studio 실행에서는 정량 계산을 수행하지 않았다."), [])

    def test_figure_reference_uses_prepared_manifest(self):
        manifest = {"figures":[{"id":"drfp_performance","caption":"그림 4. 성능"},
                               {"id":"drfp_domain","caption":"그림 5. 적용성"}]}
        nums = figure_numbers(manifest)
        wrong = "그림 2의 R²는 그림 하단 주석과 표에서 확인하고 그림 3은 분포가 아니라 표본 수·최대 유사도임을 구분한다."
        with patch("report_prose_checks.figure_numbers", return_value=nums):
            self.assertCountEqual(self.check(wrong), ["FIGURE_REFERENCE", "FIGURE_REFERENCE"])
            self.assertEqual(self.check("그림 4의 R²는 하단 주석이다. 그림 5는 표본 수·최대 유사도이다."), [])
        self.assertEqual(list(figure_reference_conflicts(wrong, {"drfp_performance": 2, "drfp_domain": 3})), [])

    def test_charge_and_length_review_not_hard_gate(self):
        charge = "4-MAP α-탄소(−0.659809 e)와 카르보닐 탄소(+0.658777 e)의 부호는 엔올레이트 형성 해석에 정성적으로 부합할 수 있다."
        source = "\n".join("## " + h + "\n" + (charge if i == 6 else "검토 문장.") for i,h in enumerate(HEADINGS))
        findings = check_author_prose(source, FACTS, ROOT)
        self.assertIn(("ENOLATE_CHARGE_REVIEW", "REVIEW"), [(x["code"], x["severity"]) for x in findings])
        findings = check_author_prose(source + "\n" + "학술적 설명 "*2300, FACTS, ROOT)
        self.assertIn(("PROSE_BUDGET", "REVIEW"), [(x["code"], x["severity"]) for x in findings])
        self.assertFalse(any(x["severity"] == "ERROR" for x in findings))

    def test_automatic_fact_repetition_advisory(self):
        card = next(c for c in fact_cards(FACTS, ROOT) if c["id"] == "RDKIT_METHOD")
        source = "\n".join("## " + h + "\n" + (card["text"] if h == card["section"] else "검토 문장.") for h in HEADINGS)
        findings = check_author_prose(source, FACTS, ROOT)
        self.assertIn(("AUTO_FACT_DUPLICATION", "REVIEW"), [(x["code"],x["severity"]) for x in findings])


    def test_table_repetition_is_advisory_not_content_failure(self):
        line = "Hydrazine N0의 2.5 Å probe 중앙값 4.741 Å, 최소값 4.682 Å, N1 중앙값 3.487 Å, 최소값 3.486 Å이다."
        source = "\n".join("## " + h + "\n" + (line if i == 7 else "검토 문장.") for i,h in enumerate(HEADINGS))
        findings = check_author_prose(source, FACTS, ROOT)
        self.assertIn(("AUTO_TABLE_VALUES_REVIEW","REVIEW"), [(x["code"],x["severity"]) for x in findings])
        self.assertFalse(any(x["severity"] == "ERROR" for x in findings))

    def test_dec20_report_regressions(self):
        self.assertCountEqual(self.check("\n".join((
            "R03은 아세토페논을 전구체로 사용한다.",
            "생성된 β-디케톤이 후처리에서 탈양성자화되는 Claisen형 축합이다.",
            "문헌 80°C는 MP보다 높아 용해 가능성이 더 크나, MP보다 높은 온도만으로 용해도가 충분하다고 단정할 수는 없다.",
            "RDKit 전체 반응식 그림(그림 9)은 원자 구조를 보여준다.",
            "세 그림에서 실제 관찰되는 공간 배치를 정성적으로 기술하되, 차이를 설명한다.",
            "SR2021 핵심 서지는 자동 삽입된다.",
            "두 그래프는 실제 축·범례를 준용하여 삽입하며 비교한다.",
        ))), ["R03_PRECURSOR", "CLAISEN_WORKUP", "MELTING_NOT_DISSOLUTION",
               "FIGURE_9_MAPPING", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK", "INSTRUCTION_LEAK"])
        self.assertEqual(self.check("R03은 4-메틸아세토페논을 사용한다. 생성물은 반응 중 탈양성자화되고 후처리와 구분한다. 그림 9는 원자 매핑이다. MP보다 높아도 용해가 입증되지 않는다."), [])

    def test_bibliography_deduplication(self):
        references = "\n".join((
            "Scholtz and Riley. https://doi.org/10.1039/D0RE00346H",
            "Reich–Bordwell compilation.", "MOPAC pKa 문서.",
            "Claisen mechanism reference.", "https://github.com/schwallergroup/synthex/tree/submission",
            "Distinct method paper. https://example.invalid/method",
            "Same method. https://example.invalid/method",
            "Synthetic test DOI 10.1234/example",
            "Same synthetic test DOI https://doi.org/10.1234/example",
        ))
        source = "\n".join("## " + h + "\n" + (references if h == "참고문헌" else "검토 문장.") for h in HEADINGS)
        self.assertCountEqual([x["code"] for x in check_author_prose(source, FACTS, ROOT) if x["severity"] == "ERROR"],
                             ["AUTO_REFERENCE_DUPLICATION"]*5+["REFERENCE_DUPLICATION"]*2)

    def test_repeated_long_prose_is_advisory(self):
        repeated = "조건 후보와 물성의 비교에서는 실제 논문 기준과 모델의 적용 한계를 서로 구분하여 판단하고 별도로 검토할 필요가 있다."
        source = "\n".join("## " + h + "\n" + (repeated if i in (0, 8) else "검토 문장.") for i,h in enumerate(HEADINGS))
        self.assertEqual([(x["code"],x["severity"]) for x in check_author_prose(source, FACTS, ROOT)], [("REPEATED_PROSE","REVIEW")])


    def test_source_rank_binding_latest_report(self):
        from report_claim_checks import source_conditions, condition_claims
        records = source_conditions(FACTS, ROOT)
        self.assertEqual(len(records), 12)
        wrong = (
            ("S01", "ASKCOS rank 1로 클로로메탄·아이소프로필 에테르를 제안하였다. rank 2는 아세톤을 포함하였다.", 3),
            ("S01", "Parrot rank 1로 에틸 아세테이트(-2.27점)를 제안하였다.", 1),
            ("S02", "ASKCOS rank 3는 물(산소 원자 O로 표기, O₂ 분자나 오존 O₃와 구별됨)을 포함한다.", 1),
            ("S02", "Parrot rank 3는 일산화탄소를 제안했다. rank 2에 나타난 Cl은 염화 이온(chloride)으로 설명한다.", 2),
            ("S01", "ASKCOS rank 3는 THF/NaH 조합을 제안했다.", 2),
        )
        for step, line, n in wrong:
            observed = [code for code, message in condition_claims(line, step+" 조건 및 물성 검토", records)]
            self.assertEqual(observed, ["CONDITION_SPECIES"]*n, line)
        for step, line in (
            ("S01","ASKCOS rank 1로 HCl·MTBE·NaOMe를 제안했다. rank 2는 methanol을 추가한다. rank 3은 Cl이 없다."),
            ("S01","Parrot 1순위는 diethyl ether이며 3순위는 THF/NaH이다."),
            ("S02","ASKCOS 3순위는 물(O)이며 산소 원자가 아니다. Parrot 3순위는 methanol이다."),
            ("S02","Parrot rank 2에 나타난 Cl은 염화 이온이 아니라 HCl 구조 표현이다."),
            ("S01","ASKCOS rank 3은 MTBE/NaOMe이다. 파라트의 3순위 THF/NaH 조합은 수분 민감성을 검토한다."),
            ("S02","ASKCOS rank 2는 ethanol과 ethyl acetate이며 [ClH]는 모든 후보에 공통이다."),
        ):
            self.assertEqual(list(condition_claims(line, step+" 조건 및 물성 검토", records)), [], line)

    def test_source_temperature_score_amount_role_and_hash_binding(self):
        from copy import deepcopy
        from report_claim_checks import source_conditions, condition_claims
        records = source_conditions(FACTS, ROOT)
        good = "S01 ASKCOS rank 1은 270.73 K(-2.42°C), score 0.03480, MTBE (amt=14.04), NaOMe (UNKNOWN)이다."
        bad = "S01 ASKCOS rank 1은 270.00 K(-4.42°C), score 0.07, MTBE (amt=13.04), NaOMe (REACTANT)이다."
        self.assertEqual(list(condition_claims(good, "S01 조건 및 물성 검토",records)), [])
        self.assertCountEqual([code for code,_ in condition_claims(bad, "S01 조건 및 물성 검토",records)],
                              ["CONDITION_TEMPERATURE"]*2+["CONDITION_SCORE","CONDITION_AMOUNT","CONDITION_ROLE"])
        bad_facts=deepcopy(FACTS)
        bad_facts["conditions"][0]["candidates"][0]["score"]=123
        with self.assertRaisesRegex(ValueError,"Condition facts differ"):
            source_conditions(bad_facts,ROOT)
        original = Path.read_text
        def changed_response(path,*args,**kwargs):
            text=original(path,*args,**kwargs)
            if path.name=="response.csv" and "AIZ-R01-S01" in str(path):
                return text.replace("CCOCC,,Cl,","CCOC(C)=O,,Cl,",1)
            return text
        with patch.object(Path,"read_text",changed_response):
            with self.assertRaisesRegex(ValueError,"Condition raw response differs"):
                source_conditions(FACTS,ROOT)

    def test_figure_and_table_reference_advisory(self):
        self.assertEqual(list(figure_reference_conflicts("그림 9의 원자 매핑을 확인했다.",{"rdkit_atom_map":9})),[])
        self.assertEqual(list(figure_reference_conflicts("그림 10의 원자 매핑을 확인했다.",{"rdkit_atom_map":9})),[(10,9,"rdkit_atom_map")])
        source="\n".join("## "+h+"\n"+("표 3을 비교하였다." if i==3 else "검토 문장.") for i,h in enumerate(HEADINGS))
        findings=check_author_prose(source,FACTS,ROOT)
        self.assertIn(("TABLE_REFERENCE_REVIEW","REVIEW"),[(x["code"],x["severity"]) for x in findings])
        self.assertFalse(any(x["severity"]=="ERROR" for x in findings))

    def test_latest_academic_errors_not_erasure(self):
        from report_claim_checks import explicit_science_conflicts
        for section, sentence, code in (
            ("선정 이유와 연구 질문","Celecoxib은 1,5-이치환된 pyrazole 골격을 가진다.","CELECOXIB_SUBSTITUTION"),
            ("구조 시각화와 반응 중심 접근성","한 방향이 더 짧은 거리는 해당 방향의 주변 차폐가 상대적으로 적을 가능성을 시사한다.","RD_SHIELDING_REVERSED"),
            ("S02 조건 및 물성 검토","문헌 80 °C는 MP보다 훨씬 높아 용액 반응을 가능하게 한다.","MP_SOLUTION_INFERENCE"),
            ("선정 이유와 연구 질문","어느 쪽 엔올레이트가 우세하게 형성될지 검토가 필요하다.","ENOLATE_REGIO"),
            ("모델과 연구 방법","Chematica/Synthia 시스템에서 발전한 접근법이다.","AIZYNTH_ORIGIN"),
            ("모델과 연구 방법","주식을 기준으로 전구체에서 출발하여 목표 분자인 Celecoxib에 도달한다.","AIZYNTH_DIRECTION"),
            ("합성 경로와 반응 메커니즘","R03은 4-메틸아세토페논 자체가 아닌 아세틸기이다.","R03_WRONG_SUBJECT"),
            ("종합 논의","S02 에틸 아세테이트는 축합 생성물로서 평형에 영향을 준다.","S02_ACETATE_PRODUCT"),
            ("수율 모델 성능과 적용 범위","null은 모델의 적용 영역 밖임을 나타낸다.","YIELD_NULL_DOMAIN"),
            ("수율 모델 성능과 적용 범위","중복 누출은 라벨 산술평균과 특허 추출 불확실성에 기인한다.","DRFP_LEAK_CAUSE"),
        ):
            self.assertIn(code,[c for c,_ in explicit_science_conflicts(sentence,section)])
        self.assertEqual(list(explicit_science_conflicts("S02 에틸 아세테이트는 축합 생성물이 아니라 문헌 분리 용매이다.","종합 논의")),[])
        self.assertEqual(list(explicit_science_conflicts("AI 수율 null은 적용 영역 밖임을 의미하지 않는다.","결론")),[])
        self.assertIn("INSTRUCTION_LEAK",self.check("세부 수치는 자동 표에 보존된다."))

    def test_rdkit_site_comparison_from_csv(self):
        import csv
        from report_claim_checks import rdkit_site_claims
        rec=FACTS["source_records"]["accessibility"]
        with (ROOT/rec["path"]).open(encoding="utf-8-sig") as f:
            rows=list(csv.DictReader(f))
        wrong="hydrazineN_2 부위는 1.5 Å probe에서 중앙값 2.855 Å, 최소 2.854 Å으로 접근 가능성이 상대적으로 높게 나타났다."
        self.assertEqual([c for c,_ in rdkit_site_claims(wrong,rows)],["RD_ACCESS_DIRECTION"])
        good="hydrazineN_2 부위는 1.5 Å probe에서 중앙값 2.855 Å, 최소 2.854 Å으로 차폐 가능성을 시사한다."
        self.assertEqual(list(rdkit_site_claims(good,rows)),[])
        self.assertIn("RDKIT_SITE_VALUE",[c for c,_ in rdkit_site_claims(good.replace("2.855","3.855"),rows)])


if __name__ == "__main__":
    unittest.main()
