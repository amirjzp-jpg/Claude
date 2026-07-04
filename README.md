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

## Notes

`scrapling[all]` pulls in the `fetchers`, `ai`, and `shell` extras (Playwright,
Patchright, curl_cffi, the MCP server, and the interactive shell). Browser
binaries are installed separately via `scrapling install`.
