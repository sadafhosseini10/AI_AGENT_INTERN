#!/usr/bin/env bash
src="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
cp "$src/save_day.sh" "$tmp/"
[ -f "$src/.gitignore" ] && cp "$src/.gitignore" "$tmp/"
cd "$tmp" || exit 1
git init -q -b main
git config user.name test
git config user.email test@example.com
echo "save_day.sh" >> .git/info/exclude
echo "today" > day.md
echo "API_KEY=fake" > .env
mkdir .venv && echo x > .venv/pyvenv.cfg
out="$(bash save_day.sh 2>&1)"
code=$?
files="$(git ls-files)"
echo "$out"
echo "tracked files:"
echo "$files"
check() { if eval "$2"; then echo "PASS $1"; else echo "FAIL $1"; fi; }
check ".env not tracked" '! grep -qx ".env" <<<"$files"'
check ".venv not tracked" '! grep -q "^.venv/" <<<"$files"'
check "day.md tracked" 'grep -qx "day.md" <<<"$files"'
check ".gitignore tracked" 'grep -qx ".gitignore" <<<"$files"'
check "no saved after failed push" '! grep -qx "saved" <<<"$out"'
check "non-zero exit" '[ "$code" -ne 0 ]'
rm -rf "$tmp"
