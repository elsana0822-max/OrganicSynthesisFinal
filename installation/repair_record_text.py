import json
from pathlib import Path
run=Path('runs/celecoxib-20261214-experiment01'); p=run/'results.json'; r=json.loads(p.read_text(encoding='utf-8'))
reason='School ASKCOS endpoint, port, deployed version and authentication method were not provided. Only request JSON was prepared in school_handoff; no ASKCOS model call was made.'
for f in r['failures']:
 if f.get('model_id')=='askcos_context_recommender': f['reason']=reason
for rec in r['conditions']:
 if rec.get('model_id')=='askcos_context_recommender':
  rec['reason']=reason
  pth=run/rec['raw_path']
  if pth.exists():
   raw=json.loads(pth.read_text(encoding='utf-8')); raw['reason']=reason; pth.write_text(json.dumps(raw,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for rec in r['models']:
 rec['source']={
 'aizynthfinder':'https://github.com/MolecularAI/aizynthfinder',
 'synthex':'https://github.com/schwallergroup/synthex/tree/submission',
 'parrot':'https://github.com/wangxr0526/Parrot',
 'rxn_yields':'https://github.com/rxn4chemistry/rxn_yields',
 'drfp_regressor':'https://github.com/reymond-group/drfp'}.get(rec['model_id'])
 if rec['model_id']=='aizynthfinder': rec['version']='4.4.1; revision 9859f5bc6c04c342b828aff20001504c238d7ac1'
 if rec['model_id']=='synthex': rec['version']='submission; revision e4ff392ef0e9bdd58799922444901d6e76e5e6fd; local prompt/budget patch'
p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# update report summary to distinguish CLI flag from the upstream hard-coded inference batch
s=run/'raw/experiment01_summary.md'; text=s.read_text(encoding='utf-8')
text=text.replace('음수 `scores`는 모델의 beam score이고 보정된 성공확률이 아니다.','음수 `scores`는 모델의 beam score이고 보정된 성공확률이 아니다. upstream inference.py에서는 CLI `--inference_batch_size 1`을 beam search에 전달하지 않고 내부 `test_batch_size=8`을 고정해 호출한다. 이번에는 reaction당 단일 행 입력만 실행했다.')
s.write_text(text,encoding='utf-8')
