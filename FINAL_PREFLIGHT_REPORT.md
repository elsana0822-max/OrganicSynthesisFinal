# 최종 보고서 작성 전 통합 검증

- 검증일: 2026-12-17 (Asia/Seoul)
- 저장소: `elsana0822-max/OrganicSynthesisFinal`, branch `main`
- 통합 run: `runs/celecoxib-20261214-experiment01-askcos-local/`
- 대상 및 대표 경로: Celecoxib / `AIz-R01-LITEXP`
- 최종 보고서 본문 및 Solar Pro 4 호출: 미실행

## 원본 근거와 파생 그림

`celecoxib-evidence.md`는 범용 Skill 지침이 아닌 `target_evidence`로 bundle에 분리되어 target ID `celecoxib`에만 포함된다. 다른 target bundle에는 이 근거 문서의 사실이나 수치가 포함되지 않는다. 지침, 대상별 메모, run 원본, 그림 및 figure manifest는 저장소 상대경로와 SHA-256으로 연결된다. 텍스트 해시는 BOM 제거 및 CRLF/LF 정규화 규칙을 쓰며, ZIP은 보관 바이트 해시도 별도로 기록한다.

전체 2단계 반응 경로 그림은 기존 검증된 순방향 reaction SMILES와 `results.json`에서 파생 생성했다. S01의 문헌 확장 단계를 AiZynthFinder 예측으로 표시하지 않고, S02의 AiZynthFinder R01 문헌 일치를 구분했다. 염산염 입력의 `[ClH]` 성분과 S01/S02 반응 구조를 함께 표시한다. 그림은 RDKit 2D 파생물이며 새로운 화학 추론이 아니다.

