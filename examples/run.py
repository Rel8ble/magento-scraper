"""Run the Magento Scraper & API on Apify and save the rows to magento-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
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
}

run = client.actor("rel8ble/magento-store-products-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("magento-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("magento-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("storeDomain"), row.get("storeName"), row.get("productId"))
