# Troubleshooting log

For each problem: what I saw, what I checked, the root cause, the fix.

## Tests used the wrong Python

- **What I saw:** My prompt showed `(.venv)`, but the `platform` line in the pytest output showed my laptop's main Python.
- **What I checked:** I looked at the path saved in `.venv/Scripts/activate`. It still pointed to `app\.venv`, which no longer existed.
- **Root cause:** I created `.venv` inside `app/` and then moved it. A virtual environment saves its own path, so it stops working properly after a move.
- **Fix:** I deleted `.venv`, created it again in the project folder and reinstalled the libraries. `python -c "import sys; print(sys.executable)"` now shows the `.venv` path.