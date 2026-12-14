import hashlib
import json
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\OrganicSynthesisWorkspace")


def git(path, *args):
    try:
        return subprocess.check_output(["git", "-C", str(path), *args], text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return None


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def path_inventory(relative):
    path = ROOT / relative
    if not path.exists():
        return {"path": str(path), "exists": False}
    files = [p for p in path.rglob("*") if p.is_file()]
    return {"path": str(path), "exists": True, "file_count": len(files), "bytes": sum(p.stat().st_size for p in files)}


repos = {
    "OrganicSynthesisFinal": {"path": str(ROOT / "repositories/OrganicSynthesisFinal"), "commit": git(ROOT / "repositories/OrganicSynthesisFinal", "rev-parse", "HEAD"), "preserve": True},
    "synthex": {"url": "https://github.com/schwallergroup/synthex/tree/submission", "commit": git(ROOT / "repositories/synthex", "rev-parse", "HEAD"), "local_patch": "installation/synthex-local-patch.diff"},
    "Parrot": {"url": "https://github.com/wangxr0526/Parrot", "commit": git(ROOT / "repositories/Parrot", "rev-parse", "HEAD"), "local_patch": "installation/parrot-local-patch.diff"},
    "rxn_yields": {"url": "https://github.com/rxn4chemistry/rxn_yields", "commit": git(ROOT / "repositories/rxn_yields", "rev-parse", "HEAD")},
    "drfp": {"url": "https://github.com/reymond-group/drfp", "commit": git(ROOT / "repositories/drfp", "rev-parse", "HEAD")},
}
assets = []
for rel in [
    "models/aizynth-data/uspto_model.onnx",
    "models/aizynth-data/uspto_templates.csv.gz",
    "models/aizynth-data/uspto_ringbreaker_model.onnx",
    "models/aizynth-data/uspto_ringbreaker_templates.csv.gz",
    "models/aizynth-data/zinc_stock.hdf5",
    "models/aizynth-data/uspto_filter_model.onnx",
    "models/parrot/Parrot_train_in_USPTO_Condition_enhance/pytorch_model.bin",
    "repositories/rxn_yields/trained_models/buchwald_hartwig/FullCV_01_split_2768/checkpoint-1730-epoch-10/pytorch_model.bin",
    "repositories/rxn_yields/trained_models/suzuki_miyaura/random_split_0_split_4032/checkpoint-3780-epoch-15/pytorch_model.bin",
    "repositories/drfp/models/buchwald-hartwig-xgb-model.json",
]:
    path = ROOT / rel
    if path.is_file():
        assets.append({"path": str(path), "bytes": path.stat().st_size, "sha256": digest(path), "included_in_handoff_zip": False})

free_after = shutil.disk_usage(ROOT).free
before = json.loads((ROOT / "installation/system_before.json").read_text(encoding="utf-8-sig"))
manifest = {
    "generated_at": datetime.now().astimezone().isoformat(),
    "workspace": str(ROOT),
    "project": {"name": "OrganicSynthesisFinal local setup", "target": "Celecoxib", "cid": 2662, "inchikey": "RZEKVGVHFLEQIL-UHFFFAOYSA-N"},
    "disk": {"drive": "C:", "free_before_bytes": before["disk_c"]["FreeSpace"], "free_after_bytes": free_after, "workspace_bytes": path_inventory(".")["bytes"]},
    "created_managed_paths": [path_inventory(p) for p in ["environments", "models", "datasets", "cache", "logs", "verification", "installation", "handoff"]],
    "external_shared_caches": [
        {"path": r"%LOCALAPPDATA%\pip\Cache", "status": "reused shared cache; before/after ownership cannot be separated; never cleanup from this task"},
        {"path": r"%CONDA_ROOT%\pkgs", "status": "existing Conda package cache; potentially shared; never cleanup from this task"},
        {"path": r"%USERPROFILE%\.conda\pkgs", "status": "existing Conda package cache; potentially shared; never cleanup from this task"},
        {"path": r"%LOCALAPPDATA%\conda\conda\pkgs", "status": "existing Conda package cache; potentially shared; never cleanup from this task"},
    ],
    "source_repositories": repos,
    "environments": [path_inventory("environments/" + p) for p in ["aizynth-py311", "synthex-py311", "parrot-py310-cpu", "parrot-py39-cpu", "yields-py38-cpu", "drfp-py311-cpu"]],
    "model_assets": assets,
    "verification_outputs": [str(p) for p in sorted((ROOT / "verification").rglob("*")) if p.is_file()],
    "handoff_archive": {"path": str(ROOT / "handoff/OrganicSynthesis_LocalSetup_Handoff.zip"), "generated_by": str(ROOT / "installation/build_handoff.ps1"), "contains_itself_in_manifest": False},
    "scripts_and_configs": [str(p) for p in sorted((ROOT / "installation").rglob("*")) if p.is_file()],
    "safe_cleanup": {"dry_run_by_default": True, "script": str(ROOT / "installation/cleanup.ps1"), "never_delete": [str(ROOT / "repositories/OrganicSynthesisFinal"), str(ROOT / "installation"), str(ROOT / "handoff")], "repositories_require_explicit_switch": "-IncludeRepositories", "script_executed": False},
    "excluded_from_handoff_zip": ["model weights", "virtual environments", "ZINC stock HDF5", "Parrot dataset archives", "large training datasets", "API keys/tokens", "temporary signed download URLs"],
    "github": {"repository": "https://github.com/elsana0822-max/OrganicSynthesisFinal", "branch": "main", "initial_commit": "d1ca05175146ea5fbc87860aa0550d8dbafd3b00", "setup_docs_commit": "56fb777", "pushed": True},
}
(ROOT / "installation/installation_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"workspace_bytes": manifest["disk"]["workspace_bytes"], "free_after_bytes": free_after, "source_revisions": repos}, ensure_ascii=False, indent=2))
