#!/usr/bin/env python3
"""Create curated Experiment03 and school handoff ZIPs; excludes binaries, weights and secrets."""
from __future__ import annotations
import argparse,hashlib,zipfile,re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
WORKSPACE=ROOT.parent.parent
RUN='runs/celecoxib-20261214-experiment01-askcos-local'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def gather(include):
 files=[]
 for path in include:
  is_external=path.startswith('handoff/')
  p=(WORKSPACE if is_external else ROOT)/path
  if p.is_file():files.append((p,path.replace('\\','/')))
  elif p.is_dir():files.extend((x,(Path(path)/x.relative_to(p)).as_posix()) for x in p.rglob('*') if x.is_file())
  else:raise FileNotFoundError(f'Required handoff source missing: {p}')
 return sorted({(f,arc) for f,arc in files},key=lambda x:x[1])
def safe(files):
 banned={'.exe','.dll','.zip','.whl','.pyd','.pyc'}
 patterns=[re.compile(rb'AIza[0-9A-Za-z_\-]{30,}'),re.compile(rb'sk-[A-Za-z0-9]{24,}'),re.compile(rb'(?i)(?:GEMINI|GOOGLE|UPSTAGE)_API_KEY\s*[:=]\s*["\']?(?!your_|<)[A-Za-z0-9_\-]{20,}')]
 for f,arc in files:
  if f.suffix.lower() in banned:raise RuntimeError(f'Binary/install artifact excluded from handoff: {f}')
  n=f.name.lower()
  if n in {'.env','credentials.json'} or any(t in n for t in ('api_key','token','secret','private_key')):raise RuntimeError(f'Secret-like path excluded from handoff: {f}')
  if f.stat().st_size>30*1024*1024:raise RuntimeError(f'Large artifact excluded from handoff: {f}')
  data=f.read_bytes()
  if any(p.search(data) for p in patterns):raise RuntimeError(f'Potential API credential pattern found; excluded: {arc}')
def write_zip(path,files):
 if path.exists():raise FileExistsError(f'Refusing to overwrite {path}')
 with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
  for f,arc in files:z.write(f,arc)
 with zipfile.ZipFile(path) as z:
  bad=z.testzip()
  if bad:raise RuntimeError(f'ZIP integrity failure: {bad}')
  entries=z.namelist()
 return {'path':str(path.resolve()),'size_bytes':path.stat().st_size,'sha256':sha(path),'entries':len(entries),'zip_test':'passed'}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output-dir',default=str(WORKSPACE/'handoff'));a=ap.parse_args()
 out=Path(a.output_dir).resolve();out.mkdir(parents=True,exist_ok=True)
 exp_paths=[f'{RUN}/analysis/experiment03',f'{RUN}/analysis/experiment02',f'{RUN}/raw/aizynthfinder',f'{RUN}/raw/conditions',f'{RUN}/raw/yields',f'{RUN}/raw/synthex_auto_20261214-144703',f'{RUN}/inputs',f'{RUN}/manifest.json',f'{RUN}/config.json',f'{RUN}/results.json',f'{RUN}/report_bundle.json',f'{RUN}/target.json',f'{RUN}/run_origin.json',f'{RUN}/model_status.csv',f'{RUN}/opencode/solar_pro4_request.md',
 'README.md','SCHOOL_START.md','AGENTS.md','config/project.json','config/model_sources.json','docs/STATUS.md','docs/MODEL_CONNECTIONS.md','docs/ASKCOS_LOCAL.md','skill/synthesis-report','school_handoff','scripts/build_experiment02_artifacts.py','scripts/parse_experiment02_mopac.py','scripts/validate_experiment02.py','scripts/run_experiment03_mopac_arc_retries.py','scripts/run_experiment03_mopac_retry2_ef_let.py','scripts/build_experiment03_artifacts.py','scripts/validate_experiment03.py','scripts/prepare_solar_pro4_request.py','scripts/package_experiment03_handoffs.py','scripts/project.py','scripts/opencode_handoff.py','handoff/github_sync_experiment03.json']
 school_paths=['school_handoff','SCHOOL_START.md','README.md','docs/STATUS.md','skill/synthesis-report',f'{RUN}/analysis/experiment03/EXPERIMENT03_REPORT.md',f'{RUN}/analysis/experiment03/figures',f'{RUN}/analysis/experiment02/EXPERIMENT02_REPORT.md',f'{RUN}/analysis/experiment02/condition_candidates_comparison.csv',f'{RUN}/raw/aizynthfinder/route_analysis.md',f'{RUN}/raw/aizynthfinder/route_structures.png',f'{RUN}/raw/aizynthfinder/route_reactions.json',f'{RUN}/opencode/solar_pro4_request.md','handoff/github_sync_experiment03.json']
 exp=gather(exp_paths);school=gather(school_paths);safe(exp);safe(school)
 r1=write_zip(out/'OrganicSynthesis_Experiment03_Handoff.zip',exp)
 r2=write_zip(out/'OrganicSynthesis_School_Final_Handoff.zip',school)
 import json
 print(json.dumps({'experiment03':r1,'school_final':r2},indent=2,ensure_ascii=False))
if __name__=='__main__':main()
