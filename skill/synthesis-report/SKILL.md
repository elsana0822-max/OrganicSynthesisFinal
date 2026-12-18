---
name: synthesis-report
description: 대상 물질의 합성 경로, 단계별 반응 조건, 수율 적용 가능성 및 추가 분석을 원본 근거와 함께 정리하고 모델 독립적인 보고서 작성을 지원한다.
---

# AI 합성 경로 분석 및 보고서 준비 Skill

## 단일 요청 실행 순서 (기존 검증 run 보고서 작성의 우선 실행 규칙)

짧은 보고서 작성 요청만으로 다음을 실제 수행한다. 초안이나 실행 안내만 반환하는 것은 완료가 아니다.

**모델 독립 실행:** 현재 사용자가 선택한 모델이 동일한 Skill, current, 11개 절, 필수 수치·분석·그림 10개, 11pt/20쪽 및 공통 검수 절차를 사용한다. 모델별 모드·경로·승인 분기는 두지 않는다. 과제 최종 제출에는 교수 지시에 따라 Solar Pro 4 작성본을 사용한다. 실제 작성 모델은 별도 기록하며 다른 모델도 동일한 품질 검수와 공식 렌더링을 수행한다.

1. 저장소 루트에서 `python scripts/finalize_report.py verify-current`를 한 번 실행한다. 실패하면 중단한다. 성공하면 current의 report_facts.md, report_outline.md, required_figures.json 및 references/report-rules.md와 해당 대상 evidence를 먼저 읽는다. report_facts.json과 report_bundle.json은 필요한 항목만 조회한다. 기계적 해시 검증은 프로그램 결과를 이용하고 원본 전체를 대화에 반복 적재하지 않는다. 원본은 누락·충돌·정확한 인용 확인에 필요한 부분만 추가 조회한다. 아래 실험 및 품질 기준은 모두 유지한다. 특히 references/report-rules.md의 대상별 section completion matrix를 본문 작성 및 기존 검토 기록의 필수 완료 기준으로 사용한다. 수치 제시·화학적 해석·한계가 모두 있어야 완료이며, 한계만 언급하거나 원본 경로만 제시하는 것은 누락이다.
2. 현재 선택된 작성 모델이 개요의 정확한 제목과 필수 수치·표·단계별 화학 분석을 포함한 Markdown 본문을 staging에 작성한다. 그림은 manifest가 삽입하므로 별도 이미지 링크나 경로 목록을 본문에 넣지 않는다. SMILES는 일반 문단 또는 코드 블록으로 작성할 수 있다. 세션 정보는 별도 기록에 둔다.
3. 실제 세션 증거와 기존 본문 검토 기록을 staging에 저장한다. **완전성 선검수:** 각 절의 필수 항목별 실제 본문/표 위치와 수치 또는 해석을 확인한다. MOPAC 수치표 없는 한계 문단, 합쳐진 Parrot 후보, 반응 SMILES 누락, 그림 경로만 나열, 단계별 종합 분석 없는 결론은 모두 FAIL이다. 9쪽처럼 짧아도 내용이 완전하면 허용하되 누락된 상태는 완료가 아니다. section completion matrix의 각 절을 실제 초안과 대조하여 누락을 작성 단계에서 해결한다. 해시는 finalizer가 계산한다. §15의 공식 render-draft 명령을 실행하며 별도 DOCX 변환기를 만들지 않는다.
4. 실패하면 오류를 모아 한 번의 수정으로 해결하고 한 번만 재렌더링한다. 동일 오류 반복, API 제한, 환경·코드 오류 또는 두 번째 실패 시 즉시 중단하여 오류와 staging 경로를 보고한다. 검수기를 수정하거나 우회하지 않는다. 기존 자료나 실험을 다시 생성하지 않는다.
5. 성공하면 실제 그림이 삽입된 DOCX/PDF와 검수 상태를 반환하고 사람의 시각 검토를 기다린다. approve-render만 최종 게시한다. 승인 전 파일은 검토용으로 명시한다.

이 실행 순서는 기존 run의 보고서 작성에 한해 아래의 전수 읽기 지시보다 우선한다. 검증 범위, 필수 내용, 화학적 정확성, 11pt 및 20쪽 제한은 완화하지 않는다.

## 1. 목표와 우선순위

요청 대상 분자의 구조와 실행 근거를 확인하고, 역합성·반응 조건·수율 모델의 실제 출력을 문헌과 비교해 합성 가능성을 검토한다. 출력은 재현 가능한 근거 bundle과 현재 선택된 모델이 작성할 한국어 학술 보고서이다. 제출 DOCX는 본문 11pt, 전체 20쪽 이하이다.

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

## 8. 보고서 작성 전 준비

