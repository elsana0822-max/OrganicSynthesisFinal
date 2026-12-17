---
name: synthesis-report
description: 대상 물질의 합성 경로, 단계별 반응 조건, 수율 적용 가능성 및 추가 분석을 원본 근거와 함께 정리하고 Solar Pro 4 보고서 작성을 준비한다.
---

# AI 합성 경로 분석 및 보고서 준비 Skill

## 1. 목표와 우선순위

요청 대상 분자의 구조와 실행 근거를 확인하고, 역합성·반응 조건·수율 모델의 실제 출력을 문헌과 비교해 합성 가능성을 검토한다. 출력은 재현 가능한 근거 bundle과 Solar Pro 4가 작성할 한국어 학술 보고서이다. 제출 DOCX는 본문 11pt, 전체 20쪽 이하이다.

활성 대상은 요청과 선택된 run의 `target_id`/`target.json`에서 결정한다. 저장된 Celecoxib run을 재현할 때는 Experiment01–08의 검증 자료를 재사용하고 이미 완료한 모델 추론을 반복하지 않는다. 새로운 대상 물질 요청은 기존 Celecoxib 결과와 분리하여 수행한다.

**대상 범위 규칙:** 이 Skill의 절차, 검증 기준, 상태·출처 구분은 범용 규칙이다. Celecoxib의 구조·문헌·반응 단계·수치·실험 이력을 다루는 아래 사례별 항목은 선택된 `target_id`가 `celecoxib`일 때만 적용한다. `celecoxib-evidence.md`는 번들의 `target_evidence`에 실린 경우에도 해당 target ID에만 적용하며 다른 물질의 사실·수치로 복사하지 않는다. 새 대상은 해당 대상의 입력, 원본 출력, 문헌 및 target-specific evidence만 근거로 삼는다. 맞는 자료가 없으면 없는 값으로 남기고, 실제 새 예측을 요청받았을 때만 새 run을 만든다.

## 2. 먼저 읽을 자료

저장소 root에서 다음을 상대경로로 연다.

1. `README.md`, `config/project.json`, `config/model_sources.json`
2. 선택된 대상의 입력 파일과 target ID, `docs/STATUS.md`, `docs/COURSE_ALIGNMENT.md`, `docs/MODEL_CONNECTIONS.md`
3. 본 Skill과 `references/models.md`, `references/result-contract.md`, `references/report-rules.md` 전체
4. 최신 통합 실행의 `manifest.json`, `config.json`, `run_origin.json`, `results.json`, `report_bundle.json`
5. 선택된 run의 원본·분석·CSV·JSON·그림. Celecoxib 재현이면 해당 통합 run의 Experiment01–08을 읽고, 새 대상이면 그 대상의 근거만 읽는다.

`report_bundle.json`의 `instructions`는 모든 대상에 적용되는 지침이다. `target_evidence`는 `target_id`로 범위가 제한된 대상별 사실과 출처이며, `evidence`는 run에 보존된 실제 실행·문헌 원본이다. 모든 항목의 경로와 해시를 검증한다. 다른 target ID의 target evidence를 현재 대상의 근거로 사용하지 않는다.

절대경로는 현재 노트북에만 유효하다. 실행 파일·가중치·모델 버전은 각 환경에서 확인하며, GitHub 재현 자료에는 상대경로·설치 안내·해시만 기록한다.

## 3. 현재 환경 사용과 실행 통제

