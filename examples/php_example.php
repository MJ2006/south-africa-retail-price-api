<?php

/**
 * PriceView South Africa Retail & Grocery Price API - PHP Example
 *
 * Get a free Sandbox or Live key (includes R50.00 starter credit):
 * https://priceview.co.za/developer/connect
 */

$apiKey = getenv('PRICEVIEW_API_KEY') ?: 'pv_test_YOUR_SANDBOX_KEY';
$endpoint = 'https://priceview.co.za/api/v1/food?q=milk&per_page=3';

$ch = curl_init($endpoint);
curl_setopt_array($ch, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HTTPHEADER => [
        'Authorization: Bearer ' . $apiKey,
        'Accept: application/json',
    ],
    CURLOPT_TIMEOUT => 15,
]);

$body = curl_exec($ch);
$status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

if ($body === false || $status >= 400) {
    fwrite(STDERR, "Request failed (HTTP {$status}): {$body}\n");
    exit(1);
}

$payload = json_decode($body, true);
foreach ($payload['data'] ?? [] as $product) {
    echo $product['title'] . ' | Lowest: R ' . ($product['lowest_price'] ?? 'N/A') . PHP_EOL;
    foreach ($product['offers'] ?? [] as $offer) {
        echo '  - ' . $offer['store_name'] . ': R ' . $offer['current_price'] . PHP_EOL;
    }
}
