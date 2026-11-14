/**
 * PriceView South Africa Retail & Grocery Price API - Node.js Example
 *
 * Get a free Sandbox or Live key (includes R50.00 starter credit):
 * https://priceview.co.za/developer/connect
 */

const API_KEY = process.env.PRICEVIEW_API_KEY || "pv_test_YOUR_SANDBOX_KEY";
const BASE_URL = "https://priceview.co.za/api/v1";

async function queryEndpoint(path, params = {}) {
  const url = new URL(`${BASE_URL}${path}`);
  Object.entries(params).forEach(([k, v]) => url.searchParams.set(k, String(v)));

  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      Accept: "application/json",
    },
  });

  if (!res.ok) {
    throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  }

  console.log({
    endpoint: path,
    mode: res.headers.get("X-PriceView-Mode"),
    costZar: res.headers.get("X-PriceView-Cost-ZAR"),
    balanceZar: res.headers.get("X-PriceView-Balance-ZAR"),
  });

  return res.json();
}

const groceries = await queryEndpoint("/food", { q: "milk", per_page: 3 });
console.log("Groceries:", groceries.data);

const retail = await queryEndpoint("/products", { q: "samsung", per_page: 3 });
console.log("Retail:", retail.data);

const specials = await queryEndpoint("/specials", { type: "food", per_page: 3 });
console.log("Specials:", specials.data);
