import sys, json
from pathlib import Path
from aizynthfinder.context.config import Configuration
config_path=Path(sys.argv[1])
config=Configuration.from_file(str(config_path))
print('CONFIG',config_path)
print('CONFIG_DIR',config_path.parent)
print('PUBLIC_ATTRS',[name for name in dir(config) if not name.startswith('_')])
for attr in ['expansion_policy','filter_policy','stock','search']:
 obj=getattr(config,attr,None)
 print(attr,type(obj).__name__,repr(obj)[:800])
print('MODEL_CONFIG_LOADED')