- 기존 노트북 CPU 환경에서 완료한 AiZynthFinder, Parrot, Yield-BERT, DRFP 실험과 기존 WSL2 ASKCOS FP 결과를 이용한다. 설치 검증과 실제 과제 추론 상태는 분리해서 인용한다.
- SynthEx는 저장된 실패 기록만 쓴다. 교수 안내에 따라 추가 API 호출을 하지 않는다.
- 모델은 순차 실행하고, 이미 완료한 추론은 반복하지 않는다. 실행 전 목표 InChIKey, 반응 구조, 체크포인트, 입력 형식, CPU/GPU, 저장 공간을 확인한다.
- 새 설치·다운로드·체크포인트·데이터가 필요하면 공식 출처·크기·라이선스·무결성·호환성을 확인하고 허용 범위를 넘지 않는다. 비용·한도 미확인 상태에서 원격 LLM을 호출하지 않는다.
- MOPAC의 과거 PM6/COSMO 결과를 유지한다. GNORM≤0.1 미달을 완전 최적화로 바꾸어 쓰지 않는다. 격리된 `mopac-bz.exe`는 절대 복원·실행하지 않는다.
- Discovery Studio 2025 Client의 실제 구조 시각화는 Experiment06에 기록된 범위만 쓴다. Experiment08의 새 원자 강조 그림은 RDKit 2D이며 DS 출력이 아니다. EPI Suite는 Experiment06 Celecoxib, Experiment07 4-methylacetophenone, Experiment08의 ethyl trifluoroacetate·β-diketone·neutral hydrazine free base 출력을 인용한다. Hydrazine free base 물성을 문헌의 hydrochloride 염에 적용하지 않는다. 추정값, EPI 내부 데이터베이스 참고값, 독립 문헌 실측값을 분리한다. 보안 차단은 우회하지 않는다.

위와 아래에 나오는 특정 환경·프로그램·실험 ID·결과 상태는 이 저장소의 Celecoxib 사례에 대한 기록이다. 새 대상에서는 저장된 최신 `target_id`에 맞는 모델과 실행만 인용하며, Celecoxib의 실험 상태를 새 대상의 상태로 전용하지 않는다.

## 4. Celecoxib 사례: 합성 경로와 단계 (target_id=celecoxib에만 적용)

대표 경로 ID는 `AIz-R01-LITEXP`이고 주요 단계 ID는 `AIZ-R01-S01`, `AIZ-R01-S02`이다. 이 경로의 출처를 정확히 설명한다. AiZynthFinder가 제시한 pyrazole 단계와 문헌에 근거해 확장한 Claisen 전구체 단계는 같은 탐색 출처가 아니다.

원본 tree·반응 SMILES와 문헌 경로를 대조해 원자·결합·작용기 변화를 검증한다. 모델 경로와 hybrid 보완, 문헌 경로를 분리한다. 출발물질 stock 가능성, tautomer, 고리 위치이성질체 및 한 단계에 포함된 복합 변환을 점검한다. 실패 경로는 실패 JSON/로그와 함께 보존한다.

화학 기작은 실제 모델의 출력이 아니다. Claisen 축합에서 염기의 enolate 생성과 친전자성 에스터 carbonyl로의 C–C 결합 형성, acyl substitution 뒤 β-dicarbonyl 형성을 설명한다. Pyrazole 형성에서는 hydrazine의 축차적 carbonyl 첨가·탈수와 고리화·물 제거를 구조 변화에 맞게 설명한다. 근거 없는 정확한 원자 번호나 단계 세부사항은 만들지 않는다.

## 5. 조건과 수율

- ASKCOS FP와 Parrot의 단계별 원본, 상위 후보, 점수 및 실제 제공 필드를 읽는다. 후보는 모델 출력으로 표시하고 화학적 타당성 평가는 별도 문장으로 쓴다.
- ASKCOS 원본 온도 단위는 K로 보존한다. Celsius 변환은 별도 산식으로 검산한다. Parrot USPTO 체크포인트가 온도를 제공하지 않으면 문헌 온도를 모델 출력 칸에 넣지 않는다.
- 후보 시약의 화학종을 구조와 upstream label에 근거해 판단한다. `Cl` 또는 `[ClH]` 표기를 충분한 근거 없이 염화 이온/라디칼로 단정하지 않는다.
- Yield-BERT의 표준화 원출력을 확인된 대응 train split/scaler가 없으면 역변환하지 않는다. 0%, 미산출, out-of-domain, blocked는 구분한다.
- DRFP는 fingerprint이다. 회귀기를 따로 확인한다. Experiment05 RandomForest의 split 누출, 내부 평가 수치, 후보 반응군 수, nearest-neighbor 유사도와 학습 범위를 반영한다. S01/S02 및 총 AI 수율은 현재 null이다.
- 문헌 분리수율 100%와 90%는 `literature` 출처로만 쓴다. 문헌과 AI 출력을 대체하거나 직접 오차 비교하지 않는다.

## 6. 추가 분석과 시각화

