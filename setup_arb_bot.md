# 🤖 Day 1: Crypto Arb Bot Setup Guide

## Goal
Get a Python script running on your computer that can "see" the price of ETH and Silver.

## Step 1: Install Software
1.  **Download VS Code** (The Editor): [https://code.visualstudio.com/](https://code.visualstudio.com/)
2.  **Download Python** (The Brain): [https://www.python.org/downloads/](https://www.python.org/downloads/)
    *   ⚠️ **IMPORTANT:** During installation, check the box **"Add Python to PATH"**.

## Step 2: Install Libraries
Open VS Code.
1.  Click **Terminal** (top menu) -> **New Terminal**.
2.  Paste this command and hit Enter:
    ```bash
    pip install ccxt
    ```

## Step 3: Create the Script
1.  In VS Code, go to **File -> New Text File**.
2.  Save it as `bot.py` (make sure it ends in `.py`).
3.  Paste this code:

```python
import ccxt
import time
from datetime import datetime

print("-----------------------------------")
print("🤖 Tom's Arb Bot: SYSTEM ONLINE")
print("-----------------------------------")

# Connect to Binance (Public data only)
exchange = ccxt.binance()

while True:
    try:
        # 1. Fetch Prices
        # We use PAXG (Gold) as a proxy test because Silver pairs are rarer on basic APIs
        eth_ticker = exchange.fetch_ticker('ETH/USDT')
        btc_ticker = exchange.fetch_ticker('BTC/USDT')
        
        eth_price = eth_ticker['last']
        btc_price = btc_ticker['last']

        # 2. Get Timestamp
        now = datetime.now().strftime("%H:%M:%S")

        # 3. Print Dashboard
        print(f"[{now}] ETH: ${eth_price} | BTC: ${btc_price}")

        # 4. Simple Logic (The "Brain")
        if eth_price < 2000:
            print(">>> 🚨 ALERT: ETH is CHEAP! Buy signal!")
        
        if btc_price > 100000:
            print(">>> 🚀 ALERT: BTC is MOONING!")

    except Exception as e:
        print(f"Error: {e}")

    # Wait 5 seconds before checking again
    time.sleep(5)
```

## Step 4: Run It
1.  In the Terminal, type:
    ```bash
    python bot.py
    ```
2.  **Success Condition:** You should see prices updating every 5 seconds.

---
**Next Step:** Once this is running, tell Tom "It's alive".
