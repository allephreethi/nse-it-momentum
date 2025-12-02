# create_sample_it_stocks.py
import json
from datetime import datetime, timezone
sample = {
  "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
  "count": 6,
  "results": [
    {"symbol":"TCS","current_price":3600.0,"previous_close":3500.0,"market_time_iso":datetime.now(timezone.utc).isoformat(),"fresh":True},
    {"symbol":"INFY","current_price":2100.0,"previous_close":2050.0,"market_time_iso":datetime.now(timezone.utc).isoformat(),"fresh":True},
    {"symbol":"WIPRO","current_price":400.0,"previous_close":395.0,"market_time_iso":datetime.now(timezone.utc).isoformat(),"fresh":True},
    {"symbol":"HCLTECH","current_price":1000.0,"previous_close":990.0,"market_time_iso":datetime.now(timezone.utc).isoformat(),"fresh":True},
    {"symbol":"TECHM","current_price":1200.0,"previous_close":1250.0,"market_time_iso":datetime.now(timezone.utc).isoformat(),"fresh":True},
    {"symbol":"MPHASIS","current_price":2000.0,"previous_close":1800.0,"market_time_iso":datetime.now(timezone.utc).isoformat(),"fresh":True}
  ]
}
with open("it_stocks.json","w",encoding="utf-8") as f:
    json.dump(sample,f,indent=2)
print("Wrote sample it_stocks.json")

