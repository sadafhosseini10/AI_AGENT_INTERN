# BUGLOG

1. Secrets were committed: `git add .` staged `.env`. Fix: add only named files.
2. `.venv` was committed: there was no `.gitignore`. Fix: ignore `.env` and `.venv/`.
3. "saved" was printed after a failed push. Fix: `git push origin main || exit 1`.
4. Unclear commit message "update". Fix: use a Conventional Commit message.
