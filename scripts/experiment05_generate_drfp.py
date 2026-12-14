import csv, json, time
from pathlib import Path
import numpy as np
from drfp import DrfpEncoder
BASE=Path(r"C:\OrganicSynthesisWorkspace\verification\experiment05")
src=BASE/'train_pool.csv'; out=BASE/'train_drfp_2048.npz'; target_out=BASE/'target_drfp_2048.npz'
rows=list(csv.DictReader(src.open(encoding='utf-8-sig',newline='')))
reactions=[r['reaction_smiles'] for r in rows]; y=np.asarray([float(r['yield_percent']) for r in rows],dtype=np.float32)
targets={"S01":"CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1","S02":"Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1"}
t=time.time(); chunks=[]
for i in range(0,len(reactions),512):
    chunks.extend(DrfpEncoder.encode(reactions[i:i+512],n_folded_length=2048,show_progress_bar=False))
X=np.asarray(chunks,dtype=np.uint8)
np.savez_compressed(out,X=X,y=y)
Xt=np.asarray(DrfpEncoder.encode(list(targets.values()),n_folded_length=2048,show_progress_bar=False),dtype=np.uint8)
np.savez_compressed(target_out,X=Xt)
results={}
XB=X.astype(bool)
for j,name in enumerate(targets):
    a=Xt[j].astype(bool); inter=np.logical_and(XB,a).sum(axis=1); union=np.logical_or(XB,a).sum(axis=1); sims=np.divide(inter,union,out=np.zeros_like(inter,dtype=float),where=union>0); order=np.argsort(sims)[-10:][::-1]
    results[name]={"top10_train_row_indices_zero_based":order.tolist(),"top10_drfp_tanimoto":sims[order].round(6).tolist(),"max_similarity":float(sims.max()),"mean_top5_similarity":float(sims[order[:5]].mean()),"train_count":len(y)}
summary={"format":"experiment05-drfp-domain-v1","features":"DRFP 2048 folded bits, default min_radius=0 radius=3 rings=true","train_pool_rows":len(y),"matrix_shape":list(X.shape),"fingerprint_generation_seconds":round(time.time()-t,2),"target_domain":results}
(BASE/'drfp_domain_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8'); print(json.dumps(summary,indent=2))
