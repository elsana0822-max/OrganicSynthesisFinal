# OrganicSynthesisFinal 작업 규칙

- 대상 물질은 사용자 확정 Celecoxib이다. 후보 약물 탐색을 다시 시작하지 않는다.
- 현재 노트북의 검증된 모델별 CPU 환경과 기존 WSL2 ASKCOS 환경을 사용한다. AiZynthFinder, Parrot, ASKCOS, SynthEx의 완료/실패 추론은 재실행하지 않는다. SynthEx는 교수 안내에 따라 실패 이력으로 종료한다.
- 수율 예측의 값·적용범위·척도·평가 데이터가 확인되지 않으면 숫자를 채택하지 않고 null과 사유를 보존한다. 문헌 수율은 AI 수율로 옮기지 않는다.
- MOPAC 기존 결과의 GNORM 미달 상태를 유지한다. 격리된 `mopac-bz.exe`는 복원·재다운로드·재추출·실행하지 않는다. 백신 설정을 변경하거나 예외를 추가하지 않는다.
- 노트북에 설치된 BIOVIA Discovery Studio 2025 Client와 다운로드된 EPA EPI Suite 파일은 현재 상태를 각각 `analysis/experiment06/experiment06_results.json`에서 확인한다. 실제 사용 여부와 실패·보류를 구분하며 프로그램이 하지 않은 계산을 주장하지 않는다.
- 이미 설치된 Pi/Feynman 환경은 프로젝트 전용 prefix에서 버전·오프라인 CLI만 검증한다. 모델 호출은 동일 모델·비용·한도 근거가 확인되고 사용자가 허용한 경우에만 한다. Solar Pro 4 보고서용 호출 한도를 보존한다.
- 통합 run과 실험 이력은 누적한다. Experiment01–05의 원본·실패를 삭제하거나 덮어쓰지 않고 후속은 Experiment06에 추가한다.
- 최종 보고서 본문은 Solar Pro 4가 이 Skill을 읽고 한국어로 작성한다. 이번 준비 단계에서 Solar를 호출하거나 최종 본문을 쓰지 않는다. 문체가 부자연스러우면 Skill 프롬프트를 고쳐 같은 근거로 재생성한다.
- 모든 결과는 상대 경로, 모델/프로그램 버전, 입력·원본·실행 기록으로 연결한다. `ready_for_report`는 파일 연결과 기록 충족을 뜻할 뿐, 화학적 타당성이나 실험 성공을 증명하지 않는다.
- API 키·토큰·개인 로컬 설정·가상환경·가중치·불명확한 재배포 권한이 있는 원본 데이터는 Git에 올리지 않는다. 기존 DeeplearningFinal 저장소는 수정하지 않는다.
