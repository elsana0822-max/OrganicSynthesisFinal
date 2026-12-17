# Solar Pro 4 보고서 작성 준비 — OrganicSynthesisFinal

1. 저장소의 `skill/synthesis-report/SKILL.md`와 `skill/synthesis-report/references/` 전체, 통합 run의 `manifest.json`, `results.json`, 최신 `report_bundle.json` 및 Experiment01–08 연결 원본·그림을 읽는다. bundle의 `instructions`는 범용 규칙, `target_evidence`는 target ID에 한정된 사실 메모, `evidence`는 run 원본이다.
2. 최신 Experiment08 문서를 기준으로 EPI Suite 추정값, EPI 내부 database 참고값, 문헌값, AI 출력, 화학적 해석을 분리한다. hydrazine EPI는 free base이며 문헌 투입물은 hydrochloride salt다.
3. 조건은 `AIz-R01-LITEXP`의 S01/S02만 사용하고 원래 score·단위·누락값을 보존한다. Parrot temperature는 미제공이다. Yield-BERT와 DRFP가 채택한 AI yield는 null이며 문헌 100%/90%는 별도 보고한다.
4. Experiment08의 `celecoxib_full_two_step_route.png` 전체 2단계 구조 반응식, Experiment06 Discovery Studio 전체 CPK 그림, Experiment07 접근성 분석, Experiment08 RDKit atom-map 및 온도/물성 그림을 figure manifest 상대경로와 caption으로 연결한다. RDKit 그림을 Discovery Studio 결과로 표현하지 않는다.
5. SynthEx 실패, MOPAC GNORM 미달, 수율 체크포인트의 한계, Experiment08 미완료 DS/harness 항목을 숨기지 않는다. ready_for_report는 기록 충족이지 화학적 인증이 아니다.
6. 한국어 학술 DOCX를 본문 11pt, 최대 20쪽(목표 약 15쪽, 권장 14–16쪽)으로 작성하고 출처·실패·한계를 포함한다. 표와 구조 그림은 실제 bundle에 있는 것만 쓴다.
7. 최종 본문은 Solar Pro 4가 작성한다. 실제 provider/model ID와 이용 가능 범위를 UI에서 확인하고 호출 기록을 남긴다. 이 요청 파일을 준비하는 과정에서는 모델/API 호출을 하지 않았다.

8. 상세 외부 프롬프트 없이도 Skill §14 및 report-rules.md의 전체 작성·검증 규칙을 적용한다. 현재 Solar Pro 4 provider/model ID, reasoning, context/output 설정 및 확인 수준을 기록한다. 권장 reasoning level은 max이며 실제 사용자가 선택한 설정을 임의 변경하지 않는다. 과거 AIMy 요청 기록은 현재 Upstage 직접 연결을 제한하지 않는다. 최신 지침 해시와 bundle을 확인하고 실제 DOCX 및 검증 기록을 report에 저장한다.

준비 자료 선택은 Skill §15를 따른다. 사용자가 버전명이나 경로를 지정하지 않아도 최신 검증 완료 준비 자료를 자동 탐색하고, 지침 해시와 원본 연결을 확인한다. 유효한 자료가 없으면 원본을 유지한 오프라인 갱신만 수행한다. 선택 버전과 검증 결과를 기록하며 실제 DOCX를 완성한다.

별도 표지·목차·초록·요약 페이지는 기본적으로 만들지 않는다. 첫 페이지 상단에는 보고서 제목만 간결하게 배치하고 바로 연구 배경 및 대상 선정 이유로 시작한다. 이름·학번·소속 등 제출자 정보는 기본적으로 기재하지 않으며 빈칸이나 자리표시자도 만들지 않는다. GitHub 계정명·커밋 작성자 등에서 제출자 정보를 추정하지 않는다. 사용자가 명시적으로 제공하고 기재를 요청한 경우에만 포함한다. 사용자 또는 교수의 명시적 요구가 있을 때만 별도 앞부분을 추가하며 전체 페이지 제한에 포함한다. 요약이 필요하면 서론 또는 결론에 통합하고 동일 결과를 반복하지 않는다. 불필요한 강제 페이지 나눔, 빈 페이지, 장식 및 로그 부록을 피한다. 14쪽 미만이어도 필수 내용이 충실하면 억지로 늘리지 않는다.

