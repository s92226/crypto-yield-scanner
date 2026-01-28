# 🚜 Crypto Yield Scanner (Delta Neutral)

## What is this?
A simple Python script that connects to Binance Futures and scans for **High Funding Rates**.

*   **Positive Rate:** Longs pay Shorts (We want this for Delta Neutral strategies).
*   **Negative Rate:** Shorts pay Longs.

## How to Run
1.  Install Python 3.
2.  Run the script:
    ```bash
    python funding_scanner_lite.py
    ```

## Logic
*   Fetches live ticker data from `fapi.binance.com`.
*   Calculates Annualized Yield (APR).
*   Filters for >10% APR opportunities.
*   Sorts by highest yield.

## Disclaimer
Not financial advice. Use at your own risk.
