#!/usr/bin/env python3
"""Packs art/<category>/ into one file per category, which Flare downloads, and lists them in
index.json. categories.json gives each folder its names and order. A folder that is not listed
there is still packed, under its own name."""
import base64, hashlib, json, pathlib

root = pathlib.Path(__file__).parent
PICTURES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
listed = json.loads((root / "categories.json").read_text())
folders = {p.name for p in (root / "art").iterdir() if p.is_dir()}
known = [c["category"] for c in listed]
listed += [{"category": f, "name": {"en": f.replace("_", " ").capitalize()}} for f in sorted(folders - set(known))]

packs, extras = [], []
for entry in listed:
    folder = root / "art" / entry["category"]
    if not folder.is_dir():
        continue
    files = {}
    for p in sorted(folder.iterdir()):
        if p.suffix == ".svg":
            files[p.stem] = p.read_text()
        elif p.suffix.lower() in PICTURES:
            kind = PICTURES[p.suffix.lower()]
            files[p.stem] = f"data:{kind};base64," + base64.b64encode(p.read_bytes()).decode()
    data = json.dumps({"files": files}, ensure_ascii=False, separators=(",", ":")).encode()
    (root / "packs" / f"{folder.name}.json").write_bytes(data)
    pack = {**entry, "kind": entry.get("kind", "clipart"), "version": hashlib.sha256(data).hexdigest()[:16], "bytes": len(data)}
    # Flare 0.3.0 reads "packs" only, and knows only SVG clipart.
    (packs if pack["kind"] == "clipart" else extras).append(pack)
(root / "index.json").write_text(json.dumps({"format": 1, "packs": packs, "extras": extras}, ensure_ascii=False, indent=1) + "\n")
print(len(packs), "clipart packs,", len(extras), "others")
