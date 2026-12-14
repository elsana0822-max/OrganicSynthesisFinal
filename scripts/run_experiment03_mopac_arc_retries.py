#!/usr/bin/env python
"""Bounded PM6/COSMO BFGS retries starting from verified MOPAC ARC geometries."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RUN = REPO / "runs" / "celecoxib-20261214-experiment01-askcos-local"
EXP2 = RUN / "analysis" / "experiment02" / "mopac"
OUT = RUN / "analysis" / "experiment03" / "mopac" / "retries_from_arc_bfgs"
BIN = Path(r"C:\OrganicSynthesisWorkspace\tools\mopac-23.2.6\mopac-23.2.6-win\bin")
EXE = BIN / "mopac.exe"
EXPECTED = {
    "mopac.exe": "0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967",
    "mopac.dll": "130fd27c7a5f9918b431affe3ff8d5bc110b96d246ff9459ecf49f037bdd5bae",
    "libiomp5md.dll": "8a90e1e81634eae33d65d34a1bc9e02a8f424df2f3ef203069c4f2e632e6fe65",
    "mopac-param.exe": "ece1b9028e4739114cb4014f7f1dac0ebbc23550ec2844f26fad26ba6d5e930a",
    "mopac-makpol.exe": "82d02a05dc50d2204114814b7dd27cfac13c2cd6ceb8ecb802af1c30d050e54c",
}
LIMIT_SECONDS = 3600
PER_JOB_TIMEOUT = 300
JOBS = [
    ("celecoxib", "01_celecoxib_retry_output_q", "01_celecoxib"),
    ("4-methylacetophenone", "02_4_methylacetophenone", "02_4_methylacetophenone"),
    ("ethyl trifluoroacetate", "03_ethyl_trifluoroacetate", "03_ethyl_trifluoroacetate"),
    ("4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione", "04_diketone", "04_4_4_4_trifluoro_1__4_methylphenyl_butane_1_3_dione"),
    ("4-sulfamidophenylhydrazine", "05_hydrazine", "05_4_sulfamidophenylhydrazine"),
    ("hydrogen chloride", "06_hcl", "06_hydrogen_chloride"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def arc_atoms(arc: Path) -> list[tuple[str, float, float, float]]:
    lines = arc.read_text(errors="replace").splitlines()
    starts = [i for i, line in enumerate(lines) if "FINAL GEOMETRY OBTAINED" in line]
    if not starts:
        raise RuntimeError(f"No final geometry section in {arc}")
    atom_re = re.compile(r"^\s*([A-Z][a-z]?)\s+([-+\d.Ee]+)\s+[+\-]?\d+\s+([-+\d.Ee]+)\s+[+\-]?\d+\s+([-+\d.Ee]+)\s+[+\-]?\d+\s*$")
    found: list[tuple[str, float, float, float]] = []
    for line in lines[starts[-1] + 1 :]:
        m = atom_re.match(line)
        if m:
            found.append((m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))))
        elif found:
            break
    if not found:
        raise RuntimeError(f"Could not parse final Cartesian coordinates in {arc}")
    return found


def main() -> None:
    if OUT.exists():
        raise SystemExit(f"Refusing to overwrite existing output: {OUT}")
    for name, digest in EXPECTED.items():
        path = BIN / name
        if not path.is_file() or sha256(path) != digest:
            raise SystemExit(f"Integrity check failed for required existing file {path}; no MOPAC job started")
    if (BIN / "mopac-bz.exe").exists():
        # Presence is recorded only; this file is never opened, hashed, copied, or run.
        bz_presence = True
    else:
        bz_presence = False
    old = json.loads((EXP2 / "parsed" / "mopac_results.json").read_text(encoding="utf-8"))
    by_id = {r["structure_id"]: r for r in old["results"]}
    OUT.mkdir(parents=True)
    manifest = {
        "experiment": "Experiment03 ARC restart bounded retries",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "mopac_version": "23.2.6",
        "executable_sha256": EXPECTED["mopac.exe"],
        "verified_support_file_sha256": {k: v for k, v in EXPECTED.items() if k != "mopac.exe"},
        "flagged_bz_present_uninspected": bz_presence,
        "bz_executed": False,
        "method": "ARC final Cartesian geometry copied into new input; PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q) BFGS",
        "cycles_keyword": None,
        "mopac_default_time_limit": "T=2D (default; per official MOPAC troubleshooting/manual)",
        "optimization_flags": "1,1,1 for every atom coordinate, matching prior unconstrained coordinate optimization",
        "per_molecule_attempts_max": 1,
        "per_molecule_attempts_absolute_limit": 2,
        "total_wall_clock_limit_seconds": LIMIT_SECONDS,
        "per_process_timeout_seconds": PER_JOB_TIMEOUT,
        "external_timeout_policy": "Each subprocess is killed after 300 s; calculation stopped at first failed validation; actual jobs completed before timeout.",
        "jobs": [],
    }
    total_start = time.monotonic()
    for index, (structure_id, old_dir, old_stem) in enumerate(JOBS, 1):
        if time.monotonic() - total_start >= LIMIT_SECONDS:
            manifest["stop_reason"] = "60 minute total wall-clock budget reached"
            break
        prior = by_id[structure_id]
        arc = Path(prior["arc_relpath"])
        original_input = EXP2 / "preparation_v4" / "inputs" / f"{old_stem}.mop"
        if not arc.is_file() or not original_input.is_file():
            raise RuntimeError(f"Missing verified ARC or source input for {structure_id}")
        atoms = arc_atoms(arc)
        source_symbols = [line.split()[0] for line in original_input.read_text(errors="replace").splitlines()[3:] if line.strip() and re.match(r"^\s*[A-Z][a-z]?\s", line)]
        if [a[0] for a in atoms] != source_symbols:
            raise RuntimeError(f"ARC atom order differs from source input for {structure_id}; job not started")
        job = OUT / f"{index:02d}_{old_dir}"
        job.mkdir()
        inp = job / f"{index:02d}_arc_bfgs.mop"
        atom_text = "\n".join(f"{el:<2} {x: .8f} 1 {y: .8f} 1 {z: .8f} 1" for el, x, y, z in atoms)
        inp.write_text(
            "PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q) BFGS\n"
            f"Experiment03 ARC restart BFGS: {structure_id}\n"
            f"Coordinates copied from prior ARC: {arc.name}; flags all free\n"
            f"{atom_text}\n",
            encoding="ascii",
        )
        start = datetime.now().astimezone().isoformat()
        t0 = time.monotonic()
        try:
            with (job / "stdout.txt").open("wb") as so, (job / "stderr.txt").open("wb") as se:
                proc = subprocess.Popen([str(EXE), inp.name], cwd=job, stdout=so, stderr=se)
                try:
                    rc = proc.wait(timeout=PER_JOB_TIMEOUT)
                    timeout = False
                except subprocess.TimeoutExpired:
                    proc.kill()
                    rc = proc.wait()
                    timeout = True
        except Exception:
            raise
        elapsed = round(time.monotonic() - t0, 3)
        out = job / f"{inp.stem}.out"
        arc_out = job / f"{inp.stem}.arc"
        txt = out.read_text(errors="replace") if out.exists() else ""
        gn = re.findall(r"GRADIENT\s+NORM\s*=\s*([\d.Ee+\-]+)", txt, re.I)
        rec = {
            "structure_id": structure_id,
            "attempt": 1,
            "source_arc": str(arc.relative_to(REPO)),
            "source_arc_sha256": sha256(arc),
            "source_atom_count": len(atoms),
            "atom_order_matches_prior_input": True,
            "command": f'mopac.exe "{inp.name}"',
            "working_directory": str(job),
            "start_local": start,
            "elapsed_seconds": elapsed,
            "timed_out": timeout,
            "exit_code": rc,
            "input_sha256": sha256(inp),
            "output_sha256": sha256(out) if out.exists() else None,
            "arc_sha256": sha256(arc_out) if arc_out.exists() else None,
            "scf_converged": "SCF FIELD WAS ACHIEVED" in txt,
            "job_ended_normally": "JOB ENDED NORMALLY" in txt,
            "final_gnorm_values_in_output": gn[-4:],
            "gnorm_target": 0.1,
            "gnorm_target_met": bool(gn and float(gn[-1]) <= 0.1),
            "mopac_bz_used": False,
        }
        manifest["jobs"].append(rec)
        (OUT / "execution_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        if timeout or rc != 0 or not rec["scf_converged"] or not rec["job_ended_normally"] or not arc_out.exists():
            manifest["stop_reason"] = f"Validation failure for {structure_id}; subsequent calculations were not started"
            (OUT / "execution_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
            break
    manifest["finished_utc"] = datetime.now(timezone.utc).isoformat()
    manifest["total_wall_clock_seconds"] = round(time.monotonic() - total_start, 3)
    (OUT / "execution_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps({"manifest": str(OUT / "execution_manifest.json"), "total_wall_clock_seconds": manifest["total_wall_clock_seconds"], "jobs": [{k: j[k] for k in ("structure_id", "elapsed_seconds", "exit_code", "scf_converged", "job_ended_normally", "final_gnorm_values_in_output", "gnorm_target_met")} for j in manifest["jobs"]]}, indent=2))


if __name__ == "__main__":
    main()
