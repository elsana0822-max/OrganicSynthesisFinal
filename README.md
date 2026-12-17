# OrganicSynthesisFinal

**AI 신약 유기합성 기말 프로젝트 · Celecoxib**

합성 경로·반응 조건·수율 예측을 실제 원본과 문헌 자료로 비교하고, 재현용 Skill을 읽은 Solar Pro 4가 최대 20쪽의 한국어 DOCX 보고서를 작성하도록 준비하는 저장소다. 최종 보고서 본문은 아직 작성하지 않았다.

## 지금 확인할 파일

1. [현재 상태](docs/STATUS.md)
2. [시작 안내](START_HERE.md)
3. [재현 Skill](skill/synthesis-report/SKILL.md)
4. [보고서 규칙](skill/synthesis-report/references/report-rules.md)
5. [통합 실행 폴더](runs/celecoxib-20261214-experiment01-askcos-local/)

## 확정된 실험 결론

- 대표 경로 `AIz-R01-LITEXP`는 AiZynthFinder의 1단계 역합성 경로와 문헌 근거의 Claisen 전구체 단계를 명시적으로 결합한 경로다. 독립적인 자동 탐색 결과로 혼동하지 않는다.
- ASKCOS FP와 Parrot는 경로 두 단계에 대한 조건 후보를 냈다. 점수 척도와 출력 필드는 모델별로 다르며, ASKCOS 온도는 원래 Kelvin 단위로 보존하고 변환 검산값을 병기한다.
- 단계별 신뢰 가능한 AI 수율은 없다. Yield-BERT 출력의 scaler가 확인되지 않았고, DRFP와 RandomForest 탐색은 USPTO split 중복·희소한 반응군·약한 내부 holdout 성능 때문에 수율을 채택하지 않았다. 문헌의 100%/90%는 별도 관측값이다.
- SynthEx 자동 경로는 문제 기록 후 교수 안내에 따라 종료했다.
- PM6/COSMO MOPAC 결과는 정상 종료·SCF 수렴과 GNORM≤0.1 수렴을 구분한다. Experiment03의 여섯 구조는 GNORM 기준 미달이고 해당 상태를 유지한다. 격리된 `mopac-bz.exe`는 사용하지 않는다.
- 노트북 Discovery Studio 2025 Client의 실제 실행, Celecoxib 및 주요 중간체의 전체 3D/CPK 화면 그림을 Experiment06에 기록한다. 입력 좌표는 RDKit 시각화 conformer이며 계산/접근성 분석은 수행하지 않았다.
- EPI Suite 추정값은 log Kow 3.47, 끓는점 500.04 °C, 녹는점 212.62 °C, 25 °C 증기압 1.19×10⁻⁹ mmHg, WSKOW 물 용해도 4.341 mg/L (25 °C)다. 물 용해도 계산은 기존 log Kow 3.47을 입력으로 사용했다. 모두 측정값이 아니며 원본과 모듈을 함께 해석한다.

## 저장소 안내

| 경로 | 용도 |
|---|---|
| `skill/synthesis-report/` | 재현 Skill 및 상세 규칙 |
| `inputs/`, `literature/` | 대상 구조와 문헌 baseline |
| `runs/` | 설치 검증, 실제 모델 원본, 통합 결과, 후속 실험 자료 |
| `scripts/` | 실행, 변환, 검증, 도표, Solar 요청, DOCX 변환 |
| `school_handoff/` | 다른 환경으로 옮길 때 쓰는 선택적 대체 환경 자료 |
| `report/` | 최종 검토한 DOCX/PDF |

GitHub에 모델 가중치, 가상환경, 대용량 데이터, 인증 정보는 포함하지 않는다. 보고서 생성 및 선택적 테스트 명령은 `START_HERE.md`와 `OPEN_CODE_START.md`에서 확인한다.


### Latest experiment status: Experiment08

Experiment07 is historical: it added a 4-methylacetophenone EPI estimate, RDKit accessibility descriptors, and a review of existing MOPAC values. Its evidence remains under `analysis/experiment07/`.


Experiment08 adds three MPBPWIN property estimates and compares them with ASKCOS and literature temperatures; it also adds RDKit reaction-center annotations and a complete two-step 2D reaction scheme derived from saved reaction SMILES. Experiment06 Discovery Studio images and Experiment07 accessibility results are reused. After the approved setup prompt, the Discovery Studio SDF loaded but its Graphics viewport stayed black; new DS reaction-center visualization and same-model harness comparison remain uncompleted. No Solar Pro 4 call was made. See the Experiment08 report, results, and figure manifest under the integrated run.
