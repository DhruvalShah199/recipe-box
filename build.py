"""recipes/*.json + template.html -> docs/index.html (the whole app in one file). Fails on malformed recipes."""
import glob, json, os, sys
rs = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("recipes/*.json"))]
need = "id url author title minutes time_estimated difficulty cuisine tags ingredients utensils steps sources gaps".split()
bad = [(r.get("id"), k) for r in rs for k in need if k not in r] + \
      [(r["id"], i) for r in rs for i in r.get("ingredients", []) if not i.get("key") or not i.get("name")]
if bad: sys.exit(f"bad recipes: {bad}")
html = open("template.html", encoding="utf-8").read().replace("/*DATA*/", json.dumps(rs, ensure_ascii=False).replace("<", "\\u003c"))
os.makedirs("docs", exist_ok=True)
open("docs/index.html", "w", encoding="utf-8").write(html)
print(len(rs), "recipes built")
