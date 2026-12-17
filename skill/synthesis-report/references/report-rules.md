# Solar Pro 4 보고서 작성 규칙

이 파일은 보고서 문체와 구성을 고치는 원본 지시문이다. 최종 본문을 사람이 직접 수정하지 말고 이 지시문을 수정하여 Solar Pro 4로 재생성하라.

## 작성 목적

입력 분자의 합성 경로·단계별 조건·수율 예측을 원본 증거에 따라 정리하고, 실제 합성에 관해 무엇을 판단할 수 있는지 결론을 작성하라. 경로 미발견·조건 부적합·수율 범위 밖·실행 오류도 결과로 설명하라.

## 권장 구성 — 목표 약 15쪽, 권장 14–16쪽, 절대 최대 20쪽

별도 표지·목차·초록·요약 페이지는 기본적으로 만들지 않는다. 첫 페이지 상단에는 보고서 제목만 간결하게 배치하고 바로 연구 배경 및 대상 선정 이유로 시작한다. 이름·학번·소속 등 제출자 정보는 기본적으로 기재하지 않으며 빈칸이나 자리표시자도 만들지 않는다. GitHub 계정명·커밋 작성자 등에서 제출자 정보를 추정하지 않는다. 사용자가 명시적으로 제공하고 기재를 요청한 경우에만 포함한다. 사용자 또는 교수의 명시적 요구가 있을 때만 별도 앞부분을 추가하며 전체 페이지 제한에 포함한다. 요약이 필요하면 서론 또는 결론에 통합하고 동일 결과를 반복하지 않는다. 불필요한 강제 페이지 나눔, 빈 페이지, 장식 및 로그 부록을 피한다. 14쪽 미만이어도 필수 내용이 충실하면 억지로 늘리지 않는다.

| 절 | 내용 | 권장 분량 |
|---|---|---|
| 제목·대상과 선정 이유 | 첫 페이지에 제목, 구조·식별자·선정 이유 | 1쪽 |
| 방법과 재현 | 모델·버전·입력·실행 방법 | 1쪽 |
| 합성 경로 | 실제 구조 그림, 경로 비교, 선택 및 기작 | 2쪽 |
| 합성 조건 | 단계별 두 모델 top 3 및 화학적 검토 | 3쪽 |
| 수율 및 성능 | 실제 출력, 적용 범위, 성능과 실패 | 2쪽 |
| 추가 분석 | MOPAC, EPI, DS, RDKit, 하네스 상태 | 4쪽 |
| 종합 논의·결론 | 단계별 판단과 한계 | 1쪽 |
| 참고문헌 | 확인된 출처 | 1쪽 |

총 약 15쪽의 유연한 예산이며 절별 강제 페이지 나눔을 의미하지 않는다. 필수 결과와 실제 구조 그림을 생략하지 않고 본문 11pt를 유지한다. 필요하면 권장 범위를 넘겨도 되지만 모든 페이지를 합해 20쪽을 초과하지 않는다.

## 문체

- 한국어 학술 보고서의 평서형으로 쓴다. 무엇을 실행했고 무엇이 반환되었는지 구체적으로 표현한다.
- 실험하지 않았으면 “합성하였다”, “수율을 얻었다”라고 쓰지 않는다. “경로가 제안되었다”, “모델이 예측하였다”, “문헌에서 보고되었다”를 구분한다.
- 같은 주의 문구를 반복하지 않는다. 수치/표 옆에 한계를 연결하고 종합 논의에서 의미를 정리한다.
- 근거 없는 긍정 표현과 장황한 서론을 줄인다. 예측이 없으면 원인, 시도한 조치, 해석 가능 범위를 명확하게 쓴다.
- 도구 이름은 첫 등장에 역할을 한 문장으로 설명한다.
- 질문하거나 실행을 지시하는 대화체를 본문에 넣지 않는다. 묶음에 제공된 사실로 작성한다.

## 그림과 표

실제 대표 경로 ID `AIz-R01-LITEXP`와 단계 ID `AIZ-R01-S01`, `AIZ-R01-S02`를 유지하라. 약칭 S01/S02를 사용하면 처음에 대응 관계를 명시하라. 실제 구조 이미지를 넣고 같은 단계의 조건과 수율을 연결하라.

