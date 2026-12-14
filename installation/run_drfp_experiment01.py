import json, sys
from pathlib import Path
import numpy as np, drfp, rdkit, xgboost as xgb
from drfp import DrfpEncoder
root=Path(r'C:\OrganicSynthesisWorkspace\repositories\OrganicSynthesisFinal'); run=root/'runs/celecoxib-20261214-experiment01'
route=json.loads((run/'raw/aizynthfinder/route_reactions.json').read_text(encoding='utf-8'))
steps=route['route_comparison'][0]
rxns={
 'AIZ-R01-S01':'CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1',
 'AIZ-R01-S02':'Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1'}
records=[]
for sid,rxn in rxns.items():
 fp=DrfpEncoder.encode([rxn],n_folded_length=2048,radius=3,rings=True)[0]
 arr=np.asarray(fp,dtype=np.uint8)
 (run/'raw/drfp'/f'{sid}.2048bit.json').write_text(json.dumps({'route_id':'AIz-R01-LITEXP','step_id':sid,'input_reaction_smiles':rxn,'fingerprint_parameters':{'length':2048,'radius':3,'rings':True},'bit_vector':arr.astype(int).tolist(),'nonzero_bits':int(np.count_nonzero(arr))},indent=2)+'\n',encoding='utf-8')
 records.append({'step_id':sid,'fingerprint_path':f'raw/drfp/{sid}.2048bit.json','nonzero_bits':int(np.count_nonzero(arr)),'regressor_available':'buchwald-hartwig-xgb-model.json','regressor_training_domain':'Buchwald-Hartwig HTE only','regressor_applicability':'out_of_domain','yield_prediction_adopted':False,'reason':'DRFP fingerprint generation is verified; the only existing XGBoost checkpoint is explicitly Buchwald-Hartwig domain and these steps are Claisen acylation/cyclocondensation.'})
out={'status':'PARTIAL','drfp_version':getattr(drfp,'__version__','unknown'),'python':sys.version.split()[0],'numpy':np.__version__,'rdkit':rdkit.__version__,'xgboost':xgb.__version__,'records':records}
(run/'raw/drfp/experiment01.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(json.dumps(out,ensure_ascii=False,indent=2))
