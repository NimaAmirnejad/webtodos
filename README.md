# webtodos

A tiny Streamlit to-do web app — one of my first Python exercises.

- `web.py` — the Streamlit interface (checkbox to complete, text box to add)
- `functions.py` — reads and writes `todos.txt`
- `.devcontainer/` — GitHub Codespaces setup

## Run

```bash
pip install -r requirements.txt
streamlit run web.py
```

`todos.txt` holds your items and is created automatically on first run; it is gitignored because it is personal data, not source code.
