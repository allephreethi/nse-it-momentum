# scraper.py (use this exact code)
import json
from datetime import datetime, timedelta, timezone
import time
import requests
import yfinance as yf
import pandas as pd

CSV_URL = "https://www.niftyindices.com/IndexConstituent/ind_niftyITlist.csv"
BACKUP_IT = ["TCS","INFY","WIPRO","HCLTECH","TECHM","LTI","MPHASIS","PERSISTENT","COFORGE","OFSS"]

def fetch_constituents():
    try:
        r = requests.get(CSV_URL, timeout=10)
        r.raise_for_status()
        # try to parse CSV; common columns: Symbol or Code
        df = pd.read_csv(pd.compat.StringIO(r.text))
        symbol_col = None
        for c in df.columns:
            if c.strip().lower() in ("symbol","code","company code","scrip"):
                symbol_col = c
                break
        if symbol_col is None:
            # fallback heuristics
            symbol_col = df.columns[0]
        syms = df[symbol_col].astype(str).str.strip().tolist()
        syms = [s.split()[0].replace(".NS","").replace(".BO","") for s in syms if s.strip()]
        if not syms:
            raise ValueError("Empty CSV parse")
        return list(dict.fromkeys(syms))
    except Exception as e:
        print("Warning: couldn't fetch remote CSV (will use backup).", str(e))
        return BACKUP_IT

def fetch_quotes_yf(symbols):
    out = []
    # yfinance can handle multi-ticker queries
    batch_size = 10
    for i in range(0, len(symbols), batch_size):
        batch = symbols[i:i+batch_size]
        tickers = [s + ".NS" for s in batch]
        tick = yf.Tickers(" ".join(tickers))
        for s in batch:
            t = tick.tickers.get(s + ".NS")
            cur = None
            prev = None
            ts = None
            try:
                info = t.info
                # prefer regularMarketPrice & previousClose
                cur = info.get("regularMarketPrice") or info.get("previousClose")
                prev = info.get("previousClose")
                # get timestamp from fast_info if available
                fi = getattr(t, "fast_info", None)
                if fi and fi.get("last_price_time"):
                    ts = int(fi.get("last_price_time"))
                else:
                    # fallback to quote_time_epoch in info
                    ts = int(info.get("quoteTimeEpoch")) if info.get("quoteTimeEpoch") else None
            except Exception as ex:
                # sometimes info raises; try history
                try:
                    hist = t.history(period="1d", interval="1m")
                    if not hist.empty:
                        cur = float(hist["Close"].iloc[-1])
                        prev = float(t.info.get("previousClose", prev or 0))
                        ts = int(hist.index[-1].tz_convert(timezone.utc).timestamp())
                except Exception:
                    pass
            out.append({
                "symbol": s,
                "current_price": (None if cur is None else float(cur)),
                "previous_close": (None if prev is None else float(prev)),
                "market_time_unix": ts
            })
        time.sleep(0.3)
    return out

def main():
    print("Attempting to fetch NIFTY IT constituents...")
    syms = fetch_constituents()
    print(f"Got {len(syms)} symbols: {syms}")
    print("Fetching quotes for", len(syms), "tickers via yfinance...")
    data = fetch_quotes_yf(syms)
    now_utc = datetime.now(timezone.utc)
    # mark freshness within 5 minutes (300s)
    results = []
    for r in data:
        ts = r.get("market_time_unix")
        fresh = False
        iso = None
        if ts:
            dt = datetime.fromtimestamp(ts, tz=timezone.utc)
            iso = dt.isoformat()
            fresh = abs((now_utc - dt).total_seconds()) <= 300
        results.append({
            "symbol": r["symbol"],
            "current_price": r["current_price"],
            "previous_close": r["previous_close"],
            "market_time_unix": r["market_time_unix"],
            "market_time_iso": iso,
            "sector": "IT",
            "fresh": fresh
        })
    out = {
        "fetched_at_utc": now_utc.isoformat(),
        "count": len(results),
        "results": results
    }
    with open("it_stocks.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    fresh_count = sum(1 for r in results if r["fresh"])
    print(f"Saved {len(results)} records to it_stocks.json. Fresh: {fresh_count}/{len(results)}")
    print("Done.")

if __name__ == "__main__":
    main()
