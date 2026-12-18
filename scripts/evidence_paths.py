"""Resolve evidence paths declared relative to the repository or its run folder."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path, PurePosixPath, PureWindowsPath


class EvidencePathError(ValueError):
    pass


def evidence_path(repo_root: Path, run_id: str | None, value: str,
                  bundle_dir: Path | None = None) -> Path:
    """Resolve a safe relative evidence path without guessing between collisions.

    Supported bases are repository root, ``runs/<run_id>``, and the directory
    containing a bundle (for handoff-local assets). The returned path is always
    contained in the repository. Absolute paths and traversal are rejected.
    """
    root = repo_root.resolve()
    if not isinstance(value, str) or not value.strip():
        raise EvidencePathError("Evidence path is empty")
    win = PureWindowsPath(value)
    posix = PurePosixPath(value.replace("\\", "/"))
    if win.is_absolute() or win.drive or posix.is_absolute():
        raise EvidencePathError(f"Evidence path must be relative: {value}")
    parts = tuple(part for part in posix.parts if part not in ("", "."))
    if not parts or ".." in parts:
        raise EvidencePathError(f"Evidence path contains traversal: {value}")
    rel = Path(*parts)
    bases = [root]
    if run_id is not None:
        if not isinstance(run_id, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", run_id):
            raise EvidencePathError("Bundle run_id is unsafe")
        bases.append(root / "runs" / run_id)
    if bundle_dir is not None:
        bases.append(bundle_dir.resolve())
    candidates: list[Path] = []
    for base in bases:
        candidate = (base / rel).resolve()
        if not candidate.is_relative_to(root):
            raise EvidencePathError(f"Evidence path escapes repository: {value}")
        if candidate.is_file() and candidate not in candidates:
            candidates.append(candidate)
    if not candidates:
        tried = ", ".join(str((base / rel)) for base in bases)
        raise FileNotFoundError(f"Evidence file not found for {value}; checked {tried}")
    if len(candidates) > 1:
        raise EvidencePathError(
            f"Evidence path is ambiguous across repository/run/bundle bases: {value}")
    return candidates[0]


def relative_to_repo(path: Path, repo_root: Path) -> str:
    resolved = path.resolve()
    root = repo_root.resolve()
    try:
        return resolved.relative_to(root).as_posix()
    except ValueError as exc:
        raise EvidencePathError(f"Resolved evidence is outside repository: {path}") from exc


def evidence_sha256(path: Path, normalization: str | None = None) -> str:
    data = path.read_bytes()
    if normalization and "UTF-8 BOM removed" in normalization:
        text = data.decode("utf-8-sig")
        if "CRLF/CR normalized to LF" in normalization:
            text = text.replace("\r\n", "\n").replace("\r", "\n")
        data = text.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def linked_evidence(repo_root: Path, run_id: str | None, bundle: dict,
                    bundle_dir: Path | None = None) -> dict[Path, dict]:
    """Return canonical resolved paths for all source and figure entries."""
    entries = []
    for key in ("evidence", "target_evidence", "figures"):
        entries.extend(x for x in bundle.get(key, []) if isinstance(x, dict))
    result: dict[Path, dict] = {}
    for item in entries:
        raw = item.get("path")
        if not isinstance(raw, str):
            continue
        path = evidence_path(repo_root, run_id, raw, bundle_dir)
        expected = item.get("sha256")
        if isinstance(expected, str):
            actual = evidence_sha256(path, item.get("hash_normalization"))
            if actual != expected:
                raise EvidencePathError(f"Evidence SHA-256 mismatch: {raw}")
        result[path] = item
    return result
