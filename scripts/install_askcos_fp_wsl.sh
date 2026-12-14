#!/usr/bin/env bash
set -euo pipefail

if ! grep -qi microsoft /proc/version; then
  echo "This helper expects an already installed WSL2 distribution." >&2
  exit 2
fi
ASKCOS_ROOT="${ASKCOS_ROOT:-$HOME/OrganicSynthesisWorkspace}"
MAMBA_ROOT_PREFIX="$ASKCOS_ROOT/mamba"
export MAMBA_ROOT_PREFIX
mkdir -p "$ASKCOS_ROOT/bin" "$MAMBA_ROOT_PREFIX"
MICROMAMBA="$ASKCOS_ROOT/bin/micromamba"
if [ ! -x "$MICROMAMBA" ]; then
  ARCHIVE="$ASKCOS_ROOT/micromamba.tar.bz2"
  curl -fLsS -o "$ARCHIVE" https://micro.mamba.pm/api/micromamba/linux-64/latest
  python3 - "$ARCHIVE" "$ASKCOS_ROOT/bin" <<'PY'
import sys, tarfile
with tarfile.open(sys.argv[1], "r:bz2") as archive:
    member = next(item for item in archive.getmembers() if item.name == "bin/micromamba")
    member.name = "micromamba"
    archive.extract(member, sys.argv[2])
PY
  rm -f "$ARCHIVE"
fi
ENV="$MAMBA_ROOT_PREFIX/envs/askcos-v2-fp"
"$MICROMAMBA" create -y -p "$ENV" -c conda-forge \
  python=3.8.17 pip=20.0.2 rdkit=2020.09.5 numpy=1.22.4
"$MICROMAMBA" run -p "$ENV" python -m pip install \
  fastapi==0.95.1 pillow==10.1.0 protobuf==3.19.0 pydantic==1.10.12 \
  rdchiral==1.1.0 requests==2.31.0 scikit-learn==1.0.2 scipy==1.7.3 \
  tensorflow-cpu==2.7.4 urllib3==1.26.16 uvicorn==0.21.1 zipp==3.20.2 \
  tensorboard==2.7.0 typing_extensions==4.13.2 \
  tensorboard==2.7.0 typing_extensions==4.13.2
"$MICROMAMBA" run -p "$ENV" python -m pip check
"$MICROMAMBA" run -p "$ENV" python -c 'import fastapi,rdkit,scipy,tensorflow,numpy; print(f"Python CPU environment ready: FastAPI {fastapi.__version__}; RDKit {rdkit.__version__}; SciPy {scipy.__version__}; TensorFlow {tensorflow.__version__}; NumPy {numpy.__version__}")'
