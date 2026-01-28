import json
import urllib.request
import time
from datetime import datetime

def fetch_funding_rates():
    print("-----------------------------------")
    print("🔎 TOM'S YIELD SCANNER (No-Pip Version)")
    print("-----------------------------------")
    
    url = "https://fapi.binance.com/fapi/v1/premiumIndex"
    
    try:
        print("CONNECTING TO BINANCE...", end=" ", flush=True)
        with urllib.request.urlopen(url) as response:
            data = response.read()
            print("SUCCESS ✅")
            
        tickers = json.loads(data)
        opportunities = []
        
        for ticker in tickers:
            symbol = ticker['symbol']
            
            # Filter: Only USDT pairs
            if not symbol.endswith('USDT'):
                continue
                
            # Get Funding Rate
            # Binance returns it as a string, e.g., "0.00010000"
            raw_rate = float(ticker['lastFundingRate'])
            
            # Calculate APR
            # Funding is every 8 hours (3 times a day)
            # APR = Rate * 3 * 365 * 100
            daily_rate = raw_rate * 3
            apr = daily_rate * 365 * 100
            
            # Filter: Show anything with > 10% APR (positive or negative)
            # Negative means Shorts pay Longs (Good for Longs)
            # Positive means Longs pay Shorts (Good for Shorts/Delta Neutral)
            if abs(apr) > 10:
                opportunities.append({
                    'symbol': symbol,
                    'apr': apr,
                    'rate_8h': raw_rate * 100
                })
        
        # Sort by Absolute APR (High Volatility = High Yield)
        opportunities.sort(key=lambda x: abs(x['apr']), reverse=True)
        
        print(f"\n🏆 TOP 10 HIGH YIELD COINS (Binance Futures)")
        print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
        print("-" * 55)
        print(f"{'COIN':<20} | {'APR':<10} | {'8H RATE':<10} | {'STRATEGY'}")
        print("-" * 55)
        
        for opp in opportunities[:15]:
            apr = opp['apr']
            strategy = "SHORT (Collecting)" if apr > 0 else "LONG (Collecting)"
            print(f"{opp['symbol']:<20} | {abs(apr):.1f}%     | {abs(opp['rate_8h']):.4f}%    | {strategy}")
            
    except Exception as e:
        print(f"\n❌ ERROR: {e}")

if __name__ == "__main__":
    fetch_funding_rates()
