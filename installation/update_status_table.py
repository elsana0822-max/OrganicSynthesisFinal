from pathlib import Path
import json,csv,subprocess
run=Path('runs/celecoxib-20261214-experiment01')
status_path=Path('docs/local_setup/model_status.csv')
with status_path.open(encoding='utf-8-sig',newline='') as f: old=list(csv.DictReader(f))
by={r['model']:r for r in old}
results=json.loads((run/'results.json').read_text(encoding='utf-8'))
rows=[]
for model in results['models']:
 name=model['model_id']
 if name=='aizynthfinder': exp='ROUTE_REVIEWED_PARTIAL'; evidence='five local raw trees; representative hybrid R01+literature Claisen expansion; origin command unavailable; exact commit in setup table'
 elif name=='synthex': exp='PARTIAL_NO_VALID_COMPLETE_ROUTE'; evidence='automatic target-only Gemini run; 11 calls/41,278 tokens; graph-valid reviewer false positive; local completion stock-only'
 elif name=='parrot': exp='INFERENCE_VERIFIED'; evidence='two representative-step forward reactions; CPU exit 0; 15 candidates each; temperatures disabled'
 elif name=='rxn_yields': exp='EXPLORATORY_RAW_ONLY'; evidence='USPTO milligram checkpoint ran on two steps; standardized outputs not converted to percent; domain unknown'
 else: exp='PARTIAL_FINGERPRINT_ONLY'; evidence='two 2048-bit features generated; BH XGBoost regressor out of domain'
 setup=by.get(name,{}); rows.append({'model_id':name,'setup_status':setup.get('status','EXISTING_ENV_REUSED'),'experiment_status':exp,'source':setup.get('source','see results.json and installation/model_sources.json'),'revision':model.get('version','unknown'),'environment':setup.get('installation_path','C:\\OrganicSynthesisWorkspace existing isolated CPU env'),'python':model.get('python',''), 'checkpoint_identity':model.get('checkpoint_identity',''), 'checkpoint_sha256':model.get('checkpoint_sha256',''), 'execution_device':model.get('device',''), 'raw_evidence':model.get('raw_path',''), 'limitations':evidence+'; '+model.get('reason','')})
with (run/'model_status.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
# Resolve exact AiZynthFinder revision already documented in the setup table.
aiz=next((x for x in old if x['model']=='AiZynthFinder'),{})
execp=run/'raw/aizynthfinder/execution.json'; ex=json.loads(execp.read_text(encoding='utf-8')); ex['source_revision']=aiz.get('revision','not preserved')
execp.write_text(json.dumps(ex,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
routesp=run/'raw/aizynthfinder/route_reactions.json'; rt=json.loads(routesp.read_text(encoding='utf-8'));rt['source_revision']=ex['source_revision'];routesp.write_text(json.dumps(rt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'rows':len(rows),'aizynth_revision':ex['source_revision']},ensure_ascii=False))


