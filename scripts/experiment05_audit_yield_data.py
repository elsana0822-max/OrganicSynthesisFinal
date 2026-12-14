from __future__ import annotations
import json, math, time
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
import pandas as pd
from rdkit import Chem, RDLogger
RDLogger.DisableLog('rdApp.warning')
from rdkit.Chem import rdMolDescriptors

DATA=Path(r"C:\OrganicSynthesisWorkspace\datasets\experiment05-uspto-yield-6dc5f5")
OUT=Path(r"C:\OrganicSynthesisWorkspace\verification\experiment05")
OUT.mkdir(parents=True,exist_ok=True)
FILES={"train":"train-00000-of-00001.parquet","validation":"val-00000-of-00001.parquet","test":"test-00000-of-00001.parquet"}
CLAISEN_ESTER=Chem.MolFromSmarts('[CX3](=O)[OX2][#6]')
KETONE=Chem.MolFromSmarts('[#6][CX3](=O)[#6]')
BETA_DICARBONYL=Chem.MolFromSmarts('[#6](=O)[#6][#6](=O)')
HYDRAZINE=Chem.MolFromSmarts('[NX3;!$(N-C=O)]-[NX3;!$(N-C=O)]')
PYRAZOLE=Chem.MolFromSmarts('[c]1[c][c][n][n]1')
TARGETS={
 'S01':'CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1',
 'S02':'Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1.[ClH]>>Cc1ccc(-c2cc(C(F)(F)F)nn2-c2ccc(S(N)(=O)=O)cc2)cc1'
}
def parse_side(side):
    mols=[]
    if not side: return None
    for smi in side.split('.'):
        m=Chem.MolFromSmiles(smi)
        if m is None:return None
        mols.append(m)
    return mols
def canon_side(side):
    ms=parse_side(side)
    if ms is None:return None
    return '.'.join(sorted(Chem.MolToSmiles(m,canonical=True,isomericSmiles=True) for m in ms))
def canonical_rxn(s):
    if not isinstance(s,str) or s.count('>>')!=1:return None
    a,b=s.split('>>')
    ca,cb=canon_side(a),canon_side(b)
    return f'{ca}>>{cb}' if ca is not None and cb is not None else None
def match_rxn(s, reactant_query, product_query):
    if not isinstance(s,str) or s.count('>>')!=1:return False
    lhs,rhs=s.split('>>')
    r=parse_side(lhs); p=parse_side(rhs)
    return bool(r and p and any(m.HasSubstructMatch(reactant_query) for m in r) and any(m.HasSubstructMatch(product_query) for m in p))
def rxn_structure(s):
    if not isinstance(s,str) or s.count('>>')!=1:return (False,False)
    a,b=s.split('>>'); return parse_side(a) is not None,parse_side(b) is not None
start=time.time(); dfs={}; schemas={}; all_rows=[]
for split,fn in FILES.items():
    p=DATA/fn
    df=pd.read_parquet(p)
    dfs[split]=df; schemas[split]={c:str(t) for c,t in df.dtypes.items()}
    df=df.copy(); df['source_split']=split
    all_rows.append(df)
df=pd.concat(all_rows,ignore_index=True)
# Canonicalize and audit reaction validity and cross-split overlap.
df['canonical_key']=df['canonical_rxn_smiles'].map(canonical_rxn)
df['reaction_valid']=df['canonical_key'].notna()
key_splits=defaultdict(set)
for k,s in zip(df['canonical_key'],df['source_split']):
    if k:key_splits[k].add(s)
valid_keys=[k for k in df['canonical_key'] if k]
split_counts={s:int((df.source_split==s).sum()) for s in FILES}
row_label=df['yield'].astype(float)
label_fields={}
for c in ['yield','CalculatedYield','TextMinedYield','MeanYield']:
    x=pd.to_numeric(df[c],errors='coerce')
    label_fields[c]={"missing":int(x.isna().sum()),"min":float(x.min()),"max":float(x.max()),"mean":float(x.mean()),"outside_0_100":int(((x<0)|(x>100)).sum()),"equal_to_yield":int(np.isclose(x,row_label,equal_nan=False).sum())}
