# recipe-box

A searchable recipe collection that works on any phone or computer, online or offline.

- **Search** by name, by phrases like "easy 30-minute recipe" or "4 ingredient chicken recipe", or by the ingredients you have.
- **Install on iPhone:** open the site in Safari, tap Share, then Add to Home Screen.
- **Add recipes** in the app by pasting text. They stay on that device until the owner adds them here.

## How it is stored

| Path | What it is |
|---|---|
| `recipes/` | One plain-text JSON file per recipe. This is the collection. |
| `template.html` | The app. |
| `docs/` | The finished website, served by GitHub Pages. Do not edit `docs/index.html` by hand. |

After changing a recipe or the app, run `python3 build.py`. To bring in recipes added in the app, run `python3 import_backup.py BACKUP_FILE` first. Only Python is needed, and any web host can serve `docs/`.

Recipes are written up in our own words, with credit and a link to each original creator.
