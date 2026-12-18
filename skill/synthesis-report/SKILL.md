---
name: synthesis-report
description: 검증된 합성 경로·조건·수율·추가 분석 근거로 실제 그림을 포함한 학술 보고서를 작성한다.
---

# AI 신약 유기합성 보고서 Skill

## 기존 실험 보고서 작성 — 최우선 단일 절차

현재 선택된 AI 모델이 본문을 작성한다. 모델별 실행 분기는 없다. 교수의 제출 조건은 Solar Pro 4이며 재현 시험 권장 reasoning은 max이다. 다른 모델도 동일한 절차를 사용한다.

1. GitHub main의 이 Skill과 동일 revision의 자료 및 공식 생성 코드를 사용한다. 코드 실행에 필요한 파일만 로컬에 확보한다. 기존 Celecoxib run은 `runs/celecoxib-20261214-experiment01-askcos-local/`이다. 별도 Codex 작업, ZIP, archive 탐색, 전체 테스트, 새 실험이나 별도 모델 호출은 요구하지 않는다.
2. 저장소 루트에서 `python scripts/finalize_report.py verify-current`를 실행한다. Skill 변경으로 준비 자료의 해시가 오래된 경우에만 `python scripts/current_report_handoff.py prepare`를 한 번 실행하고 다시 검증한다. 이는 현재 코드가 요구하는 로컬 준비 작업이며 GitHub push나 ZIP 생성이 아니다. 원본 손상이나 실행 오류가 계속되면 중단한다.
3. current의 report_facts.md, report_outline.md, required_figures.json과 references/report-rules.md, references/celecoxib-evidence.md를 읽는다. JSON 및 원본은 정확한 수치·화학종·출처 확인에 필요한 항목만 조회한다. report-rules의 11절 completion matrix는 필수 내용 기준이다. 기존 실험을 반복하지 않는다.
4. 정확한 outline 제목으로 staging에 report.md를 작성한다. 목표는 그림 포함 15–18쪽, 최대 20쪽, A4/20mm/본문 11pt/줄 간격 1.15. 연구 목적과 방법은 간결하게, 경로와 조건은 비교표 중심, 수율과 추가 분석은 실제 수치 및 해석 중심으로 작성한다. 종합 논의는 새로운 연결과 후보 판단만, 결론은 짧게 쓴다. 같은 수치와 한계를 여러 절에서 반복하지 않는다. 표는 최대 6열, 긴 화합물명은 정의한 약칭을 사용한다. 필수 내용이나 그림을 줄이지 않는다. 그림 삽입 위치 표시, 임의 캡션, 별도 그림 번호를 작성하지 않는다. manifest와 공식 렌더러가 실제 그림 10개를 삽입한다.
5. 실제 작성 세션 기록과 과학적 검토를 기존 staging 형식에 남긴다. 모델/provider/harness/reasoning/context/output은 관찰값만 기록하고 미확인은 unverified로 둔다. 기계적 발췌·경로·해시는 공식 코드에 맡긴다. 원본과 일치하는 화학종을 사용한다: S01 ASKCOS NaOMe(문헌 NaOEt와 구분), Parrot C1CCOC1은 THF, S02 O는 물, CCOC(C)=O는 ethyl acetate. Claisen 생성물 탈양성자화는 반응 중, 산성 후처리는 재양성자화이다. DS 표시 모드는 확인되지 않으면 일반 3D로 기술한다. Yield-BERT 학습 범위와 DRFP 그림 축은 실제 근거대로 기술한다.
6. 반드시 `python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md`를 실행한다. 별도 DOCX 변환 코드나 이미지 없는 대체 문서를 만들지 않는다. 실제 DOCX/PDF에 그림 10개가 들어 있고 실제 렌더 페이지가 20쪽 이하이며 본문 11pt인지 확인한다. 본문 오류나 분량 초과는 모아서 한 번 수정하고 한 번 재렌더링한다. 시스템/경로/해시/API 오류는 본문 반복 수정으로 해결하지 않는다. 두 번째 실패 시 진단과 MD 경로만 반환하고 미완성 DOCX를 최종본으로 제공하지 않는다.
7. 성공한 공식 staging DOCX/PDF만 검토용으로 반환한다. 사람의 시각 검토 후 `python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>`로 게시한다. 사람 승인이나 검수 결과를 조작하지 않는다. 작성 모델 신원은 품질 승인 조건이 아니다.

