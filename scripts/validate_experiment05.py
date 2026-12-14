from __future__ import annotations
import hashlib,json,sys
from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
RUN=REPO/'runs'/'celecoxib-20261214-experiment01-askcos-local'; OUT=RUN/'analysis'/'experiment05'
def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
errors=[]
for n in ['uspto_yield_audit.json','drfp_domain_summary.json','drfp_rf_metrics.json','download_verification.json','software_security_review.json','experiment05_results.json']:
 if not (OUT/n).is_file(): errors.append(f'missing {n}')
verification=load(OUT/'download_verification.json')
for item in verification['files']:
 p=Path(r'C:\OrganicSynthesisWorkspace')/Path(item['path_relative_to_workspace'])
 if not p.is_file():errors.append(f'download missing: {item["name"]}');continue
 if p.stat().st_size!=item['bytes']:errors.append(f'size mismatch: {item["name"]}')
 if sha(p)!=item['sha256']:errors.append(f'SHA-256 mismatch: {item["name"]}')
 if item['published_sha256'] and item['published_sha256']!=item['sha256']:errors.append(f'published hash mismatch: {item["name"]}')
audit=load(OUT/'uspto_yield_audit.json'); metrics=load(OUT/'drfp_rf_metrics.json'); result=load(OUT/'experiment05_results.json'); security=load(OUT/'software_security_review.json')
if audit['rows']!=36564 or audit['reaction_parse']['valid_rows']!=36564:errors.append('dataset row/parse validation failed')
if audit['cross_split_overlap_unique_reactions']!={'train':12188,'validation':12188,'test':12188}:errors.append('split leakage summary changed or invalid')
if metrics['accepted_target_yield']!={'S01':None,'S02':None}:errors.append('target DRFP yields must remain null')
if result['yield_bert']['valid_yield_percent']!={'AIZ-R01-S01':None,'AIZ-R01-S02':None}:errors.append('Yield-BERT yields must remain null')
if security['epi_suite']['exe_execution'] or security['epi_suite']['install']:errors.append('EPI execution/install state must remain false')
for n in ['drfp_holdout_vs_baseline.png','drfp_domain_support.png']:
 if not (OUT/n).is_file():errors.append(f'missing figure {n}')
bundle=load(RUN/'report_bundle.json')
if bundle.get('experiment_followups',{}).get('experiment05',{}).get('accepted_ai_yield_percent')!={'AIZ-R01-S01':None,'AIZ-R01-S02':None}:errors.append('report bundle target yield state mismatch')
if errors:
 print(json.dumps({'status':'FAIL','errors':errors},indent=2));sys.exit(1)
print(json.dumps({'status':'PASS','checks':['download sizes and SHA-256','dataset rows and reaction parsing','split leakage detected','target yield values remain null','EPI non-execution','figures exist','integrated report bundle']},indent=2))
