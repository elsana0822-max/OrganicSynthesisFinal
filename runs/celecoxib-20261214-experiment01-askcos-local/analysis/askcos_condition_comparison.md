# ASKCOS–Parrot–문헌 조건 비교

대상 경로: `AIz-R01-LITEXP`. AI 경로의 두 단계에 기존 Parrot 결과, 실제 ASKCOS v2 FP 응답, 문헌 조건을 단계별로 나란히 기록했다. 이 비교는 합성 실험 결과가 아니다.

| 단계 | 출처 | 상위 1 조건/온도 | 점수 | 문헌 대비 해석 |
|---|---|---|---:|---|
| AIZ-R01-S01 | ASKCOS FP rank 1 | Cl (neutral chlorine atom SMILES; chemically suspect here) (`Cl`), role UNKNOWN; MTBE (`COC(C)(C)C`), role UNKNOWN; sodium methoxide (`CO[Na]`), role UNKNOWN; 270.73 K / -2.42 °C | 0.034800 | score는 보정된 성공확률/수율이 아니다. |
| AIZ-R01-S01 | Parrot USPTO rank 1 | `CCOCC; Cl; C[O-].[Na+]`; 온도 미지원 | -2.2676 | Parrot 점수 척도는 ASKCOS와 직접 비교하지 않는다. |
| AIZ-R01-S01 | 문헌 (RSC 2021) | base=sodium ethoxide in situ from sodium; solvent=absolute ethanol; temperature_c=25; duration_h=3 | — | isolated yield 100%; 문헌 실험값이다. |
| AIZ-R01-S02 | ASKCOS FP rank 1 | ethanol (`CCO`), role UNKNOWN; 301.81 K / 28.66 °C | 0.288659 | score는 보정된 성공확률/수율이 아니다. |
| AIZ-R01-S02 | Parrot USPTO rank 1 | `CCO`; 온도 미지원 | -1.2558 | Parrot 점수 척도는 ASKCOS와 직접 비교하지 않는다. |
| AIZ-R01-S02 | 문헌 (RSC 2021) | base=not specified; solvent=absolute ethanol; temperature_c=80; duration_h=17; 염=4-sulfamidophenylhydrazine hydrochloride | — | isolated yield 90%; 문헌 실험값이다. |

## ASKCOS 상위 3개 raw 요약

예측된 agent는 endpoint에서 role이 빠져 `UNKNOWN`이다. `amt`에는 단위가 반환되지 않았으므로 당량/질량/몰수로 해석하지 않는다. 온도는 원본 K와 계산된 °C를 같이 적었다. 시간·촉매는 API가 반환하지 않았다.

### AIZ-R01-S01
| Rank | Predicted agents (`SMILES`, role, amt raw) | Temperature (K / °C) | Score |
|---:|---|---:|---:|
| 1 | Cl (neutral chlorine atom SMILES; chemically suspect here) (`Cl`, UNKNOWN, 1.8364770412445068); MTBE (`COC(C)(C)C`, UNKNOWN, 14.041703224182129); sodium methoxide (`CO[Na]`, UNKNOWN, 1.3506088256835938) | 270.73 / -2.42 | 0.03480021 |
| 2 | methanol (`CO`, UNKNOWN, 12.066587448120117); Cl (neutral chlorine atom SMILES; chemically suspect here) (`Cl`, UNKNOWN, 1.2866345643997192); MTBE (`COC(C)(C)C`, UNKNOWN, 16.897350311279297); sodium methoxide (`CO[Na]`, UNKNOWN, 1.4082540273666382) | 269.97 / -3.18 | 0.03012143 |
| 3 | MTBE (`COC(C)(C)C`, UNKNOWN, 15.605910301208496); sodium methoxide (`CO[Na]`, UNKNOWN, 1.556790828704834) | 268.12 / -5.03 | 0.01423248 |
### AIZ-R01-S02
| Rank | Predicted agents (`SMILES`, role, amt raw) | Temperature (K / °C) | Score |
|---:|---|---:|---:|
| 1 | ethanol (`CCO`, UNKNOWN, 35.12232208251953) | 301.81 / 28.66 | 0.28865942 |
| 2 | ethanol (`CCO`, UNKNOWN, 26.834928512573242); ethyl acetate (`CCOC(C)=O`, UNKNOWN, 101.86901092529297) | 299.11 / 25.96 | 0.03330038 |
| 3 | ethanol (`CCO`, UNKNOWN, 28.606857299804688); water (`O`, UNKNOWN, 231.06057739257812) | 298.64 / 25.49 | 0.03227581 |

## Parrot 상위 3개와 온도 지원

Parrot USPTO CSV는 온도를 지원하지 않는 설정이었다. 아래 점수는 Parrot 내부 순위 점수다.

### AIZ-R01-S01
| Rank | Catalyst | Solvents | Reagents | Score |
|---:|---|---|---|---:|
| 1 | 미제공 | CCOCC | Cl, C[O-].[Na+] | -2.2676 |
| 2 | 미제공 | COC(C)(C)C | Cl, C[O-].[Na+] | -2.5014 |
| 3 | 미제공 | C1CCOC1 | [H-].[Na+] | -2.9515 |

### AIZ-R01-S02
| Rank | Catalyst | Solvents | Reagents | Score |
|---:|---|---|---|---:|
| 1 | 미제공 | CCO | 미제공 | -1.2558 |
| 2 | 미제공 | CCO | Cl | -2.1196 |
| 3 | 미제공 | CO | 미제공 | -2.5905 |

## 화학적 판단과 제한

- S01 문헌의 sodium ethoxide/absolute ethanol/25 °C와 달리 ASKCOS 상위 목록은 MTBE와 sodium methoxide를 제시하고, rank 1 온도는 −2.42 °C다. Parrot도 sodium alkoxide 계열은 제시하지만 ether solvent/Cl/H− 후보를 포함하고 온도를 주지 않는다. `Cl` 단독 agent와 저온·용매 조합은 근거 없이 실험 조건으로 채택하지 않는다.
- S02에서 ASKCOS와 Parrot는 ethanol을 상위 용매로 제시해 문헌의 absolute ethanol과 맞는다. 그러나 ASKCOS 온도 rank 1은 28.66 °C로 문헌의 80 °C와 차이가 크다. Parrot 온도와 반응 시간은 미지원이다. ASKCOS rank 2/3의 ethyl acetate/water는 문헌 조건에 없는 예측이며 별도 검증이 필요하다.
- ASKCOS score와 Parrot score는 모델별 원점수이며 서로 비교 가능한 확률/수율이 아니다. API 후보의 agent 양에는 단위가 없다. 후보 순위는 실험 성공을 보증하지 않는다. 문헌 산출율은 S01 100%, S02 90% isolated yield이며 AI 산출율이 아니다.
- 실제 반응 실험은 수행하지 않았다. 후보를 최종 실험 조건으로 확정하려면 지도교수/문헌 검토와 안전·반응성 평가가 필요하다. 이 문서는 조건 예측 원본과 해석을 분리한다.

원본 request/response, execution metadata, response SHA-256은 `raw/askcos_local/`에 보존되어 있다. ASKCOS record는 `scripts/model_io.py import-conditions`로 follow-on run에 가져왔다.
