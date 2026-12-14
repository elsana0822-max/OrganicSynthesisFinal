import json,csv
from pathlib import Path
root=Path('.'); run=root/'runs/celecoxib-20261214-experiment01'; p=run/'results.json'; x=json.loads(p.read_text(encoding='utf-8'))
if not any(m.get('model_id')=='askcos_context_recommender' for m in x['models']):
 x['models'].append({'model_id':'askcos_context_recommender','status':'blocked','version':None,'source':'https://gitlab.com/mlpds_mit/askcosv2/context_recommender','checkpoint_identity':None,'checkpoint_sha256':None,'raw_path':'raw/conditions/askcos_context_recommender/AIz-R01-LITEXP/AIZ-R01-S01/limitation.json','reason':'School-only service endpoint, port, deployment version and authentication method not provided; request JSON prepared but no call made.'})
p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
rows=[]
for m in x['models']:
 if m['model_id']=='askcos_context_recommender': exp='BLOCKED_NOT_CALLED'; evidence='school service endpoint/deployment unknown; request JSON prepared only'
 elif m['model_id']=='aizynthfinder': exp='ROUTE_REVIEWED_PARTIAL'; evidence='five local raw trees; representative hybrid R01+literature Claisen expansion; origin command unavailable; exact commit in setup table'
 elif m['model_id']=='synthex': exp='PARTIAL_NO_VALID_COMPLETE_ROUTE'; evidence='automatic target-only Gemini run; 11 calls/41,278 tokens; graph-valid reviewer false positive; local completion stock-only'
 elif m['model_id']=='parrot': exp='INFERENCE_VERIFIED'; evidence='two representative-step forward reactions; CPU exit 0; 15 candidates each; temperatures disabled'
 elif m['model_id']=='rxn_yields': exp='EXPLORATORY_RAW_ONLY'; evidence='USPTO milligram checkpoint ran on two steps; standardized outputs not converted to percent; domain unknown'
 else: exp='PARTIAL_FINGERPRINT_ONLY'; evidence='two 2048-bit features generated; BH XGBoost regressor out of domain'
 rows.append({'model_id':m['model_id'],'experiment_status':exp,'version':m.get('version') or 'not verified','source':m.get('source',''),'checkpoint':m.get('checkpoint_identity',''),'checkpoint_sha256':m.get('checkpoint_sha256',''),'raw_evidence':m.get('raw_path',''),'limitations':evidence+'; '+m.get('reason','')})
with (run/'model_status.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