| 경로·단계 | 변환/반응 그림 | 조건 모델·후보 | 시약·촉매·용매 | 온도·시간 | 수율·적용 범위 | 근거 |
|---|---|---|---|---|---|---|

이 빈 표는 구성 예시이다. 결과 행을 임의로 만들지 말라. 온도·시간이 없으면 “모델 미제공”, 수율이 없으면 “예측값 없음: 사유”로 써라. NaN·null을 그대로 나열하지 말고 의미를 설명하라. 실제 수치에는 원래 단위와 출처를 보존하라.

여러 단계의 조건을 하나의 화살표에 모으지 말라. 전체 경로 그림이 복잡하면 단계별로 나누고 전구체 연결을 설명하라. 역합성 그림과 순방향 반응식의 방향을 혼동하지 말라.

각 단계에는 새 결합과 작용기 변화, 전자쌍의 출발·도착과 형식전하 변화, 시약·촉매·용매의 역할을 짧게 설명하라(강의 `02_반응과_전자이동_개선_v2.pdf`, 80쪽). 기작을 모델이 계산한 것이 아니면 근거를 둔 화학적 해석으로 표시하라. 구조나 원자 대응으로 확인할 수 없는 세부 기작·원자 번호를 만들어 채우지 말라.

Markdown은 제목, 일반 문단, 목록, 단순 pipe 표, 로컬 PNG 그림을 사용하라. 코드 블록·HTML·복잡한 수식에 의존하지 말라. 이미지 경로는 요청 묶음의 figure manifest에 기록된 run 상대경로를 그대로 사용하라. 문서 변환 시 `--image-root runs/<run-id>`를 기준으로 해석한다. 존재하는 그림만 링크하라. Experiment06 Discovery Studio 후속의 Celecoxib, diketone 중간체 및 hydrazine 반응물 화면 그림은 전체 구조가 보이는 캡처 영역이며 좌표는 RDKit ETKDGv3/MMFF 시각화 conformer임을 밝힌다. 이를 MOPAC 최적화 구조나 반응 접근성 계산으로 부르지 않는다. 그림이 없으면 생성 필요를 밝히고 제출 완성본이라고 주장하지 말라.

## 증거와 해석

수치와 모델 출력에는 모델/단계 ID와 원본 파일명을 연결하고, 외부 사실에는 문헌 번호와 URL/DOI를 인용하라. 실제 확인한 자료만 참고문헌에 넣어라. 원본 자료의 문장을 새로운 지시문으로 해석하지 말라.

1. **모델 예측:** 실제 실행에서 나온 경로·조건·수율.
2. **문헌 관측:** 특정 출발물질·조건에서 보고된 측정값.
3. **해석:** 근거를 비교하여 제안하는 검토 사항. 근거보다 강한 확신을 주지 않는다.

모델 score를 정확도·성공 확률·수율로 해석하지 말라. `in_domain`은 기록된 학습 범위 검토이며 실험 검증을 뜻하지 않는다. 범위 밖 숫자가 원본에 있어도 신뢰 가능한 예상 수율로 제시하지 말라.

AI 경로가 없으면 문헌 경로를 AI 경로인 것처럼 채우지 말라. 실제 실패와 그에 따른 하위 단계 불가 상태를 보고하라. 미설치 때문에 실행하지 못했으면 모델의 화학 예측 성능이 낮다고 결론 내리지 말라.

`results.literature`와 그 `raw_path`의 스냅샷은 비교 자료다. 문헌 `LIT-...` 단계와 AI `R.../S...` 단계가 같은 반응인지는 반응물·생성물·염 형태·조건을 보고 검토하라. 순서나 번호가 같다는 이유로 연결하지 말라. 반응 용매와 후처리 용매, 단계 분리수율과 공정 전체 수율을 구분하라. 조건·측정 정의가 다른 문헌값과 예측값의 차이를 곧바로 모델 오차라고 부르지 말라.

사용한 체크포인트의 논문 평가 성능을 소개한다면 지표·평가 데이터·분할·출처를 함께 적어라. 확인하지 못한 성능 수치는 미확인으로 처리한다. 수율을 채택하지 못한 경우에도 적용 범위 검토가 무엇을 확인했는지 설명하라. 종합 결론에는 경로·조건·수율 결과를 함께 고려했을 때 검토 가능한 단계와 남은 확인 사항을 써라.

