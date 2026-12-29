"""Small helper for writing recipe files. Ingredient line: 'amount | name | key' plus flags: ? optional, ~ guessed."""
import json
def save(id, author, title, ing, steps, utensils, minutes, est, difficulty, cuisine, tags, serves="", gaps=(), sources=("caption",), alt=""):
    out, group = [], ""
    for l in ing.strip().splitlines():
        l = l.strip()
        if l.startswith("#"): group = l[1:].strip(); continue
        flags = l[:2]; l = l.lstrip("?~ ")
        a, n, k = [x.strip() for x in l.split("|")]
        out.append(dict(group=group, amount=a, name=n, key=k, optional="?" in flags, guess="~" in flags))
    json.dump(dict(id=id, url=f"https://www.instagram.com/p/{id}/", author=author, title=title, alt=alt, serves=serves,
        minutes=minutes, time_estimated=est, difficulty=difficulty, cuisine=cuisine, tags=tags, ingredients=out,
        utensils=utensils, steps=[s.strip() for s in steps.strip().splitlines()], sources=list(sources), gaps=list(gaps)),
        open(f"recipes/{id}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
