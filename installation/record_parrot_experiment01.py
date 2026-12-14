import csv, hashlib, json, subprocess
from pathlib import Path
from datetime import datetime, timezone
repo=Path(r'C:\OrganicSynthesisWorkspace\repositories\OrganicSynthesisFinal')
run=repo/'runs/celecoxib-20261214-experiment01'; raw=run/'raw/parrot'
model_manifest=json.loads(Path(r'C:\OrganicSynthesisWorkspace\models\parrot\extracted-asset-manifest.json').read_text(encoding='utf-8'))
checkpoint=next(x for x in model_manifest['files'] if x['path'].endswith('pytorch_model.bin'))
rev=subprocess.check_output(['git','-C',r'C:\OrganicSynthesisWorkspace\repositories\Parrot','rev-parse','HEAD'],text=True).strip()
manifest=json.loads((run/'inputs/conditions/AIz-R01-LITEXP/manifest.json').read_text(encoding='utf-8'))
for sid in ('AIZ-R01-S01','AIZ-R01-S02'):
 response=raw/f'{sid}.official.csv'; content=response.read_bytes()
 inp=next(s for s in manifest['steps'] if s['step_id']==sid)['inputs']['parrot']
 finish=datetime.fromtimestamp(response.stat().st_mtime,timezone.utc).isoformat(timespec='seconds')
 execution={'format':'project-model-execution-v1','model_id':'parrot','executed':True,'exit_code':0,'source_revision':rev,'checkpoint_identity':'Parrot_train_in_USPTO_Condition_enhance; official trained checkpoint; USPTO condition dataset','checkpoint_sha256':checkpoint['sha256'],'started_utc':'Launch timestamp not captured by initial PowerShell wrapper; run was after request preparation at 2026-12-14T06:00:15Z','finished_utc':finish,'argv':['python.exe','inference.py','--config_path','installation/parrot_uspto_cpu.yaml','--input_path',f'inputs/conditions/AIz-R01-LITEXP/{sid}.parrot.txt','--output_path',f'raw/parrot/{sid}.official.csv','--num_workers','2','--inference_batch_size','1','--gpu','-1'],'input_sha256':inp['sha256'],'response_sha256':hashlib.sha256(content).hexdigest(),'device':'CPU','duration_seconds':None,'duration_note':'Wall time not captured; official progress output reports condition generation 14.69 sec for S01 and corresponding beam-search phase in execution log.'}
 (raw/f'{sid}.execution.json').write_text(json.dumps(execution,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 with response.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
 with (raw/f'{sid}.top3.csv').open('w',encoding='utf-8',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows[:3])
 summary={'route_id':'AIz-R01-LITEXP','step_id':sid,'model':'Parrot','model_version':rev,'checkpoint':'Parrot_train_in_USPTO_Condition_enhance','checkpoint_sha256':checkpoint['sha256'],'dataset':'USPTO condition corpus; inference label index loaded','device':'CPU','input_reaction_smiles':rows[0]['rxn_smiles'],'source_csv':f'raw/parrot/{sid}.official.csv','top3_csv':f'raw/parrot/{sid}.top3.csv','temperature_prediction':None,'temperature_reason':'inference config use_temperature=false (USPTO); no Reaxys model used','raw_candidate_count':len(rows),'command_exit_code':0}
 (raw/f'{sid}.summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('created execution records and top3 extracts')
