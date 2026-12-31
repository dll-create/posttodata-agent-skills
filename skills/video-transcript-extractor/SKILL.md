---
name: video-transcript-extractor
description: Retrieve available YouTube and TikTok captions with timestamps using PostToData MCP or REST ($0.006/call) without cookies, browser automation, or IP bans.
---

# YouTube & TikTok Transcript Extractor

## Procedure

1. Collect up to 5 public YouTube or TikTok video URLs or numeric IDs (keep long IDs as strings).
2. Preview the cost with `dry_run=1` (free, no key needed) before running a batch.
3. Call `get_transcript` (MCP) or `GET https://posttodata.com/v1/{youtube|tiktok}/transcript?id=...&max_price_usd=0.006`.
4. Preserve segment start timestamps and the canonical watch URL for every quoted line.
5. Note that this retrieves existing available caption tracks—if a video has no captions, report it explicitly rather than guessing; failed calls cost `$0`.
