import json, sys, time
from pathlib import Path
from datetime import datetime, timezone
from simpletransformers.classification import ClassificationModel

ROOT=Path(r'C:\OrganicSynthesisWorkspace')
REPO=ROOT/'repositories/OrganicSynthesisFinal'
RUN=REPO/'runs/celecoxib-20261214-experiment01'
MODEL=ROOT/'repositories/rxn_yields/trained_models/uspto/uspto_milligram_random_test_epochs_2_pretrained_randomized/checkpoint-30204-epoch-2'
REACTIONS={
 'AIZ-R01-S01':'CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1',
 'AIZ-R01-S02':'Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1'
}

def main():
    model=ClassificationModel('bert',str(MODEL),args={'regression':True,'silent':True,'use_multiprocessing':False,'process_count':1},use_cuda=False)
    results=[]
    for sid,rxn in REACTIONS.items():
        started=datetime.now(timezone.utc).isoformat(timespec='seconds'); t=time.perf_counter()
        output=model.predict([rxn])[0]
        elapsed=time.perf_counter()-t
        raw=float(output.item()) if hasattr(output,'item') else float(output[0])
        results.append({'route_id':'AIz-R01-LITEXP','step_id':sid,'model':'Yield-BERT USPTO milligram random split','checkpoint':str(MODEL),'reaction_smiles':rxn,'normalized_output':raw,'output_scale':'standardized regression value; no percent conversion','elapsed_seconds':round(elapsed,3),'started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),'device':'CPU','accepted_yield_percent':None,'applicability':'unknown','reason':'USPTO patent yield data is noisy and split by gram/milligram product mass. The route reaction family/substrate domain is not documented for this checkpoint; actual experiment scale is unspecified; matching checkpoint training mean/std for reverse standardization is absent. Preserve raw output only; no percent yield is claimed.'})
    out=RUN/'raw/yields/yieldbert_uspto_milligram_exploratory.json'
    out.write_text(json.dumps({'source_revision':'d9e6b87ce1b881978490d68bfc00021e3b48127a','checkpoint_scope':'USPTO milligram subset, random test split, 2 epochs, pretrained, randomized SMILES; checkpoint name as provided by official repository','outputs':results},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'output':str(out),'results':results},ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()