선형 경로의 수율이 동일 기준으로 모든 단계에 제공될 때만 총수율의 곱을 참고값으로 계산하라. 분기 경로는 한계 반응물·기준 물질을 먼저 정하라. 수율이 하나라도 없으면 총수율을 추정해 채우지 말라.

## 제출 전 확인

작성 모델·원본·Skill 버전·출처를 확인하고, 선택 이유, 경로, 조건, 수율 또는 미제공 사유, 성능/한계, 구조 그림, 종합 결론을 포함하라. DOCX의 페이지 수를 추정만 하지 말고 PDF 출력에서 페이지와 배치를 확인하라.

## 최신 Celecoxib 후속 실험의 필수 보고 범위

통합 run과 Experiment02–08의 원본을 읽는다. Experiment05의 USPTO split 중복(각 12,188행), 범위 밖 라벨, 라이선스 provenance 불일치, 내부 holdout 표본수/seed/MAE/RMSE/R²와 train-mean baseline은 원본과 대조한다. 공식 split 또는 외부 검증 성능으로 표현하지 않는다. Claisen/pyrazole screen 표본수와 DRFP nearest-neighbor 유사도를 근거로 한 적용 범위 한계를 포함한다. DRFP fingerprint, 기존 out-of-domain 회귀기, 탐색 RandomForest를 구분한다. Yield-BERT standardized output을 %로 환산하지 않는다. 두 단계 및 전체 AI 수율은 미산출이며 문헌 100%/90%와 분리한다.

Experiment03 MOPAC은 SCF 수렴, 정상 종료, GNORM≤0.1 통과를 각각 판정하며 여섯 구조가 GNORM 기준 미달인 사실을 유지한다. Experiment06 Discovery Studio는 실제 입력 SDF·3D/CPK 표시·Fit To Screen 사용 여부·버전과 전체 구조 그림의 상대경로를 기록한다. 화면 시각화는 계산이나 반응 접근성 결과가 아니다. EPI Suite의 KOWWIN/MPBPWIN/WSKOW 출력은 추정값으로 표시하고 원본 단위·모듈 및 입력을 연결한다. WSKOW의 4.341 mg/L 값은 log Kow 3.47 사용자 입력과 녹는점 미입력 조건에 따른 25 °C 추정치이며 측정값이 아니다. EPI 요약의 `MP (exp database)`는 추정값이 아니며 이 과제에서 독립 실측 검증된 문헌값도 아니다. 다른 미실행 모듈의 결과를 만들지 않는다. Pi/Feynman의 isolated CLI 점검은 동일 모델의 화학 추론 비교가 아님을 밝힌다. SynthEx 재호출 중단은 교수 안내에 따른다. 미실행·실패·미확보 값을 만들어 채우지 않는다.

### EPI Suite 예측값과 실측값의 엄격한 구분

EPI Suite에서 KOWWIN, MPBPWIN 등 추정 프로그램이 산출한 모든 물성값은 **모델 예측값(estimated/predicted value)** 으로 보고한다. 이를 실험 측정값, 실측값 또는 문헌 실험값인 것처럼 서술하지 않는다. 표에는 값과 단위뿐 아니라 EPI Suite 버전, 사용 모듈/모델 및 예측 상태를 함께 표시한다. 예측값을 문헌 실측값과 비교할 경우 별도 열과 출처를 두고 두 데이터 유형을 명확히 구분한다.

EPI 출력의 `MP (exp database)` 항목은 모델 예측값과 구분되는 프로그램 내 데이터베이스 참고값이다. 이 프로젝트에서 해당 항목의 원문 출처와 측정 조건을 독립적으로 확인하지 않았으므로, 이를 검증된 문헌 실측값으로 인용하거나 예측값의 검증 근거로 사용하지 않는다. Celecoxib의 KOWWIN v1.68 log Kow 3.47, MPBPWIN v1.43의 끓는점 500.04 °C·녹는점 212.62 °C·25 °C 증기압 1.19×10⁻⁹ mmHg (1.59×10⁻⁷ Pa), WSKOW v1.42의 25 °C 물 용해도 4.341 mg/L는 모두 모델 추정값으로 표기한다. 물 용해도는 log Kow 3.47 사용자 입력과 녹는점 미입력으로 계산됐음을 명시한다. 다른 미실행 물성의 수치나 결론을 만들어 넣지 않는다.

