#!/usr/bin/env python3
"""Export only non-sensitive text/source members for offline review; never execute them."""
from __future__ import annotations
import json, re, zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit-source-review"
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
ALLOWED = {".py", ".toml", ".md", ".txt", ".json", ".yml", ".yaml", ".sh", ".bat", ".ps1", ".sql", ".kt", ".kts", ".xml", ".patch"}
MAX_MEMBER = 5 * 1024 * 1024

def safe_path(name):
    normalized = name.replace("\\", "/")
    p = PurePosixPath(normalized)
    return not p.is_absolute() and ".." not in p.parts and bool(p.parts)

def main():
    OUT.mkdir(exist_ok=True)
    report = {"mode": "source/document export only; no code execution", "archives": []}
    for archive in ARCHIVES:
        source = ROOT / archive
        if not source.is_file():
            report["archives"].append({"archive": archive, "status": "MISSING"})
            continue
        dest = OUT / archive.removesuffix(".zip")
        with zipfile.ZipFile(source) as zf:
            bad = zf.testzip()
            if bad:
                raise SystemExit(f"ZIP integrity failure: {archive}")
            copied, skipped, unsafe = [], [], []
            for info in zf.infolist():
                if info.is_dir():
                    continue
                name = info.filename
                if not safe_path(name):
                    unsafe.append(name)
                    continue
                normalized = name.replace("\\", "/")
                if SENSITIVE.search(normalized):
                    skipped.append(name)
                    continue
                if (PurePosixPath(normalized).suffix.lower() not in ALLOWED and not (PurePosixPath(normalized).suffix.lower() == ".zip" and "/tests/fixtures/" in "/" + normalized)) or info.file_size > MAX_MEMBER:
                    skipped.append(name)
                    continue
                target = dest.joinpath(*PurePosixPath(normalized).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(info))
                copied.append(name)
            if unsafe:
                raise SystemExit(f"Unsafe ZIP member path in {archive}")
            report["archives"].append({"archive": archive, "status": "EXPORTED", "copied": len(copied), "skipped": len(skipped), "copied_paths": copied, "skipped_names_only": skipped})
    # Safe root-level project documentation. Explicitly exclude credentials and binaries.
    root_docs = [
        "01_operating_charter.md", "02_runtime_protocol.md", "FOUNDATION_SPEC_AR.md",
        "QND_ANDROID_MILESTONE.md", "QND_MASTER_PLAN.md", "QND_REMOTE_ACCESS_FOUNDATION_0.1_SPEC_AR.md",
        "QND_RESEARCH_REGISTER_v0.1.md", "QND_SECURITY_AUDIT_0.1.3_AR.md",
        "RELEASE_VERIFICATION_qnd_foundation_0.1.2.txt", "SHA256SUMS_QND_OWNER_ACCESS_0.1.3.txt",
        "SHA256SUMS_qnd_foundation_0.1.2.txt", "QND_OWNER_ACCESS_0.1.3.post1_TERMUX_GUIDE_FIX.patch",
    ]
    root_out = OUT / "repository-documents"
    root_out.mkdir(exist_ok=True)
    for name in root_docs:
        p = ROOT / name
        if p.is_file():
            (root_out / name).write_bytes(p.read_bytes())
    (OUT / "EXPORT_REPORT.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"archives_exported": sum(x["status"] == "EXPORTED" for x in report["archives"]),
                      "files_copied": sum(x.get("copied", 0) for x in report["archives"]),
                      "sensitive_or_nontext_files_skipped": sum(x.get("skipped", 0) for x in report["archives"]),
                      "root_docs_copied": sum(1 for n in root_docs if (ROOT/n).is_file()),
                      "mode": report["mode"]}, indent=2))

if __name__ == "__main__":
    main()
