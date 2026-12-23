#!/usr/bin/env python3
"""Packs art/<category>/*.svg into one file per category, which Flare downloads."""
import hashlib, json, pathlib

root = pathlib.Path(__file__).parent
index = []
for folder in sorted(p for p in (root / "art").iterdir() if p.is_dir()):
    files = {p.stem: p.read_text() for p in sorted(folder.glob("*.svg"))}
    data = json.dumps({"files": files}, ensure_ascii=False, separators=(",", ":")).encode()
    (root / "packs" / f"{folder.name}.json").write_bytes(data)
    index.append({"category": folder.name, "version": hashlib.sha256(data).hexdigest()[:16], "bytes": len(data)})
(root / "index.json").write_text(json.dumps({"packs": index}, indent=1) + "\n")
print(len(index), "packs,", sum(p["bytes"] for p in index) // 1024 // 1024, "MB")
