from pathlib import Path
p=Path('docs/STATUS.md')
lines=p.read_text(encoding='utf-8').splitlines()
replacements={
'| 구조·출처 입력 |':'| 구조·출처 입력 | PubChem 식별자·구조 출처 기록 | 노트북 RDKit에서 목표 구조 확인 완료 |',
'| 조건 모델 연결 |':'| 조건 모델 연결 | Parrot 공식 USPTO 모델 실행, 학교 ASKCOS 입력 준비 | Parrot CPU 본실험 완료; ASKCOS 학교 서버 정보 미확인 |',
'| 수율 검토·기록 |':'| 수율 검토·기록 | Yield-BERT raw 탐색 출력, DRFP 지문, domain review | 백분율 수율은 없음; USPTO 스케일·출력척도/도메인 불명, BH 전용 회귀 OOD |',
'| 로컬 AiZynthFinder |':'| 로컬 AiZynthFinder | `INFERENCE_VERIFIED` + 본실험 경로 검토 | 5 trees 원본 보존; AIz-R01-LITEXP 혼합 대표 경로와 구조 그림 생성 |',
'| 로컬 SynthEx |':'| 로컬 SynthEx | `PARTIAL` | 목표 전용 Gemini 실행 11 calls/41,278 tokens; route review false positive·completion stock-only, 전체 경로 미확보 |',
'| 로컬 Parrot |':'| 로컬 Parrot | setup `INFERENCE_VERIFIED`; 과제 경로 두 단계 추론 완료 | 각 단계 15 raw 후보, top-3, CPU 및 exit 0 기록; 온도 미지원 |',
'| 로컬 Yield-BERT |':'| 로컬 Yield-BERT | setup `INFERENCE_VERIFIED`; USPTO milligram 체크포인트 탐색 추론 | 실제 raw 표준화 출력은 보존; 적용범위 unknown, % 변환 불가로 채택 수율 없음 |',
'| 로컬 DRFP |':'| 로컬 DRFP | setup `INFERENCE_VERIFIED`; 두 단계 2048-bit 특징 생성 | 기존 BH 회귀 모델은 OOD; 과제 수율 예측값 없음 |',
'| 통합 Celecoxib 조건·수율 분석 |':'| 통합 Celecoxib 조건·수율 분석 | Parrot 조건 후보와 미산출/범위 상태를 단계별로 기록 | literature와 모델 결과 비교는 run 결과 참고; 수율은 null |',
'| 구조 그림 |':'| 구조 그림 | RDKit 경로 구조 gallery와 학교용 3D SDF 준비 | Discovery Studio/MOPAC 계산은 미실행 |'}
for i,line in enumerate(lines):
 for prefix,new in replacements.items():
  if line.startswith(prefix): lines[i]=new
p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
readme=Path('README.md'); s=readme.read_text(encoding='utf-8')
old='현재 **로컬 모델 환경 설치와 예제 추론 검증**을 마쳤습니다. 이 검증은 Celecoxib 제출용 분석 및 Solar Pro 4 보고서와 구분합니다. Celecoxib 실제 경로·조건·수율 분석과 최종 보고서는 아직 후속 작업입니다. 모델별 설치 상태는 [docs/STATUS.md](docs/STATUS.md), 로컬 실행 기록은 [docs/local_setup/](docs/local_setup/)에서 확인합니다.'
new='로컬 모델 설치 검증과 별도로 Celecoxib 본실험 1차를 실행했습니다. AiZynthFinder 원본 경로 검토, Parrot USPTO 조건 추론(대표 경로 두 단계), Yield-BERT 표준화 점수 탐색 및 DRFP 특징 생성 결과는 `runs/celecoxib-20261214-experiment01/`에 있습니다. 체크포인트 범위와 출력을 검토해 백분율 수율을 채택하지 않았습니다. SynthEx는 제한된 Gemini 자동 실행에서 완전하고 화학적으로 타당한 경로를 만들지 못했습니다. 학교 전용 ASKCOS·MOPAC·EPI Suite·Discovery Studio는 `school_handoff/`에서 이어갑니다. 최종 Solar Pro 4 보고서는 아직 작성하지 않았습니다. 현재 상태는 [docs/STATUS.md](docs/STATUS.md)를 확인합니다.'
if old in s: s=s.replace(old,new)
readme.write_text(s,encoding='utf-8')
school=Path('SCHOOL_START.md'); ss=school.read_text(encoding='utf-8')
notice='\n> 업데이트: 노트북에서 기존 검증 CPU 환경을 이용한 AiZynthFinder·SynthEx·Parrot·Yield-BERT·DRFP 실행을 허용합니다. 최신 Celecoxib 입력과 단계 ID는 [school_handoff](school_handoff/README.md)에 있습니다. 학교 ASKCOS 서버 주소·포트·버전은 제공 전까지 미확인이므로 확인된 값 없이 호출하지 않습니다.\n'
if '학교 ASKCOS 서버 주소·포트·버전은 제공 전까지 미확인' not in ss: ss=ss.replace('# 학교 컴퓨터에서 이어서 하기','# 학교 컴퓨터에서 이어서 하기\n'+notice)
school.write_text(ss,encoding='utf-8')
