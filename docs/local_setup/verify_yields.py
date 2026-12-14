import json
import os
import sys
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "2"

import numpy as np
import pandas as pd
import torch
from rxnfp.models import SmilesClassificationModel
from rxn_yields.data import generate_buchwald_hartwig_rxns

root = Path(r"C:\OrganicSynthesisWorkspace\repositories\rxn_yields")
data = pd.read_csv(root / "data" / "Suzuki-Miyaura" / "random_splits" / "random_split_0.tsv", sep="\t")
split = 4032
train = data.iloc[:split]
test = data.iloc[split : split + 1]
model_path = root / "trained_models" / "suzuki_miyaura" / "random_split_0_split_4032" / "checkpoint-3780-epoch-15"
model = SmilesClassificationModel(
    "bert",
    str(model_path),
    num_labels=1,
    args={"regression": True, "silent": True, "use_multiprocessing": False, "use_multiprocessing_for_evaluation": False},
    use_cuda=False,
)
raw = model.predict(test.rxn.values)[0]
prediction_normalized = float(np.asarray(raw).reshape(-1)[0])
prediction_percent = float(np.clip(prediction_normalized * float(train.y.std()) + float(train.y.mean()), 0, 1) * 100)
result = {
    "status": "INFERENCE_VERIFIED",
    "command_exit_code": 0,
    "scope": "official Suzuki-Miyaura HTE held-out sample; not Celecoxib",
    "model": "rxn_yields trained_models/suzuki_miyaura/random_split_0_split_4032/checkpoint-3780-epoch-15",
    "python": sys.version.split()[0],
    "torch": torch.__version__,
    "cuda_available": torch.cuda.is_available(),
    "input_rxn_smiles": str(test.rxn.iloc[0]),
    "dataset_yield_fraction": float(test.y.iloc[0]),
    "normalized_model_output": prediction_normalized,
    "train_yield_mean_fraction": float(train.y.mean()),
    "train_yield_std_fraction": float(train.y.std()),
    "prediction_yield_percent": prediction_percent,
    "interpretation": "benchmark smoke test only; out-of-domain Celecoxib prediction not evaluated",
}
out = Path(r"C:\OrganicSynthesisWorkspace\verification\rxn_yields\suzuki_example.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))

bh = pd.read_excel(root / "data" / "Buchwald-Hartwig" / "Dreher_and_Doyle_input_data.xlsx", sheet_name="FullCV_01")
bh["rxn"] = generate_buchwald_hartwig_rxns(bh)
bh_train = bh.iloc[:2767]
bh_test = bh.iloc[2767:2768]
bh_model_path = root / "trained_models" / "buchwald_hartwig" / "FullCV_01_split_2768" / "checkpoint-1730-epoch-10"
bh_model = SmilesClassificationModel(
    "bert",
    str(bh_model_path),
    num_labels=1,
    args={"regression": True, "silent": True, "use_multiprocessing": False, "use_multiprocessing_for_evaluation": False},
    use_cuda=False,
)
bh_raw = bh_model.predict(bh_test.rxn.values)[0]
bh_normalized = float(np.asarray(bh_raw).reshape(-1)[0])
bh_prediction = float(np.clip(bh_normalized * float(bh_train.Output.std()) + float(bh_train.Output.mean()), 0, 100))
bh_result = {
    "status": "INFERENCE_VERIFIED",
    "command_exit_code": 0,
    "scope": "official Buchwald-Hartwig HTE held-out sample; not Celecoxib",
    "model": "rxn_yields trained_models/buchwald_hartwig/FullCV_01_split_2768/checkpoint-1730-epoch-10",
    "python": sys.version.split()[0],
    "torch": torch.__version__,
    "cuda_available": torch.cuda.is_available(),
    "input_rxn_smiles": str(bh_test.rxn.iloc[0]),
    "dataset_yield_percent": float(bh_test.Output.iloc[0]),
    "normalized_model_output": bh_normalized,
    "prediction_yield_percent": bh_prediction,
    "interpretation": "benchmark smoke test for the published Buchwald-Hartwig C-N coupling domain; not Celecoxib",
}
bh_out = out.parent / "buchwald_hartwig_example.json"
bh_out.write_text(json.dumps(bh_result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(bh_result, ensure_ascii=False, indent=2))
