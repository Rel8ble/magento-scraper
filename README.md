# Magento Scraper & API - Products, Prices, Stock, SKUs, Variants

**Magento scraper**, **Magento products scraper** and **Magento price scraper** for any **Magento 2 / Adobe Commerce** store. Paste store domains, category URLs or product URLs (one store or hundreds), add keywords or SKUs if you like, and get every product as a row: **name, SKU, final price, regular price, discount % and amount, currency, stock status, categories, configurable options (colour, size ...), child variants with their own SKU, price and stock, rating, review count, images and descriptions**. It reads the store's public **storefront GraphQL API** (`/graphql`), the same API Magento's own PWA and headless storefronts use: plain HTTP, no browser, no login, no API keys, **$0.70 per 1,000 products**, no start fee.

Use it as a **Magento product export**, a **competitor price and stock monitor**, a **SKU price checker** for a known product list, or an unofficial Magento product API for Google Sheets, Make, Zapier, n8n or an AI agent.

**What goes in:** store, category or product URLs, plus optional keywords, SKUs and filters. **What comes out:** one row per product. **When to use it:** you need prices and stock from Magento shops you do not run. **Typical cost:** $0.70 for 1,000 products; the default run (100 products from the demo store) costs $0.07 and took 4.2 seconds locally.

> **Store page:** [Magento Scraper & API - Products, Prices, Stock, SKUs, Variants](https://apify.com/rel8ble/magento-store-products-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| storeDomain | storeName | name | price | regularPrice | discountAmount |
|---|---|---|---|---|---|
| vitamix.com | Default Store View | Certified Reconditioned Alta™ Pro | 299.95 | 549.95 | 250 |
| vitamix.com | Default Store View | Ascent® X5 SmartPrep™ Kitchen System | 704.07 | 749.95 | 45.88 |
| vitamix.com | Default Store View | 5-Speed Immersion Blender Complete Bundle | 215.98 | 239.9 | 23.92 |
| lampsplus.com | Website Storeview | Millennium Lighting Decco 6 Light Pendan... | 158 | 189.9 | 31.9 |
| lampsplus.com | Website Storeview | Millennium Lighting Ellmira 1 Light Pend... | 176 | 223.9 | 47.9 |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install "apify-client>=3"
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/magento-store-products-scraper").call(run_input={
    "storeUrls": [
        "https://www.vitamix.com/shop/blenders",
        "www.lampsplus.com"
    ],
    "searchKeywords": [
        "pendant light"
    ],
    "onSaleOnly": True,
    "maxProductsPerStore": 4,
    "includeVariants": True
})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/magento-store-products-scraper').call({
    "storeUrls": [
        "https://www.vitamix.com/shop/blenders",
        "www.lampsplus.com"
    ],
    "searchKeywords": [
        "pendant light"
    ],
    "onSaleOnly": true,
    "maxProductsPerStore": 4,
    "includeVariants": true
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~magento-store-products-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"storeUrls":["https://www.vitamix.com/shop/blenders","www.lampsplus.com"],"searchKeywords":["pendant light"],"onSaleOnly":true,"maxProductsPerStore":4,"includeVariants":true}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/magento-store-products-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/magento-store-products-scraper).

## Pricing

Pay per result: **$0.70 per 1,000 products** (event `result`), no start fee. One product = one result, also with variants nested. Stores that fail (not Magento 2, GraphQL off, bot protection, robots.txt barring /graphql, offline) and rows removed by your filters are never charged.

## Use cases

- **Scheduled price monitoring**: schedule daily runs over competitor Magento shops with keywords or SKUs, and diff `price`, `regularPrice` and `discountPercent` by `storeDomain + sku`.
- **MAP and reseller checks**: brands check what their resellers' Magento stores charge for their SKUs.
- **Stock tracking**: `inStock` per product and per variant (colour / size).
- **Catalog export and migration**: SKUs, options, variants, images and descriptions into a sheet, a PIM or another platform.
- **Market research**: products, price ranges and categories per store.

## FAQ

### Which stores work?

Magento 2.3 and newer (Magento Open Source and Adobe Commerce) with the storefront GraphQL API at `/graphql`, which is on by default. Older stores that miss a field (for example `uid` or `only_x_left_in_stock`) still work: the actor drops the fields that store does not know and leaves them empty. Magento 1, Shopify and WooCommerce are reported as failed and not charged.

### Why did a store fail?

The run summary (`RUN_SUMMARY` in the key-value store) gives the reason per store: no `/graphql`, bot protection (captcha / access denied), robots.txt bars `/graphql`, DNS or TLS errors, or a wrong store view code. Many large Magento shops sit behind bot protection; those fail cleanly and cost nothing.

### Does it respect robots.txt?

Yes. It reads each store's robots.txt first, skips stores that disallow `/graphql`, and waits the requested Crawl-delay (capped at 10 seconds) between requests to that store.

### Why is a price empty?

Products without a public price (quote-only or B2B items that show 0) get `price: null`. Prices are the guest (not logged in) prices of the default customer group.

### Why is the product URL different from the one I see in the browser?

The URL is built from the store's base URL and the product `url_key`. Headless storefronts (PWA, Hyva, custom front ends) may also serve the product under another path; both usually work.

### Is this an official Magento or Adobe product?

No. This actor is not affiliated with, endorsed by or connected to Adobe, Magento or the stores it reads. It reads public catalog data that the stores publish through their standard storefront API.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
