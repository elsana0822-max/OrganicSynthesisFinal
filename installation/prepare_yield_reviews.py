import json
from pathlib import Path
run=Path('runs/celecoxib-20261214-experiment01')
route='AIz-R01-LITEXP'
steps={
'AIZ-R01-S01':('CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1','Claisen acylation / beta-diketone formation'),
'AIZ-R01-S02':('Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1','hydrazine-diketone pyrazole cyclocondensation')}
models={
'rxn_yields':('unknown','USPTO patent-yield regression split by gram/milligram product mass; broad/noisy corpus with no documented per-checkpoint reaction-family/substrate scope for these reactions. Trial CPU outputs are stored only as standardized raw values in raw/yields/yieldbert_uspto_milligram_exploratory.json; the label mean/std for conversion to percent are absent.'),
'drfp_regressor':('out_of_domain','The only existing DRFP XGBoost regressor is trained for Buchwald-Hartwig HTE C-N coupling. Claisen acylation and pyrazole cyclocondensation are outside that explicitly specialized reaction family. DRFP fingerprints were generated, but no yield was predicted or adopted.')}
for sid,(rxn,family) in steps.items():
 for model,(app,reason) in models.items():
  review={'format':'project-yield-review-v1','route_id':route,'step_id':sid,'reaction_smiles':rxn,'model_id':model,'applicability':app,'reaction_family':family,'training_reaction_family':'USPTO patent yields split by gram/milligram scale' if model=='rxn_yields' else 'Buchwald-Hartwig HTE C-N coupling only','training_substrate_scope':'Broad USPTO patents; checkpoint family and substrate neighborhood unavailable' if model=='rxn_yields' else 'Buchwald-Hartwig HTE substrate panel','training_condition_scope':'Reaction SMILES input; no explicit model condition fields; USPTO yield labels are noisy' if model=='rxn_yields' else 'HTE Buchwald-Hartwig condition panel; not these reaction conditions','checkpoint_identity':'uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2; raw output exploratory only' if model=='rxn_yields' else 'repositories/drfp/models/buchwald-hartwig-xgb-model.json','checkpoint_sha256':None,'training_sources':['https://github.com/rxn4chemistry/rxn_yields','https://github.com/reymond-group/drfp'], 'assessment':{'reaction_family_match':None if model=='rxn_yields' else False,'substrate_scope_match':None if model=='rxn_yields' else False,'condition_scope_match':None if model=='rxn_yields' else False},'reason':reason,'prediction':None}
  path=run/'inputs/yield_reviews'/f'{sid}.{model}.json'; path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
