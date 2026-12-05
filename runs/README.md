# 실행 결과 폴더

아직 실제 실행 결과가 없습니다. 학교에서 `python scripts/project.py init-run --run-id celecoxib-001`로 생성합니다. 동일 이름을 덮어쓰지 않습니다.

- `target.json`, `config.json`: 그 실행에 사용한 입력·설정 사본
- `manifest.json`: 실행 식별자·시각·프로젝트 커밋
- `raw/`: 실제 모델 출력·stdout/stderr·환경·실패 근거
- `results.json`: 원본에서 정리한 경로·단계별 조건·수율·적용 범위·실패
- `figures/`: SMILES에서 생성한 구조 그림과 출처 기록
- `report_bundle.json`: 검사를 거친 Solar 입력 자료
- `report/<attempt>/`: Solar 응답 원본·본문·작성 모델 기록

작은 공개 가능한 실행 자료는 검토 후 Git에 올립니다. 모델 가중치·가상환경·대용량 데이터는 학교에 두고 다운로드 출처·정확한 버전·SHA256을 남깁니다. API 키와 비공개 로컬 정보는 커밋하지 않습니다. 실패를 수정하더라도 기존 원본을 지우지 말고 새로운 실행 ID를 사용합니다.
