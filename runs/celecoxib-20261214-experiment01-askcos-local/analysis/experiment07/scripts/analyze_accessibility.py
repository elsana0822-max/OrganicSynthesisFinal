from pathlib import Path
import json, math, csv, hashlib, time
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem, Draw, rdMolDescriptors
from PIL import Image, ImageDraw, ImageFont

PROJECT=Path(__file__).resolve().parents[5]
started=time.perf_counter()
RUN=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parents[1]
SDF=PROJECT/'school_handoff'/'structures'/'celecoxib_route_structures_3d.sdf'
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'figures').mkdir(exist_ok=True)
(OUT/'accessibility').mkdir(exist_ok=True)
(OUT/'raw'/'identity').mkdir(parents=True,exist_ok=True)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
records=[m for m in Chem.SDMolSupplier(str(SDF),removeHs=False) if m is not None]
print('sdf records',len(records))
for i,m in enumerate(records,1): print(i,m.GetProp('_Name') if m.HasProp('_Name') else '',Chem.MolToSmiles(Chem.RemoveHs(m)),rdMolDescriptors.CalcMolFormula(m),m.GetNumAtoms())
# identify source records by canonical smiles fragments/name
specs=[
 {'name':'4-methylacetophenone','record':next(i for i,m in enumerate(records) if 'CC(=O)c1ccc(C)cc1'==Chem.MolToSmiles(Chem.RemoveHs(m))),'site':'alpha_C','atom':0,'kind':'nucleophile'},
 {'name':'ethyl_trifluoroacetate','record':next(i for i,m in enumerate(records) if Chem.MolToSmiles(Chem.RemoveHs(m))=='CCOC(=O)C(F)(F)F'),'site':'carbonyl_C','atom':3,'kind':'electrophile'},
 {'name':'diketone','record':next(i for i,m in enumerate(records) if Chem.MolToSmiles(Chem.RemoveHs(m))=='Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1'),'site':'carbonyl_C','atom':[5,8],'kind':'electrophile'},
 {'name':'4-sulfamidophenylhydrazine','record':next(i for i,m in enumerate(records) if Chem.MolToSmiles(Chem.RemoveHs(m))=='NNc1ccc(S(N)(=O)=O)cc1'),'site':'hydrazine_N','atom':[0,1],'kind':'nucleophile'},
]
# Canonical atom indexes could differ; atom index references use source SDF original indices as explicitly audited.
# Confirm element and neighbors, then construct conformer ensembles.
rows=[]; site_summaries=[]; source_maps=[]; visuals={}
for sp in specs:
    src=records[sp['record']]
    mol=Chem.Mol(src)
    # Explicit-H source has one conformer. Generate 40 diverse ETKDGv3 conformers and minimize.
    base=Chem.RemoveHs(mol)
    mh=Chem.AddHs(base)
    params=AllChem.ETKDGv3(); params.randomSeed=20261216; params.numThreads=1; params.pruneRmsThresh=0.35
    cids=list(AllChem.EmbedMultipleConfs(mh,numConfs=40,params=params))
    if not cids: raise RuntimeError('No conformers: '+sp['name'])
    energies=[]
    for cid in cids:
        ff=AllChem.MMFFGetMoleculeForceField(mh,AllChem.MMFFGetMoleculeProperties(mh),confId=cid)
        ff.Minimize(maxIts=500)
        energies.append((float(ff.CalcEnergy()),cid))
    emin=min(e for e,_ in energies)
    selected=[(e,c) for e,c in sorted(energies) if e<=emin+5][:12]
    # Verify atom count and intended atom elements / neighbor identity.
    sites=sp['atom'] if isinstance(sp['atom'],list) else [sp['atom']]
    if sp['name'] in ('diketone','4-sulfamidophenylhydrazine'):
        visuals[sp['name']]=(Chem.Mol(mh),selected[0][1],sites)
    for idx in sites:
        if idx>=base.GetNumAtoms(): raise RuntimeError(f'bad atom index {sp["name"]}:{idx}')
    source_maps.append({'name':sp['name'],'sdf_record':sp['record']+1,'atom_count_heavy':base.GetNumAtoms(),'canonical_smiles':Chem.MolToSmiles(base),'formula':rdMolDescriptors.CalcMolFormula(base),'target_atoms':[{'index':idx,'element':base.GetAtomWithIdx(idx).GetSymbol(),'neighbors':[{'index':n.GetIdx(),'element':n.GetSymbol(),'bond':str(base.GetBondBetweenAtoms(idx,n.GetIdx()).GetBondType())} for n in base.GetAtomWithIdx(idx).GetNeighbors()]} for idx in sites],'candidate_conformers':len(cids),'selected_conformers':len(selected),'relative_energy_window_kcal_mol':5.0,'selected_energy_range_kcal_mol':[min(e for e,c in selected)-emin,max(e for e,c in selected)-emin]})
    for site_i,idx in enumerate(sites):
        atom=base.GetAtomWithIdx(idx); xyz=[]
        # compute molecule-internal approach shielding descriptors over conformers
        for energy,cid in selected:
            conf=mh.GetConformer(cid); pos=np.array(conf.GetPositions()); origin=pos[idx]
            if sp['kind']=='electrophile':
                oxy=[n.GetIdx() for n in atom.GetNeighbors() if n.GetSymbol()=='O' and base.GetBondBetweenAtoms(idx,n.GetIdx()).GetBondType()==Chem.BondType.DOUBLE]
                other=[n.GetIdx() for n in atom.GetNeighbors() if n.GetIdx() not in oxy]
                if not oxy or not other: continue
                vco=(pos[oxy[0]]-origin); vco=vco/np.linalg.norm(vco)
                axis=(pos[other[0]]-origin); axis=axis/np.linalg.norm(axis)
                normal=np.cross(vco,axis); nn=np.linalg.norm(normal)
                if nn<1e-8: continue
                normal/=nn
                # BD angle measured between C=O vector (C->O) and incoming nucleophile-to-carbon vector (C->approach); use 107°.
                for side in [-1,1]:
                    direction=(-math.cos(math.radians(107))*vco + side*math.sin(math.radians(107))*normal)
                    direction/=np.linalg.norm(direction)
                    xyz.append((energy,cid,direction,'BD107_side'+str(side)))
            elif sp['name']=='4-methylacetophenone':
                # alpha-C deprotonation site; outward vector points away from carbonyl C and ring substituent.
                nbrs=[n.GetIdx() for n in atom.GetNeighbors() if n.GetSymbol()!='H']
                v=np.zeros(3)
                for ni in nbrs:
                    d=pos[ni]-origin; v-=d/np.linalg.norm(d)
                if np.linalg.norm(v)>1e-8: xyz.append((energy,cid,v/np.linalg.norm(v),'alpha_C_outward'))
            else:
                # Approximate N lone-pair/outward direction as negative normalized sum of bonded-atom vectors.
                v=np.zeros(3)
                for n in atom.GetNeighbors():
                    d=pos[n.GetIdx()]-origin; v-=d/np.linalg.norm(d)
                if np.linalg.norm(v)>1e-8: xyz.append((energy,cid,v/np.linalg.norm(v),'N_outward'))
        # Evaluate nonbonded atoms against line and approach endpoint; excludes target and directly bonded atoms. Include all remaining heavy atoms; H excluded from count, distances heavy atom only.
        for energy,cid,direction,label in xyz:
            conf=mh.GetConformer(cid); pos=np.array(conf.GetPositions()); origin=pos[idx]
            excluded={idx}|{n.GetIdx() for n in base.GetAtomWithIdx(idx).GetNeighbors()}
            heavy=[a.GetIdx() for a in base.GetAtoms() if a.GetSymbol()!='H' and a.GetIdx() not in excluded]
            for dist in [1.5,2.0,2.5,3.0,4.0]:
                point=origin+dist*direction
                ds=np.array([np.linalg.norm(pos[j]-point) for j in heavy]) if heavy else np.array([])
                min_d=float(ds.min()) if len(ds) else None
                nwithin=int(np.sum(ds<=2.0)) if len(ds) else 0
                rows.append({'molecule':sp['name'],'reaction_step':'S01' if sp['name'] in ('4-methylacetophenone','ethyl_trifluoroacetate') else 'S02','reactive_site':sp['site'] if len(sites)==1 else f'{sp["site"]}_{site_i+1}','atom_index':idx,'atom_element':atom.GetSymbol(),'conformer_id':cid,'relative_mmff_energy_kcal_mol':round(energy-emin,5),'approach_model':label,'approach_angle_deg':107 if label.startswith('BD') else None,'path_distance_from_reactive_atom_A':dist,'nearest_excluded_nonbonded_heavy_atom_A':round(min_d,3) if min_d is not None else None,'heavy_atoms_within_2A_of_path_point':nwithin,'count_radius_A':2.0,'excluded_atoms':'target and directly bonded atoms'})
    # Index-labeled 2D image from this canonical molecule, ensure mapping corresponds canonical atom ids in supplied source (H removal preserves heavy atom order).
    draw=Chem.Mol(base)
    for a in draw.GetAtoms(): a.SetProp('atomNote',str(a.GetIdx()))
    im=Draw.MolToImage(draw,size=(1000,650),legend=sp['name']+' (heavy atom indices; highlighted reaction centers)',highlightAtoms=sites,highlightColor=(0.95,0.32,0.20))
    im.save(OUT/'figures'/f'{sp["name"]}_atom_indices.png')

