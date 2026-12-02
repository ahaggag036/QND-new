#!/usr/bin/env python3
"""Read-only inventory and integrity checks for QND release archives.

Never extracts or executes archive members. Never prints credential, key, database,
or secret file contents. The report records only names, counts, and pass/fail data.
"""
from __future__ import annotations
import hashlib
import json
import re
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = [
    "qnd_foundation_prototype_0.1.2.zip",
    "QND_OWNER_ACCESS_0.1.3.zip",
    "QND_OWNER_ACCESS_0.1.3_AIMLAPI_PATCH.zip",
    "QND_MASTER_LIBRARY_v1.1_2026-11-26.zip",
    "NQD_UCS_v0.1_bootstrap.zip",
    "PAOOOO_WT_GATE1_BOOTSTRAP_0.1.zip",
    "QCCE_Companion_Cognitive_Operating_Kit_v0.1.zip",
]
SENSITIVE = re.compile(r"(credential|secret|token|signing|private.?key|runtime\\.sqlite|\\.sqlite3?$|\\.db$|(^|/)\\.env)", re.I)
SAFE_EXT = {".py", ".toml", ".md", ".txt", ".json", ".yml", ".yaml", ".sh", ".bat", ".ps1", ".sql", ".kt", ".kts", ".xml"}
MAX_TOTAL = 1024 * 1024 * 1024

def parse_manifest(path: Path):
    expected = {}
    if not path.exists():
        return expected
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^([0-9a-fA-F]{64})\\s+\\*?(.+?)\\s*$", line)
        if m:
            expected[m.group(2).replace("\\\\", "/")] = m.group(1).lower()
    return expected

def safe_name(name: str):
    p = PurePosixPath(name)
    return not p.is_absolute() and ".." not in p.parts and "\\\\" not in name and not name.startswith("/")

def inspect_archive(filename: str):
    path = ROOT / filename
    if not path.is_file():
        return {"file": filename, "present": False}
    raw_hash = hashlib.sha256(path.read_bytes()).hexdigest()
    try:
        with zipfile.ZipFile(path) as zf:
            infos = zf.infolist()
            bad_member = zf.testzip()
            total = sum(i.file_size for i in infos)
            unsafe = [i.filename for i in infos if not safe_name(i.filename)]
            oversized = total > MAX_TOTAL
            high_ratio = [i.filename for i in infos if i.file_size > 10_000_000 and i.compress_size and i.file_size / i.compress_size > 200]
            sensitive = [i.filename for i in infos if SENSITIVE.search(i.filename)]
            safe_sources = sorted(i.filename for i in infos if not SENSITIVE.search(i.filename) and PurePosixPath(i.filename).suffix.lower() in SAFE_EXT)
            result = {
                "file": filename, "present": True, "archive_bytes": path.stat().st_size,
                "archive_sha256": raw_hash, "members": len(infos), "uncompressed_bytes": total,
                "zip_integrity": "PASS" if bad_member is None else "FAIL",
                "bad_member": bad_member, "unsafe_paths": unsafe, "over_1gib": oversized,
                "high_compression_ratio_members": high_ratio,
                "sensitive_named_members": sensitive,
                "safe_source_inventory": safe_sources,
            }
            if filename == "qnd_foundation_prototype_0.1.2.zip":
                expected = parse_manifest(ROOT / "SHA256SUMS_qnd_foundation_0.1.2.txt")
                want = expected.get(filename)
                result["expected_archive_sha256_present"] = bool(want)
                result["expected_archive_sha256_match"] = bool(want and want == raw_hash)
            if filename == "QND_OWNER_ACCESS_0.1.3.zip":
                expected = parse_manifest(ROOT / "SHA256SUMS_QND_OWNER_ACCESS_0.1.3.txt")
                checks = []
                names = [i.filename for i in infos]
                for rel, digest in expected.items():
                    matches = [n for n in names if n == rel or n.endswith("/" + rel)]
                    if len(matches) != 1:
                        checks.append({"path": rel, "status": "MISSING_OR_AMBIGUOUS"})
                        continue
                    # Hash bytes only for comparison; never print contents or per-file hashes.
                    data = zf.read(matches[0])
                    checks.append({"path": rel, "status": "PASS" if hashlib.sha256(data).hexdigest() == digest else "MISMATCH"})
                result["manifest_entries"] = len(checks)
                result["manifest_passed"] = sum(x["status"] == "PASS" for x in checks)
                result["manifest_failed"] = sum(x["status"] == "MISMATCH" for x in checks)
                result["manifest_missing_or_ambiguous"] = sum(x["status"] == "MISSING_OR_AMBIGUOUS" for x in checks)
                result["manifest_failed_paths"] = [x["path"] for x in checks if x["status"] != "PASS"]
            return result
    except Exception as exc:
        return {"file": filename, "present": True, "zip_integrity": "ERROR", "error_type": type(exc).__name__}

def main():
    reports = [inspect_archive(name) for name in ARCHIVES]
    out = {"repository": "ahaggag036/QND-new", "mode": "read-only; no extraction or execution", "archives": reports}
    (ROOT / "qnd-archive-audit-report.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    lines = ["# QND Archive Audit", "", "Read-only inventory. Archives were not extracted or executed.", ""]
    for r in reports:
        if not r.get("present"):
            lines += [f"## {r['file']}", "Not found.", ""]
            continue
        lines += [f"## {r['file']}", f"- ZIP integrity: **{r.get('zip_integrity')}**",
                  f"- Members: {r.get('members')}; uncompressed bytes: {r.get('uncompressed_bytes')}",
                  f"- Unsafe paths: {len(r.get('unsafe_paths', []))}; oversized: {r.get('over_1gib')}",
                  f"- Sensitive-named entries (names only): {len(r.get('sensitive_named_members', []))}"]
        if "expected_archive_sha256_match" in r:
            lines.append(f"- Published archive SHA-256 matches manifest: **{r['expected_archive_sha256_match']}**")
        if "manifest_entries" in r:
            lines.append(f"- Internal file hashes: {r['manifest_passed']}/{r['manifest_entries']} pass; {r['manifest_failed']} mismatch; {r['manifest_missing_or_ambiguous']} missing/ambiguous")
        lines += ["", "Safe source/document paths:"]
        lines += [f"- `{p}`" for p in r.get("safe_source_inventory", [])]
        lines += [""]
    (ROOT / "qnd-archive-audit-report.md").write_text("\\n".join(lines), encoding="utf-8")
    print(json.dumps({"archives_present": sum(bool(r.get("present")) for r in reports),
                      "zip_integrity_pass": sum(r.get("zip_integrity") == "PASS" for r in reports),
                      "sensitive_named_entries": {r["file"]: len(r.get("sensitive_named_members", [])) for r in reports if r.get("present")},
                      "foundation_archive_hash_match": next((r.get("expected_archive_sha256_match") for r in reports if r["file"] == "qnd_foundation_prototype_0.1.2.zip"), None),
                      "owner_manifest": next(({k:r.get(k) for k in ("manifest_entries","manifest_passed","manifest_failed","manifest_missing_or_ambiguous")} for r in reports if r["file"] == "QND_OWNER_ACCESS_0.1.3.zip"), None)}, indent=2))
    if any(r.get("zip_integrity") != "PASS" for r in reports if r.get("present")):
        raise SystemExit(1)
    if any(r.get("unsafe_paths") or r.get("over_1gib") for r in reports if r.get("present")):
        raise SystemExit(2)

if __name__ == "__main__":
    main()
