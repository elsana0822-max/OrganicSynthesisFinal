"""Download the official AiZynthFinder 4.4.1 public data files into a chosen folder.
Uses the upstream URLs and filenames, with resumable 1 MiB streaming and SHA-256 logging.
"""
import argparse, hashlib, json, os, time
from pathlib import Path
import requests

FILES = [
    ("uspto_model.onnx", "https://zenodo.org/record/7797465/files/uspto_model.onnx"),
    ("uspto_templates.csv.gz", "https://zenodo.org/record/7341155/files/uspto_unique_templates.csv.gz"),
    ("uspto_ringbreaker_model.onnx", "https://zenodo.org/record/7797465/files/uspto_ringbreaker_model.onnx"),
    ("uspto_ringbreaker_templates.csv.gz", "https://zenodo.org/record/7341155/files/uspto_ringbreaker_unique_templates.csv.gz"),
    ("zinc_stock.hdf5", "https://ndownloader.figshare.com/files/23086469"),
    ("uspto_filter_model.onnx", "https://zenodo.org/record/7797465/files/uspto_filter_model.onnx"),
]
YAML = """expansion:\n  uspto:\n    - {}/uspto_model.onnx\n    - {}/uspto_templates.csv.gz\n  ringbreaker:\n    - {}/uspto_ringbreaker_model.onnx\n    - {}/uspto_ringbreaker_templates.csv.gz\nfilter:\n  uspto: {}/uspto_filter_model.onnx\nstock:\n  zinc: {}/zinc_stock.hdf5\n"""

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("folder", type=Path); args=ap.parse_args()
    folder=args.folder.resolve(); folder.mkdir(parents=True, exist_ok=True)
    results=[]; session=requests.Session()
    for name,url in FILES:
        dest=folder/name; part=folder/(name+".part")
        existing=part.stat().st_size if part.exists() else 0
        headers={"Range": f"bytes={existing}-"} if existing else {}
        with session.get(url, stream=True, headers=headers, timeout=(30,180)) as r:
            r.raise_for_status()
            if existing and r.status_code != 206:
                existing=0; part.unlink(missing_ok=True)
            mode="ab" if existing else "wb"
            expected=int(r.headers.get("Content-Length",0)) + existing
            print(f"START {name} resume={existing} expected_bytes={expected or 'unknown'} source={r.url}", flush=True)
            total=existing; last=0; started=time.time()
            with open(part,mode) as f:
                for chunk in r.iter_content(chunk_size=1024*1024):
                    if chunk:
                        f.write(chunk); total += len(chunk)
                        if total-last >= 20*1024*1024:
                            print(f"PROGRESS {name} bytes={total} elapsed_s={int(time.time()-started)}", flush=True); last=total
        digest=hashlib.sha256()
        with open(part,"rb") as f:
            for chunk in iter(lambda:f.read(4*1024*1024),b""): digest.update(chunk)
        os.replace(part,dest)
        row={"filename":name,"url":url,"final_url":r.url,"bytes":dest.stat().st_size,"sha256":digest.hexdigest()}
        results.append(row); print("DONE "+json.dumps(row),flush=True)
    # Match upstream config paths using absolute paths for reliable Windows loading.
    root=str(folder).replace("\\","/")
    config=(YAML.format(root,root,root,root,root,root)).replace("//","/")
    (folder/"config.yml").write_text(config,encoding="utf-8")
    (folder/"download-manifest.json").write_text(json.dumps({"files":results},indent=2),encoding="utf-8")
    print("ALL_DONE",flush=True)
if __name__=="__main__": main()
