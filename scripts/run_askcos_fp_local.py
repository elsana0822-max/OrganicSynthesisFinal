#!/usr/bin/env python3
"""Run the official ASKCOS Context Recommender FP endpoint against saved requests."""
import argparse
import hashlib
import json
import os
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OFFICIAL_EXAMPLE = {
    "smiles": "CC(=O)O.Fc1ccccc1Nc1cccc2ccccc12>>Cc1c2cccc(F)c2nc2c1ccc1ccccc12",
    "n_conditions": 3,
}


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def read_mem_available_gib():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024 / 1024
    return None


def descendants_rss(pid):
    result = subprocess.run(
        ["ps", "-eo", "pid=,ppid=,rss=,%cpu="], capture_output=True, text=True, check=True
    )
    rows = {}
    for line in result.stdout.splitlines():
        fields = line.split()
        if len(fields) == 4:
            rows[int(fields[0])] = (int(fields[1]), int(fields[2]), float(fields[3]))
    included = {pid}
    changed = True
    while changed:
        changed = False
        for child, (parent, _, _) in rows.items():
            if parent in included and child not in included:
                included.add(child)
                changed = True
    vals = [rows[x] for x in included if x in rows]
    return {
        "process_tree_rss_gib": round(sum(x[1] for x in vals) / 1024 / 1024, 3),
        "process_tree_cpu_pct_sum": round(sum(x[2] for x in vals), 1),
        "pids": sorted(included),
    }