`analysis/experiment02`–최신 Experiment 자료를 재사용한다. MOPAC은 생성열·HOMO/LUMO·gap·전하·좌표·GNORM을 원본 출력과 검산하되 반응 장벽/수율의 증거라고 쓰지 않는다. O–H가 없는 Celecoxib에 수업의 O–H pKa 절차를 그대로 적용하지 않는다.

EPI Suite의 Experiment06/07/08 실제 출력을 각각의 `analysis/experimentXX/` 원본 위치에서 확인한다. 관찰된 GUI는 EPI v4.10이며 KOWWIN v1.68, MPBPWIN v1.43, WSKOW v1.42를 사용했다. Celecoxib의 WSKOWWIN 물 용해도 4.341 mg/L (25 °C), log S = −4.944와 4-methylacetophenone의 MP/BP는 다시 계산하지 않는다. Experiment08의 ethyl trifluoroacetate, β-diketone 및 neutral hydrazine free base MP/BP는 추정값이다. Hydrazine hydrochloride 염에는 free-base 수치를 적용하지 않는다. EPI 내부 데이터베이스 참고값과 독립 문헌 실측값을 구분한다. 빠진 개별 화면 캡처는 manifest에서 미보존으로 기록한다.

Discovery Studio는 실제 화면에서 사용한 기능, 입력 구조, 버전, 화면·출력 파일을 확인한다. Experiment06 후속에서 저장한 Celecoxib, diketone 중간체 및 4-sulfamidophenylhydrazine 반응물의 전체 CPK 화면 이미지는 `discovery_studio_followup.images`에 기록되어 있다. 좌표는 기존 RDKit ETKDGv3/MMFF 시각화 conformer로, MOPAC 최적화 구조가 아니다. Fit To Screen은 화면 맞춤만 뜻하며 계산이나 반응 접근성 분석을 수행한 것은 아니다. RDKit/Matplotlib 그림은 DS 결과라고 표시하지 않는다.

기존 그림이 충분하면 재생성하지 않는다. 모든 figure는 단계 ID·출처·구조 경로와 연결하고 누락 경로는 검증한다. 서로 다른 점수척도는 같은 축에 비교하지 않으며 미산출 수율을 0으로 그리지 않는다.

## 7. 결과 연결 및 검증

`references/result-contract.md`의 상태와 스키마를 따른다. 실제 원본 경로를 상대경로로 기록하고 다음을 검증한다.

- 목표 SMILES/InChIKey, route/step ID, 입력·생성물 구조 및 반응 방향 일치
- AI, 문헌, 화학적 해석, 수업용 또는 탐색용 값 구분
- 원본과 요약 수치·온도 변환·SHA-256 일치
- 모델 실행/설치/불가/실패/미실행의 정확한 상태
- 그림·CSV·DOCX bundle 참조 대상의 실제 존재
- parent run과 후속 Experiment 간 출처·해시 관계

`ready_for_report`는 필수 기록/참조가 연결되었음을 뜻한다. 모델 성능, 구조 타당성, 실험 성공, 인용 정확성을 자동 인증하지 않는다. 실패와 null을 지우지 않는다.

## 8. 보고서 작성 전 준비

Solar Pro 4 호출 전 오프라인으로 report bundle과 요청 프롬프트를 최신화하고 검증한다. `OPEN_CODE_START.md`의 실행 절차와 `references/report-rules.md`의 작성·검증 계약을 사용한다. 교수 또는 사용자가 선택한 Solar Pro 4가 Skill과 결과를 직접 읽어 본문을 작성한다. 현재 세션의 provider는 과거 준비 기록과 달라도 된다. 비용·사용 한도가 확인되지 않은 별도 모델 호출은 하지 않는다.

보고서에 대상 선정 이유, 모델 역할·버전·성능·실패, 대표 경로, 구조 그림, 두 단계 조건·수율 또는 미산출 사유, 유기화학 기작 해석, 추가 분석, 한계·문헌 비교·참고문헌을 포함한다. DOCX 20쪽 이하로 변환하고 페이지 수·그림 배치·참고문헌을 검증한다. 본문 문체가 어색하면 사람이 본문을 고치지 말고 `references/report-rules.md`와 프롬프트를 수정한 뒤 Solar가 같은 원본으로 다시 작성한다.

## 9. 결과 기록 위치