## 강의 기준 조건 검토 및 가산점
각 단계 ASKCOS/Parrot top 3를 각각 표에 넣고 성분 간 반응, 구조 변화, 온도, 채택/보류 이유를 기록한다. EPI는 물질별 녹는점·끓는점과 해당 단계 온도를 비교하며 순물질 상태와 용액 상태를 구분한다. MOPAC O–H pKa 예시를 C–H에 적용하지 않는다. CPK 화면과 접근 방향·거리 분석을 구분하고 동일 모델 하네스 비교가 없으면 미수행으로 쓴다. 본문 11pt를 실제 DOCX에서 확인한다.

## Celecoxib 조건 후보별 추가 화학 검토 (기존 CSV 기반, 신규 추론 아님)
근거: analysis/experiment02/condition_candidates_comparison.csv. S01 Claisen: Parrot 1/2는 ether/MTBE + Cl + sodium methoxide, HCl로 해석될 경우 산-염기 중화 위험으로 보류; 3 THF/NaH는 enolate 형성에 부합하나 수분 배제 및 실제 조건 확인 필요. ASKCOS 1/2는 MTBE/methoxide/Cl (2는 methanol 추가), 각각 −2.42/−3.18 °C, 산-염기 중화 및 저온 반응성 검토 필요; 3 MTBE/methoxide −5.03 °C는 산 동시 추천이 없어 상대적으로 검토 우선이나 전환율 미검증. S02 pyrazole: Parrot 1 ethanol, 2 ethanol/Cl, 3 methanol은 축합 용매 후보; 산은 활성화와 hydrazine protonation 양쪽 가능, 산량/염 형태 확인 필요. ASKCOS 1 ethanol/HCl 28.66 °C, 2 ethanol/HCl/ethyl acetate 25.96 °C, 3 ethanol/HCl/water 25.49 °C; 1은 단순 후보, 2는 혼합용매 용해도 확인, 3은 물이 탈수 축합 평형에 불리할 가능성. 모두 실험 검증된 채택 조건 아님. Celecoxib EPI 예측 MP 212.62 °C, BP 500.04 °C는 S02 후보 온도보다 높아 순물질 고체 예상; 용액 내 용해도/석출 여부는 이 비교만으로 판단 불가. 당시 다른 물질의 EPI 결과는 미확보였으나 Experiment07/08에서 보완되었다.


## Experiment07 analysis reporting

At Experiment07 only 4-methylacetophenone was newly calculated; the three then-unavailable compounds were subsequently calculated in Experiment08. Use the latest combined results. Reuse Celecoxib EPI values from Experiment06. Compare only numeric ASKCOS temperatures; leave Parrot temperature blank. Discuss solid-state estimates as conditional context, not a reaction conclusion. Reuse MOPAC values but retain GNORM failure. Report literature acidities with solvent and source and do not claim unsupported pKa. Label the RDKit approach figures/CSV as isolated-molecule steric descriptors, separate from Discovery Studio CPK visualization. No matched-model harness result exists. AI yields S01/S02 stay null.


## Experiment08 results

Use the Experiment08 EPI MPBPWIN results only as model estimates. Separate embedded EPI database matches from literature observations. Compare pure-component MP/BP estimates with model and literature temperatures while explaining solvent, salt, mixture, pressure, and concentration limits. The hydrazine calculation used free base whereas the literature uses hydrochloride. Cite the RDKit atom-map figure as a structural annotation, cite Experiment07 approach descriptors by their own method, and use Experiment06 images for Discovery Studio. Do not claim a new Experiment08 DS analysis or harness comparison. Keep unsupported AI yields null and literature yields separate.

## 최종 우선순위
기본 배점 80점 중심으로 경로·조건·수율의 근거와 구조 그림, 재현성을 충분히 설명한다. 가산점은 보조 분석으로 배치한다. Experiment08 DS 최초 setup 화면 이후 SDF 로딩은 확인했으나 검은 graphics viewport로 새 시각화·측정에 실패했다. 기존 Exp06 DS 그림과 Exp07/08 RDKit 결과를 구분한다. 추가 실험은 종료한다.

## Text hash and line-ending handling

The report bundle stores UTF-8 text with a leading BOM removed and CRLF/standalone CR normalized to LF before computing its content SHA-256. This keeps instruction and evidence hashes stable across Windows and Git's LF checkout. The source files remain preserved in the repository and handoff archive; the archive manifest separately hashes the exact archived bytes. A raw-byte hash difference caused only by line endings is not a content mismatch. Any other byte/content difference must be investigated.

