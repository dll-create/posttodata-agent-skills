#!/usr/bin/env python3
"""Zero-dependency Reddit + X + Hacker News pain-point scanner using PostToData REST API.

Usage:
  # Free dry-run price quote (no key needed):
  python3 examples/pain_point_scan.py "youtube transcript api"

  # Live scan ($0.007 total with max_price_usd spending guards):
  POSTTODATA_API_KEY=ptd_... python3 examples/pain_point_scan.py "youtube transcript api" --live
"""

import json
import os
import sys
import urllib.parse
import urllib.request

BASE = "https://posttodata.com/v1"
PLATFORMS = [("reddit", "0.003"), ("x", "0.003"), ("hackernews", "0.001")]


def fetch(platform: str, query: str, max_price: str, live: bool, api_key: str) -> dict:
    params = {
        "query": query,
        "limit": "5",
        "format": "compact",
        "max_price_usd": max_price,
    }
    if not live:
        params["dry_run"] = "1"
    url = f"{BASE}/{platform}/search?{urllib.parse.urlencode(params)}"
    headers = {"User-Agent": "posttodata-agent-skills/1.0"}
    if live:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    args = sys.argv[1:]
    live = "--live" in args
    query = next((a for a in args if not a.startswith("--")), "twitter api alternative")
    api_key = os.environ.get("POSTTODATA_API_KEY", "").strip()
    if live and not api_key:
        raise SystemExit("POSTTODATA_API_KEY is required when using --live")

    for platform, cap in PLATFORMS:
        data = fetch(platform, query, cap, live, api_key)
        billing = (data.get("meta") or {}).get("billing") or {}
        items = ((data.get("data") or {}).get("items")) or []
        print(f"\n=== {platform.upper()} (cap=${cap}, billing={billing}) ===")
        if not live:
            print(json.dumps(data, indent=2, ensure_ascii=False)[:400])
            continue
        for item in items:
            title = item.get("title") or (item.get("text") or "")[:90].replace("\n", " ")
            print(f"- {title}\n  {item.get('url')}")


if __name__ == "__main__":
    main()
