#!/usr/bin/env python3
"""Creates a folder skeleton for a new credential.

    python scripts/new_credential.py "Google" "Intro to Generative AI" --type certificate
"""
import argparse, json, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


p = argparse.ArgumentParser()
p.add_argument("issuer"); p.add_argument("title")
p.add_argument("--type", default="certificate", choices=["badge", "certificate", "diploma"])
a = p.parse_args()

folder = ROOT / "credentials" / f"{slug(a.issuer)}-{slug(a.title)}"
folder.mkdir(parents=True, exist_ok=False)
(folder / "credential.json").write_text(json.dumps({
    "title": a.title, "issuer": a.issuer, "type": a.type, "category": "",
    "issued": "YYYY-MM", "expires": None, "credential_id": None, "verify_url": None,
    "skills": [], "description": "", "files": ["badge.png"]
}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Created {folder}\nNow: copy your files in, edit credential.json, run python scripts/build.py")
