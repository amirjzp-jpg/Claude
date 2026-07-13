# bamipet.com — full site data export (July 2026)

Complete public-data extraction of **bamipet.com** (پت شاپ بامی پت — an Iranian
online pet shop selling dog, cat, bird, and small-animal food and supplies).

Data was collected through the **Bright Data MCP server** (`scrape_as_markdown`),
which was required because the site blocks direct non-residential requests.
Rather than scraping ~1,120 rendered HTML pages, the crawl reads the site's open
**WordPress / WooCommerce Store REST API**, returning the same data as clean
structured JSON. Elementor-built info pages (about, delivery, contact, etc.) have
no REST body, so those were scraped as HTML and de-boilerplated.

## Files

| File | Contents |
|------|----------|
| `bamipet_full.md` | Single human-readable report: summary/stats, full category tree, 520-product catalog table, 427 product descriptions, all 34 blog articles (full text), and 6 info pages. |
| `products.json` | All 520 products: name, permalink, SKU, type, prices (regular/sale/current, IRT), on-sale flag, stock status, rating, review count, category memberships, weight/dimensions, and cleaned description text. |
| `bamipet_products.csv` | Flat spreadsheet catalog of key product fields. |
| `categories.json` | 59-category taxonomy: id, name, slug, parent, product count. |
| `blog_posts_index.json` | Blog post index (title, slug, link, date, categories, tags). |
| `blog_posts_content.json` | Full blog article body text keyed by post id (34/35 captured). |

## Snapshot summary

- **520 products** — 172 in stock, 348 out of stock, 102 on sale.
- Prices in **IRT (Toman)**: min 45,000 · median ~375,000 · max 15,400,000.
- Catalog skews toward cats; food is the largest segment. Deepest discounts ~57%.
- **59 categories**, **35 blog posts**, **26 pages**.

## Business details

- Founded ~Dey 1397 (Dec 2018). Two in-person branches: Tehran and Eslamshahr.
- Head office: Tehran, North Eskandari St, Toosi St, No. 117, Unit 6.
- Hours: Sat–Wed 10:00–18:00, Thu 10:00–14:00.
- Phone 09305616043 · email info@bamipet.com · nationwide shipping across Iran.

## Notes & caveats

- All data is **public** catalog/blog content served by the site's own API/pages.
  No login or paywall was bypassed and no personal data was collected.
- Prices/stock are a **point-in-time snapshot** (July 2026) and change often.
- `robots.txt`-disallowed paths (cart, checkout, account, filters) were not crawled.
- Persian text is UTF-8; descriptions/articles were HTML-stripped to readable text.
