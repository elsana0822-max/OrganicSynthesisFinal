# 최종 보고서 작성 전 통합 검증 — 진행 기록

- 검증일: 2026-12-17 (Asia/Seoul)
- 저장소: `elsana0822-max/OrganicSynthesisFinal`, `main`
- 시작 기준 commit: `384f7d9a713d63133f2d6b38bdfad27b7dd49d30`
- 통합 run: `runs/celecoxib-20261214-experiment01-askcos-local/`
- 대상/경로: Celecoxib / `AIz-R01-LITEXP`
- 새 화학 실험, AI 재추론, Solar Pro 4 호출, 최종 제출 본문: 수행하지 않음

## 원본 대조 결과

- PubChem CID 2662의 저장 구조를 RDKit으로 검증했다. 분자식 `C17H14F3N3O2S`, InChIKey `RZEKVGVHFLEQIL-UHFFFAOYSA-N`가 일치한다. pyrazole은 N1=p-sulfamoylphenyl, C3=CF3, C5=p-tolyl, C4=H이며 sulfonamide가 유지된다.
- RDKit 그래프에서 `Cl`/`[ClH]`는 중성 HCl, `[Cl-]`는 −1 chloride, `[Cl]`은 중성 radical chlorine atom으로 확인했다. 반응상 역할과 화학량론은 SMILES 문법 판정과 분리했다.
- ASKCOS 원응답 S01 K 값은 270.7319608659, 269.9738682568, 268.1166935921 K이며 환산값은 −2.418039, −3.176132, −5.033306 °C다. 기존의 `270.00 K` 표기는 원본과 불일치함을 근거 메모에서 정정했다. S01 1순위 methanol 부재, 2순위 포함, 3순위 Cl 부재를 확인했다. S02 세 원온도/환산값도 원본 기준으로 기록했다. Parrot top 3 점수와 필드는 CSV와 일치하며 온도 필드는 없다.
- Scholtz & Riley 원문에서 서지(*React. Chem. Eng.* 2021, 6, 138–146; DOI `10.1039/D0RE00346H`), Na 1.4 eq를 이용한 S01 in situ NaOEt 생성, S01 100%, S02 90%, batch 전체 20 h/90%를 대조했다. 단계 수율을 임의로 곱하지 않는다. FDA 승인일은 원 승인서 텍스트를 이번 검사에서 읽지 못해 FDA 후속 공식 행정기록의 1998-12-31 및 NDA 20-998 표기를 근거로 남겼다.
- DRFP 수치는 Experiment05 원본과 회귀 테스트에서 검산했다. 데이터셋 `jablonkagroup/uspto_yield` revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`; split별 동일 12,188행/전체 36,564행; 필터 통과 11,955행; 내부 seed-42 split 9,564/2,391. Holdout MAE 19.9857102 %p, RMSE 23.8305928 %p, R² 0.0782459; mean baseline MAE 20.9479256, RMSE 24.8300645, R² −0.0006936. 근사 반응군 95/14, max Tanimoto 0.274/0.386. 적용범위와 약한 성능으로 AI 수율은 계속 null이며 DRFP 성능/domain 그림 두 개를 근거로 연결한다.
- MOPAC E02와 E03 best의 동일 시도 생성열/HOMO/LUMO/gap/GNORM을 원본 JSON과 대조하고 gap을 `LUMO−HOMO`로 재계산했다. 모든 GNORM이 0.1을 초과한다. S01/S02 반응중심 원자 번호는 시작 SDF와 E03 geometry SDF 원자 순서가 보존된 구조에 한해 atomic charge CSV와 연결했다. 부분수렴 전자구조/전하는 barrier, 수율, 확정 구조의 근거로 쓰지 않는다.
- EPI WSKOWWIN Celecoxib 4.341 mg/L (25 °C)와 Experiment08 세 물질 MPBPWIN 원본 파일 SHA-256, 자유 염기 hydrazine 입력을 확인했다. Experiment06 Discovery Studio CPK 이미지 3개와 Experiment08 검은 그래픽 뷰포트 실패 기록을 분리했으며 RDKit 분석/그림은 DS 출력으로 보지 않는다.

## Skill 및 자동 검수 변경

- `SKILL.md` §18에 작성 후 실제 본문 내용 게이트를 연결했다.
- `report-rules.md`에 일곱 가지 내용 기준의 위치/excerpt/근거/수치/그림 검수 계약과 실행 CLI를 추가했다.
- 대상별 근거 문서에 조건 원본 정밀값, DRFP 성능·분할, MOPAC 전자구조 및 atom mapping charge, EPI/DS/RDKit 범위와 독립 검산 결과를 추가했다. 실험 원본은 수정하지 않았다.
- `scripts/report_content_gate.py`는 실제 Markdown/DOCX 본문, 기준별 본문 excerpt, bundle 출처, 수치 검산 입력, figure manifest 및 DOCX 내부 이미지 바이트를 검사한다. 템플릿 상태만 PASS로 바꾸어서는 통과하지 않는다. 화학/학술 판단은 자동 인증하지 않는다고 명시한다.
- OpenCode handoff prompt와 `author_review.template.json`을 해당 게이트에 맞췄고 테스트에 포함했다.

## 테스트와 문서 렌더링

- `python -m compileall -q scripts tests`: 통과.
- `python -m unittest discover -s tests -v`: **88 통과, 0 실패**.
- `python scripts/project.py check`: `preparation_valid` (파일 준비 확인만 의미).
- 통합 run의 `project.py bundle`: 성공, `ready_for_report=true` (기록 연결 상태만 의미).
- `opencode_handoff.py check` 및 최신 준비 버전 자동 선택: 오프라인 통과.
- Word COM Microsoft Word 16.0: 20쪽 fixture 통과 및 PDF export, 21쪽 fixture 21쪽 확인 후 차단(exit 1, PDF 미생성).
- Markdown→DOCX 실제 smoke test: 한글, 표, 전체 2단계 화학 구조 이미지 삽입. Word 16.0으로 PDF 변환 및 페이지 수 확인. 한글 정상 표시, 본문 Normal 11pt, A4(210×297 mm), 네 변 20 mm, DOCX 내 image 관계 확인. DOCX와 PDF 모두 1쪽이고 PDF/반환 파일 해시가 검증 JSON과 일치했다. DOCX-only/PDF-only/both 세 출력 모드 모두 실험했다.
- LibreOffice는 실행 파일을 찾지 못해 미사용. Word 검증을 실제 수행했으므로 해당 제한을 별도 기록한다. 제출용 보고서 자체는 아직 없어 그 페이지/내용 검증은 수행하지 않았다. 저장소 `report/`에는 과거 완성 51쪽 보고서가 없다.

## 준비 버전

- 새 handoff: `final-preflight-prepared-v20` (기존 v18/v19 보존).
- 최신 selector가 인수 없이 v20을 선택했다. 모델/API 호출은 없었다.
- `report_bundle.json`과 v20 번들 바이트는 동일: SHA-256 `1bb85aa516913b5849188032f0cb11c1405da4d2969f3698dac40515b4b7058a`, 419,581 bytes. Evidence 47건, 그림 26건, figure manifest 1건.
- Skill/reference 정규화 해시: SKILL `3f8c149e0d29c1b9cd2f72261b998c0982a4efcde1c8f392ef298b44b7681bfd`; report-rules `0f6b29af4e046b8e15b9500d73963a8aac8ce53ca9cb3e54ad3ebdb01f066cdf`; models `76550a6731de4e3684ddf3645f7d92653411627cb22cf66b3b3e501d7120bfe3`; result-contract `5372193270371c817e6950947d023adfd9cc8aa22c1efaf3285f69d679d80642`; Celecoxib evidence `8c54243d13a9bbf65fbf403e70db0442e54a7aa8be6d8aba59ee4ead595ca137`.
- Handoff manifest SHA-256 `917fdbf7559906e5982cc8ce1a9e17df6ff1204ba8dbce8ed6d4b0171cfd0932`.

## 남은 단계

아직 handoff ZIP을 만들고 독립 압축 해제 환경에서 최신 88개 테스트를 실행하지 않았다. 이 검증 후 manifest와 이 문서를 최종 갱신하고 main에 반영한다. 최종 제출 DOCX/PDF 및 실제 Solar Pro 4 작성 환경은 아직 존재하지 않으므로 이를 검증했다고 주장하지 않는다.
