import json,hashlib,subprocess
from pathlib import Path
repo=Path('.'); run=repo/'runs/celecoxib-20261214-experiment01'; respath=run/'results.json'
r=json.loads(respath.read_text(encoding='utf-8'))
checkpoint=Path(r'C:\OrganicSynthesisWorkspace\models\parrot\extracted-asset-manifest.json')
parrot_manifest=json.loads(checkpoint.read_text(encoding='utf-8'))
parrot_ckpt=next(x for x in parrot_manifest['files'] if x['path'].endswith('pytorch_model.bin'))
parrot_rev=subprocess.check_output(['git','-C',r'C:\OrganicSynthesisWorkspace\repositories\Parrot','rev-parse','HEAD'],text=True).strip()
revision=subprocess.check_output(['git','-C',r'C:\OrganicSynthesisWorkspace\repositories\rxn_yields','rev-parse','HEAD'],text=True).strip()
# Hash only checkpoint identifying metadata/weights; do not copy weights.
yield_ckpt=Path(r'C:\OrganicSynthesisWorkspace\repositories\rxn_yields\trained_models\uspto\uspto_milligram_random_test_epochs_2_pretrained_randomized\checkpoint-30204-epoch-2\pytorch_model.bin')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
yield_sha=sha(yield_ckpt)
records=[
 {'model_id':'parrot','status':'INFERENCE_VERIFIED','version':parrot_rev,'python':'3.9.25','device':'CPU','checkpoint_identity':'Parrot_train_in_USPTO_Condition_enhance','checkpoint_sha256':parrot_ckpt['sha256'],'raw_path':'raw/parrot/AIZ-R01-S01.summary.json','reason':'Official inference.py run for both representative-route steps; exit code 0; 15 condition candidates per step. Setup verification and Celecoxib experiment outputs are separately preserved. USPTO config does not predict temperature.'},
 {'model_id':'rxn_yields','status':'PARTIAL','version':revision,'python':'3.8.20','device':'CPU','checkpoint_identity':'uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2','checkpoint_sha256':yield_sha,'raw_path':'raw/yields/yieldbert_uspto_milligram_exploratory.json','reason':'Official SimpleTransformers inference ran on both steps. Raw outputs 0.0080288853 and 0.0067261667 are standardized regression values with no matching checkpoint mean/std or verified reaction-domain scope; no percent-yield prediction is adopted. Initial Windows multiprocessing failure log is preserved.'},
 {'model_id':'drfp_regressor','status':'PARTIAL','version':'DRFP 0.3.7; XGBoost 3.2.0','python':'3.11.18','device':'CPU','checkpoint_identity':'Buchwald-Hartwig XGBoost regressor available, but not applied because both reactions are out of domain','raw_path':'raw/drfp/experiment01.json','reason':'Generated two 2048-bit reaction fingerprints (42 and 68 nonzero bits). Existing trained regressor is specific to Buchwald-Hartwig; no Celecoxib yield prediction was attempted/adopted.'}
]
for x in records:
 r['models']=[m for m in r['models'] if m.get('model_id')!=x['model_id']]
 r['models'].append(x)