Celecoxib 최신 통합 결과는 `runs/celecoxib-20261214-experiment01-askcos-local/`이다. Experiment01–07 원본은 유지하고 Experiment08은 `analysis/experiment08/`에 추가한다. 이후 분석도 각 Experiment 폴더에 원본·버전·날짜·입력·명령·종료 코드와 함께 상대경로로 연결한다. `school_handoff/`는 선택 자료이며 기본 실행 전제가 아니다.

## 10. 강의 기준 최종 보완
기존 run 보고서 재현과 새 물질 예측을 구분한다. 새 물질은 docs/MODEL_CONNECTIONS.md의 init → 실제 역합성 → 경로 선택 → 단계별 조건 요청 → 원본 import → 수율 적용 범위 검토 → bundle 순서로 진행한다. 각 모델의 입력·실행·출력·주의·upstream은 references/models.md를 따른다. 각 단계 두 조건 모델의 top 3 후보를 개별 검토하고 채택/보류 이유를 기록한다. 추가 분석은 반응 단계와 연결하되 미수행 분석을 성공으로 쓰지 않는다. 본문 11pt를 렌더링 후 확인한다.


## 11. Experiment07 추가 분석

Experiment07은 과거 후속 기록이다. Experiment01–06 원본은 보존한다. 당시 결과/manifest, 원본 출력, csv, 코드와 그림을 SHA-256으로 검증한다.

Experiment07 시점에는 4-methylacetophenone만 새로 산출됐고 나머지 세 반응물 계산은 GUI modal 문제로 완료되지 않았다. Experiment08은 그 세 입력의 EPI 요약을 추가했다. 최신 결과는 Experiment08 절을 따른다. 순물질 융점과 ASKCOS 온도 비교는 상태 가능성의 맥락일 뿐 용액 상태·반응성·수율을 단정하지 않는다. Parrot 온도는 비워 둔다.

MOPAC의 기존 GNORM 0.1 미달 사실을 유지한다. 공식 문서에서 확인된 pKa 기능은 O-H만을 다루며 C-H/N-H에 적용하지 않는다. 산성도 문헌은 용매를 명시하고 단순 MOPAC 생성열 차이로 pKa를 만들지 않는다.

반응 중심 접근성은 별도 RDKit 산출이다. SDF atom index, conformer 선택, Bürgi–Dunitz 접근 벡터와 거리 지표를 재현성 파일로 확인한다. 이는 분자 내 기하학적 장애 descriptors이며 DS 계산, 반응 속도, regioselectivity 또는 수율이 아니다.

OpenCode/Pi/Feynman 비교는 동일 Skill hash, 입력 및 같은 모델/provider, 비용과 quota가 확인됐을 때만 실행한다. Experiment07과 Experiment08 모두 비용/provider 확인이 되지 않아 공통 과제만 남겼고 호출하지 않았다.

결과 상태, 미산출/실패, AI 수율 null 및 문헌값을 구분하고 실제 파일 경로 근거를 인용한다. 최종 DOCX는 본문 11pt, 목표 약 15쪽(권장 14–16쪽), 절대 최대 20쪽이다.


## 12. Experiment08 — EPI 물질 상태 비교, 원자 매핑 및 선택적 하네스 실행 조건

`analysis/experiment08/EXPERIMENT08_REPORT.md`, `experiment08_results.json`, `model_status.csv`, `experiment08_manifest.json`을 읽는다. Experiment08에서는 ethyl trifluoroacetate, 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione 및 중성 4-sulfamidophenylhydrazine 자유 염기(free base)의 MPBPWIN 추정값을 추가했다. 반응 문헌에서는 염산염을 사용하므로 자유 염기의 물성을 염산염에 적용하지 않는다. 기존 Celecoxib 및 4-methylacetophenone 결과를 재사용한다.

`epi_temperature_comparison.csv`와 해당 그림을 이용하여 ASKCOS 조건 후보의 온도 및 별도로 구분된 SR2021 문헌 반응 온도를 MPBPWIN의 순수 성분 물성 추정값과 비교한다. Parrot의 온도 정보는 여전히 미확보 상태이다. EPI 내부 데이터베이스의 일치 항목은 독립적인 측정값이 아니다. 물질 상태 비교만으로 용해 여부, 반응 가능성, 수율 또는 반응 성공 여부를 확정할 수 없다.

