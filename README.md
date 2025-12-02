# Indian Stock Market Analysis — NIFTY IT Momentum

Files:
- scraper.py        : fetches NIFTY IT constituents and obtains recent prices (uses Yahoo / fallback).
- analyzer.py       : computes % change vs previous close, lists top 5 momentum movers.
- create_sample_it_stocks.py : creates a sample it_stocks.json for offline/demo use.
- it_stocks.json    : sample data (included so tests run without API).
- requirements.txt  : Python dependencies.

How to run (Windows PowerShell):
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. python scraper.py          # or use create_sample_it_stocks.py if scraper fails
5. python analyzer.py

Note:
- Live scraping depends on public endpoints (NSE / Yahoo). If endpoints block, use `create_sample_it_stocks.py` (included) to generate sample data and rerun `analyzer.py`.
- `it_stocks.json` is included as a sample so the analyzer output can be reproduced.

Sample analyzer output is in `analyzer_output.txt`.
