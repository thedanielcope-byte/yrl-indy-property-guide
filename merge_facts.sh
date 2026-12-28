#!/bin/bash
# Apply only the fact changes from communities.json (vs $1) to generated pages, leaving everything else as it is live.
# Run after editing communities.json and committing: ./merge_facts.sh <commit before the edit>. Then review git diff:
# where both sides changed, the new text wins, so check that no "Reviewed ... Updated <month>" line moved.
set -e
BASE=${1:-origin/main}; T=$(mktemp -d); cd "$(dirname "$0")"
[ -z "$(git status --porcelain)" ] || { echo "commit first"; exit 1; }
gen(){ python3 build_neighborhood_roundups.py >/dev/null; mkdir -p $T/$1; for d in best/neighborhoods-in-*; do mkdir -p $T/$1/$d; cp $d/index.html $T/$1/$d/; done; git checkout -q -- .; }
gen new
git show $BASE:communities.json > communities.json; gen old
n=0; for d in best/neighborhoods-in-*; do f=$d/index.html
 if ! cmp -s $T/old/$f $T/new/$f; then git merge-file --theirs $f $T/old/$f $T/new/$f && r=ok || r="CONFLICT"; echo "$r $f"; n=$((n+1)); fi; done
echo "$n pages with fact changes"; git status --short | wc -l