새로운 `reaction_center_atom_mapping.png`는 RDKit을 이용한 2차원 주석 이미지이다. Experiment07의 접근성 분석 수치와 Experiment06의 Discovery Studio CPK 캡처는 선행 작업으로 연결되어 있다. Experiment08에서는 최초 실행 시 `Set Up Discovery Studio` 창이 열렸고, 이후 재시도에서 SDF 파일을 불러왔으나 그래픽 뷰포트가 검은 화면으로 남아(`FAILED_RENDER_BLACK_GRAPHICS_VIEW`) 새로운 Discovery Studio 반응 중심 시각화 이미지를 생성하지 못했다. RDKit 분석을 Discovery Studio의 결과로 기술하지 않는다.

OpenCode/Pi/Feynman CLI 버전은 확인할 수 있었으나, 무료 사용 권한과 사용량 한도가 검증된 동일 모델 및 제공자를 확보하지 못했다. 하네스를 통한 모델 호출은 수행하지 않았다. 해당 비교는 미실행 상태로 유지한다. 기존 AI 수율 값은 null로 유지하며, MOPAC의 GNORM 기준은 여전히 미충족 상태이고 Solar Pro 4는 호출하지 않았다.

## 13. 최종 작성 우선순위
기본 배점 80점(정보 다양성 30, 구조 이미지 중심 가독성 30, Solar Pro 4 재현성 20)을 우선한다. Experiment08로 추가 실험을 종료하며 가산점 미수행 항목 때문에 보고서 작성을 지연하지 않는다. 최신 결과가 과거 기록보다 우선한다. DS 재시도 근거는 analysis/experiment08/discovery_studio_retry.json을 확인하되 실제 경로는 manifest를 따른다.

## 14. 독립 보고서 작성 및 재현 조건

사용자가 본 Skill로 보고서 작성을 요청하면 상세한 외부 프롬프트가 없어도 본 Skill과 필수 참조 문서의 모든 작성 규칙을 적용하여 실제 DOCX를 완성한다. 기존 Celecoxib run의 재현 요청은 새 물질 예측 요청과 구분하며 Experiment01–08을 다시 실행하지 않는다. 별도 프롬프트는 작업 시작 지시일 뿐 필수 작성 규칙의 유일한 출처가 되어서는 안 된다.

평가 기준은 합성 정보 다양성 30점(경로·수율·조건), 가독성 30점(실제 구조 이미지 중심), Skill 활용 Solar Pro 4 재현성 20점, 추가 분석 20점(하네스 비교·MOPAC·EPI Suite·Discovery Studio)이다. 미수행 항목을 성공으로 채우지 않는다.

작성 전 실제 Solar Pro 4 모델 ID, provider, 하네스/버전, 선택된 reasoning level, context window, output limit을 확인 가능한 범위에서 별도 재현성 기록에 남긴다. Upstage 직접 연결과 AIMy 등 다른 제공자를 구분하며 과거 handoff의 모델 ID를 현재 실행값으로 복사하지 않는다. 권장 reasoning level은 max이며, 실제 실행에서는 사용자가 선택한 추론 수준을 유지하고 임의 변경하지 않는다. 모델 공식 최대 사양, 로컬 설정값, 실제 API 전달 및 서버 적용 확인 수준을 구분하고 미확인값은 미확인으로 남긴다. 특정 reasoning 수준의 품질 검증은 실제 수행한 경우에만 완료로 기록한다. Skill의 권장값 자체가 API 설정을 바꾸지는 않는다. 과제에서 별도 요구하지 않는 한 provider/model ID, context/output limit, reasoning 설정을 보고서 본문에 기술환경 표로 삽입하지 않는다. 본문에는 화학 모델의 역할·출처·버전·반응/데이터 범위와 학술적 재현에 필요한 설정을 포함한다.

최신 Skill과 bundle의 지침 해시 및 원본 연결을 확인한다. 과거 요청 자료와 충돌하면 최신 Skill·검증된 원본·최신 후속 결과를 우선한다. 오래된 provider 지정이나 해시가 현재 작성에 맞지 않으면 원본 실험을 변경하지 않고 오프라인 준비 자료만 갱신한다. 실제 Solar Pro 4가 아닌 경우 최종 본문 작성을 중단한다.