## 과학적 근거 및 범위

기존 run 보고서에는 위 절차가 우선한다. 아래는 실험 수행 및 근거 해석 기준이며 기존 보고서 작성 시 전수 재실행이나 전체 원본 적재를 요구하지 않는다.

## 1. 목표와 우선순위

요청 대상 분자의 구조와 실행 근거를 확인하고, 역합성·반응 조건·수율 모델의 실제 출력을 문헌과 비교해 합성 가능성을 검토한다. 출력은 재현 가능한 근거 bundle과 현재 선택된 모델이 작성할 한국어 학술 보고서이다. 제출 DOCX는 본문 11pt, 전체 20쪽 이하이다.

활성 대상은 요청과 선택된 run의 `target_id`/`target.json`에서 결정한다. 저장된 Celecoxib run을 재현할 때는 Experiment01–08의 검증 자료를 재사용하고 이미 완료한 모델 추론을 반복하지 않는다. 새로운 대상 물질 요청은 기존 Celecoxib 결과와 분리하여 수행한다.

**대상 범위 규칙:** 이 Skill의 절차, 검증 기준, 상태·출처 구분은 범용 규칙이다. Celecoxib의 구조·문헌·반응 단계·수치·실험 이력을 다루는 아래 사례별 항목은 선택된 `target_id`가 `celecoxib`일 때만 적용한다. `celecoxib-evidence.md`는 번들의 `target_evidence`에 실린 경우에도 해당 target ID에만 적용하며 다른 물질의 사실·수치로 복사하지 않는다. 새 대상은 해당 대상의 입력, 원본 출력, 문헌 및 target-specific evidence만 근거로 삼는다. 맞는 자료가 없으면 없는 값으로 남기고, 실제 새 예측을 요청받았을 때만 새 run을 만든다.

## 2. 자료 범위

새 대상 예측 시 README, config, docs/MODEL_CONNECTIONS.md, references/models.md 및 result-contract.md를 사용한다. 기존 보고서 작성은 위 단일 절차를 따른다.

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

Discovery Studio는 실제 화면에서 사용한 기능, 입력 구조, 버전, 화면·출력 파일을 확인한다. Experiment06 후속에서 저장한 Celecoxib, diketone 중간체 및 4-sulfamidophenylhydrazine 반응물의 전체 3D 구조 화면 이미지는 `discovery_studio_followup.images`에 기록되어 있다. 좌표는 기존 RDKit ETKDGv3/MMFF 시각화 conformer로, MOPAC 최적화 구조가 아니다. Fit To Screen은 화면 맞춤만 뜻하며 계산이나 반응 접근성 분석을 수행한 것은 아니다. RDKit/Matplotlib 그림은 DS 결과라고 표시하지 않는다.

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


## 추가 분석과 제출 기준
Experiment01–08 원본을 유지한다. Experiment07의 산성도 및 RDKit 접근성, Experiment08의 EPI 3종 추가와 DS 검은 화면 실패를 대상 evidence에 따라 보고한다. Feynman 패키지 버전만 확인되었고 CLI 명령은 시간 초과되었다. 동일 모델/provider 하네스 비교는 미실행이다. 추가 실험은 하지 않는다. 기본 배점 80점(정보 다양성 30, 가독성 30, Solar Pro 4 재현성 20)과 추가 분석 20점 기준을 따른다. 모델 실행과 보고서 작성은 구분한다. 본문에는 학술 근거만 포함하고 작성 환경·해시 기록은 별도로 유지한다.
