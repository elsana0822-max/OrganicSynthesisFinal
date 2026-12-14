# OrganicSynthesisFinal 작업 규칙

- 사용자 확정 대상은 세레콕시브이다. 후보 탐색을 다시 시작하지 않는다.
- 먼저 README.md, config/project.json, skill/synthesis-report/SKILL.md를 읽는다.
- 노트북은 기존 검증된 CPU 환경에서 AiZynthFinder, SynthEx, Parrot, Yield-BERT, DRFP를 순차 실행할 수 있다. 새 설치·대용량 다운로드·재학습은 하지 않는다.
- ASKCOS Context Recommender, MOPAC, EPI Suite, Discovery Studio는 확인된 학교 환경에서만 실행한다. 학교 endpoint/port/version을 추측하지 않는다.
- 최종 보고서 본문은 Solar Pro 4가 Skill을 읽고 작성한다. 다른 모델은 코드·Skill·결과 검증을 준비할 수 있다.
- 실제 결과가 준비되면 노트북 OpenCode의 Solar Pro 4로 본문을 작성할 수 있다. 기존 provider/auth 설정을 덮어쓰거나 새 API 키 생성을 필수로 요구하지 않는다. 실제 선택 모델과 작성 세션을 기록한다.
- 원본 출력과 로그를 보존한다. 문헌값, 다른 모델의 추정, 테스트용 데이터를 실제 예측 결과로 바꾸지 않는다.
- 대표 AI 경로의 모든 단계에서 조건·수율 결과 또는 미산출 근거를 확인한다. 문헌 단계 번호를 AI 단계 번호와 자동 대응시키지 않는다.
- 실패를 숨기지 않는다. 미실행, 실행 오류, 경로 미발견, 적용 범위 밖을 구별한다.
- DRFP는 반응 지문이다. 학습된 수율 회귀 모델 없이 수율을 산출했다고 쓰지 않는다.
- 문체 수정은 Skill 프롬프트 수정 후 Solar 재생성으로 처리한다. 고정된 화학 결과를 문체 수정 때문에 재실행하지 않는다.
- API 키, 개인 경로가 포함된 로컬 설정, 모델 가중치, 가상환경, 데이터셋을 Git에 올리지 않는다. 작은 재현 자료와 공개 가능한 원본·그림은 검토 후 저장한다.
- 학교 환경이 확인되면 사용한 버전·커밋·체크포인트 해시·명령어를 기록한다. 현재 확인하지 않은 버전을 임의로 고정했다고 말하지 않는다.
- 무관한 DeeplearningFinal 저장소는 수정하지 않는다.
