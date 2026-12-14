import json
from pathlib import Path
p=Path('runs/celecoxib-20261214-experiment01/results.json'); r=json.loads(p.read_text(encoding='utf-8'))
source=json.loads(Path('literature/celecoxib_baseline.json').read_text(encoding='utf-8'))
if r['literature'] and source.get('scope'): r['literature'][0]['scope']=source['scope']
p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
