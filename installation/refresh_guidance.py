from pathlib import Path
p=Path('AGENTS.md'); s=p.read_text(encoding='utf-8').splitlines()
out=[]
for line in s:
 if line.startswith('- 기본은 준비 모드이다.'):
  out.append('- 노트북은 기존 검증된 CPU 환경에서 AiZynthFinder, SynthEx, Parrot, Yield-BERT, DRFP를 순차 실행할 수 있다. 새 설치·대용량 다운로드·재학습은 하지 않는다.')
 elif line.startswith('- 학교 컴퓨터의 기존 환경을 확인한 뒤'):
  out.append('- ASKCOS Context Recommender, MOPAC, EPI Suite, Discovery Studio는 확인된 학교 환경에서만 실행한다. 학교 endpoint/port/version을 추측하지 않는다.')
 else: out.append(line)
p.write_text('\n'.join(out)+'\n',encoding='utf-8')
p=Path('README.md'); lines=p.read_text(encoding='utf-8').splitlines()
for i,line in enumerate(lines):
 if line.startswith('준비·입출력 변환·OpenCode 전달 도구는'):
  lines[i]='준비·입출력 변환·OpenCode 전달 도구는 Python 표준 라이브러리를 사용합니다. 이미 검증된 노트북의 CPU 모델 환경은 `C:\\OrganicSynthesisWorkspace`에서 재사용할 수 있습니다. ASKCOS·MOPAC·EPI Suite·Discovery Studio는 확인된 학교 환경에서 실행합니다. 모델 가중치·학습 데이터·환경은 GitHub에 포함하지 않습니다.'
p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
p=Path('docs/STATUS.md'); s=p.read_text(encoding='utf-8')
s=s.replace('기준: 2026-12-14. 로컬 설치·예제 검증 원본은 `C:\\OrganicSynthesisWorkspace`에 보존하고, 공개 가능한 요약·재현 자료는 [`docs/local_setup/`](local_setup/)에 둔다. 이 설정 검증은 제출용 Celecoxib 분석과 구분한다.','기준: 2026-12-14. setup 검증과 Celecoxib 본실험은 분리한다. 로컬 본실험 원본·재현 스크립트는 `runs/celecoxib-20261214-experiment01/`과 `installation/`에, 설정 검증 자료는 [`docs/local_setup/`](local_setup/)에 보존한다.')
s=s.replace('코드·형식 smoke test와 별개로 로컬 전용 환경에서 위 모델의 setup 예제 추론을 수행했다. 그 결과를 실제 Celecoxib 보고서의 합성 조건·수율로 사용하지 않았으며 `runs/`의 과제 실행 자료로 복사하지 않았다. 사용자 OpenCode의 Solar 연결도 검증하지 않았다. 확인한 upstream 소스 커밋은 로컬 설치와 구분해 기록했다.','기존 로컬 설치 예제 추론은 setup 검증이다. 본실험은 별도 run ID로 관리한다. 사용자 OpenCode의 Solar 연결은 아직 검증하지 않았다. 확인한 upstream 소스 커밋과 실제 설치 revision은 구분해 기록했다.')
s=s.replace('이번 로컬 환경 작업에서는 ASKCOS를 설치하지 않았다. Parrot USPTO, Yield-BERT HTE, DRFP Buchwald–Hartwig 체크포인트의 setup 예제는 별도 CPU 환경에서 실제 추론했다. 각 적용 범위 및 Windows 패치는 [로컬 설치 보고서](local_setup/INSTALLATION_REPORT.md)에 있다. 이 setup 예제는 project `runs/`의 통합 Celecoxib 실행·결과가 아니다.','ASKCOS는 로컬 설치/추론에서 제외했고 학교 주소·버전 확인 뒤 실행한다. Parrot·Yield-BERT·DRFP 본실험 기록은 run directory의 per-step raw outputs에 있다. Yield-BERT standardized output을 percent로 변환하지 않았고 DRFP BH regressor는 out-of-domain이다.')
s=s.replace('Yield-BERT / DRFP 과제 경로 수율은 진행 중이며, 체크포인트 범위와 출력 척도가 불확실하면 숫자를 채택하지 않는다.','')
p.write_text(s,encoding='utf-8')
p=Path('skill/synthesis-report/references/models.md'); t=p.read_text(encoding='utf-8')
t=t.replace('이 문서는 도구별 역할과 기록 지침이다. 학교의 설치 버전·가중치·실행 가능 여부를 확인한 기록은 아직 없다. 수업에서 준비한 환경을 우선 사용한다.','이 문서는 도구별 역할과 기록 지침이다. setup status는 `docs/local_setup/model_status.csv`, 본실험 상태·출력은 해당 run의 `model_status.csv`와 `results.json`에서 확인한다. 기존 노트북 CPU 환경은 재사용하고 모델을 순차 실행한다. ASKCOS·MOPAC·EPI Suite·Discovery Studio는 학교에서만 실행한다.')
t=t.replace('실행: `scripts/run_aizynth.py`가 학교의 `aizynthcli`를 호출한다. 실제 설정·가중치 경로를 지정한다. 자동 다운로드는 없다.','실행: `scripts/run_aizynth.py` 또는 기존 실행 산출물을 사용한다. 이번 본실험은 setup 단계의 로컬 CPU 원본 tree 다섯 개를 재사용했으며 정확한 원래 CLI는 보존되지 않아 재구성하지 않았다. 자동 다운로드는 없다.')
t=t.replace('이 준비 단계에서 `submission`의 실행 연결은 미확인이다. 조회 실패만으로 모델이 삭제되었거나 실행 불가능하다고 단정하지 않는다.','이번 실제 target-only Gemini run은 strategy/route/review를 생성했지만 화학적으로 완결된 경로가 아니었다. 오류·false-positive critic 및 stock-only completion은 `raw/synthex_auto_20261214-144703/`에 보존한다. 안내된 자동 탐색과 문헌/AiZynth 참고 guided 실험은 구분한다.')
t=t.replace('실제 사전학습 모델과 설정은 학교에서 확인한다.','현재 USPTO 체크포인트 `Parrot_train_in_USPTO_Condition_enhance`와 CPU 설정을 사용했다. 과제 단계 두 건의 top-15 원본과 상위 3개 결과는 run raw 파일에 있다.')
t=t.replace('누락 파일의 다운로드·설치는 학교에서만 진행한다.','검증된 노트북 기존 환경과 체크포인트만 재사용한다. 이 USPTO 설정은 temperature를 출력하지 않는다.')
p.write_text(t,encoding='utf-8')
# Clear notice in school start prompt: source work is already complete on laptop; school tasks are ASKCOS and optional analyses.
p=Path('SCHOOL_START.md'); t=p.read_text(encoding='utf-8')
t=t.replace('기존 환경과 모델 파일부터 확인합니다.','학교의 ASKCOS 서비스·수율 실습 체크포인트·선택 프로그램만 우선 확인합니다. 노트북 본실험 결과는 `school_handoff/`에서 재사용합니다.')
t=t.replace('기존 Python/conda 환경, AiZynthFinder, ASKCOS, Parrot, 수율 체크포인트,\nSynthEx와 Solar Pro 4의 실제 연결 상태를 확인하라.','기존 학교 Python/conda 환경, ASKCOS 서비스 endpoint/version, 수업 수율 체크포인트,\n선택 프로그램(MOPAC/EPI Suite/Discovery Studio)을 확인하라. 노트북에서 완료된 CPU 모델 결과를 다시 덮어쓰지 말라.')
p.write_text(t,encoding='utf-8')
