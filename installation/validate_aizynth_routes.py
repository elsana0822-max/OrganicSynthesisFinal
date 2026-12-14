import json
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors
from rdkit.Chem import inchi
from rdkit.Chem.MolStandardize import rdMolStandardize
w=Path(r"C:\OrganicSynthesisWorkspace")
inp=json.loads((w/"repositories"/"OrganicSynthesisFinal"/"inputs"/"celecoxib.json").read_text(encoding="utf-8"))
target=Chem.MolFromSmiles(inp["smiles"])
print("target_inchikey",inchi.MolToInchiKey(target),"matches",inchi.MolToInchiKey(target)==inp["inchikey"])
data=json.loads((w/"verification"/"aizynth"/"celecoxib_local_search.json").read_text(encoding="utf-8"))
routes=[]
def walk(n):
    if n.get("type")=="reaction": yield n
    for c in n.get("children",[]) or []: yield from walk(c)
def leaves(n):
    if n.get("type")=="mol" and not n.get("children"): yield n
    for c in n.get("children",[]) or []: yield from leaves(c)
for i,t in enumerate(data,1):
    rr=list(walk(t)); ll=list(leaves(t)); reaction=rr[0] if rr else {}
    precursor=[x.get("smiles") for x in ll]
    keys=[]
    for smi in precursor:
        mol=Chem.MolFromSmiles(smi); keys.append(inchi.MolToInchiKey(mol) if mol else None)
    routes.append({"route_id":f"AIz-R{i:02d}","precursors":precursor,"precursor_keys":keys,"stock":[x.get("in_stock") for x in ll],"reaction":reaction.get("smiles"),"mapped":reaction.get("metadata",{}).get("mapped_reaction_smiles"),"score":t.get("scores"),"metadata":t.get("metadata")})
print(json.dumps(routes,indent=2))
if len(routes)>=2:
    a=Chem.MolFromSmiles(routes[0]["precursors"][0])
    b=Chem.MolFromSmiles(routes[1]["precursors"][1] if "C(=O)" in routes[1]["precursors"][1] else routes[1]["precursors"][0])
    en=rdMolStandardize.TautomerEnumerator()
    print("R01 dione",routes[0]["precursors"][1])
    print("R02 candidates",routes[1]["precursors"])
    for smi in (routes[0]["precursors"][1],*routes[1]["precursors"]):
       m=Chem.MolFromSmiles(smi)
       print("tautomer",smi,"formula",rdMolDescriptors.CalcMolFormula(m),"canonical",Chem.MolToSmiles(en.Canonicalize(m)))