import hashlib,json,os,re,subprocess,zipfile
from pathlib import Path
repo=Path('.'); hand=Path(r'C:\OrganicSynthesisWorkspace\handoff')
head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
origin=subprocess.check_output(['git','rev-parse','origin/main'],text=True).strip()
ls=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]
if not(head==origin==ls): raise SystemExit('main SHA mismatch')
paths=['runs/celecoxib-20261214-experiment01/results.json','runs/celecoxib-20261214-experiment01/raw/experiment01_summary.md','runs/celecoxib-20261214-experiment01/raw/parrot/AIZ-R01-S01.official.csv','runs/celecoxib-20261214-experiment01/raw/parrot/AIZ-R01-S02.official.csv','runs/celecoxib-20261214-experiment01/raw/yields/yieldbert_uspto_milligram_exploratory.json','runs/celecoxib-20261214-experiment01/raw/drfp/experiment01.json','skill/synthesis-report/SKILL.md','school_handoff/structures/celecoxib_route_structures_3d.sdf']
for p in paths:
 local=(repo/p).read_bytes().replace(b'\r\n',b'\n')
 remote=subprocess.check_output(['git','show',f'origin/main:{p}']).replace(b'\r\n',b'\n')
 if hashlib.sha256(local).digest()!=hashlib.sha256(remote).digest(): raise SystemExit('file mismatch: '+p)
manifest=json.loads(Path('installation/experiment01_handoff_archives.json').read_text(encoding='utf-8'))
secret=os.environ.get('GEMINI_API_KEY'); secret_b=secret.encode() if secret else None
pattern=re.compile(rb'(?:AIza[0-9A-Za-z_-]{30,}|sk-[A-Za-z0-9_-]{20,})')
for key,label in [('experiment','OrganicSynthesis_Experiment01_Handoff.zip'),('school','OrganicSynthesis_School_Handoff.zip')]:
 record=manifest[key]; path=Path(record['path'])
 if path.name!=label or not path.is_file(): raise SystemExit('missing archive '+label)
 data=path.read_bytes()
 if hashlib.sha256(data).hexdigest()!=record['sha256'] or len(data)!=record['bytes']: raise SystemExit('archive checksum mismatch '+label)
 with zipfile.ZipFile(path) as z:
  bad=z.testzip()
  if bad: raise SystemExit('CRC failed '+bad)
  names=z.namelist()
  if label.startswith('OrganicSynthesis_Experiment'):
   required=['runs/celecoxib-20261214-experiment01/results.json','runs/celecoxib-20261214-experiment01/raw/yields/yieldbert_execution.log','docs/EXPERIMENT01_GITHUB.md']
  else:
   required=['school_handoff/inputs/route_reactions.json','school_handoff/scripts/run_askcos_confirmed_endpoint.ps1','school_handoff/structures/celecoxib_route_structures_3d.sdf']
  if not all(x in names for x in required): raise SystemExit('missing handoff contents '+label)
  for name in names:
   b=z.read(name)
   if (secret_b and secret_b in b) or pattern.search(b): raise SystemExit('credential scan flagged archive member '+name)
print(json.dumps({'main_head':head,'remote_matches':True,'selected_files_match':len(paths),'archives':{k:{'path':v['path'],'sha256':v['sha256'],'files':v['files'],'bytes':v['bytes'],'crc':'ok','credential_scan':'passed'} for k,v in manifest.items()},'free_disk_gib':round(__import__('shutil').disk_usage('C:/').free/(1024**3),2)},indent=2))