## 필수 실행형 DOCX 검증 게이트 (최신, 이전 변환 지침보다 우선)

Solar Pro 4가 본문을 작성하고 초안 DOCX를 만든 뒤 반드시 저장소 루트에서 `python scripts/report_layout_gate.py <초안.docx> <새 출력.docx>`를 실행한다. 이 코드는 본문을 대신 작성하지 않는다. A4 210×297 mm, 사방 20 mm, 본문 11pt, 줄 간격 1.15를 적용한다. 표는 최대 6열, 긴 화학적 검토는 표 밖의 문단으로 분리한다. 모델별 top 3 수치와 조건은 유지한다. 실제 PDF 렌더링에서 20쪽 이하여야 출력이 생성된다. DOCX app.xml Pages, Markdown 분량, 추정 페이지 수는 검증 근거로 금지한다. 실행 실패·렌더러/의존성 부재 시 검증 실패 또는 미확인으로 기록하고 최종 제출 완료를 선언하지 않는다. 임의 대체 코드로 우회하지 않는다. 출력 DOCX와 rendered.pdf 및 layout.json의 해시와 페이지 수를 확인하고 실제 PDF 모든 페이지의 표 잘림·그림·글자·빈 페이지를 육안 검토한다. 자동 게이트 통과만으로 내용/가독성 검증 완료를 주장하지 않는다. 수정 후에는 반드시 새 출력 경로에서 다시 실행한다. 목표 약 15쪽, 최대 20쪽, 표지·목차·별도 요약·제출자 정보 생략. DRFP 실제 MAE/RMSE/R² 및 baseline, 최신 MOPAC 재시도, 통합 2D 반응 구조 그림, 후보 경로 배제 이유, 정확한 문헌 서지 및 실제 작성 환경을 원본에서 검증한다. 실험 재실행이나 추가 모델 호출은 하지 않는다.


## 최종 통합 출력 계약 — 이전 출력 형식 지침보다 우선
출력 형식 미지정 시 동일 Solar 본문으로 DOCX와 PDF를 모두 생성한다. 명시적 요청 시 해당 형식을 우선한다. 저장소 루트에서 python scripts/report_layout_gate.py <초안.docx> <새 출력.docx> --format both (또는 docx/pdf)를 실행한다. PDF는 반드시 보정된 동일 DOCX에서 렌더링한다. 독립 Markdown→PDF 변환으로 대체하지 않는다. Windows Word가 있으면 Word 재페이지화 및 PDF export를 우선하며 없으면 LibreOffice를 사용한다. Word 검증 미수행은 DOCX 검증 기록에 명시하되 PDF 검증과 구분한다. 양쪽 렌더러가 사용 가능하면 각각 실제 페이지 수를 확인하고 어느 쪽이든 20쪽 초과 시 수정한다. 14–16쪽은 권장이지 통과 보장이 아니다. 글꼴 대체 여부 및 실제 배치를 확인한다. layout.json의 해시와 반환 파일을 대조하고 육안 및 내용 검증을 별도로 기록한다. 렌더러나 의존성이 없으면 설치를 임의 수행하지 않고 미검증 초안으로 남긴다. 기존 준비 자료의 해시가 달라졌으면 §15에 따라 오프라인 갱신 후 작성한다. 과거 51쪽/25쪽 렌더링 주장은 원본 DOCX와 로그가 없어 검증되지 않았다. 이를 템플릿이나 실측 근거로 사용하지 않는다.

최종 내용 검수는 `skill/synthesis-report/references/report-rules.md`의 '내용 검수 필수 계약 (15쪽 초안 검토 반영)'을 반드시 적용한다. Solar 작성 환경은 별도 재현성 기록에만 필수이며 보고서 본문 필수 항목이 아니다. 전체 2D 반응식 및 최신 MOPAC 결과를 실제 삽입·대조하고 항목별 검수 기록을 작성한 뒤 레이아웃 게이트를 통과해야 한다.