보고서 작성 후 실제 DOCX와 작성·검증 기록을 report 폴더에 저장한다. 기존 파일을 무단 덮어쓰지 않고 별도 버전으로 저장한다. 다른 모델로 본문을 대신 작성하거나 자동 GitHub push하지 않는다. 신규 설치·추가 실험·별도 추론 비교는 사용자 요청 없이 수행하지 않는다. 상세한 최종 검증 및 기록 항목은 references/report-rules.md를 따른다.

## 15. 보고서 준비 자료 자동 선택

사용자가 대상 물질과 보고서 작성 요청만 전달해도 본 절을 적용한다. 준비 버전명, run ID, 파일 경로 또는 상세 프롬프트를 사용자에게 요구하지 않는다.

1. 기존 Celecoxib 통합 run은 §9의 상대경로에서 찾는다. 해당 run의 `opencode/final-preflight-prepared-v*` 디렉터리를 숫자 버전 내림차순으로 검사하되, 현재 원본·지침 해시와 준비 검증을 통과한 최신 자료만 선택한다. 과거 기준 버전 번호를 현재 실행 지침으로 고정하지 않는다.
2. 각 후보의 `handoff_manifest.json`, `report_bundle.json`, `prompt.md`와 통합 run의 manifest/results/bundle을 대조한다. 대상·run·원본 및 그림 경로와 해시, 최신 Skill과 필수 참조 문서의 지침 해시, 준비 검증 상태를 확인한다. 텍스트 정규화 해시와 원본 바이트 해시는 각 계약에 맞게 비교한다. 단순히 번호가 크다는 이유로 선택하지 않는다.
3. 최신 지침과 근거가 일치하고 검증을 통과한 가장 높은 버전을 선택한다. 현재 provider와 과거 요청 provider가 다르면 현재 실제 설정을 유지한다. 과거 prompt는 보조 자료이며 최신 Skill보다 우선하지 않는다.
4. 유효한 준비 자료가 없거나 Skill 변경으로 해시가 오래된 경우 기존 원본을 유지한 채 `scripts/project.py`, `scripts/opencode_handoff.py` 및 필요한 준비 스크립트의 실제 --help와 OPEN_CODE_START.md를 확인하여 오프라인 bundle/요청 자료를 갱신하고 검증한다. 기존 준비 폴더는 덮어쓰지 않는다. 새 실험, 별도 모델/API 호출, 설치 또는 GitHub push는 하지 않는다. 갱신 후에도 필수 근거 검증에 실패하면 구체적 사유를 기록하고 최종 본문 작성을 중단한다.
5. 선택한 준비 버전, 상대경로, manifest 및 지침 해시, 검증 결과를 작성 기록에 남긴다. 준비 자료 선택 자체를 Solar 작성 성공이나 화학적 검증으로 간주하지 않는다. §14 및 references/report-rules.md에 따라 실제 DOCX까지 완성한다.

## 16. 제출 완료 강제 조건

references/report-rules.md의 필수 제출 게이트를 반드시 적용한다. 목표 약 15쪽(권장 14–16쪽), 표지부터 부록까지 최대 20쪽, 본문 11pt를 유지한다. 실제 DOCX 렌더링 페이지 수 및 필수 이미지·표·내용을 검증한다. 초과 또는 변환 오류 시 현재 Solar 작성 세션에서 수정·재렌더링한다. 미검증 또는 실패 문서는 초안이며 제출 완료로 반환하지 않는다. Markdown 변환 계약 및 이미지 경로를 사전 검사하고 실험 원본을 변경하지 않는다. 본 절은 기존의 분량 및 검증 지침을 강화하며 상세 외부 프롬프트 없이 적용한다.

별도 표지·목차·초록·요약 페이지는 기본적으로 만들지 않는다. 첫 페이지 상단에는 보고서 제목만 간결하게 배치하고 바로 연구 배경 및 대상 선정 이유로 시작한다. 이름·학번·소속 등 제출자 정보는 기본적으로 기재하지 않으며 빈칸이나 자리표시자도 만들지 않는다. GitHub 계정명·커밋 작성자 등에서 제출자 정보를 추정하지 않는다. 사용자가 명시적으로 제공하고 기재를 요청한 경우에만 포함한다. 사용자 또는 교수의 명시적 요구가 있을 때만 별도 앞부분을 추가하며 전체 페이지 제한에 포함한다. 요약이 필요하면 서론 또는 결론에 통합하고 동일 결과를 반복하지 않는다. 불필요한 강제 페이지 나눔, 빈 페이지, 장식 및 로그 부록을 피한다. 14쪽 미만이어도 필수 내용이 충실하면 억지로 늘리지 않는다.

