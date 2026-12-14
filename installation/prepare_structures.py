import json
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolDescriptors
from rdkit.Chem import Draw
root=Path(r'C:\OrganicSynthesisWorkspace\repositories\OrganicSynthesisFinal')
run=root/'runs/celecoxib-20261214-experiment01'
route=json.loads((run/'raw/aizynthfinder/route_reactions.json').read_text(encoding='utf-8'))
records=[('celecoxib_target','Celecoxib',route['target_smiles']),('p_methylacetophenone','4-methylacetophenone','CC(=O)c1ccc(C)cc1'),('ethyl_trifluoroacetate','ethyl trifluoroacetate','CCOC(=O)C(F)(F)F'),('trifluoromethyl_diketone','4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione','Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1'),('sulfamidophenylhydrazine','4-sulfamidophenylhydrazine','NNc1ccc(S(N)(=O)=O)cc1'),('hydrogen_chloride','hydrogen chloride','[ClH]')]
writer=Chem.SDWriter(str(root/'school_handoff/structures/celecoxib_route_structures_3d.sdf'))
write_gallery=[]; target3d=None
for ident,name,smiles in records:
 m=Chem.MolFromSmiles(smiles)
 if m is None: raise ValueError('invalid SMILES '+ident)
 m=Chem.AddHs(m)
 params=AllChem.ETKDGv3(); params.randomSeed=20261214; params.numThreads=1
 ret=AllChem.EmbedMolecule(m,params)
 if ret!=0: raise RuntimeError('3D embedding failed '+ident)
 ff=AllChem.MMFFGetMoleculeForceField(m,AllChem.MMFFGetMoleculeProperties(m))
 if ff: ff.Minimize(maxIts=200)
 m.SetProp('_Name',name); m.SetProp('ID',ident); m.SetProp('SMILES',Chem.MolToSmiles(Chem.RemoveHs(m))); m.SetProp('SOURCE','AiZynthFinder R01 / literature-linked reaction inputs; generated 3D conformer for software visualization only; no molecular dynamics or quantum calculation')
 writer.write(m)
 write_gallery.append(Chem.RemoveHs(m))
 if ident=='celecoxib_target': target3d=m
writer.close()
# 2D target structure file readable by standard MOL/SDF tools
Chem.MolToMolFile(Chem.RemoveHs(target3d),str(root/'school_handoff/structures/celecoxib_2d.mol'))
# MOPAC-compatible Cartesian input seed. Geometry is RDKit ETKDG+MMFF, not a MOPAC result.
lines=['PM7 PRECISE XYZ GNORM=0.5','Celecoxib initial RDKit ETKDGv3/MMFF conformer; not MOPAC optimized','Generated for subsequent school-computer MOPAC calculation']
conf=target3d.GetConformer()
for atom in target3d.GetAtoms():
 p=conf.GetAtomPosition(atom.GetIdx()); lines.append(f'{atom.GetSymbol():2s} {p.x: .8f} 0 {p.y: .8f} 0 {p.z: .8f} 0')
(root/'school_handoff/mopac/celecoxib.mop').write_text('\n'.join(lines)+'\n',encoding='ascii')
# Local display image of route molecules with labels for the handoff folder.
img=Draw.MolsToGridImage(write_gallery,molsPerRow=3,subImgSize=(480,340),legends=[r[1] for r in records],useSVG=False)
img.save(str(run/'raw/aizynthfinder/route_structures.png'))
print(json.dumps({'sdf':str(root/'school_handoff/structures/celecoxib_route_structures_3d.sdf'),'mol':str(root/'school_handoff/structures/celecoxib_2d.mol'),'mopac_input':str(root/'school_handoff/mopac/celecoxib.mop'),'gallery':str(run/'raw/aizynthfinder/route_structures.png'),'structures':len(records),'mopac_executed':False,'discovery_studio_executed':False},indent=2))
