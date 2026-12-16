import os

if __name__ == "__main__":
    ticker_arg = os.environ.get("TICKER") or (sys.argv[1] if len(sys.argv) > 1 else "")
    if not ticker_arg.strip():
        print("Provide a ticker via TICKER env var or command line (e.g. python stock_fact_sheet.py AAPL)")
        sys.exit(1)

    report_md = build_report(ticker_arg)
    filename = f"{ticker_arg.strip().upper()}_fact_sheet.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report_md)

    print(report_md)
    print(f"\nSaved to {filename}")
