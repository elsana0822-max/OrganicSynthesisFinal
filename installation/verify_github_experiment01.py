import hashlib,subprocess
from pathlib import Path
paths=['runs/celecoxib-20261214-experiment01/results.json','runs/celecoxib-20261214-experiment01/raw/experiment01_summary.md','runs/celecoxib-20261214-experiment01/raw/aizynthfinder/route_reactions.json','runs/celecoxib-20261214-experiment01/raw/parrot/AIZ-R01-S01.official.csv','runs/celecoxib-20261214-experiment01/raw/parrot/AIZ-R01-S02.official.csv','runs/celecoxib-20261214-experiment01/raw/yields/yieldbert_uspto_milligram_exploratory.json','runs/celecoxib-20261214-experiment01/raw/drfp/experiment01.json','runs/celecoxib-20261214-experiment01/raw/synthex_auto_20261214-144703/reviewed_routes.json','skill/synthesis-report/SKILL.md','school_handoff/structures/celecoxib_route_structures_3d.sdf']
repo=Path('.')
subprocess.run(['git','fetch','origin','main'],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
ls=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]
head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); origin=subprocess.check_output(['git','rev-parse','origin/main'],text=True).strip()
if ls!=head or origin!=head: raise SystemExit('Remote main does not match local HEAD')
rows=[]
for p in paths:
 local=(repo/p).read_bytes()
 remote=subprocess.run(['git','show',f'origin/main:{p}'],check=True,stdout=subprocess.PIPE).stdout
 localnorm=local.replace(b'\r\n',b'\n'); remotenorm=remote.replace(b'\r\n',b'\n')
 localsha=hashlib.sha256(localnorm).hexdigest(); remsha=hashlib.sha256(remotenorm).hexdigest()
 blob_local=subprocess.check_output(['git','rev-parse',f'HEAD:{p}'],text=True).strip(); blob_remote=subprocess.check_output(['git','rev-parse',f'origin/main:{p}'],text=True).strip()
 if localsha!=remsha or blob_local!=blob_remote: raise SystemExit('Remote file content mismatch: '+p)
 rows.append((p,blob_remote,remsha))
report=['# Experiment 01 GitHub verification','',f'- Experiment commit on main: `{head}`','- Remote branch: `origin/main`','- Verification: `git fetch origin main`, `git ls-remote origin refs/heads/main`, Git blob ID comparison, and SHA-256 of normalized file contents retrieved with `git show origin/main:<path>`.','- Result: local HEAD, fetched origin/main, and ls-remote SHA are identical. Selected files match after Git line-ending normalization.','- Model environments, datasets, credentials, and model weights are excluded.','','| File | Git blob | Normalized SHA-256 |','|---|---|---|']
report += [f'| `{p}` | `{blob}` | `{sha}` |' for p,blob,sha in rows]
Path('docs/EXPERIMENT01_GITHUB.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
print(f'verified remote main {head}; {len(rows)} selected files match')