def post_json(url, payload, timeout):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        url, data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read()
            status = response.status
        decoded = json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        status = exc.code
        try:
            decoded = json.loads(raw.decode("utf-8"))
        except Exception:
            decoded = {"error_body": raw.decode("utf-8", errors="replace")}
    return status, decoded, raw, time.perf_counter() - start, body


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True, help="Windows checkout as /mnt/c/... in WSL")
    parser.add_argument("--upstream", type=Path, required=True, help="Official upstream checkout path")
    parser.add_argument("--models", type=Path, required=True, help="Official v2 model directory")
    parser.add_argument("--output", type=Path, required=True, help="Output directory under the project")
    parser.add_argument("--port", type=int, default=9901)
    parser.add_argument("--request-timeout", type=int, default=1800)
    args = parser.parse_args()

    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    log_path = output / "uvicorn.log"
    requests = {"official_example": OFFICIAL_EXAMPLE}
    request_hashes = {"official_example": hashlib.sha256((json.dumps(OFFICIAL_EXAMPLE, ensure_ascii=False, indent=2) + "\n").encode("utf-8")).hexdigest()}
    for step in ("AIZ-R01-S01", "AIZ-R01-S02"):
        source = args.repo / "school_handoff" / "inputs" / f"{step}.askcos.json"
        requests[step] = json.loads(source.read_text(encoding="utf-8-sig"))
        source_bytes = source.read_bytes()
        request_hashes[step] = hashlib.sha256(source_bytes).hexdigest()
        (output / f"request_{step}.json").write_bytes(source_bytes)
    (output / "request_official_example.json").write_text(
        json.dumps(OFFICIAL_EXAMPLE, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    env = os.environ.copy()
    env.update({
        "CUDA_VISIBLE_DEVICES": "-1", "TF_CPP_MIN_LOG_LEVEL": "2",
        "TF_NUM_INTRAOP_THREADS": "2", "TF_NUM_INTEROP_THREADS": "1",
        "OMP_NUM_THREADS": "2", "OPENBLAS_NUM_THREADS": "1",
        "app_V2_DIR": str(args.models),
    })
    argv = [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1",
            "--port", str(args.port), "--workers", "1"]
    source_revision = subprocess.run(["git", "-C", str(args.upstream), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    started = utc_now()
    with log_path.open("wb") as log:
        server = subprocess.Popen(argv, cwd=args.upstream, env=env, stdout=log,
                                  stderr=subprocess.STDOUT, start_new_session=True)
        samples = []
        stop_sampler = threading.Event()
        def sample():
            while not stop_sampler.is_set():
                try:
                    row = {"utc": utc_now(), "mem_available_gib": read_mem_available_gib()}
                    row.update(descendants_rss(server.pid))
                    samples.append(row)
                    if row["mem_available_gib"] is not None and row["mem_available_gib"] < 0.8:
                        server.terminate()
                        return
                except Exception:
                    pass
                stop_sampler.wait(1.0)
        sampler = threading.Thread(target=sample, daemon=True)
        sampler.start()
        responses = {}
        error = None
        try:
            health_url = f"http://127.0.0.1:{args.port}/health"
            deadline = time.time() + 300
            while time.time() < deadline:
                if server.poll() is not None:
                    raise RuntimeError(f"uvicorn exited early with code {server.returncode}")
                try:
                    with urllib.request.urlopen(health_url, timeout=2) as response:
                        if response.status == 200:
                            break
                except Exception:
                    time.sleep(1)
            else:
                raise TimeoutError("official FastAPI health endpoint did not become ready in 300 seconds")
            for key, payload in requests.items():
                request_started = utc_now()
                status, decoded, raw, elapsed, wire_body = post_json(
                    f"http://127.0.0.1:{args.port}/api/v2/condition/FP", payload,
                    args.request_timeout
                )
                filename = "response_official_example.json" if key == "official_example" else f"response_{key}.json"
                (output / filename).write_bytes(raw)
                wire_filename = "request_body_official_example.json" if key == "official_example" else f"request_body_{key}.json"
                (output / wire_filename).write_bytes(wire_body)
                responses[key] = {
                    "http_status": status, "started_utc": request_started, "finished_utc": utc_now(),
                    "duration_seconds": round(elapsed, 3),
                    "candidate_count": len(decoded) if isinstance(decoded, list) else None,
                    "prepared_input_sha256": request_hashes[key], "request_file": wire_filename,
                    "transmitted_request_sha256": hashlib.sha256(wire_body).hexdigest(),
                    "response_file": filename, "response_sha256": hashlib.sha256(raw).hexdigest(),
                }
                if not isinstance(decoded, list) or len(decoded) < 3:
                    raise RuntimeError(f"{key}: expected at least three condition candidates")
        except Exception as exc:
            error = {"type": type(exc).__name__, "message": str(exc)}
        finally:
            if server.poll() is None:
                server.terminate()
                try:
                    server.wait(timeout=20)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait(timeout=10)
            stop_sampler.set()
            sampler.join(timeout=5)

    final = {
        "format": "askcos-local-run-v1", "service": "official upstream app.main:app",
        "endpoint": f"POST http://127.0.0.1:{args.port}/api/v2/condition/FP",
        "model_type": "FP", "server_argv": argv, "server_cwd": str(args.upstream),
        "model_directory": str(args.models), "upstream_revision": source_revision,
        "python_version": sys.version,
        "started_utc": started, "finished_utc": utc_now(), "server_exit_code": server.returncode,
        "requests": responses, "resource_samples": samples,
        "max_process_tree_rss_gib": max((x["process_tree_rss_gib"] for x in samples), default=None),
        "min_mem_available_gib": min((x["mem_available_gib"] for x in samples if x["mem_available_gib"] is not None), default=None),
        "error": error,
    }
    (output / "run_manifest.json").write_text(
        json.dumps(final, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"error": error, "requests": responses,
                      "max_process_tree_rss_gib": final["max_process_tree_rss_gib"],
                      "min_mem_available_gib": final["min_mem_available_gib"],
                      "server_exit_code": final["server_exit_code"]}, ensure_ascii=False))
    return 0 if error is None and all(v["candidate_count"] >= 3 for v in responses.values()) else 2


if __name__ == "__main__":
    raise SystemExit(main())