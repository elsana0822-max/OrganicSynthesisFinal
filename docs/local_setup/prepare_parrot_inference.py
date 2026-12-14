import hashlib, json, shutil, zipfile
from pathlib import Path
import yaml
root=Path(r"C:\OrganicSynthesisWorkspace")
source_zip=root/"datasets/parrot/USPTO_condition_final.zip"
model_zip=root/"models/parrot/Parrot_train_in_USPTO_Condition_enhance.zip"
data_dir=root/"datasets/parrot/USPTO_condition_final"
model_dir=root/"models/parrot/Parrot_train_in_USPTO_Condition_enhance"
data_dir.mkdir(parents=True,exist_ok=True); model_dir.mkdir(parents=True,exist_ok=True)
# Inference reads only this label-index map from the 2.3 GB uncompressed dataset archive.
member="USPTO_condition_final/USPTO_condition_alldata_idx.pkl"
out=data_dir/"USPTO_condition_alldata_idx.pkl"
with zipfile.ZipFile(source_zip) as z:
 info=z.getinfo(member)
 with z.open(info) as src, out.open('wb') as dst: shutil.copyfileobj(src,dst)
# Extract only the official trained checkpoint files, rejecting paths outside its root.
with zipfile.ZipFile(model_zip) as z:
 for info in z.infolist():
  if info.is_dir(): continue
  rel=Path(*Path(info.filename).parts[1:])
  target=(model_dir/rel).resolve()
  if not str(target).startswith(str(model_dir.resolve())+"\\"): raise ValueError(f"unsafe archive path {info.filename}")
  target.parent.mkdir(parents=True,exist_ok=True)
  with z.open(info) as src, target.open('wb') as dst: shutil.copyfileobj(src,dst)
# Derive the inference config from the upstream USPTO config and point it at isolated local assets.
repo=root/"repositories/Parrot"
config=yaml.safe_load((repo/"configs/config_inference_use_uspto.yaml").read_text(encoding='utf-8'))
ma=config['model_args']; ma['pretrained_path']=model_dir.as_posix(); ma['best_model_dir']=model_dir.as_posix(); ma['output_dir']=(root/"verification/parrot/model-output").as_posix(); ma['thread_count']=4
config['dataset_args']['dataset_root']=data_dir.as_posix()
config_path=root/"installation/parrot_uspto_cpu.yaml"
config_path.write_text(yaml.safe_dump(config,sort_keys=False,allow_unicode=True),encoding='utf-8')
# Preserve the exact upstream test input as verification evidence.
source_input=(repo/"test_files/input_demo.txt").read_text(encoding='utf-8')
verification=root/"verification/parrot"; verification.mkdir(parents=True,exist_ok=True)
input_path=verification/"input_demo.txt"; input_path.write_text(source_input,encoding='utf-8')
def file_record(p):
 h=hashlib.sha256();
 with p.open('rb') as f:
  for b in iter(lambda:f.read(4*1024*1024),b''): h.update(b)
 return {"path":str(p),"bytes":p.stat().st_size,"sha256":h.hexdigest()}
records=[file_record(out)]+[file_record(p) for p in sorted(model_dir.rglob('*')) if p.is_file()]
(root/"models/parrot/extracted-asset-manifest.json").write_text(json.dumps({"files":records},indent=2),encoding='utf-8')
print('DATA_PICKLE',json.dumps(file_record(out)))
print('MODEL_FILES',len(records)-1)
for r in records[1:]: print('MODEL_FILE',json.dumps(r))
print('CONFIG',config_path)
print('INPUT',input_path,repr(source_input))
