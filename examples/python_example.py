"""
PriceView South Africa Retail & Grocery Price API - Python Example

Get a free Sandbox or Live key (includes R50.00 starter credit):
https://priceview.co.za/developer/connect
"""

import os
import requests

API_KEY = os.getenv("PRICEVIEW_API_KEY", "pv_test_YOUR_SANDBOX_KEY")
BASE_URL = "https://api.priceview.co.za/v1"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Accept": "application/json",
}


def compare_groceries(query: str = "milk", per_page: int = 3) -> None:
    res = requests.get(
        f"{BASE_URL}/food",
        params={"q": query, "per_page": per_page},
        headers=HEADERS,
        timeout=15,
    )
    res.raise_for_status()
    print("Mode:", res.headers.get("X-PriceView-Mode"))
    print("Cost ZAR:", res.headers.get("X-PriceView-Cost-ZAR"))
    print("Balance ZAR:", res.headers.get("X-PriceView-Balance-ZAR"))

    for item in res.json().get("data", []):
        print(f"\n{item['title']} (Lowest: R {item.get('lowest_price')})")
        for offer in item.get("offers", []):
            print(f"  - {offer['store_name']}: R {offer['current_price']}")


def compare_retail(query: str = "iphone", per_page: int = 3) -> None:
    res = requests.get(
        f"{BASE_URL}/products",
        params={"q": query, "compared_only": 1, "per_page": per_page},
        headers=HEADERS,
        timeout=15,
    )
    res.raise_for_status()
    for item in res.json().get("data", []):
        print(f"\n{item['title']} (Save up to R {item.get('max_savings', 0)})")
        for offer in item.get("offers", []):
            print(f"  - {offer['store_name']}: R {offer['current_price']}")


if __name__ == "__main__":
    compare_groceries("milk")
    compare_retail("iphone")
