# Solar Pro 4 보고서 작성 준비 — OrganicSynthesisFinal

1. 저장소의 `skill/synthesis-report/SKILL.md`와 `skill/synthesis-report/references/` 전체, 통합 run의 `manifest.json`, `results.json`, 최신 `report_bundle.json` 및 Experiment01–08 연결 원본·그림을 읽는다.
2. 최신 Experiment08 문서를 기준으로 EPI Suite 추정값, EPI 내부 database 참고값, 문헌값, AI 출력, 화학적 해석을 분리한다. hydrazine EPI는 free base이며 문헌 투입물은 hydrochloride salt다.
3. 조건은 `AIz-R01-LITEXP`의 S01/S02만 사용하고 원래 score·단위·누락값을 보존한다. Parrot temperature는 미제공이다. Yield-BERT와 DRFP가 채택한 AI yield는 null이며 문헌 100%/90%는 별도 보고한다.
4. Experiment06 Discovery Studio 전체 CPK 그림, Experiment07 접근성 분석, Experiment08 RDKit atom-map 및 온도/물성 그림을 실제 경로와 caption으로 연결한다. RDKit 그림을 Discovery Studio 결과로 표현하지 않는다.
5. SynthEx 실패, MOPAC GNORM 미달, 수율 체크포인트의 한계, Experiment08 미완료 DS/harness 항목을 숨기지 않는다. ready_for_report는 기록 충족이지 화학적 인증이 아니다.
6. 한국어 학술 DOCX를 본문 11pt, 최대 20쪽(권장 약 15쪽)으로 작성하고 출처·실패·한계를 포함한다. 표와 구조 그림은 실제 bundle에 있는 것만 쓴다.
7. 최종 본문은 Solar Pro 4가 작성한다. 실제 provider/model ID와 이용 가능 범위를 UI에서 확인하고 호출 기록을 남긴다. 이 요청 파일을 준비하는 과정에서는 모델/API 호출을 하지 않았다.

8. 상세 외부 프롬프트 없이도 Skill §14 및 report-rules.md의 전체 작성·검증 규칙을 적용한다. 현재 Solar Pro 4 provider/model ID, reasoning, context/output 설정 및 확인 수준을 기록한다. 이 환경의 OpenCode 모델 목록에는 `upstage/solar-pro4`가 있고 Upstage 인증 항목이 저장되어 있으나, 기본 선택 모델은 고정되어 있지 않으므로 실제 실행 화면과 응답의 모델 ID를 확인한다. Upstage 공식 API는 `https://api.upstage.ai/v1` 및 `solar-pro-4` alias를 안내하며 이전 `solar-pro4` alias도 지원한다. 개발·문서 준비 중 reasoning은 medium을 사용하고, 최종 보고서 재현 검증에는 max를 권장한다. 실제 사용자가 선택한 설정을 임의 변경하지 말고 전달·적용 확인 수준을 기록한다. 최신 지침 해시와 bundle을 확인하고 실제 DOCX 및 검증 기록을 report에 저장한다.
