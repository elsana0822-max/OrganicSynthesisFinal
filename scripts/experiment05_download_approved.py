from __future__ import annotations
import hashlib, json, os, sys, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit, urlunsplit

DATA = Path(r"C:\OrganicSynthesisWorkspace\datasets\experiment05-uspto-yield-6dc5f5")
EPI = Path(r"C:\OrganicSynthesisWorkspace\installation\episuite\experiment05-downloads")
FILES = [
 ("dataset", DATA, "train-00000-of-00001.parquet", "https://huggingface.co/datasets/jablonkagroup/uspto_yield/resolve/6dc5f59536eb7fa882bce73f3e3361452a2d2da0/raw_data/train-00000-of-00001.parquet", 4775758, "d6a2e52c53a13cc7e4d4af67f2aefedb6ea3f2df21692616dc4f91ccd18cca05"),
 ("dataset", DATA, "val-00000-of-00001.parquet", "https://huggingface.co/datasets/jablonkagroup/uspto_yield/resolve/6dc5f59536eb7fa882bce73f3e3361452a2d2da0/raw_data/val-00000-of-00001.parquet", 4775773, "2ea30736f63c06b991435635b1a4aae794f0d5c9b3fe7f90624f0def09965128"),
 ("dataset", DATA, "test-00000-of-00001.parquet", "https://huggingface.co/datasets/jablonkagroup/uspto_yield/resolve/6dc5f59536eb7fa882bce73f3e3361452a2d2da0/raw_data/test-00000-of-00001.parquet", 4775706, "3965b4611ca8ca79b4d2c4f7b18b8d828331fd2d7af1714541548010b8d7394f"),
 ("epi", EPI, "episetup_v411_3.exe", "https://www.epa.gov/sites/default/files/2015-09/episetup_v411_3.exe", 73789440, None),
 ("epi", EPI, "epi_2017_july19_update_files.zip", "https://www.epa.gov/sites/default/files/2017-10/epi_2017_july19_update_files.zip", 19087832, None),
]
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
 return h.hexdigest()
def get(item):
 group, root, name, url, expected_size, expected_hash = item
 root.mkdir(parents=True, exist_ok=True)
 dst=root/name
 if dst.exists(): raise FileExistsError(f"Refusing to overwrite: {dst}")
 req=Request(url, headers={"User-Agent":"OrganicSynthesisFinal-Experiment05/1.0"})
 start=time.time()
 with urlopen(req, timeout=60) as response:
  final=response.geturl(); status=response.status; headers=dict(response.headers.items())
  tmp=dst.with_suffix(dst.suffix+".partial")
  if tmp.exists(): raise FileExistsError(f"Refusing to overwrite partial: {tmp}")
  h=hashlib.sha256(); count=0
  try:
   with tmp.open('xb') as out:
    while True:
     b=response.read(1024*1024)
     if not b: break
     out.write(b); h.update(b); count+=len(b)
   digest=h.hexdigest()
   ok=(count==expected_size and (expected_hash is None or digest==expected_hash))
   if not ok: raise ValueError(f"Validation failed {name}: bytes={count}, sha256={digest}")
   tmp.replace(dst)
  except Exception:
   # preserve partial for diagnosis; never treat it as valid
   raise
 parts=urlsplit(final)
 safe_final=urlunsplit((parts.scheme,parts.netloc,parts.path,"",""))
 result={"category":group,"file":name,"url":url,"final_url_without_query":safe_final,"http_status":status,"bytes":count,"expected_bytes":expected_size,"sha256":digest,"expected_sha256":expected_hash,"sha256_match":expected_hash is None or digest==expected_hash,"size_match":count==expected_size,"content_type":headers.get("Content-Type"),"elapsed_seconds":round(time.time()-start,2),"path":str(dst)}
 print(json.dumps(result,ensure_ascii=False))
 return result
if __name__=='__main__':
 wanted=sys.argv[1:] or ["dataset"]
 results=[]
 for item in FILES:
  if item[0] in wanted: results.append(get(item))
 print(json.dumps({"completed":results},ensure_ascii=False,indent=2))