보고서 작성 전 오프라인으로 report bundle과 요청 프롬프트를 최신화하고 검증한다. `OPEN_CODE_START.md`의 실행 절차와 `references/report-rules.md`의 작성·검증 계약을 사용한다. 교수 또는 사용자가 선택한 모델이 Skill과 결과를 직접 읽어 본문을 작성한다. 현재 세션의 provider는 과거 준비 기록과 달라도 된다. 비용·사용 한도가 확인되지 않은 별도 모델 호출은 하지 않는다.

보고서에 대상 선정 이유, 모델 역할·버전·성능·실패, 대표 경로, 구조 그림, 두 단계 조건·수율 또는 미산출 사유, 유기화학 기작 해석, 추가 분석, 한계·문헌 비교·참고문헌을 포함한다. DOCX 20쪽 이하로 변환하고 페이지 수·그림 배치·참고문헌을 검증한다. 본문 문체가 어색하면 사람이 본문을 고치지 말고 `references/report-rules.md`와 프롬프트를 수정한 뒤 작성 모델이 같은 원본으로 다시 작성한다.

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

결과 상태, 미산출/실패, AI 수율 null 및 문헌값을 구분하고 실제 원본 근거를 연결한다. 최종 DOCX는 본문 11pt, 권장 목표 15–18쪽, 절대 최대 20쪽이다.


## 12. Experiment08 — EPI 물질 상태 비교, 원자 매핑 및 선택적 하네스 실행 조건

`analysis/experiment08/EXPERIMENT08_REPORT.md`, `experiment08_results.json`, `model_status.csv`, `experiment08_manifest.json`을 읽는다. Experiment08에서는 ethyl trifluoroacetate, 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione 및 중성 4-sulfamidophenylhydrazine 자유 염기(free base)의 MPBPWIN 추정값을 추가했다. 반응 문헌에서는 염산염을 사용하므로 자유 염기의 물성을 염산염에 적용하지 않는다. 기존 Celecoxib 및 4-methylacetophenone 결과를 재사용한다.

`epi_temperature_comparison.csv`와 해당 그림을 이용하여 ASKCOS 조건 후보의 온도 및 별도로 구분된 SR2021 문헌 반응 온도를 MPBPWIN의 순수 성분 물성 추정값과 비교한다. Parrot의 온도 정보는 여전히 미확보 상태이다. EPI 내부 데이터베이스의 일치 항목은 독립적인 측정값이 아니다. 물질 상태 비교만으로 용해 여부, 반응 가능성, 수율 또는 반응 성공 여부를 확정할 수 없다.

새로운 `reaction_center_atom_mapping.png`는 RDKit을 이용한 2차원 주석 이미지이다. Experiment07의 접근성 분석 수치와 Experiment06의 Discovery Studio 3D 구조 캡처는 선행 작업으로 연결되어 있다. Experiment08에서는 최초 실행 시 `Set Up Discovery Studio` 창이 열렸고, 이후 재시도에서 SDF 파일을 불러왔으나 그래픽 뷰포트가 검은 화면으로 남아(`FAILED_RENDER_BLACK_GRAPHICS_VIEW`) 새로운 Discovery Studio 반응 중심 시각화 이미지를 생성하지 못했다. RDKit 분석을 Discovery Studio의 결과로 기술하지 않는다.

OpenCode/Pi CLI 버전과 Feynman 설치 패키지 버전은 확인했으나 Feynman CLI 버전 명령은 시간 초과되었고, 무료 사용 권한과 사용량 한도가 검증된 동일 모델 및 제공자를 확보하지 못했다. 하네스를 통한 모델 호출은 수행하지 않았다. 해당 비교는 미실행 상태로 유지한다. 기존 AI 수율 값은 null로 유지하며, MOPAC의 GNORM 기준은 여전히 미충족 상태이고 Solar Pro 4는 호출하지 않았다.

## 13. 최종 작성 우선순위
기본 배점 80점(정보 다양성 30, 구조 이미지 중심 가독성 30, Solar Pro 4 재현성 20)을 우선한다. Experiment08로 추가 실험을 종료하며 가산점 미수행 항목 때문에 보고서 작성을 지연하지 않는다. 최신 결과가 과거 기록보다 우선한다. DS 재시도 근거는 analysis/experiment08/discovery_studio_retry.json을 확인하되 실제 경로는 manifest를 따른다.

## 14. 독립 보고서 작성 및 재현 조건

사용자가 본 Skill로 보고서 작성을 요청하면 상세한 외부 프롬프트가 없어도 본 Skill과 필수 참조 문서의 모든 작성 규칙을 적용하여 실제 DOCX를 완성한다. 기존 Celecoxib run의 재현 요청은 새 물질 예측 요청과 구분하며 Experiment01–08을 다시 실행하지 않는다. 별도 프롬프트는 작업 시작 지시일 뿐 필수 작성 규칙의 유일한 출처가 되어서는 안 된다.