## 필수 실행형 DOCX 검증 게이트 (최신, 이전 변환 지침보다 우선)

Solar Pro 4가 본문을 작성하고 초안 DOCX를 만든 뒤 반드시 저장소 루트에서 `python scripts/report_layout_gate.py <초안.docx> <새 출력.docx>`를 실행한다. 이 코드는 본문을 대신 작성하지 않는다. A4 210×297 mm, 사방 20 mm, 본문 11pt, 줄 간격 1.15를 적용한다. 표는 최대 6열, 긴 화학적 검토는 표 밖의 문단으로 분리한다. 모델별 top 3 수치와 조건은 유지한다. 실제 PDF 렌더링에서 20쪽 이하여야 출력이 생성된다. DOCX app.xml Pages, Markdown 분량, 추정 페이지 수는 검증 근거로 금지한다. 실행 실패·렌더러/의존성 부재 시 검증 실패 또는 미확인으로 기록하고 최종 제출 완료를 선언하지 않는다. 임의 대체 코드로 우회하지 않는다. 출력 DOCX와 rendered.pdf 및 layout.json의 해시와 페이지 수를 확인하고 실제 PDF 모든 페이지의 표 잘림·그림·글자·빈 페이지를 육안 검토한다. 자동 게이트 통과만으로 내용/가독성 검증 완료를 주장하지 않는다. 수정 후에는 반드시 새 출력 경로에서 다시 실행한다. 목표 약 15쪽, 최대 20쪽, 표지·목차·별도 요약·제출자 정보 생략. DRFP 실제 MAE/RMSE/R² 및 baseline, 최신 MOPAC 재시도, 통합 2D 반응 구조 그림, 후보 경로 배제 이유, 정확한 문헌 서지 및 실제 작성 환경을 원본에서 검증한다. 실험 재실행이나 추가 모델 호출은 하지 않는다.


## 최종 제출 형식별 페이지 검증 (우선 적용)
LibreOffice PDF 렌더링 게이트는 DOCX의 Word 페이지 수를 인증하지 않는다. DOCX 제출 시 동일 최종 파일을 Microsoft Word에서 재페이지화하여 실제 페이지 수를 확인한다. Windows와 Word가 사용 가능하면 `powershell -File scripts/word_page_gate.ps1 -Docx <최종.docx>`를 실행하고 출력 JSON 및 SHA-256을 기록한다. Word가 없으면 Word 검증 미수행으로 명시하고 DOCX 제출 검증 완료를 선언하지 않는다. PDF 제출을 사용자가 선택하면 실제 제출할 PDF 자체를 검증하며 별도 DOCX 페이지 수를 보장하지 않는다. 어느 경우에도 app.xml Pages 또는 추정값으로 대체하지 않는다. 과거 51쪽/25쪽 측정 주장은 이를 뒷받침하는 원본 DOCX와 렌더러 로그가 현재 검증 자료에서 확인되지 않아 미검증으로 취급한다. 그 주장을 템플릿 또는 실측 근거로 인용하지 말고 실제 최종 파일을 다시 렌더링해 측정한다.


## 최종 통합 출력 계약 — 이전 출력 형식 지침보다 우선
출력 형식 미지정 시 동일 Solar 본문으로 DOCX와 PDF를 모두 생성한다. 명시적 요청 시 해당 형식을 우선한다. 저장소 루트에서 python scripts/report_layout_gate.py <초안.docx> <새 출력.docx> --format both (또는 docx/pdf)를 실행한다. PDF는 반드시 보정된 동일 DOCX에서 렌더링한다. 독립 Markdown→PDF 변환으로 대체하지 않는다. Windows Word가 있으면 Word 재페이지화 및 PDF export를 우선하며 없으면 LibreOffice를 사용한다. Word 검증 미수행은 DOCX 검증 기록에 명시하되 PDF 검증과 구분한다. 양쪽 렌더러가 사용 가능하면 각각 실제 페이지 수를 확인하고 어느 쪽이든 20쪽 초과 시 수정한다. 14–16쪽은 권장이지 통과 보장이 아니다. 글꼴 대체 여부 및 실제 배치를 확인한다. layout.json의 해시와 반환 파일을 대조하고 육안 및 내용 검증을 별도로 기록한다. 렌더러나 의존성이 없으면 설치를 임의 수행하지 않고 미검증 초안으로 남긴다. 기존 준비 자료의 해시가 달라졌으면 §15에 따라 오프라인 갱신 후 작성한다. 51쪽 보고서의 이전 서식/본문을 최종 템플릿으로 사용하지 않는다.

