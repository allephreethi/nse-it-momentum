# analyzer.py (drop this in)
import json, math
from datetime import datetime, timezone

INPATH = "it_stocks.json"

def safe_pct_change(current, prev):
    try:
        if current is None or prev is None:
            return None
        if prev == 0:
            return None
        return ((current - prev) / prev) * 100.0
    except:
        return None

def main():
    try:
        with open(INPATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("File it_stocks.json not found. Run scraper.py first.")
        return
    rows = data.get("results", [])
    table = []
    for r in rows:
        cur = r.get("current_price")
        prev = r.get("previous_close")
        pct = safe_pct_change(cur, prev)
        table.append({
            "symbol": r.get("symbol"),
            "current": cur,
            "prev": prev,
            "pct": pct,
            "abs_pct": abs(pct) if pct is not None else -1,
            "fresh": r.get("fresh")
        })
    # print all rows for debug
    print("All IT tickers (pct change from prev close):")
    for t in sorted(table, key=lambda x: (x["abs_pct"] if x["pct"] is not None else -1), reverse=True):
        pctstr = f"{t['pct']:+6.2f}%" if t['pct'] is not None else "   N/A "
        print(f"{t['symbol']:8} | Cur: {t['current']!s:>8} | Prev: {t['prev']!s:>8} | Δ%: {pctstr} | {'FRESH' if t['fresh'] else 'STALE'}")
    movers = [t for t in table if t['pct'] is not None and abs(t['pct']) >= 1.0]
    if not movers:
        print("\nNo IT stocks with abs(Δ%) >= 1% at this moment.")
        return
    top5 = sorted(movers, key=lambda x: x['abs_pct'], reverse=True)[:5]
    print("\nTop 5 movers by |Δ%|:")
    for i, t in enumerate(top5, 1):
        print(f"{i}. {t['symbol']:8} | Cur: {t['current']} | Prev: {t['prev']} | Δ%: {t['pct']:+.2f}% | {'FRESH' if t['fresh'] else 'STALE'}")

if __name__ == "__main__":
    main()