평가 기준은 합성 정보 다양성 30점(경로·수율·조건), 가독성 30점(실제 구조 이미지 중심), Skill 활용 Solar Pro 4 재현성 20점, 추가 분석 20점(하네스 비교·MOPAC·EPI Suite·Discovery Studio)이다. 미수행 항목을 성공으로 채우지 않는다.

작성 전 실제 작성 모델 ID, provider, 하네스/버전, 선택된 reasoning level, context window, output limit을 확인 가능한 범위에서 별도 재현성 기록에 남긴다. Upstage 직접 연결과 AIMy 등 다른 제공자를 구분하며 과거 handoff의 모델 ID를 현재 실행값으로 복사하지 않는다. 교수의 Solar Pro 4 재현 시험 권장 reasoning level은 max이며, 실제 실행에서는 사용자가 선택한 추론 수준을 유지하고 임의 변경하지 않는다. 모델 공식 최대 사양, 로컬 설정값, 실제 API 전달 및 서버 적용 확인 수준을 구분하고 미확인값은 미확인으로 남긴다. 특정 reasoning 수준의 품질 검증은 실제 수행한 경우에만 완료로 기록한다. Skill의 권장값 자체가 API 설정을 바꾸지는 않는다. 과제에서 별도 요구하지 않는 한 provider/model ID, context/output limit, reasoning 설정을 보고서 본문에 기술환경 표로 삽입하지 않는다. 본문에는 화학 모델의 역할·출처·버전·반응/데이터 범위와 학술적 재현에 필요한 설정을 포함한다.

최신 Skill과 bundle의 지침 해시 및 원본 연결을 확인한다. 과거 요청 자료와 충돌하면 최신 Skill·검증된 원본·최신 후속 결과를 우선한다. 오래된 provider 지정이나 해시가 현재 작성에 맞지 않으면 원본 실험을 변경하지 않고 오프라인 준비 자료만 갱신한다. 작성 모델의 종류는 실행 차단 조건이 아니다.

보고서 작성 후 초안과 검증 기록을 staging에 저장한다. 기존 사용자 파일을 무단 덮어쓰지 않는다. 다른 모델로 본문을 대신 작성하거나 자동 GitHub push하지 않는다. 신규 설치·추가 실험·별도 추론 비교는 사용자 요청 없이 수행하지 않는다. 최종 제출은 아래 공식 승인 절차만 사용한다.

## 15. 짧은 요청으로 시작하는 단일 공식 작성 절차

사용자가 “제공된 synthesis-report Skill을 활용하여 [대상]의 보고서를 작성해 줘”처럼 짧게 요청하면 이 절차를 추가 질문 없이 시작한다. 기존 검증 run 재현과 신규 대상 예측을 구분하고, 완료된 실험은 반복하지 않는다.

1. 저장소 루트에서 `python scripts/finalize_report.py verify-current`를 실행한다. 고정 `runs/<run-id>/opencode/current/`만 사용하며 archive, 과거 handoff, 이전 보고서를 검색하거나 fallback하지 않는다.
2. current의 `report_bundle.json`, `report_facts.json`, `report_facts.md`, `report_outline.md`, `required_figures.json`, `handoff_manifest.json`을 확인한다. manifest의 모든 해시와 root/current bundle 동일성을 검증한다. 누락·손상·불일치는 즉시 중단 사유다.
3. current의 canonical facts를 최종값 선택표로 사용한다. 각 수치의 원본 상대경로와 SHA-256을 확인하고 initial/follow-up 결과를 혼합하지 않는다. 허용·금지 해석을 따른다.
4. 현재 선택된 작성 모델이 `report_outline.md`의 정확한 제목을 사용하여 staging에 Markdown 본문을 작성한다. 실제 세션의 provider, model, reasoning 등은 세션 기록에서 관찰한 값만 기록한다. 기술적 해시와 절대경로는 본문에 싣지 않는다.
5. 작성자는 화학적 의미 검토에 집중한다. 검수 기록의 기계적 필드는 공식 코드가 생성하도록 하며, 해당 기능이 아직 구현되지 않았다면 반복 수작업 대신 준비 단계의 결함으로 보고한다. 자동 검수는 학술적 의미 전체를 인증하지 않는다. 화학적 의미와 인용을 직접 검토한다.
6. `python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md`를 실행한다. Adjacent review.json and session_record.json are defaults. The renderer synchronizes draft path/hash; changed bytes reset approvals and require re-review. Required figures are inserted automatically; common content and layout gates apply.
7. 결과는 버전별 `report/staging/<session-id>/renders/<render-id>/`에만 생성된다. 실제 Word 또는 지원되는 renderer로 페이지 수, DOCX/PDF, 이미지 객체, 표, A4, 여백, 본문 11pt 및 그림을 검사한다. 모든 모델에 동일한 AWAITING_HUMAN_VISUAL_REVIEW 상태를 적용한다.
8. 사람이 동일 렌더의 모든 페이지에서 잘림, 그림 표시, 캡션과 배치를 확인하고 DOCX/PDF/proof 해시에 연결된 visual review를 작성한다. 검토 전 자동으로 PASS 처리하지 않는다.
9. After human visual review, use `python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>` for any author model. Review/session/visual-review paths default to session/render directories. Current sources and output hashes are checked again; missing or failed gates block publication. Quality approval is not certification of course submission eligibility.

