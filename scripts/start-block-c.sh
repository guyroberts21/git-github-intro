#!/bin/bash
# Rebuilds the demo repo as it stands at the END of Block B (ready to start Block C).
# Safe to run any number of times: it deletes and recreates ONLY the git-basics-demo folder.
# Reminder: if you already created the GitHub repo on camera, delete it (Settings > Danger zone)
# or use a new name before you record Block C again.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
"$HERE/start-block-b.sh" >/dev/null

DEMO="${DEMO:-$HOME/Desktop/Projects/programming/git-basics-demo}"
cd "$DEMO"

git switch -q -c add-toppings
cat >> pancakes.md <<'TOPPINGS'

## Toppings
- Lemon
- Sugar
TOPPINGS
git commit -q -am "Add toppings"
git switch -q main
git merge -q --no-ff add-toppings -m "Merge add-toppings"
git branch -q -d add-toppings

perl -pi -e 's/3 eggs/156 eggs/' pancakes.md
git commit -q -am "Oops"
git revert --no-edit HEAD >/dev/null

echo "Ready for Block C."
echo "Now run:  cd \"$DEMO\""
