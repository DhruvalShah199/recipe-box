"""Move recipes added in the app into the shared collection.

usage: python3 import_backup.py recipe-box-backup-DATE.json && python3 build.py
Only recipes are read; favourites and notes in the backup stay private.
"""
import json, os, re, sys
b = json.load(open(sys.argv[1], encoding="utf-8"))
if b.get("app") != "recipe-box": sys.exit("not a Recipe Box backup")
for r in b["mine"]:
    if not re.fullmatch(r"[\w-]+", r["id"]): sys.exit(f"odd recipe id: {r['id']!r}")
    p = f"recipes/{r['id']}.json"
    print("updated" if os.path.exists(p) else "added", r["title"])
    json.dump(r, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
