#!/bin/bash
# Copy the published files (no scripts, data or source folders) into ./preview-site for the preview Worker.
# The GA4 id is swapped out in the copy so preview clicks never land in the real Analytics.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; root="$(cd "$here/../.." && pwd)"; out="$here/preview-site"
rm -rf "$out"; mkdir -p "$out"
rsync -a --exclude='.*' --exclude='node_modules' --exclude='/cloudflare' --exclude='/supabase' --exclude='/valuation-tool' \
  --exclude='/data' --exclude='/fresh_posts' --exclude='*.py' --exclude='*.md' --exclude='*.sh' --exclude='*.csv' "$root/" "$out/"
find "$out" -name '*.html' -print0 | xargs -0 perl -pi -e 's/G-SNV86NLT23/G-PREVIEW0000/g'
printf 'User-agent: *\nDisallow: /\n' > "$out/robots.txt"
echo "preview files: $(find "$out" -type f | wc -l | tr -d ' ')"
