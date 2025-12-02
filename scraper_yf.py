# scraper_yf.py
import json
from datetime import datetime, timezone
import yfinance as yf

# Replace or maintain this list if your existing script fetches the symbols
SYMBOLS = ["TCS","INFY","WIPRO","HCLTECH","TECHM","LTI","MPHASIS","PERSISTENT","COFORGE","OFSS"]

def fetch_with_yfinance(symbols):
    results = []
    now_unix = int(datetime.now(timezone.utc).timestamp())
    for s in symbols:
        ticker = yf.Ticker(s + ".NS")
        info = ticker.history(period="1d", interval="1m")
        # Try to pick the latest row if available
        if not info.empty:
            last_row = info.iloc[-1]
            current = float(last_row["Close"])
            # previous close from info if available
            prev_close = ticker.info.get("previousClose") or None
            # yfinance does not always give precise unix time for each row; use now
            market_time_iso = datetime.now(timezone.utc).isoformat()
            fresh = True  # assume fresh because we requested 1m history
        else:
            current = None
            prev_close = ticker.info.get("previousClose") or None
            market_time_iso = None
            fresh = False
        results.append({
            "symbol": s,
            "current_price": current,
            "previous_close": prev_close,
            "market_time_iso": market_time_iso,
            "fresh": fresh
        })
    return results

def main():
    res = fetch_with_yfinance(SYMBOLS)
    out = {
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "count": len(res),
        "results": res
    }
    with open("it_stocks.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print("Saved it_stocks.json with", len(res), "records.")

if __name__ == "__main__":
    main()