최종 내용 검수는 `skill/synthesis-report/references/report-rules.md`의 '내용 검수 필수 계약 (15쪽 초안 검토 반영)'을 반드시 적용한다. Solar 작성 환경은 별도 재현성 기록에만 필수이며 보고서 본문 필수 항목이 아니다. 전체 2D 반응식 및 최신 MOPAC 결과를 실제 삽입·대조하고 항목별 검수 기록을 작성한 뒤 레이아웃 게이트를 통과해야 한다.


## 17. 2차 검토 반영 및 내용 회귀 방지 (필수)
작성 전 references/report-rules.md의 '2차 보고서 필수 내용 게이트'와 활성 대상 최신 근거 문서 전체를 읽는다. Celecoxib은 references/celecoxib-evidence.md의 '2차 보고서 검토'를 원본과 대조한다. 이 계약은 과거 요약 지침보다 우선한다. 구조·기작·조건 원본 검산, DRFP 데이터 및 두 기존 그림, MOPAC 실제 전자구조 표와 해석, EPI/DS/RDKit 단계별 논의, 문헌 근거 및 종합 판단을 반드시 반영한다. GNORM이나 실패 사유만 적는 것은 충분하지 않다. 작성 전 계획과 작성 후 실제 본문 검수 기록을 작성한다. 최신 지침 해시 변경 시 §15에 따라 bundle/handoff를 오프라인 갱신하고 검증한다. 본문은 Solar Pro 4만 작성한다. 기존 실험 원본 보존, 새 실험 및 별도 모델 호출 금지.

## 18. 작성 후 내용·의미 검수 기록과 실행 게이트

보고서 작성 요청 자료의 최신 `author_review.template.json`을 복사하여 작성 후 실제 보고서 검수 파일을 만든다. 일곱 내용 기준과 대상별 semantic review 항목 각각에 본문 heading/excerpt, bundle 원본 경로, 수치 검산, 그림 연결 및 실제 검수 기록을 남긴다. 템플릿의 PASS 자체는 검수가 아니다. Celecoxib 대상이면 `report_content_gate.py`가 원자 연결·단계/물질 귀속·물성 행·모델/실행 구분·그림 참조를 구조적으로 대조하고, 그림 축/범례/캡션 및 기작 해석은 검수자와 검수 방법을 기록한 실제 수동 검토를 요구한다. 화학적 타당성을 자동 게이트가 인증한다고 쓰지 않는다. 필수 내용이 빠졌다면 Solar가 같은 근거로 새 본문을 생성하고 content gate와 레이아웃 게이트를 다시 실행한다. 원본 부재는 사유와 함께 제한으로 서술하되 필수 구조 그림을 생략하는 이유가 될 수 없다.


## 3차 보고서 품질 계약 — 반드시 적용
작성 전 references/report-rules.md의 '3차 내용 검수'와 활성 대상별 근거의 최신 판정표를 읽는다. Celecoxib는 references/celecoxib-evidence.md의 '3차 보고서(16쪽) 오류 방지용 대상별 판정표'를 전부 적용한다. 숫자 존재 검사에 그치지 않고 분자/단계/원자/실행/단위 대응, 반응 연결성, 물성 부등식, 모델 필드 의미, 그림 축과 캡션을 실제 본문에서 검수한다. 추가 분석은 단계별 판단에 활용하고 이전 유효 결과를 누락하지 않는다. 17–19쪽 허용, 최대20쪽 및 본문11pt 유지. 필수 오류가 남으면 최종 반환하지 않고 같은 Solar 세션에서 수정·재렌더·재검수한다. 별도 근거표와 검수 기록은 보고서 본문에 반복 삽입하지 않는다. 최신 지침 해시와 bundle/handoff를 오프라인 갱신하고 검증한 후 작성한다.