작성 모델이 임의 경로에 별도 DOCX를 생성하는 행위 자체를 완전히 막을 수는 없다. 다만 공식 `render-draft`와 `approve-render` 이외의 결과는 미검증 초안이며 제출용 승인 산출물이 아니다.

## 16. 출력 품질 기준

- 한국어 학술 보고서, A4, 네 면 20 mm, 본문 11 pt. 권장 분량은 15–18쪽, 전체 절대 제한은 20쪽이다.
- 별도 표지·목차·장문 요약, 반복 결론, 경로 및 해시 부록을 만들지 않는다. 핵심 수치와 필수 구조 그림을 분량 축소 목적으로 삭제하지 않는다.
- 본문은 현재 선택된 모델이 작성한다. 결정론적 renderer는 문장을 다시 쓰지 않고 표·서식·manifest 그림 삽입 및 검증만 수행한다.
- DOCX와 PDF는 한 본문에서 생성한다. 출력 형식 미지정 시 기본은 DOCX와 PDF 모두다.
- `report/final/`에 직접 저장하지 않는다. 게시 경로의 파일만 검수 완료본이다.
- 자동 검수는 구조·근거·수치 연결을 점검하며, 화학적 타당성과 수동 육안 검토를 대신하지 않는다.


## 최신 필수 완료 조건 — 29쪽 비공식 초안 재발 방지
짧은 보고서 작성/변환 요청에도 본 절을 적용한다. Celecoxib이면 references/celecoxib-evidence.md의 '29쪽 비공식 변환 초안 재발 방지'와 references/report-rules.md의 '최신 초안 오류 회귀 검수 및 분량 계약'을 반드시 읽고 실제 초안의 각 절과 대조한다. 기존 모호한 설명보다 최신 판정표 및 검증 원본 우선. 특히 MOPAC 전하/후속 GNORM, RDKit C5/C8 및 거리 의미, 조건 화학종, EPI 용해도, 서지정보를 원본에서 확인한다. canonical facts와 원본이 다르면 중단하고 오프라인 준비 자료를 수정한다. 수치 오류가 있는 MD는 렌더링하지 않는다.
MD 작성만으로 완료하지 않는다. DOCX/PDF 요청은 공식 render-draft를 실행해 실제 페이지 수와 필수 그림 및 content/layout gate 결과를 확인한다. 20쪽 초과 또는 오류 시 작성 모델이 중복을 줄이고 재작성/재렌더링한다. 11pt와 필수 결과/그림을 희생하지 않는다. 공식 렌더 실패 시 원인을 보고하고 일반 변환본으로 우회하지 않는다. 사람 시각 검토 전에는 공식 staging 결과만 검토용으로 제공하며 approve-render 후에만 검수 완료본으로 표시한다. 별도 상세 사용자 프롬프트는 필요하지 않다.


## 공통 실행 효율 계약
현재 선택된 작성 모델에 동일하게 적용한다. 기존 정확성·완전성·필수 그림·11pt·20쪽 기준을 유지한다. 검증된 manifest의 명시적 기준 디렉터리로 경로를 해석하고 원본 존재 및 해시를 코드에서 확인한다. 본문 발췌는 실제 초안에서 추출하며 쉼표나 공백 때문에 본문을 수정하지 않는다. 한국어 설폰아마이드/술폰아미드와 sulfonamide 등 검증된 동등 용어는 문맥과 구조를 확인하여 인정한다. 파일 경로와 해시는 본문에 강제로 넣지 않는다. 기계적 검수 필드는 코드가 생성하고 의미 검토와 사람 승인 상태를 자동 PASS로 만들지 않는다. 검수 오류는 한 번에 모아 본문 오류와 시스템 오류를 구분한다. 본문 수정은 최대 두 차례 후에도 실패하면 초안과 진단을 보존하고 중단한다. 시스템 오류는 모델의 반복 수정으로 우회하지 않는다. 공식 코드가 이 계약을 지원하지 않으면 준비 단계에서 수정 및 시험해야 하며 작성 중 임의 검수 우회나 코드 변경을 하지 않는다.
