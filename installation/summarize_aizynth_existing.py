import json
from pathlib import Path
p=Path(r"C:\OrganicSynthesisWorkspace\verification\aizynth\celecoxib_local_search.json")
d=json.loads(p.read_text(encoding="utf-8"))
print("type",type(d).__name__,"count",len(d) if isinstance(d,list) else d.keys())
def walk(node):
    if node.get("type")=="reaction":
        yield node
    for c in node.get("children",[]) or []: yield from walk(c)
def leaves(node):
    if node.get("type")=="mol" and not node.get("children"): yield node.get("smiles"),node.get("in_stock")
    for c in node.get("children",[]) or []: yield from leaves(c)
for i,t in enumerate(d if isinstance(d,list) else d.get("trees",[]),1):
    print("TREE",i,"score",t.get("scores"),"metadata",t.get("metadata"))
    for r in walk(t):
        print(" REACTION",r.get("smiles"))
        m=r.get("metadata",{}); print("  template",m.get("template_code"),m.get("policy_name"),m.get("classification"),"mapped",m.get("mapped_reaction_smiles"))
    print(" LEAVES",list(leaves(t)))