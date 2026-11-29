#!/bin/bash
# Rebuilds the demo repo as it stands at the END of Block A (ready to start Block B).
# Safe to run any number of times: it deletes and recreates ONLY the git-basics-demo folder.
set -euo pipefail

DEMO="${DEMO:-$HOME/Desktop/Projects/programming/git-basics-demo}"
case "$DEMO" in
  */git-basics-demo) ;;
  *) echo "Refusing to delete '$DEMO': the folder must be called git-basics-demo"; exit 1 ;;
esac

rm -rf "$DEMO"
mkdir -p "$DEMO"
cd "$DEMO"

git init -q -b main
git config user.name  "$(git config --global user.name  || echo Demo)"
git config user.email "$(git config --global user.email || echo demo@example.com)"

cat > pancakes.md <<'RECIPE'
# Pancakes
Serves: 4

## Ingredients
- 200g flour
- 2 eggs
- 300ml milk
- Pinch of salt

## Method
1. Whisk everything into a smooth batter.
2. Rest for 10 minutes.
3. Cook in a hot pan, about 1 minute each side.
RECIPE

git add pancakes.md
git commit -q -m "Add pancake recipe"
perl -pi -e 's/2 eggs/3 eggs/' pancakes.md
git commit -q -am "Use 3 eggs"

echo "Ready for Block B."
echo "Now run:  cd \"$DEMO\""
