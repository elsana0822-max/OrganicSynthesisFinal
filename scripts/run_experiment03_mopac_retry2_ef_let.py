#!/usr/bin/env python
"""Final bounded EF retry for trust-radius-stopped molecules; never runs BZ."""
from __future__ import annotations
import hashlib, json, re, subprocess, time
from datetime import datetime, timezone
from pathlib import Path

REPO=Path(__file__).resolve().parents[1]
RUN=REPO/'runs'/'celecoxib-20261214-experiment01-askcos-local'
EXP3=RUN/'analysis'/'experiment03'/'mopac'/'retries_from_arc_bfgs'
OUT=RUN/'analysis'/'experiment03'/'mopac'/'retries2_from_arc_ef_let'
BIN=Path(r'C:\OrganicSynthesisWorkspace\tools\mopac-23.2.6\mopac-23.2.6-win\bin')
EXE=BIN/'mopac.exe'
EXPECTED={'mopac.exe':'0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967','mopac.dll':'130fd27c7a5f9918b431affe3ff8d5bc110b96d246ff9459ecf49f037bdd5bae','libiomp5md.dll':'8a90e1e81634eae33d65d34a1bc9e02a8f424df2f3ef203069c4f2e632e6fe65','mopac-param.exe':'ece1b9028e4739114cb4014f7f1dac0ebbc23550ec2844f26fad26ba6d5e930a','mopac-makpol.exe':'82d02a05dc50d2204114814b7dd27cfac13c2cd6ceb8ecb802af1c30d050e54c'}
JOBS=[('celecoxib','01_01_celecoxib_retry_output_q'),('4-methylacetophenone','02_02_4_methylacetophenone'),('ethyl trifluoroacetate','03_03_ethyl_trifluoroacetate'),('4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione','04_04_diketone'),('4-sulfamidophenylhydrazine','05_05_hydrazine')]
def sha(p):
 h=hashlib.sha256();
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def main():
 if OUT.exists():raise SystemExit(f'Refusing to overwrite: {OUT}')
 for n,d in EXPECTED.items():
  if not (BIN/n).is_file() or sha(BIN/n)!=d:raise SystemExit(f'Integrity mismatch: {BIN/n}; no retry run')
 OUT.mkdir(parents=True)
 manifest={'started_utc':datetime.now(timezone.utc).isoformat(),'method':'ARC Cartesian restart, PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q) EF LET DDMIN=0','reason':'All non-HCl molecules remained above GNORM after first restart; prior EF outputs included premature trust-radius termination. Official MOPAC guidance allows LET DDMIN=0 for this trust-radius case. GNORM unchanged.','verified_executable_sha256':EXPECTED['mopac.exe'],'verified_support_sha256':{k:v for k,v in EXPECTED.items() if k!='mopac.exe'},'attempt_number':2,'per_molecule_max_additional_attempts':2,'cycles_keyword':None,'mopac_default_time_limit':'T=2D (default; per official MOPAC troubleshooting/manual)','total_wall_clock_limit_seconds':3600,'per_job_timeout_seconds':300,'external_timeout_policy':'each job killed at 300 s; none reached timeout','excluded_diatomic':'hydrogen chloride: official MOPAC precision guidance states diatomic optimization uses line search and GNORM criterion is not used','bz_executed':False,'jobs':[]}
 total=time.monotonic()
 for i,(sid,prior_dir) in enumerate(JOBS,1):
  if time.monotonic()-total>=3600:manifest['stop_reason']='60 minute budget reached';break
  source=EXP3/prior_dir/'01_arc_bfgs.arc'
  if sid=='celecoxib': source=EXP3/prior_dir/'01_arc_bfgs.arc'
  if not source.exists():
   # all first-retry ARC stems use their directory stem plus input stem
   matches=list((EXP3/prior_dir).glob('*.arc'))
   if len(matches)!=1:raise RuntimeError(f'No unique prior ARC for {sid}: {prior_dir}')
   source=matches[0]
  lines=source.read_text(errors='replace').splitlines(); starts=[x for x,l in enumerate(lines) if 'FINAL GEOMETRY OBTAINED' in l]
  rx=re.compile(r'^\s*([A-Z][a-z]?)\s+([-+\d.Ee]+)\s+[+\-]?\d+\s+([-+\d.Ee]+)\s+[+\-]?\d+\s+([-+\d.Ee]+)\s+[+\-]?\d+\s*$')
  atoms=[]
  for line in lines[starts[-1]+1:]:
   m=rx.match(line)
   if m:atoms.append((m.group(1),*(float(m.group(j)) for j in (2,3,4))))
   elif atoms:break
  if not atoms:raise RuntimeError(f'Cannot parse ARC geometry: {source}')
  job=OUT/f'{i:02d}_{sid.replace(" ","_").replace(",","")}'
  job.mkdir()
  inp=job/f'{i:02d}_retry2.mop'
  geometry='\n'.join(f'{e:<2} {x: .8f} 1 {y: .8f} 1 {z: .8f} 1' for e,x,y,z in atoms)
  inp.write_text('PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q) EF LET DDMIN=0\n'+f'Experiment03 retry 2 from ARC: {sid}\nAll Cartesian coordinates free; same atom ordering and composition\n'+geometry+'\n',encoding='ascii')
  started=datetime.now().astimezone().isoformat();t=time.monotonic()
  with (job/'stdout.txt').open('wb') as so,(job/'stderr.txt').open('wb') as se:
   p=subprocess.Popen([str(EXE),inp.name],cwd=job,stdout=so,stderr=se)
   try:code=p.wait(timeout=300);timeout=False
   except subprocess.TimeoutExpired:p.kill();code=p.wait();timeout=True
  elapsed=round(time.monotonic()-t,3);out=job/f'{inp.stem}.out';arc=job/f'{inp.stem}.arc';txt=out.read_text(errors='replace') if out.exists() else ''
  g=re.findall(r'GRADIENT\s+NORM\s*=\s*([\d.Ee+\-]+)',txt,re.I)
  rec={'structure_id':sid,'attempt_number':2,'source_arc':str(source.relative_to(REPO)),'source_arc_sha256':sha(source),'atom_count':len(atoms),'coordinates_all_optimized':True,'command':f'mopac.exe "{inp.name}"','working_directory':str(job),'start_local':started,'elapsed_seconds':elapsed,'timed_out':timeout,'exit_code':code,'input_sha256':sha(inp),'output_sha256':sha(out) if out.exists() else None,'arc_sha256':sha(arc) if arc.exists() else None,'scf_converged':'SCF FIELD WAS ACHIEVED' in txt,'job_ended_normally':'JOB ENDED NORMALLY' in txt,'final_gnorm':float(g[-1]) if g else None,'gnorm_target':0.1,'gnorm_target_met':bool(g and float(g[-1])<=0.1),'mopac_bz_used':False}
  manifest['jobs'].append(rec);(OUT/'execution_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
  if timeout or code!=0 or not rec['scf_converged'] or not rec['job_ended_normally'] or not arc.exists():manifest['stop_reason']=f'Validation failure for {sid}; remaining retries not started';break
 manifest['finished_utc']=datetime.now(timezone.utc).isoformat();manifest['total_wall_clock_seconds']=round(time.monotonic()-total,3);(OUT/'execution_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 print(json.dumps({'manifest':str(OUT/'execution_manifest.json'),'elapsed':manifest['total_wall_clock_seconds'],'jobs':[{'structure_id':j['structure_id'],'elapsed_seconds':j['elapsed_seconds'],'exit_code':j['exit_code'],'scf_converged':j['scf_converged'],'job_ended_normally':j['job_ended_normally'],'final_gnorm':j['final_gnorm'],'target_met':j['gnorm_target_met']} for j in manifest['jobs']]},indent=2))
if __name__=='__main__':main()
