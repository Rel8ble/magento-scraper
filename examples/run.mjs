// Run the Magento Scraper & API on Apify from Node.js.
// npm install apify-client   then   APIFY_TOKEN=... node run.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN ?? '<YOUR_APIFY_TOKEN>' });

const input = {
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
};

const run = await client.actor('rel8ble/magento-store-products-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} rows`);
writeFileSync('magento-scraper.json', JSON.stringify(items, null, 2));
for (const row of items.slice(0, 5)) console.log(row.storeDomain, row.storeName, row.productId);