# consolidate path-point observations
csvp=OUT/'accessibility'/'approach_accessibility_by_conformer.csv'
with csvp.open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Summary distribution by molecule/site/distance, distinguish two sides and conformers
summary=[]
for key in sorted({(r['molecule'],r['reactive_site'],r['approach_model'],r['path_distance_from_reactive_atom_A']) for r in rows}):
    rs=[r for r in rows if (r['molecule'],r['reactive_site'],r['approach_model'],r['path_distance_from_reactive_atom_A'])==key]
    vals=[r['nearest_excluded_nonbonded_heavy_atom_A'] for r in rs if r['nearest_excluded_nonbonded_heavy_atom_A'] is not None]
    counts=[r['heavy_atoms_within_2A_of_path_point'] for r in rs]
    summary.append({'molecule':key[0],'reactive_site':key[1],'approach_model':key[2],'path_distance_A':key[3],'n_conformer_directions':len(rs),'median_nearest_heavy_atom_A':round(float(np.median(vals)),3) if vals else None,'min_nearest_heavy_atom_A':round(min(vals),3) if vals else None,'median_heavy_atom_count_within_2A':round(float(np.median(counts)),2) if counts else None,'interpretation':'intramolecular geometric shielding descriptor; not rate or selectivity'})
with (OUT/'accessibility'/'approach_accessibility_summary.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
(OUT/'accessibility'/'atom_mapping_and_method.json').write_text(json.dumps({'source_sdf':str(SDF.relative_to(PROJECT)),'source_sdf_sha256':sha(SDF),'rdkit_version':Chem.rdBase.rdkitVersion,'ETKDG':'ETKDGv3','seed':20261216,'requested_conformers':40,'selected_rule':'up to 12 lowest-energy MMFF conformers within 5 kcal/mol of minimum after minimization','MMFF':'MMFF94s? RDKit MMFF force field default MMFF94','approach':'carbonyl: two Bürgi–Dunitz-plane vectors at 107 degrees to C=O; alpha-C/hydrazine N: approximate outward direction from bonded-atom vectors','distance_grid_A':[1.5,2.0,2.5,3.0,4.0],'heavy_atom_count_radius_A':2.0,'excluded':'reactive atom and its directly bonded atoms; intramolecular heavy atoms only','molecule_atom_maps':source_maps,'limitations':['isolated molecules rather than encounter complexes','not solvent-aware or reaction trajectory analysis','N lone pair orientation approximated geometrically','no prediction of kinetics, yield, or regioselectivity']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# overview figure, use median clearance at point 2.5 A
import matplotlib.pyplot as plt
sel=[r for r in summary if r['path_distance_A']==2.5]
labels=[f"{r['molecule']}\n{r['reactive_site']}\n{r['approach_model']}" for r in sel]
values=[r['median_nearest_heavy_atom_A'] or 0 for r in sel]
fig,ax=plt.subplots(figsize=(12,6)); ax.bar(range(len(values)),values,color=['#517ca4' if 'S01' in l else '#d99059' for l in labels]);ax.set_xticks(range(len(values)));ax.set_xticklabels(labels,rotation=35,ha='right',fontsize=8);ax.set_ylabel('Median nearest nonbonded heavy-atom distance (Å)');ax.set_title('Intramolecular steric shielding at a 2.5 Å approach-path point');ax.grid(axis='y',alpha=.25);fig.tight_layout();fig.savefig(OUT/'figures'/'approach_accessibility_summary.png',dpi=180);plt.close(fig)

# Representative RDKit/Python 3D depiction of reaction centers and local approach vectors.
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
fig=plt.figure(figsize=(13,6))
for panel,(name,title) in enumerate([('diketone','S02 beta-diketone carbonyl approach'),('4-sulfamidophenylhydrazine','S02 hydrazine N approach proxy')],1):
    mh,cid,sites=visuals[name];conf=mh.GetConformer(cid);pos=np.array(conf.GetPositions());ax=fig.add_subplot(1,2,panel,projection='3d')
    colors={'C':'#555555','O':'#d62728','N':'#1f77b4','F':'#2ca9bc','S':'#d6a800','H':'#eeeeee'}
    for bond in mh.GetBonds():
        i,j=bond.GetBeginAtomIdx(),bond.GetEndAtomIdx();ax.plot(*zip(pos[i],pos[j]),color='#777777',linewidth=1.1,alpha=.8)
    for atom in mh.GetAtoms():
        i=atom.GetIdx();el=atom.GetSymbol();ax.scatter(*pos[i],s=58 if el!='H' else 12,c=colors.get(el,'#888888'),edgecolors='black',linewidths=.25,depthshade=True)
        if el!='H':ax.text(*pos[i],str(i),fontsize=7)
    arrow_ends=[]
    for k,idx in enumerate(sites):
        origin=pos[idx];atom=mh.GetAtomWithIdx(idx)
        if name=='diketone':
            oxy=[n.GetIdx() for n in atom.GetNeighbors() if n.GetSymbol()=='O' and mh.GetBondBetweenAtoms(idx,n.GetIdx()).GetBondType()==Chem.BondType.DOUBLE]
            other=[n.GetIdx() for n in atom.GetNeighbors() if n.GetIdx() not in oxy and n.GetSymbol()!='H']
            vco=pos[oxy[0]]-origin;vco/=np.linalg.norm(vco);axis=pos[other[0]]-origin;axis/=np.linalg.norm(axis);normal=np.cross(vco,axis);normal/=np.linalg.norm(normal)
            for side in (-1,1):
                direction=-math.cos(math.radians(107))*vco+side*math.sin(math.radians(107))*normal;direction/=np.linalg.norm(direction)
                length=2.0;arrow_ends.append(origin+length*direction)
                ax.quiver(*origin,*direction,length=length,color=('#d95f02' if k==0 else '#7570b3'),arrow_length_ratio=.18,linewidth=1.8)
        else:
            direction=np.zeros(3)
            for nb in atom.GetNeighbors():
                vec=pos[nb.GetIdx()]-origin;direction-=vec/np.linalg.norm(vec)
            if np.linalg.norm(direction)>1e-9:
                direction/=np.linalg.norm(direction);length=2.0;arrow_ends.append(origin+length*direction);ax.quiver(*origin,*direction,length=length,color=('#1b9e77' if k==0 else '#e7298a'),arrow_length_ratio=.18,linewidth=1.8)
    extent=np.vstack([pos]+arrow_ends);lo=extent.min(axis=0)-.35;hi=extent.max(axis=0)+.35
    ax.set_xlim(lo[0],hi[0]);ax.set_ylim(lo[1],hi[1]);ax.set_zlim(lo[2],hi[2])
    ax.set_title(title+'\nrepresentative ETKDGv3/MMFF conformer');ax.set_xlabel('x (Å)');ax.set_ylabel('y (Å)');ax.set_zlabel('z (Å)');ax.view_init(elev=24,azim=42);ax.set_box_aspect((1,1,1))
fig.suptitle('RDKit/Python geometry illustration; not Discovery Studio or a transition-state model',fontsize=10);fig.tight_layout();fig.savefig(OUT/'figures'/'reaction_center_approach_vectors_3d.png',dpi=180);plt.close(fig)
result={'status':'partial_success','analysis':'RDKit conformer-ensemble local approach shielding descriptors','molecules':len(specs),'detail_rows':len(rows),'summary_rows':len(summary),'elapsed_seconds':round(time.perf_counter()-started,3),'python_version':__import__('sys').version.split()[0],'rdkit_version':Chem.rdBase.rdkitVersion,'files':[str(csvp.relative_to(PROJECT)),str((OUT/'accessibility'/'approach_accessibility_summary.csv').relative_to(PROJECT)),str((OUT/'accessibility'/'atom_mapping_and_method.json').relative_to(PROJECT)),str((OUT/'figures'/'reaction_center_approach_vectors_3d.png').relative_to(PROJECT))]}
(OUT/'accessibility'/'execution_result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