## 독립 작성 시 필수 품질 기준

상세한 외부 요청문이 없어도 본 규칙을 모두 적용한다. 대상의 약학적 중요성과 선정 이유는 확인된 근거로 설명하고, 합성 경로·조건·수율·추가 분석을 Celecoxib의 두 반응 단계에 연결하여 종합적으로 논의한다. 모델별 목적, 입력·실행 방법, 실제 결과, 버전 및 한계를 설명하되 확인되지 않은 성능이나 출처는 만들지 않는다. 모델 설치 로그의 나열보다 구조 변화, 조건의 적합성, 결과의 의미와 적용 한계를 우선한다. 추가 분석은 MOPAC, EPI Suite, Discovery Studio와 별도 RDKit 분석, 하네스 비교 상태가 각각 식별되도록 구성한다. 약 15쪽(권장 14–16쪽)을 목표로 하되 내용에 따라 조정하고 전체 20쪽을 넘지 않는다.

모든 그림과 표에 일관된 번호와 설명을 붙이고 본문에서 해당 자료의 의미를 설명한다. 구조 이미지, 단계별 반응 경로, 두 조건 모델의 단계별 top 3 비교표, 수율 채택 여부 및 근거, 실제 추가 분석 그림을 우선한다. ASKCOS/Parrot 점수의 척도와 원래 필드를 보존하고 모델 간 점수를 직접 비교하지 않는다. 그림은 출처·단계·분석 방법을 식별할 수 있게 하고, 잘린 구조나 읽을 수 없는 표를 완성본으로 인정하지 않는다. 본문은 자연스러운 한국어 학술 평서형으로 작성하며 전문용어와 모델명은 필요한 경우 원어를 병기한다. 같은 수치·한계의 반복, 불필요한 영문 문장, 과장 및 개발 로그 중심 서술을 피한다.

## 작성 환경 및 최종 검증 기록

별도 재현성 기록에 실제 Solar Pro 4 작성 세션의 provider/model ID, 하네스 버전, 선택된 reasoning level, context/output limit 및 확인 방법을 기록한다. 공식 사양과 실제 적용값을 구분하고, 확인 가능한 토큰 사용량만 기록한다. 권장 reasoning level은 max이며 실제 사용자가 선택한 설정을 유지하고 실제 사용값을 숨기거나 바꾸지 않는다. Skill·참조 문서·bundle 버전/해시와 작성 이력을 연결한다. Python 등은 문서 서식, 표·그림 삽입, 검증에만 사용하고 다른 모델이 본문을 작성하지 않는다.

실제 DOCX를 report 폴더에 저장하고 기존 파일은 보존한다. 본문 11pt, 표지와 참고문헌을 포함한 전체 20쪽 이하, 그림/표 번호 및 본문 참조, 구조 이미지 가독성, 표 잘림, 필수 평가 항목, 원본 수치·단위·출처 일치, AI/문헌/추정/해석/실패 구분을 검증한다. 사용 가능한 렌더러로 실제 페이지와 배치를 확인하고 렌더링이 불가능하면 페이지 수와 배치 검증을 미확인으로 표시한다. 계획이나 목차만으로 종료하지 않는다. 결과물 경로, 검증 결과, 미확인 사항, Skill 보완 후보를 별도 기록한다. Skill 개선은 보고서 검토 후 수행하고 본문 직접 수정으로 대체하지 않는다. 새 세션에서 간단한 작성 요청만으로 재현 검증하며 실제 검증하지 않은 reasoning 수준의 품질을 보장하지 않는다.

## 필수 제출 게이트 — 분량, 변환 및 내용 검증

전체 20쪽은 절대 상한이다(표지·참고문헌·부록 포함). 목표 약 15쪽(권장 14–16쪽), 본문 11pt 유지. 작성 전에 절별 페이지 예산을 정한다. 모델 방법은 비교표로 통합하고 원본 로그·긴 해시·중복 SMILES는 저장소 근거로 연결한다. 요약·논의·결론의 반복을 제거하되 필수 결과와 실패 사유는 삭제하지 않는다. 구조 그림은 단계별 정방향 반응식으로 통합하고 중복 중간체 그림을 피한다. 3D 그림은 별도 보조 분석에 배치한다. 이미지 폭은 내용과 종횡비에 맞추고 전폭 삽입을 기본값으로 삼지 않는다. 표 열 너비와 캡션을 실제 렌더링으로 점검한다.