그림: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/figures/celecoxib_full_two_step_route.png`

해시: `cc053693d5365fb777e2bb47adb13ee85839004a34ee0a6f4fc5ff52e50f1fbe`

크기: 3000 × 1740 px, 300 DPI. figure manifest와 최신 report bundle에 포함한다.

## 확인된 결과 범위와 한계

- AiZynthFinder, ASKCOS 및 Parrot 결과는 보존된 실제 원본을 사용한다. AiZynthFinder 예측 경로와 문헌 기반 S01 확장을 구분한다. ASKCOS는 로컬 WSL2 추론 결과이며 학교 서비스 실행으로 잘못 표시하지 않는다.
- ASKCOS/Parrot 후보는 단계별 원본 점수와 온도를 유지한다. Parrot의 온도는 미제공 값으로 둔다.
- 신뢰 가능한 적용 범위 및 역표준화 근거가 없는 AI 수율은 S01/S02 모두 `null`이다. 문헌 분리수율 100%, 90%는 별도 문헌값이다.
- DRFP 별도 내부 holdout 결과는 기록하되, split 중복·반응 유형 적용 범위·약한 절대 성능 때문에 Celecoxib AI 수율로 채택하지 않는다.
- Experiment02/03 MOPAC의 SCF/정상 종료와 구조 최적화 상태를 구분한다. GNORM≤0.1 기준은 충족하지 않았다. 기존 구조를 완전 최적화로 부르지 않는다.
- EPI Suite 값은 추정치이며 내부 DB 참고값·독립 실측 문헌값과 구분한다. Hydrazine 계산은 free base이고 문헌 투입물은 hydrochloride다.
- Experiment06의 Discovery Studio CPK 이미지 3개는 실제 DS 산출물이다. Experiment08 재시도에서는 SDF를 열었으나 Graphics viewport 검은 화면으로 종료되어 새 DS 시각화는 미완료다. RDKit 분석과 혼동하지 않는다.
- 같은 모델/provider로 OpenCode·Pi·Feynman 비교는 비용과 entitlement를 확인하지 못해 미실행이다.
- 과거 51/25페이지 실보고서 검증 주장은 원본 보고서와 렌더 로그가 없어 검증 불가로 정정했다. 이번 DOCX smoke test만 실제 측정했다.

## 실행 검증

- `python -m compileall -q scripts tests`: 통과.
- `python -m unittest discover -s tests -v`: 76개 통과, 0 실패. Windows Word COM 테스트에서 20쪽 입력은 통과, 21쪽 입력은 DOCX/PDF 출력 없이 차단했다.
- `python scripts/project.py check`: `preparation_valid`; 이는 파일 준비 검사이며 구조나 화학적 타당성 검증이 아니다.
- 기존 run의 `python scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local`: 성공, `ready_for_report=True`. 이 플래그는 근거 기록 상태를 뜻한다.
- OpenCode `check`, 버전 관찰 및 handoff 검증은 오프라인으로 수행한다. v16 요청은 모델을 호출하지 않는다.
- 최종 handoff ZIP을 저장소 밖의 새 경로에 Python 표준 ZIP 도구로 풀고, 그 폴더를 working directory로 하며 `PYTHONPATH`를 비운 상태에서 compileall 및 전체 unittest를 수행했다. 독립 ZIP 환경에서도 76개 통과, 0 실패.
- 독립 smoke 문서에서 Markdown→DOCX→Word PDF 변환을 실제 수행했다. Word 16.0이 DOCX를 1쪽으로 재페이지화했고 PDF도 1쪽이었다. 한글 본문, Normal 11pt, A4, 사방 20mm, 표 1개, 실제 전체 반응 그림 1개 및 반환 파일 SHA-256을 확인했다. 렌더된 페이지 이미지도 검토했다. LibreOffice는 설치되지 않아 비교하지 않았다.
- ZIP 패키저는 저장소에 커밋된 파일만 포함하고, secret 패턴, 파일별 바이트 해시, CRC, 내부/외부 manifest 및 ZIP 안팎의 report bundle SHA를 확인한다. 생성된 파일과 원격 일치 커밋은 외부 manifest를 기준으로 한다.
- smoke 문서는 `C:\OrganicSynthesisWorkspace\verification\report-smoke-20261217\`에 있으며 최종 제출 보고서가 아니다.
- `scripts/finalize_experiment08.py`는 전체 경로 그림이 manifest에 있는 최신 Experiment08을 덮어쓰지 않도록 보호 거부를 확인했다.
- 최신 오프라인 작성 자료는 `opencode/final-preflight-prepared-v18/`이며 no-argument 자동 선택이 v18을 검증·선택했다. handoff mode는 `report_handoff`; 준비 시 모델/API 호출은 없었다. OpenCode `v2.5.1`은 이 컴퓨터의 `--version` 명령으로 관찰했다. `upstage/solar-pro4`는 handoff의 요청 메타데이터이지 실제 활성 세션 모델 확인이 아니다.
- v18의 `report_bundle.json`과 run root의 standalone bundle은 바이트 단위로 동일하며 SHA-256은 `c6a149ed77b2ef8c4544cb356cb645a260b514c4578be8f4741f2024666dc929`이다. Windows CRLF와 Git LF는 저장소 소스 파일에 대한 정규화 해시와 배포 파일의 원시 바이트 해시를 구분한다. 최종 재검산에서 bundle의 47개 근거, 26개 그림, figure manifest, Experiment08 36개 항목을 지정된 해시 정규화 방식으로 대조했다.

## 최종 보고서 판정

근거 연결 및 오프라인 준비 검사는 통과했다. 보고서 작성은 최신 검증 handoff를 선택한 뒤 Solar Pro 4의 실제 작성 세션에서 시작할 수 있다. 해당 세션의 provider/model 설정과 작성자 기록은 아직 관찰되지 않았으며, 실제 생성 보고서의 페이지 수·인용·시각 품질 검수도 아직 수행하지 않았다. 최종 요구는 한국어 DOCX, 본문 11pt, 전체 20쪽 이하이며, `ready_for_report`는 화학적 검증이나 보고서 완성 인증이 아니다.

최신 handoff 경로·bundle 해시, ZIP 출처 커밋 및 보관 파일 해시는 최종 인수인계 manifest가 기준이다.
