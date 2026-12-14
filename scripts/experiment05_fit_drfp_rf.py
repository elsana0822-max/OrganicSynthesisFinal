import json,time
from pathlib import Path
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
BASE=Path(r"C:\OrganicSynthesisWorkspace\verification\experiment05")
with np.load(BASE/'train_drfp_2048.npz') as z: X=z['X']; y=z['y']
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42,shuffle=True)
start=time.time(); model=RandomForestRegressor(n_estimators=120,max_depth=20,min_samples_leaf=3,max_features='sqrt',n_jobs=2,random_state=42)
model.fit(Xtr,ytr); pred=model.predict(Xte); elapsed=time.time()-start
base=np.full_like(yte,float(ytr.mean()))
def metrics(y,p): return {'MAE_percentage_points':float(mean_absolute_error(y,p)),'RMSE_percentage_points':float(mean_squared_error(y,p)**0.5),'R2':float(r2_score(y,p))}
out={'format':'experiment05-drfp-rf-evaluation-v1','model':'scikit-learn RandomForestRegressor','settings':{'n_estimators':120,'max_depth':20,'min_samples_leaf':3,'max_features':'sqrt','n_jobs':2,'random_state':42},'fingerprint':'DRFP 2048-bit, default min_radius=0 radius=3 rings=true','dataset':'train split only; canonical reaction dedup; label 0-100% inclusive','rows':{'train':len(ytr),'test':len(yte)},'seed':42,'test':metrics(yte,pred),'baseline_train_mean':float(ytr.mean()),'baseline_test':metrics(yte,base),'fit_predict_seconds':round(elapsed,2),'peak_working_set_mib':None,'accepted_target_yield':{'S01':None,'S02':None},'target_rejection_reasons':['official train/validation/test inputs and labels are identical, so official split metrics leak; replaced with seeded internal holdout only','candidate Claisen screen has 95 unique train rows; pyrazole cyclocondensation has 14, insufficient for target-specific validation','DRFP nearest-neighbor max Tanimoto is low for S01 and only moderate for S02; no route-specific calibration','generic patent-derived model is exploratory and does not support adopting reaction-specific yields']}
(BASE/'drfp_rf_metrics.json').write_text(json.dumps(out,indent=2),encoding='utf-8'); print(json.dumps(out,indent=2))
