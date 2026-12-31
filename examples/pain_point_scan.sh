#!/usr/bin/env bash
set -euo pipefail

QUERY="${1:-twitter api alternative}"

echo "=== 1. Free dry_run=1 price quotes (no API key required) ==="
for pair in "reddit:0.003" "x:0.003" "hackernews:0.001"; do
  platform="${pair%%:*}"
  cap="${pair##*:}"
  echo "--- ${platform} (cap \$${cap}) ---"
  curl -fsS --get "https://posttodata.com/v1/${platform}/search" \
    --data-urlencode "query=${QUERY}" \
    --data-urlencode "limit=5" \
    --data-urlencode "max_price_usd=${cap}" \
    --data-urlencode "dry_run=1"
  echo ""
done

if [ -z "${POSTTODATA_API_KEY:-}" ]; then
  echo "Set POSTTODATA_API_KEY to execute live calls (total cap: \$0.007)."
  exit 0
fi

echo "=== 2. Live 3-platform pain-point scan (Markdown output) ==="
for pair in "reddit:0.003" "x:0.003" "hackernews:0.001"; do
  platform="${pair%%:*}"
  cap="${pair##*:}"
  echo "### ${platform}"
  curl -fsS --get "https://posttodata.com/v1/${platform}/search" \
    -H "Authorization: Bearer ${POSTTODATA_API_KEY}" \
    --data-urlencode "query=${QUERY}" \
    --data-urlencode "limit=5" \
    --data-urlencode "format=markdown" \
    --data-urlencode "max_price_usd=${cap}"
  echo ""
done
