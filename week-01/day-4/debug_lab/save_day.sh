#!/usr/bin/env bash
git add day.md .gitignore
git commit -q -m "docs(week-01): save day"
git push origin main || exit 1
echo "saved"
