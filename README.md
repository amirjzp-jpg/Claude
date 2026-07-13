# Scrapling

Setup for running [Scrapling](https://github.com/D4Vinci/Scrapling) — an
undetectable web scraping library for Python.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
scrapling install   # installs Playwright/Camoufox browser dependencies
```

## Usage

```bash
source .venv/bin/activate
python example.py https://example.com
```

Or interactively:

```bash
source .venv/bin/activate
scrapling shell
```

```python
from scrapling.fetchers import Fetcher, StealthyFetcher, DynamicFetcher

# Fast HTTP fetch (curl_cffi with browser TLS/header impersonation)
page = Fetcher.get("https://example.com")

# Full browser fetch with anti-bot evasion (Camoufox-based)
page = StealthyFetcher.fetch("https://example.com")

# Full browser fetch via Playwright/Patchright
page = DynamicFetcher.fetch("https://example.com", headless=True)

print(page.status)
print(page.css_first("title::text"))
```

## Bright Data MCP server

This repo ships a project-scoped MCP config (`.mcp.json`) that connects Claude
Code to the [Bright Data MCP server](https://github.com/brightdata/brightdata-mcp)
over SSE. The API token is read from the `BRIGHTDATA_API_TOKEN` environment
variable so it never gets committed:

```bash
export BRIGHTDATA_API_TOKEN=<your-api-token>
```

With that set, Claude Code picks up the server automatically when you open
this project (approve the project MCP config when prompted). To install it
user-wide instead of per-project:

```bash
claude mcp add --transport sse --scope user brightdata "https://mcp.brightdata.com/sse?token=<your-api-token>"
```

Verify with `claude mcp list`.

## Notes

`scrapling[all]` pulls in the `fetchers`, `ai`, and `shell` extras (Playwright,
Patchright, curl_cffi, the MCP server, and the interactive shell). Browser
binaries are installed separately via `scrapling install`.
