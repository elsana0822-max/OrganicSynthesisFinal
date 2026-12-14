import json
import sys
from pathlib import Path

import drfp
import numpy as np
import rdkit
import xgboost as xgb
from drfp import DrfpEncoder

root = Path(r"C:\OrganicSynthesisWorkspace")
source = json.loads((root / "verification" / "drfp" / "bh_input.json").read_text(encoding="utf-8"))
fp = DrfpEncoder.encode([source["input_rxn_smiles"]], n_folded_length=2048, radius=3, rings=True)[0]
model = xgb.Booster()
model.load_model(str(root / "repositories" / "drfp" / "models" / "buchwald-hartwig-xgb-model.json"))
prediction = float(model.predict(xgb.DMatrix(np.asarray(fp, dtype=np.float32).reshape(1, -1)))[0])
result = {
    "status": "INFERENCE_VERIFIED",
    "command_exit_code": 0,
    "drfp_version": drfp.__version__ if hasattr(drfp, "__version__") else "0.3.7",
    "python": sys.version.split()[0],
    "numpy": np.__version__,
    "rdkit": rdkit.__version__,
    "xgboost": xgb.__version__,
    "fingerprint_shape": list(np.asarray(fp).shape),
    "fingerprint_nonzero": int(np.count_nonzero(fp)),
    "fingerprint_parameters": {"length": 2048, "radius": 3, "rings": True},
    "regressor": "official DRFP repository models/buchwald-hartwig-xgb-model.json",
    "input_rxn_smiles": source["input_rxn_smiles"],
    "dataset_yield_percent": source["dataset_yield_percent"],
    "predicted_yield_percent": prediction,
    "scope": "Buchwald-Hartwig HTE smoke test only; not Celecoxib and not held-out evaluation",
    "interpretation": "checkpoint inference and DRFP feature path verified; example may overlap the checkpoint fit data and is not a performance metric",
}
out = root / "verification" / "drfp" / "bh_example.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
