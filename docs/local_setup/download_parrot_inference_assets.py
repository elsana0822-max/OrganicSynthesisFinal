"""Download only Parrot's official USPTO inference checkpoint and label-map source archive."""
import hashlib, json
from pathlib import Path
import gdown

assets=[
  {"name":"USPTO_condition_final.zip","id":"1aX70qzZrJ9TZ9KpqnvUVR8WBxiTwXOsI","dest":Path(r"C:\OrganicSynthesisWorkspace\datasets\parrot\USPTO_condition_final.zip"),"role":"official USPTO condition dataset archive; required label-index pickle for inference"},
  {"name":"Parrot_train_in_USPTO_Condition_enhance.zip","id":"1gFV2KdVKaLCTeb3nrzopyYHXbM0G_cr_","dest":Path(r"C:\OrganicSynthesisWorkspace\models\parrot\Parrot_train_in_USPTO_Condition_enhance.zip"),"role":"official trained USPTO Parrot inference checkpoint"},
]
rows=[]
for a in assets:
 a["dest"].parent.mkdir(parents=True,exist_ok=True)
 url=f"https://drive.google.com/uc?id={a['id']}"
 result=gdown.download(id=a['id'],output=str(a['dest']),quiet=False,resume=True,retries=3)
 if not result or not a['dest'].is_file(): raise RuntimeError(f"download failed: {a['name']}")
 h=hashlib.sha256()
 with a['dest'].open('rb') as f:
  for b in iter(lambda:f.read(4*1024*1024),b''): h.update(b)
 row={"name":a['name'],"source":url,"file_id":a['id'],"path":str(a['dest']),"bytes":a['dest'].stat().st_size,"sha256":h.hexdigest(),"role":a['role']}
 rows.append(row); print('DOWNLOADED',json.dumps(row),flush=True)
manifest=Path(r"C:\OrganicSynthesisWorkspace\models\parrot\asset-manifest.json")
manifest.write_text(json.dumps({"assets":rows},indent=2),encoding='utf-8')
print('ALL_DONE',flush=True)
