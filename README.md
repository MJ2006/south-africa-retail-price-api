# South Africa Retail & Grocery Price API (PriceView)

Real-time South African retail, electronics, pharmacy, furniture, fashion, and grocery price comparison REST API. Query live ZAR prices, specials, 3-for-2 promotions, price history, and barcodes across **20 major South African retailers** through one unified JSON API.

* **Interactive Docs & Sandbox Tester:** https://priceview.co.za/developer/connect
* **Claim R50.00 Free API Credit (up to 2,500 live search results):** https://priceview.co.za/register
* **OpenAPI 3.0 Spec:** https://priceview.co.za/openapi.json

---

## Supported South African Retailers

| Vertical | Retailer | Store Slug (`store=`) |
| --- | --- | --- |
| General & Tech | Takealot | `takealot` |
| General & Tech | Amazon South Africa | `amazon-sa` |
| Fashion & Home | Bash | `bash` |
| Fashion | Superbalist | `superbalist` |
| PC & Gaming | Evetech | `evetech` |
| Refurbished Tech | Revibe | `revibe` |
| Electronics & Home | HiFi Corp | `hificorp` |
| Pharmacy & Health | Clicks | `clicks` |
| Pharmacy & Health | Dis-Chem | `dischem` |
| Grocery & Food | Checkers | `checkers` |
| Grocery & Food | Pick n Pay | `pnp` |
| Grocery & Food | Shoprite | `shoprite` |
| Grocery & Food | SPAR | `spar` |
| Grocery & Food | Woolworths | `woolworths` |
| Home & Furniture | Mr Price Home | `mrphome` |
| Home & Furniture | Lewis | `lewis` |
| Home & Furniture | Bradlows | `bradlows` |
| Home & Furniture | Decofurn | `decofurn` |
| Home & Appliances | Fair Price | `fairprice` |
| Fashion, Cellular & Home | PEP | `pep` |

---

## Base URL & Authentication

* **Base URL:** `https://api.priceview.co.za/v1`

Pass your API key via the `Authorization` header:

```http
Authorization: Bearer pv_test_YOUR_SANDBOX_KEY
Accept: application/json
```

### Environments & Pricing (ZAR)

* **Sandbox (`pv_test_...`):** Free (`R 0.00` balance deduction). Fixed 1-item sample response, page 1 only, 15 requests/min, 100 requests/day.
* **Live (`pv_live_...`):** Every new account starts with **R 50.00 free starter credit**. Metered at **R 0.02 per product** on instant search, **R 0.05 per product** on catalog/food/specials/store products (up to 25 per page, max page 50), **R 0.05 per lookup** on product detail and store locations, **R 0.10 per lookup** on barcodes, and **R 0.25** for live upstream price sync (`/status`, `/usage`, and `/stores` are free). Up to 60 requests/min.

Every response includes billing headers:
* `X-PriceView-Mode`: `sandbox` or `live`
* `X-PriceView-Cost-ZAR`: exact ZAR charged for the call
* `X-PriceView-Balance-ZAR`: remaining wallet balance

---

## Endpoints

| Method | Endpoint | Billing | Description |
| --- | --- | --- | --- |
| `GET` | `/status` | Free | Service health check and live ZAR pricing schedule |
| `GET` | `/usage` | Free | Current ZAR wallet balance, spend totals, and key status |
| `GET` | `/stores` | Free | Active retailers, product counts, and supported categories |
| `GET` | `/stores/{store}/products` | R 0.05 / product | Search and browse products for a specific retail or grocery store (`q`, `category`, `specials_only`, `in_stock`, `per_page`, `page`) |
| `GET` | `/store-locations` | R 0.05 / call | Physical grocery chain branches and independent stores by city, brand, or GPS radius |
| `GET` | `/search` | R 0.02 / product | Fast instant lookup (`q`, `type=all\|products\|food`, `store`, `limit`) |
| `GET` | `/products` | R 0.05 / product | Paginated retail catalog (`q`, `category`, `store`, `compared_only`, `per_page`, `page`) |
| `GET` | `/food` | R 0.05 / product | Grocery prices across Checkers, Pick n Pay, Shoprite, SPAR, and Woolworths (`q`, `store`, `category`, `specials_only`, `per_page`, `page`) |
| `GET` | `/specials` | R 0.05 / product | Verified specials, price drops, and 3-for-2 promotions (`type`, `store`, `q`, `per_page`, `page`) |
| `GET` | `/products/{product}` | R 0.05 / lookup | Full product specs, all retailer offers, savings, and price history series |
| `GET` | `/barcode/{code}` | R 0.10 / lookup | Look up a product by 8 to 14 digit EAN/UPC/GTIN barcode (`R 0.00` on 404) |
| `POST` | `/products/{product}/sync` | R 0.25 / sync | Live-refresh prices and promos across tracked stores (dry-run in sandbox; pass `?store={slug}` for faster single-store sync or use a 45s client timeout) |

---

## Quick Start Examples

### cURL

Compare grocery prices for `milk` across Checkers, Pick n Pay, Shoprite, and SPAR:

```bash
curl -X GET "https://api.priceview.co.za/v1/food?q=milk&per_page=3" \
  -H "Authorization: Bearer pv_test_YOUR_SANDBOX_KEY" \
  -H "Accept: application/json"
```

Compare electronics prices for `iphone` across Takealot, Amazon SA, and HiFi Corp:

```bash
curl -X GET "https://api.priceview.co.za/v1/products?q=iphone&compared_only=1&per_page=3" \
  -H "Authorization: Bearer pv_test_YOUR_SANDBOX_KEY" \
  -H "Accept: application/json"
```

### Python (`examples/python_example.py`)

```python
import os
import requests

API_KEY = os.getenv("PRICEVIEW_API_KEY", "pv_test_YOUR_SANDBOX_KEY")
BASE_URL = "https://api.priceview.co.za/v1"

res = requests.get(
    f"{BASE_URL}/food",
    params={"q": "milk", "per_page": 3},
    headers={"Authorization": f"Bearer {API_KEY}", "Accept": "application/json"},
    timeout=15,
)
res.raise_for_status()
print("Cost ZAR:", res.headers.get("X-PriceView-Cost-ZAR"))
print("Balance ZAR:", res.headers.get("X-PriceView-Balance-ZAR"))

for item in res.json().get("data", []):
    print(item["title"], "-> Lowest: R", item["lowest_price"])
```

### JavaScript / Node.js (`examples/node_example.mjs`)

```javascript
const apiKey = process.env.PRICEVIEW_API_KEY || "pv_test_YOUR_SANDBOX_KEY";
const res = await fetch("https://api.priceview.co.za/v1/products?q=samsung&per_page=3", {
  headers: {
    Authorization: `Bearer ${apiKey}`,
    Accept: "application/json",
  },
});

const json = await res.json();
console.log("Balance ZAR:", res.headers.get("X-PriceView-Balance-ZAR"));
console.log(json.data);
```

### PHP (`examples/php_example.php`)

See [examples/php_example.php](examples/php_example.php) for a ready-to-run PHP cURL script.

---

## Import into Postman / RapidAPI / AI Agents

Import [`openapi.json`](openapi.json) directly or point your tool at:

```
https://priceview.co.za/openapi.json
```

## License

MIT
