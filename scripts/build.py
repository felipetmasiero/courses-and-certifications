#!/usr/bin/env python3
"""Regenerates README tables, per-credential pages and credentials/INDEX.json.

Each folder in credentials/ holds a credential.json plus the original files.
The script validates metadata, computes SHA-256 hashes and rewrites the
generated sections. Standard library only.

    python scripts/build.py          # rebuild
    python scripts/build.py --check  # fail if anything is out of date (CI)
"""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CRED_DIR = ROOT / "credentials"
README = ROOT / "README.md"
MARK = {"creds": ("<!-- CREDENTIALS:START -->", "<!-- CREDENTIALS:END -->"),
        "skills": ("<!-- SKILLS:START -->", "<!-- SKILLS:END -->")}
REQUIRED = ["title", "issuer", "type", "issued", "files"]
TYPES = {"badge", "certificate", "diploma"}
IMG = (".png", ".jpg", ".jpeg", ".svg")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load():
    items, errors = [], []
    for meta_path in sorted(CRED_DIR.glob("*/credential.json")):
        folder = meta_path.parent
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        for key in REQUIRED:
            if not meta.get(key):
                errors.append(f"{folder.name}: missing '{key}'")
        if meta.get("type") not in TYPES:
            errors.append(f"{folder.name}: type must be one of {sorted(TYPES)}")
        meta["sha256"] = {}
        for name in meta.get("files", []):
            f = folder / name
            if f.exists():
                meta["sha256"][name] = sha256(f)
            else:
                errors.append(f"{folder.name}: file not found: {name}")
        meta["id"] = folder.name
        items.append(meta)
    items.sort(key=lambda m: m.get("issued", ""), reverse=True)
    return items, errors


def thumb(m, prefix):
    files = m["files"]
    pick = next((f for f in files if f.startswith("thumb.")), None) or \
           next((f for f in files if f.lower().endswith(IMG)), None)
    return f"![{m['title']}]({prefix}{pick})" if pick else ""


def verify_link(m):
    return f"[Verify]({m['verify_url']})" if m.get("verify_url") else "Pending"


def render_table(items):
    head = ["| | Credential | Issuer | Type | Issued | Valid until | Verification |",
            "|:-:|---|---|---|---|---|---|"]
    rows = [f"| {thumb(m, f'credentials/{m['id']}/')} | [**{m['title']}**](credentials/{m['id']}) "
            f"| {m['issuer']} | {m['type'].title()} | {m['issued']} "
            f"| {m.get('expires') or 'No expiry'} | {verify_link(m)} |" for m in items]
    return "\n".join(head + rows)


def render_skills(items):
    skills = sorted({s for m in items for s in m.get("skills", [])}, key=str.lower)
    return " · ".join(f"`{s}`" for s in skills) if skills else "_Skills will appear here as credentials are added._"


def render_detail(m):
    rows = [("Issuer", m["issuer"]), ("Recipient", m.get("recipient")),
            ("Type", m["type"].title()), ("Category", m.get("category")),
            ("Issued", m["issued"]), ("Valid until", m.get("expires") or "No expiry"),
            ("Credential ID", f"`{m['credential_id']}`" if m.get("credential_id") else None),
            ("Issued via", m.get("platform")),
            ("Verification", f"[{m['verify_url']}]({m['verify_url']})" if m.get("verify_url") else "Pending")]
    out = [f"# {m['title']} · {m['issuer']}", "", f"![{m['title']}]({next(f for f in m['files'] if f.startswith('badge') or f.lower().endswith(IMG))})", ""]
    if m.get("description"):
        out += [m["description"], ""]
    out += ["| | |", "|---|---|"] + [f"| **{k}** | {v} |" for k, v in rows if v]
    if m.get("criteria"):
        out += ["", "## Earning criteria", "", m["criteria"]]
    if m.get("skills"):
        out += ["", "## Skills", ""] + [f"- {s}" for s in m["skills"]]
    out += ["", "## File integrity (SHA-256)", "", "```"] + \
           [f"{h}  {n}" for n, h in m["sha256"].items()] + ["```",
           "", "Check locally with `shasum -a 256 <file>`.", "",
           "[← Back to all credentials](../../README.md)", ""]
    return "\n".join(out)


def replace(text, key, body):
    s, e = MARK[key]
    if s not in text or e not in text:
        sys.exit(f"README marker missing: {s}")
    head, rest = text.split(s, 1)
    _, tail = rest.split(e, 1)
    return f"{head}{s}\n{body}\n{e}{tail}"


def main():
    check = "--check" in sys.argv
    items, errors = load()
    if errors:
        sys.exit("\n".join(errors))

    outputs = {CRED_DIR / "INDEX.json": json.dumps(items, indent=2, ensure_ascii=False) + "\n"}
    for m in items:
        outputs[CRED_DIR / m["id"] / "README.md"] = render_detail(m)
    readme = README.read_text(encoding="utf-8")
    readme = replace(readme, "creds", render_table(items) + f"\n\n**{len(items)} credential{'' if len(items) == 1 else 's'}**")
    readme = replace(readme, "skills", render_skills(items))
    outputs[README] = readme

    stale = [p for p, c in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != c]
    if check:
        if stale:
            sys.exit("Out of date: " + ", ".join(str(p.relative_to(ROOT)) for p in stale) + "\nRun: python scripts/build.py")
        print("OK"); return
    for p, c in outputs.items():
        p.write_text(c, encoding="utf-8")
    print(f"Built {len(items)} credential(s).")


if __name__ == "__main__":
    main()