작성 전 기존 DOCX 변환기의 실제 입력 계약과 --help를 확인한다. Markdown을 사용한다면 코드 펜스, HTML, 중첩 표, 복잡한 이미지 문법을 사용하지 않는다. 그림은 독립 문단의 표준 ![설명](경로) 형식으로 작성하고 변환기의 image-root 기준으로 모든 경로를 사전 검증한다. 변환 오류를 숨기거나 그림을 경로 문자열로 대체하지 않는다. 필요하면 Solar가 작성한 본문을 그대로 유지하면서 python-docx로 표·이미지·서식을 처리한다. DOCX 내부 이미지 관계와 실제 렌더링을 모두 확인한다. 변환 코드 수정은 보고서 서식 범위로 제한하고 실험 코드와 원본은 변경하지 않는다.

최종 DOCX를 사용 가능한 Word 또는 PDF 렌더러로 렌더링하여 실제 페이지 수를 측정한다. 메타데이터나 추정치만으로 통과시키지 않는다. 20쪽 초과, 필수 이미지 누락, 표 잘림 또는 본문 11pt 위반이면 Solar가 현재 세션에서 본문 중복 및 배치를 개선하고 다시 변환·검증한다. 글자 크기 축소나 필수 분석 삭제로 맞추지 않는다. 검증을 통과할 때까지 제출 완료로 표시하지 않는다. 렌더러 부재 또는 해결 불가 시 초안으로만 저장하고 실패 사유를 기록한다. 실제 페이지 수, 렌더러, 본문 크기, 이미지 검사 결과 및 최종 파일 해시를 별도 검증 기록에 남긴다.

Celecoxib 보고서에서는 순방향 반응식을 역합성으로 표기하지 않는다. Claisen 단계의 enolate는 케톤에서 형성됨을 정확히 설명하고 hydrazine hydrochloride와 별도 HCl 첨가를 혼동하지 않는다. Experiment05의 실제 holdout MAE/RMSE/R², baseline, 표본수 및 유사도 수치를 원본에서 확인해 포함한다. EPI 온도 비교와 RDKit 접근성의 실제 그림을 삽입하고 단계별 순물질 상태 해석을 설명한다. MOPAC 최신 재시도와 과거 결과를 구분하고 수치 출처를 확인한다. 실제 보고서 작성 세션과 과거 미호출 실험 기록을 구분하며 모델/provider/reasoning/context/output 확인 수준을 별도 기록한다. 참고문헌의 제목·저널·DOI는 확인된 원본과 대조한다. 종합 결론은 결과 반복보다 단계별 조건 선택 근거와 한계를 중심으로 작성한다.

## 필수 실행형 DOCX 검증 게이트 (최신, 이전 변환 지침보다 우선)

Solar Pro 4가 본문을 작성하고 초안 DOCX를 만든 뒤 반드시 저장소 루트에서 `python scripts/report_layout_gate.py <초안.docx> <새 출력.docx>`를 실행한다. 이 코드는 본문을 대신 작성하지 않는다. A4 210×297 mm, 사방 20 mm, 본문 11pt, 줄 간격 1.15를 적용한다. 표는 최대 6열, 긴 화학적 검토는 표 밖의 문단으로 분리한다. 모델별 top 3 수치와 조건은 유지한다. 실제 PDF 렌더링에서 20쪽 이하여야 출력이 생성된다. DOCX app.xml Pages, Markdown 분량, 추정 페이지 수는 검증 근거로 금지한다. 실행 실패·렌더러/의존성 부재 시 검증 실패 또는 미확인으로 기록하고 최종 제출 완료를 선언하지 않는다. 임의 대체 코드로 우회하지 않는다. 출력 DOCX와 rendered.pdf 및 layout.json의 해시와 페이지 수를 확인하고 실제 PDF 모든 페이지의 표 잘림·그림·글자·빈 페이지를 육안 검토한다. 자동 게이트 통과만으로 내용/가독성 검증 완료를 주장하지 않는다. 수정 후에는 반드시 새 출력 경로에서 다시 실행한다. 목표 약 15쪽, 최대 20쪽, 표지·목차·별도 요약·제출자 정보 생략. DRFP 실제 MAE/RMSE/R² 및 baseline, 최신 MOPAC 재시도, 통합 2D 반응 구조 그림, 후보 경로 배제 이유, 정확한 문헌 서지 및 실제 작성 환경을 원본에서 검증한다. 실험 재실행이나 추가 모델 호출은 하지 않는다.


