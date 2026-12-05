# 출처와 읽을 자료

현재 대상과 도구를 준비하기 위한 출처입니다. 문헌의 수치가 이 저장소의 모델 예측값으로 들어가 있지는 않습니다. 학교에서 실제 실행한 소스 커밋·모델 버전·가중치 해시를 별도 기록해야 합니다.

| ID | 자료 | 사용할 위치 |
|---|---|---|
| PUBCHEM-2662 | [Celecoxib, CID 2662](https://pubchem.ncbi.nlm.nih.gov/compound/2662) | 이름·SMILES·InChIKey·분자식 확인 |
| LIT-01 | Scholtz C, Riley DL. *Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib*. React. Chem. Eng. 2021, 6, 138–146. [DOI](https://doi.org/10.1039/D0RE00346H) | AI 경로와 비교할 문헌 경로 및 단계별 조건·수율 |
| AIZ-CLI | [AiZynthFinder CLI](https://molecularai.github.io/aizynthfinder/cli.html) | 실제 실행 명령과 원본 결과 형식 |
| AIZ-CONFIG | [AiZynthFinder configuration](https://molecularai.github.io/aizynthfinder/configuration.html) | 탐색 예산과 stock/policy 설정 |
| UPSTAGE | [Upstage getting started](https://console.upstage.ai/docs/getting-started) | 공식 Solar Pro 4 모델 ID와 API |
| YIELD-DATA | [rxn_yields data](https://rxn4chemistry.github.io/rxn_yields/data/) | 수율 학습 데이터·반응 범위 확인 |

모델 저장소 6개는 [models.md](../skill/synthesis-report/references/models.md)에 모았습니다. 문헌 수율을 옮길 때는 **반응 단계, 출발물질, 조건, isolated/assay 구분, 표·스킴 번호**까지 기록합니다. 전체 경로 수율을 특정 한 단계의 수율로 옮기지 않습니다.

## 수업 자료

사용자가 제공한 과제 안내와 다음 수업 자료를 참고 대상으로 기록합니다. 강의 PDF 원본은 이 공개 저장소에 재업로드하지 않습니다.

- `w13_수율과_반응조건_코딩에이전트_활용_실습용 (1).pdf`
- `03_합성경로_탐색과_해석_개선_v7.pdf`
- `02_반응과_전자이동_개선_v2.pdf`

프로프라놀롤 예시는 보고서 표현 방식의 참고입니다. 그 물질의 반응·조건·수율을 세레콕시브 결과로 재사용하지 않습니다.
