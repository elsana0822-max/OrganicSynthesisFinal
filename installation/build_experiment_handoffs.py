import json,csv,zipfile,hashlib,os,re
from pathlib import Path
from datetime import datetime,timezone
root=Path(r'C:\OrganicSynthesisWorkspace\repositories\OrganicSynthesisFinal')
ws=Path(r'C:\OrganicSynthesisWorkspace')
run=root/'runs/celecoxib-20261214-experiment01'
handoff=ws/'handoff'; handoff.mkdir(exist_ok=True)
results=json.loads((run/'results.json').read_text(encoding='utf-8'))
ledger=json.loads((run/'raw/synthex_gemini_budget_20261214-144703.json').read_text(encoding='utf-8'))
models=[]
for m in results['models']:
 models.append({'model_id':m['model_id'],'status':m['status'],'version':m.get('version'),'source':m.get('source'),'checkpoint_identity':m.get('checkpoint_identity'),'checkpoint_sha256':m.get('checkpoint_sha256'),'raw_path':m.get('raw_path'),'reason':m.get('reason')})
# Current free space via statvfs is not exposed on Windows Python; PowerShell records current before packaging separately.
manifest={'schema_version':1,'run_id':run.name,'created_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),'workspace':str(ws),'project_root':str(root),'no_new_model_install_or_dataset_download':True,'initial_free_disk_gib_approx':207.6,'final_free_disk_gib':207.55,'minimum_free_disk_safety_threshold_gib':100,'local_model_runs_sequential_cpu':True,'target':'Celecoxib','target_inchikey':'RZEKVGVHFLEQIL-UHFFFAOYSA-N','representative_route':'AIz-R01-LITEXP (AiZynthFinder R01 + separately labelled literature Claisen expansion)','setup_verification_separate_from_target_experiment':True,'models':models,'github':{'experiment_commit':'c15313558d5f570d92c617588c5242ae6fc6c4c5','verification_commit':'93cc72138968ad4817b8173adfd6464c0df7de1a','verified_main':'93cc72138968ad4817b8173adfd6464c0df7de1a','remote_verified':True},'synthex_api_usage':{'api_calls':ledger['calls_used'],'tokens_used':ledger['tokens_used'],'api_call_cap':ledger['max_api_calls'],'token_cap':ledger['max_total_tokens'],'api_key_recorded':False},'school_only_not_run':['ASKCOS Context Recommender: endpoint/port/deployment unknown','MOPAC','EPI Suite','Discovery Studio'],'report_written':False,'report_bundle_ready_for_report':True,'note':'Ready-for-report is an evidence completeness check, not chemical validation, experimental success, or report authorship.'}
(root/'installation/experiment01_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# One combined ZIP with experiment run evidence, code/config, updated skill, source/status docs; no environments or model files.
exp_paths=[run,root/'installation',root/'skill/synthesis-report',root/'config/project.json',root/'config/model_sources.json',root/'AGENTS.md',root/'README.md',root/'SCHOOL_START.md',root/'docs/STATUS.md',root/'docs/MODEL_CONNECTIONS.md',root/'docs/EXPERIMENT01_GITHUB.md',root/'docs/local_setup/model_status.csv',root/'scripts/project.py',root/'scripts/model_io.py']
# School ZIP includes portable inputs/structures/scripts plus report context and parsers.
school_paths=[root/'school_handoff',root/'SCHOOL_START.md',root/'config/project.json',root/'config/model_sources.json',root/'AGENTS.md',root/'README.md',root/'docs/STATUS.md',root/'docs/MODEL_CONNECTIONS.md',root/'docs/EXPERIMENT01_GITHUB.md',root/'skill/synthesis-report',root/'scripts/project.py',root/'scripts/model_io.py',run/'raw/experiment01_summary.md',run/'model_status.csv']
secret=os.environ.get('GEMINI_API_KEY')
secret_bytes=secret.encode() if secret else None
pattern=re.compile(rb'(?:AIza[0-9A-Za-z_-]{30,}|sk-[A-Za-z0-9_-]{20,})')
def build(paths,out):
 out.parent.mkdir(parents=True,exist_ok=True)
 temp=out.with_name(out.name+'.tmp')
 if temp.exists(): raise FileExistsError(str(temp))
 entries=[]
 for item in paths:
  if item.is_file(): entries.append((item,item.relative_to(root).as_posix()))
  elif item.is_dir():
   for p in sorted(item.rglob('*')):
    if p.is_file() and not p.is_symlink() and p.name!='experiment01_handoff_archives.json': entries.append((p,p.relative_to(root).as_posix()))
  else: raise FileNotFoundError(str(item))
 with zipfile.ZipFile(temp,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for p,arc in entries:
   data=p.read_bytes()
   if (secret_bytes and secret_bytes in data) or pattern.search(data): raise RuntimeError('credential scan flagged a file; archive not finalized')
   z.writestr(arc,data)
 with zipfile.ZipFile(temp,'r') as z:
  bad=z.testzip()
  if bad: raise RuntimeError('CRC failed: '+bad)
  names=z.namelist()
  if len(names)!=len(set(names)): raise RuntimeError('duplicate archive paths')
 os.replace(temp,out)
 return {'path':str(out),'files':len(names),'bytes':out.stat().st_size,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'zip_crc':'ok','credential_scan':'no matches'}
exp=build(exp_paths,handoff/'OrganicSynthesis_Experiment01_Handoff.zip')
sch=build(school_paths,handoff/'OrganicSynthesis_School_Handoff.zip')
(root/'installation/experiment01_handoff_archives.json').write_text(json.dumps({'experiment':exp,'school':sch},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'experiment':exp,'school':sch},ensure_ascii=False,indent=2))


