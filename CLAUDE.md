# Recipe Box

Public repository, so never commit Instagram exports, videos, comments, saved links or app backups.

- Each recipe is `recipes/<id>.json`; the id is the Instagram post code. Skip ids that already exist.
- Write recipes with `recipe_lib.save(...)`, then run `python3 build.py`. It rewrites `docs/index.html` and rejects malformed recipes.
- Everything is in English. Translate other languages and keep the dish's original name.
- Never invent details. List missing amounts in `gaps`, mark guessed ingredients, and set `time_estimated` unless the creator states the time.
- Reword the steps, credit the creator and link the original.
- `key` is the plain ingredient name used for search and counting. Reuse existing keys. Salt, black pepper, oil and water are not counted.
- When reading Instagram posts: no login, slow pace, and stop at the first rate limit.
