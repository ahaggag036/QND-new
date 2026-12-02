#!/usr/bin/env python3
"""Read-only inventory and integrity checks for QND release archives."""
from __future__ import annotations
import hashlib, json, re, zipfile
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
SENSITIVE = re.compile(r"(credential|secret|token|signing|private.?key|runtime\.sqlite|\.sqlite3?$|\.db$|(^|/)\.env|secure_artifact_pointers)", re.I)
SAFE_EXT = {".py", ".toml", ".md", ".txt", ".json", ".yml", ".yaml", ".sh", ".bat", ".ps1", ".sql", ".kt", ".kts", ".xml", ".patch"}
MAX_TOTAL = 1024 * 1024 * 1024

def parse_manifest_text(text: str):
    expected = {}
    for line in text.splitlines():
        m = re.match(r"^([0-9a-fA-F]{64})\s+\*?(.+?)\s*$", line)
        if m:
            expected[m.group(2).replace("\\", "/")] = m.group(1).lower()
    return expected

def parse_manifest_file(path: Path):
    return parse_manifest_text(path.read_text(encoding="utf-8", errors="replace")) if path.exists() else {}

def verify_entries(zf: zipfile.ZipFile, expected: dict[str, str]):
    names = [i.filename.replace("\\", "/") for i in zf.infolist()]
    checks = []
    for rel, digest in expected.items():
        rel = rel.replace("\\\\", "/")
        while rel.startswith("./"):
            rel = rel[2:]
        matches = [n for n in names if n == rel or n.endswith("/" + rel)]
        if len(matches) != 1:
            checks.append({"path": rel, "status": "MISSING_OR_AMBIGUOUS"})
            continue
        data = zf.read(matches[0])
        checks.append({"path": rel, "status": "PASS" if hashlib.sha256(data).hexdigest() == digest else "MISMATCH"})
    return {
        "entries": len(checks),
        "passed": sum(x["status"] == "PASS" for x in checks),
        "failed": sum(x["status"] == "MISMATCH" for x in checks),
        "missing_or_ambiguous": sum(x["status"] == "MISSING_OR_AMBIGUOUS" for x in checks),
        "failed_paths": [x["path"] for x in checks if x["status"] != "PASS"],
    }

def safe_name(name: str):
    normalized = name.replace("\\", "/")
    p = PurePosixPath(normalized)
    return not p.is_absolute() and ".." not in p.parts

def member_text(zf: zipfile.ZipFile, suffix: str):
    matches = [n for n in zf.namelist() if n.replace("\\", "/").endswith("/" + suffix) or n == suffix]
    if len(matches) != 1:
        return None
    return zf.read(matches[0]).decode("utf-8", errors="replace")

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
            sensitive = [i.filename for i in infos if SENSITIVE.search(i.filename.replace("\\", "/"))]
            safe_sources = sorted(i.filename for i in infos if not SENSITIVE.search(i.filename.replace("\\", "/")) and PurePosixPath(i.filename.replace("\\", "/")).suffix.lower() in SAFE_EXT)
            result = {
                "file": filename, "present": True, "archive_bytes": path.stat().st_size,
                "archive_sha256": raw_hash, "members": len(infos), "uncompressed_bytes": total,
                "zip_integrity": "PASS" if bad_member is None else "FAIL",
                "bad_member": bad_member, "unsafe_paths": unsafe, "over_1gib": total > MAX_TOTAL,
                "sensitive_named_members": sensitive, "safe_source_inventory": safe_sources,
            }
            if filename == "qnd_foundation_prototype_0.1.2.zip":
                expected = parse_manifest_file(ROOT / "SHA256SUMS_qnd_foundation_0.1.2.txt")
                want = expected.get(filename)
                result["published_archive_sha256_match"] = bool(want and want == raw_hash)
            if filename == "QND_OWNER_ACCESS_0.1.3.zip":
                expected = parse_manifest_file(ROOT / "SHA256SUMS_QND_OWNER_ACCESS_0.1.3.txt")
                result["internal_file_manifest"] = verify_entries(zf, expected)
            if filename == "QND_OWNER_ACCESS_0.1.3_AIMLAPI_PATCH.zip":
                text = member_text(zf, "AIMLAPI_SHA256SUMS.txt")
                result["aimlapi_patch_manifest"] = verify_entries(zf, parse_manifest_text(text or ""))
            if filename == "QND_MASTER_LIBRARY_v1.1_2026-11-26.zip":
                text = member_text(zf, "SHA256SUMS_LIBRARY.txt")
                result["master_library_manifest"] = verify_entries(zf, parse_manifest_text(text or ""))
            if filename == "NQD_UCS_v0.1_bootstrap.zip":
                text = member_text(zf, "manifest.json")
                try:
                    manifest = json.loads(text or "{}")
                    result["nqd_ucs_manifest"] = verify_entries(zf, manifest.get("files", {}))
                except Exception:
                    result["nqd_ucs_manifest"] = {"error": "invalid_manifest"}
            if filename == "PAOOOO_WT_GATE1_BOOTSTRAP_0.1.zip":
                text = member_text(zf, "SHA256SUMS.txt")
                result["paoooo_manifest"] = verify_entries(zf, parse_manifest_text(text or ""))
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
        for key in ("internal_file_manifest", "aimlapi_patch_manifest", "master_library_manifest", "nqd_ucs_manifest", "paoooo_manifest"):
            if key in r:
                m = r[key]
                lines.append(f"- {key}: {m.get('passed',0)}/{m.get('entries',0)} pass; {m.get('failed',0)} mismatch; {m.get('missing_or_ambiguous',0)} missing/ambiguous")
        if "published_archive_sha256_match" in r:
            lines.append(f"- Published archive SHA-256 matches manifest: **{r['published_archive_sha256_match']}**")
        lines += ["", "Safe source/document paths:"]
        lines += [f"- {p}" for p in r.get("safe_source_inventory", [])]
        lines += [""]
    (ROOT / "qnd-archive-audit-report.md").write_text("\n".join(lines), encoding="utf-8")
    summary = {"archives_present": sum(bool(r.get("present")) for r in reports),
               "zip_integrity_pass": sum(r.get("zip_integrity") == "PASS" for r in reports),
               "sensitive_named_entries": {r["file"]: len(r.get("sensitive_named_members", [])) for r in reports if r.get("present")},
               "manifests": {r["file"]: {k:v for k,v in r.items() if k.endswith("_manifest")} for r in reports if any(k.endswith("_manifest") for k in r)},
               "foundation_archive_hash_match": next((r.get("published_archive_sha256_match") for r in reports if r["file"] == "qnd_foundation_prototype_0.1.2.zip"), None)}
    print(json.dumps(summary, indent=2))
    if any(r.get("zip_integrity") != "PASS" for r in reports if r.get("present")):
        raise SystemExit(1)
    if any(r.get("unsafe_paths") or r.get("over_1gib") for r in reports if r.get("present")):
        raise SystemExit(2)

if __name__ == "__main__":
    main()