## 최종 제출 형식별 페이지 검증 (우선 적용)
LibreOffice PDF 렌더링 게이트는 DOCX의 Word 페이지 수를 인증하지 않는다. DOCX 제출 시 동일 최종 파일을 Microsoft Word에서 재페이지화하여 실제 페이지 수를 확인한다. Windows와 Word가 사용 가능하면 `powershell -File scripts/word_page_gate.ps1 -Docx <최종.docx>`를 실행하고 출력 JSON 및 SHA-256을 기록한다. Word가 없으면 Word 검증 미수행으로 명시하고 DOCX 제출 검증 완료를 선언하지 않는다. PDF 제출을 사용자가 선택하면 실제 제출할 PDF 자체를 검증하며 별도 DOCX 페이지 수를 보장하지 않는다. 어느 경우에도 app.xml Pages 또는 추정값으로 대체하지 않는다. 기존 51쪽 문서의 LibreOffice 실측은 51쪽, A4 및 20mm 여백만 보정한 실측은 25쪽이었다. 따라서 서식 보정만으로 충분하다고 가정하지 말고 Solar가 중복과 표 구성을 개선한 뒤 재검증한다.


## 최종 통합 출력 계약 — 이전 출력 형식 지침보다 우선
출력 형식 미지정 시 동일 Solar 본문으로 DOCX와 PDF를 모두 생성한다. 명시적 요청 시 해당 형식을 우선한다. 저장소 루트에서 python scripts/report_layout_gate.py <초안.docx> <새 출력.docx> --format both (또는 docx/pdf)를 실행한다. PDF는 반드시 보정된 동일 DOCX에서 렌더링한다. 독립 Markdown→PDF 변환으로 대체하지 않는다. Windows Word가 있으면 Word 재페이지화 및 PDF export를 우선하며 없으면 LibreOffice를 사용한다. Word 검증 미수행은 DOCX 검증 기록에 명시하되 PDF 검증과 구분한다. 양쪽 렌더러가 사용 가능하면 각각 실제 페이지 수를 확인하고 어느 쪽이든 20쪽 초과 시 수정한다. 14–16쪽은 권장이지 통과 보장이 아니다. 글꼴 대체 여부 및 실제 배치를 확인한다. layout.json의 해시와 반환 파일을 대조하고 육안 및 내용 검증을 별도로 기록한다. 렌더러나 의존성이 없으면 설치를 임의 수행하지 않고 미검증 초안으로 남긴다. 기존 준비 자료의 해시가 달라졌으면 §15에 따라 오프라인 갱신 후 작성한다. 51쪽 보고서의 이전 서식/본문을 최종 템플릿으로 사용하지 않는다.