# calculate formula agreement
calc=pd.to_numeric(df.CalculatedYield,errors='coerce'); text=pd.to_numeric(df.TextMinedYield,errors='coerce')
label_fields['yield_semantics']={"mean_yield_matches_arithmetic_mean_count":int(np.isclose(row_label,(calc+text)/2,equal_nan=False).sum()),"within_tolerance_true_count":int(df.WithinTolerance.fillna(False).sum()),"within_tolerance_false_count":int((df.WithinTolerance==False).sum()),"interpretation":"yield and MeanYield are arithmetic means of CalculatedYield and TextMinedYield in checked records; values are percentage points (sampled source-generated instruction text says X%); noisy patent extraction, not experimental ground truth; values can exceed 100 and should be audited/filtered."}
# target reaction classes
class_counts={}
def fast_prefilter(s, name):
    if not isinstance(s,str) or s.count('>>')!=1: return False
    lhs,rhs=s.split('>>')
    if name=='claisen':
        return 'C(=O)O' in lhs and lhs.count('C(=O)')>=2 and rhs.count('C(=O)')>=2
    return (('NN' in lhs or 'N-N' in lhs) and 'C(=O)' in lhs and 'nn' in rhs)
for name,qreact,qprod in [('claisen',Chem.MolFromSmarts('[CX3](=O)[OX2][#6]'),BETA_DICARBONYL),('pyrazole_cyclocondensation',HYDRAZINE,PYRAZOLE)]:
    class_counts[name]={}
    for split in FILES:
        sub=df[df.source_split==split]
        candidates=[s for s in sub['canonical_rxn_smiles'] if fast_prefilter(s,name)]
        class_counts[name][split]=int(sum(match_rxn(s,qreact,qprod) for s in candidates))
        class_counts[name][split+'_prefilter_candidates']=len(candidates)
    class_counts[name]['total']=sum(class_counts[name][s] for s in FILES)
    class_counts[name]['definition']='SMARTS-based coarse screen with string prefilter of reactant and product structures; not expert reaction-class annotation.'
# exact duplicate overlap and distinct counts
per_split={}
for s in FILES:
    ks=[k for k,sp in zip(df.loc[df.source_split==s,'canonical_key'],df.loc[df.source_split==s,'source_split']) if k]
    c=Counter(ks)
    per_split[s]={"valid_reaction_rows":len(ks),"unique_canonical_reactions":len(c),"duplicate_rows_within_split":len(ks)-len(c)}
cross={s:int(sum(1 for k,ss in key_splits.items() if len(ss)>1 and s in ss)) for s in FILES}
# Model dataset export limited to rows with valid reactions and bounded labels. Contains source data: keep outside repo.
model=df[df.canonical_key.notna() & row_label.between(0,100)].copy()
model_out=OUT/'approved_uspto_yield_curated_local.csv'
model[['canonical_key','yield','source_split']].rename(columns={'canonical_key':'reaction_smiles','yield':'yield_percent','source_split':'split'}).to_csv(model_out,index=False)
summary={"format":"experiment05-uspto-yield-audit-v1","source_dataset":"jablonkagroup/uspto_yield raw_data","revision":"6dc5f59536eb7fa882bce73f3e3361452a2d2da0","rows":len(df),"rows_by_split":split_counts,"schemas":schemas,"reaction_parse":{"valid_rows":int(df.reaction_valid.sum()),"invalid_rows":int((~df.reaction_valid).sum()),"valid_rate":float(df.reaction_valid.mean())},"labels":label_fields,"canonical_reaction_duplicates":per_split,"cross_split_overlap_unique_reactions":cross,"class_screens":class_counts,"model_candidate":{"rows_bounded_yield_0_100_and_rdkit_valid":len(model),"yield_filter":"[0,100] percent inclusive; preserve raw source elsewhere; exploratory training only","csv_path":str(model_out),"csv_rows":len(model)},"target_reactions":TARGETS,"target_domain_note":"Exact reactants and products not expected to appear; assess DRFP nearest-neighbor similarities and coarse reaction-class counts before inference.","license_note":"Dataset card states CC0 but parent ChemPile-LIFT card states CC BY-NC-SA 4.0; local academic noncommercial analysis only, no raw data or weights to GitHub; attribution/provenance retained.","elapsed_seconds":round(time.time()-start,2)}
path=OUT/'uspto_yield_audit.json'; path.write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({"summary_path":str(path),"rows":len(df),"valid":summary['reaction_parse']['valid_rows'],"label_fields":label_fields,"splits":per_split,"cross_split_unique":cross,"classes":class_counts,"bounded_model_rows":len(model),"elapsed_seconds":summary['elapsed_seconds']},indent=2,ensure_ascii=False))