respath.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
summary='''# Celecoxib 본실험 1차 요약 — 2026-12-14

## 대표 경로 및 출처

선정 경로 `AIz-R01-LITEXP`는 AiZynthFinder 4.4.1 원본 R01과 문헌 기반 Claisen 선행 단계를 결합했다. R01은 p-methyl aryl trifluoromethyl diketone과 4-sulfamidophenylhydrazine 계열의 pyrazole cyclocondensation을 목표 구조로 연결한다. AiZynthFinder는 stock diketone에서 시작하는 한 단계 retrosynthesis를 냈으며, diketone 생성 S01은 논문에서 가져온 **별도 문헌 확장**이다. 따라서 전 구간을 AI가 예측한 route가 아니다.

R02는 R01 diketone의 enol tautomer라 별도 경로로 중복 집계하지 않았다. R03은 4-methylacetophenone, ethyl trifluoroacetate, hydrazine을 한 template로 Celecoxib에 연결해 여러 변환의 telescoped/compressed 가능성이 있다. R04/R05의 aryl fluoride/bromide 기반 N-arylation은 대안 disconnection이나 선택한 baseline의 조건·regioselectivity와 대조가 부족해 미선택했다. raw tree와 비교 설명은 `raw/aizynthfinder/`에 있다. 목표 InChIKey는 `RZEKVGVHFLEQIL-UHFFFAOYSA-N`; Colab 원본은 작업 공간에서 발견하지 못해 대조 불가다.

## Parrot 조건 예측 (USPTO; CPU)

공식 `inference.py`, commit `{parrot_rev}`, checkpoint `Parrot_train_in_USPTO_Condition_enhance` (SHA-256 `{parrot_sha}`), Python 3.9.25를 사용했다. 각 입력에서 원본 15개 후보 CSV와 실행 로그를 보존했다. 표는 원본의 top-3다. 음수 `scores`는 모델의 beam score이고 보정된 성공확률이 아니다.

| Step | rank | Catalyst | Solvent | Reagent | score | 검토 |
|---|---:|---|---|---|---:|---|
| S01 Claisen | 1 | — | diethyl ether | chloride; sodium methoxide | -2.2676 | 문헌의 EtOH/NaOEt 조건과 불일치. 염화물 역할 불명, ethyl ester에 methoxide는 대응 알콕사이드가 아니므로 채택하지 않음 |
| S01 Claisen | 2 | — | MTBE | chloride; sodium methoxide | -2.5014 | 같은 부적합/불명 조합 |
| S01 Claisen | 3 | — | THF | sodium hydride | -2.9515 | 강염기 조건은 단순 모델 후보; 문헌과 다르고 조건·안전성 검토 없이 채택하지 않음 |
| S02 pyrazole | 1 | — | ethanol | — | -1.2558 | 문헌의 absolute ethanol과 용매가 일치하지만 온도·시간·시약의 완전 조건은 제공하지 않음 |
| S02 pyrazole | 2 | — | ethanol | chloride | -2.1196 | 염화물의 역할 근거가 없어 후보 그대로 채택하지 않음 |
| S02 pyrazole | 3 | — | methanol | — | -2.5905 | 문헌 용매와 다르고 추가 조건 정보 없음 |

USPTO 모델 설정은 `use_temperature=false`여서 온도는 미출력이다. 다른 Reaxys 온도 체크포인트를 사용하지 않았다. 보고된 문헌 조건과 독립으로 비교해야 한다.

## 문헌 기준 (AI 출력과 별도)

RSC 2021 batch route, DOI 10.1039/D0RE00346H: S01 4-methylacetophenone + ethyl trifluoroacetate의 Claisen 단계, sodium에서 in situ 생성한 sodium ethoxide (1.4 eq), absolute ethanol, 25°C, 3 h, 100% isolated. S02 diketone + 4-sulfamidophenylhydrazine hydrochloride, absolute ethanol, 80°C, 17 h, 0.08 M, base not specified, 90% isolated. 이는 문헌값이지 새 AI 수율이 아니다. [논문](https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h)

## Yield-BERT 및 DRFP

USPTO milligram Yield-BERT checkpoint `{yield_sha}`는 두 실제 route reaction SMILES로 CPU 추론했다. 출력은 standardized regression values S01 `0.0080288853`, S02 `0.0067261667`이며 퍼센트가 아니다. matching training mean/std가 없고 모델의 reaction-family/substrate scope와 실제 반응 규모가 확인되지 않아 applicability `unknown`, 채택 수율 `null`이다. 연구 보고서에서 USPTO 특허 yield data는 noisy하고 gram/milligram 규모별 분포 차이가 있다고 설명한다.

DRFP 2048-bit features는 두 단계에서 각각 42/68 nonzero bits로 생성됐다. 보유 XGBoost regressor는 Buchwald–Hartwig HTE 전용이므로 Claisen과 pyrazole cyclocondensation 모두 out_of_domain이며 yield 숫자를 만들지 않았다. DRFP 자체는 yield model이 아니다.

## SynthEx 자동 실행 결과

목표 구조만 입력한 Gemini `gemini-3.5-flash-lite` 자동 run은 11 API calls / 41,278 tokens를 사용했다 (설정 상한 20 calls / 60,000 tokens). Strategy/route/review 단계를 만들었지만 제시한 `remove_group` 연결은 sulfonamide C-S 제거와 leaving-group 없는 bare-phenyl N-arylation으로 화학적으로 불완전하다. Critic의 satisfactory 판단은 false positive다. Analyst는 필수 `<reaction_conditions>` tag 누락으로 실패했다. local AiZynth completion은 stock leaf만 solved로 표시하고 새 단계를 만들지 않았다. 이 결과는 독립적인 완성 경로로 채택하지 않았다.

## 재현성과 남은 일

Parrot raw outputs, execution records, input/checkpoint hashes, logs; Yield-BERT raw standardized outputs/domain review; DRFP bit vectors; AiZynth tree/source snapshots; SynthEx Gemini ledger/raw run; structure gallery와 school 3D SDF는 같은 run 및 school_handoff에 기록했다. 설치 예제 검증과 본실험은 `results.json`/`docs/STATUS.md`에서 구분한다. ASKCOS, MOPAC, EPI Suite, Discovery Studio 실제 프로그램 계산은 수행하지 않았다. 최종 보고서도 작성하지 않았다.
'''.format(parrot_rev=parrot_rev,parrot_sha=parrot_ckpt['sha256'],yield_sha=yield_sha)
(run/'raw/experiment01_summary.md').write_text(summary,encoding='utf-8')
print(json.dumps({'parrot_revision':parrot_rev,'parrot_checkpoint_sha256':parrot_ckpt['sha256'],'yield_checkpoint_sha256':yield_sha,'models_added':len(records),'summary':str(run/'raw/experiment01_summary.md')},indent=2))