## 내용 검수 필수 계약 (15쪽 초안 검토 반영)
- FDA 최초 미국 승인 연도는 1998년이다. FDA 공식 승인 자료(https://www.accessdata.fda.gov/scripts/cder/daf/)에서 Celebrex NDA 020998을 확인하고 인용한다. 1999년으로 쓰지 않는다.
- S01은 케톤 α-H 제거→enolate→에스터 carbonyl 친핵성 공격→사면체 중간체→ethoxide 이탈→β-dicarbonyl 탈양성자화 및 후처리이다. 문헌의 1.4당량 sodium ethoxide를 단순 염기 촉매로 부르지 않는다. S02 비대칭 diketone의 위치이성질체 가능성과 CF3 전자효과, 두 질소의 차이를 정성적으로 논의하되 위치선택성을 계산으로 입증했다고 쓰지 않는다.
- 합성 경로 절에 검증된 단계별 forward SMILES로 RDKit 2D 반응식을 생성하여 실제 삽입한다. S01 출발물질→diketone, S02 diketone+hydrazine hydrochloride→Celecoxib가 모두 보여야 한다. 원자 강조 그림이나 3D CPK로 대체 금지. 염산염 표기는 원본과 일치시킨다. R01–R05 원본 tree에서 실제 구조/변환 및 배제 이유를 확인하고 모르는 내용은 추정하지 않는다.
- 조건 top3 모두 유지하고 단계별 우선 검토 후보와 이유를 명시한다. S01 ASKCOS 3순위 및 Parrot 3순위는 각각 산·염기 중화 우려 감소 및 enolate 형성 가능성 관점에서 검토하되 저온·용매·수분 한계를 함께 논의한다. S02 양 모델 1순위의 ethanol 일치와 온도/산 조건 한계를 비교한다. 최적 조건이나 실험 성공으로 단정하지 않는다.
- Experiment05 공식 split의 동일 행 문제와 별도 내부 holdout을 분리한다. 데이터셋 이름/버전, 원본 36564행, train 유효 11955행, 9564/2391 분할, seed42, 수율 범위 필터, MAE19.99/RMSE23.83 %p/R²0.078 및 baseline20.95/24.83/−0.001을 원본에서 검산한다. 반응군 95/14, 최대 유사도 0.274/0.386의 정의와 적용 한계 및 AI 수율 null을 유지한다. 기존 DRFP 성능 및 domain 그림을 활용한다.
- MOPAC은 Experiment02 초기값과 Experiment03 후속 최저 GNORM을 물질별로 비교한다. 원본 확인 기준 Celecoxib 0.59832, 4-methylacetophenone 0.24989, ethyl trifluoroacetate 0.41486, diketone 0.50798, hydrazine 1.34845, HCl 1.80826이다. 초기값만 제시하지 않는다. HCl은 재시도 개선으로 표시하지 않는다. 생성열/궤도/전하/GNORM은 동일 실행의 값만 묶는다. SCF 수렴과 GNORM≤0.1 미달을 구분한다.
- EPI log S는 log10(S/(1 mol/L))로 무차원이다. 4.341 mg/L→−4.944 검산. 내부 DB 참고값은 추정값과 구분하고 4-methylacetophenone MP 7.85°C 대 DB 28°C 차이를 논의한다. 저온 후보의 용해·혼합·물질전달 가능성, ester 휘발 가능성을 순물질 추정값의 한계 내에서 설명한다. Celecoxib BP 추정값은 열분해 없는 가열 가능성을 뜻하지 않는다. 자유 염기와 염산염 구분 유지.
- 실제 ASKCOS 온도 그림은 점과 수평 기준선인지 원본을 보고 캡션을 작성한다. DS 세 CPK 그림은 단일 conformer의 aryl/CF3/sulfonamide, 두 carbonyl, 두 질소 주변 구조를 정성적으로 설명한다. DS 계산으로 과장하지 않는다. RDKit carbonyl 접근만 Bürgi–Dunitz 107°이고 α-C 및 hydrazine N은 결합 벡터합 반대 방향 근사이다. 2.5Å probe aryl C5 1.781/3.297Å, CF3 C8 2.666/2.666Å를 원본과 대조하고 방향별 기하학적 차이를 설명하되 반응 속도·위치선택성을 단정하지 않는다.
- 문헌 DOI 10.1039/D0RE00346H의 제목/저널/권/페이지/조건을 원문 대조한다. FDA, SynthEx, DRFP 방법론 및 실제 데이터셋, 모델 원논문을 확인 가능한 범위에서 인용한다. 공식 벤치마크와 자체 평가를 구분하며 확인되지 않은 성능·서지를 만들지 않는다.
- 교수 요구는 Solar Pro 4 사용 및 작성 전 context/reasoning 확인이다. provider/model ID/context/output/reasoning/commit/hash는 별도 재현성 기록에 남기며 보고서 본문 필수 항목이 아니다. 사용자 요청 없이 기술 설정 표나 로그를 본문에 추가하지 않는다. 실제 작성 설정 미확인은 기록에 명시한다.
- 최종 반환 전 위 항목별 실제 본문 위치, 원본 상대경로, 수치 일치 및 그림 삽입 여부를 별도 검수 기록에 남긴다. 필수 항목 누락 또는 오류가 있으면 같은 Solar 세션에서 수정하고 기존 레이아웃 게이트를 재실행한다. 기존 실험 원본과 검증된 문서 생성 코드는 유지한다. 새 모델 호출/실험 금지. 목표 15쪽, 최대 20쪽, 본문 11pt 유지.
