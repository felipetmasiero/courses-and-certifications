#!/usr/bin/env python3
"""Regenerates the README credential table and credentials/INDEX.json.

Each folder in credentials/ holds a credential.json plus the original files
(badge PNG, certificate PDF, screenshots). The script:
  * validates the metadata,
  * computes a SHA-256 hash of every file (tamper evidence),
  * rewrites the section of README.md between the CREDENTIALS markers.

Usage:
    python scripts/build.py          # rebuild
    python scripts/build.py --check  # fail if anything is out of date (CI)
"""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CRED_DIR = ROOT / "credentials"
README = ROOT / "README.md"
START, END = "<!-- CREDENTIALS:START -->", "<!-- CREDENTIALS:END -->"
REQUIRED = ["title", "issuer", "type", "issued", "files"]
ICON = {"badge": "🏅", "certificate": "📜", "diploma": "🎓"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def load():
    items, errors = [], []
    for meta_path in sorted(CRED_DIR.glob("*/credential.json")):
        folder = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        for key in REQUIRED:
            if not meta.get(key):
                errors.append(f"{folder.name}: missing '{key}'")
        hashes = {}
        for name in meta.get("files", []):
            f = folder / name
            if f.exists():
                hashes[name] = sha256(f)
            else:
                errors.append(f"{folder.name}: file not found: {name}")
        meta["id"] = folder.name
        meta["sha256"] = hashes
        items.append(meta)
    items.sort(key=lambda m: m.get("issued", ""), reverse=True)
    return items, errors


def row(m):
    icon = ICON.get(m["type"], "🏅")
    img = next((f for f in m["files"] if f.lower().endswith((".png", ".jpg", ".jpeg", ".svg"))), None)
    thumb = f'<img src="credentials/{m["id"]}/{img}" width="72" alt="{m["title"]}">' if img else icon
    url = m.get("verify_url")
    verify = f"[✅ Verify]({url})" if url else "⏳ link pending"
    cid = f'`{m["credential_id"]}`' if m.get("credential_id") else "—"
    return (f'| {thumb} | **{m["title"]}**<br>{m["issuer"]} | {icon} {m["type"].title()} '
            f'| {m["issued"]} | {cid} | {verify} | [Details](credentials/{m["id"]}) |')


def render(items):
    out = ["| | Credential | Type | Issued | ID | Verification | Files |",
           "|---|---|---|---|---|---|---|"]
    out += [row(m) for m in items]
    out.append("")
    out.append(f"**Total: {len(items)}** · Last build: see commit history.")
    return "\n".join(out)


def main():
    check = "--check" in sys.argv
    items, errors = load()
    if errors:
        print("\n".join(errors)); sys.exit(1)

    index = json.dumps(items, indent=2, ensure_ascii=False) + "\n"
    readme = README.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        print("README markers not found"); sys.exit(1)
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    new_readme = f"{head}{START}\n{render(items)}\n{END}{tail}"

    index_path = CRED_DIR / "INDEX.json"
    if check:
        stale = (not index_path.exists() or index_path.read_text(encoding="utf-8") != index
                 or new_readme != readme)
        if stale:
            print("Out of date. Run: python scripts/build.py"); sys.exit(1)
        print("OK"); return
    index_path.write_text(index, encoding="utf-8")
    README.write_text(new_readme, encoding="utf-8")
    print(f"Built {len(items)} credential(s).")


if __name__ == "__main__":
    main()
