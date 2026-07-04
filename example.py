"""Minimal Scrapling smoke test.

Run with:
    source .venv/bin/activate
    python example.py [URL]
"""

import sys

from scrapling.fetchers import Fetcher


def main() -> None:
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    page = Fetcher.get(url)
    print("Status:", page.status)
    title = page.css_first("title::text")
    print("Title:", title)


if __name__ == "__main__":
    main()
