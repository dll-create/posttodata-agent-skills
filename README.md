# PostToData Agent Skills & MCP Examples

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-dll-create-posttodata-agent-skills-e780673a/badge.svg)](https://www.tensorblock.co/mcp/servers/github-dll-create-posttodata-agent-skills-e780673a)

> **Read-only social media data API & Streamable HTTP MCP server for AI agents across 20 live platforms — pay per successful call from `$0.001`, zero social cookies, hard per-call budget ceilings (`max_price_usd`).**

- **Website**: https://posttodata.com/
- **MCP Endpoint (Streamable HTTP + OAuth)**: `https://posttodata.com/mcp`
- **REST Base URL**: `https://posttodata.com/v1/{platform}/{action}`
- **Machine-Readable Discovery**: [`/llms.txt`](https://posttodata.com/llms.txt) · [`/openapi.json`](https://posttodata.com/openapi.json) · [`/prices.json`](https://posttodata.com/prices.json) · [`/.well-known/mcp.json`](https://posttodata.com/.well-known/mcp.json) · [`/.well-known/agent-card.json`](https://posttodata.com/.well-known/agent-card.json)

---

## Why PostToData for AI Agents?

- **One unified schema across 20 live platforms**: Reddit, X (Twitter), Hacker News, Bluesky, YouTube (including captions/transcripts), TikTok (including captions), Instagram, Threads, Facebook, Pinterest, LinkedIn, Telegram, Xiaohongshu (RedNote), Douyin, Bilibili, Weibo, Zhihu, Kuaishou, WeChat, plus **Meta Ad Library** and **Google Ads Transparency**.
- **Zero cookies, zero platform accounts**: Read public posts, comments, profiles, captions, and public ad creatives without risking personal logins or residential proxies.
- **Pay-per-successful-call USD billing**: No `$100/mo` Twitter subscriptions or expiring credit bundles. Failed calls, timeouts, `404 not_found`, and `412 price_limit_exceeded` cost `$0`.
- **Hard spending guardrails for autonomous agents**: Pass `max_price_usd` (REST or MCP) or `X-Max-Price` (HTTP header) to fail closed with HTTP `412` before any upstream request or balance debit. Use `dry_run=1` for free live price previews.
- **LLM-optimized Markdown output**: Pass `format=markdown` to shrink context usage dramatically while preserving verifiable source URLs.

---

## Quick Connect (MCP)

### Claude.ai & ChatGPT (OAuth — No Key Needed)
Add `https://posttodata.com/mcp` as a custom remote MCP connector and sign in with Google OAuth.

### Claude Code
```bash
claude mcp add --scope user --transport http posttodata https://posttodata.com/mcp \
  --header "Authorization: Bearer $POSTTODATA_API_KEY"
```

### Cursor (`~/.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "posttodata": {
      "url": "https://posttodata.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:POSTTODATA_API_KEY}"
      }
    }
  }
}
```

### Codex (`~/.codex/config.toml`)
```toml
[mcp_servers.posttodata]
url = "https://posttodata.com/mcp"
bearer_token_env_var = "POSTTODATA_API_KEY"
```

### Google Antigravity
```bash
agy mcp add --header "Authorization: Bearer $POSTTODATA_API_KEY" posttodata https://posttodata.com/mcp
```

---

## Install Agent Skills

```bash
npx skills add dll-create/posttodata-agent-skills
```

Included MIT-licensed skills in [`skills/`](./skills):

| Skill | Use Case | Typical Cost |
| --- | --- | --- |
| [`posttodata-social-research`](./skills/posttodata-social-research/SKILL.md) | Unified multi-platform social listening with `max_price_usd` caps & mandatory source citations | `$0.001–$0.006` / call |
| [`pain-point-scanner`](./skills/pain-point-scanner/SKILL.md) | Cross-platform Reddit + X + Hacker News customer pain-point & buying-intent scan | `$0.007` / 3-platform scan |
| [`video-transcript-extractor`](./skills/video-transcript-extractor/SKILL.md) | Bounded YouTube & TikTok caption retrieval with timestamps (no cookies or bot blocks) | `$0.006` / video |
| [`ad-library-research`](./skills/ad-library-research/SKILL.md) | Public Meta Ad Library (brand name) & Google Ads Transparency (company domain) creative brief | `$0.006` / lookup |

---

## Free Price Preview (`dry_run=1`, No API Key Required)

```bash
# Preview exact USD cost without spending credit or sending an API key
curl --get "https://posttodata.com/v1/reddit/search" \
  --data-urlencode "query=twitter api alternative" \
  --data-urlencode "limit=10" \
  --data-urlencode "max_price_usd=0.003" \
  --data-urlencode "dry_run=1"
```

See [`examples/pain_point_scan.sh`](./examples/pain_point_scan.sh) and [`examples/pain_point_scan.py`](./examples/pain_point_scan.py) for complete zero-dependency runnable examples.

---

## Transparent Per-Call Pricing Highlights

| Platform Group | Starting Price (USD / HTTP 200) | Notes |
| --- | --- | --- |
| Hacker News, Bluesky | `$0.001` | Search, posts, comments, profiles |
| Reddit, X (Twitter), LinkedIn, Zhihu | `$0.003` | No Reddit OAuth or `$100/mo` X tier required |
| YouTube, TikTok, Instagram, Threads, Facebook, Pinterest, Xiaohongshu, Douyin, Meta Ads, Google Ads | `$0.006` | Includes available YouTube/TikTok captions & public ad libraries |

Check live action-level pricing anytime at https://posttodata.com/prices.json or estimate a workflow with the free [API Cost Calculator](https://posttodata.com/en/guides/api-cost-calculator).

## License

MIT — see [LICENSE](./LICENSE).
