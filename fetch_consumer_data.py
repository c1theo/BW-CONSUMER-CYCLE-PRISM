"""Fetch and SHA-256 pin official FRED & Yahoo Finance corpus for BW-CONSUMER-CYCLE-PRISM."""
import hashlib
import json
import pathlib
import shutil
import subprocess
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

SIBLING_DIRS = [
    ROOT.parent / "healthcare-biopharma-prism" / "data",
    ROOT.parent / "semiconductor-capex-prism" / "data",
    ROOT.parent / "infra-utilities-prism" / "data",
]

FRED_SERIES = [
    # Strict +1m publication-lagged Consumer, Retail & Household Debt series (8)
    "PCE",          # Personal Consumption Expenditures
    "PCEPI",        # Personal Consumption Expenditures: Chain-type Price Index (Real PCE = PCE/PCEPI)
    "RSAFS",        # Advance Retail Sales: Retail Trade and Food Services (starts 1992-01)
    "UMCSENT",      # University of Michigan: Consumer Sentiment
    "DRCCLACBS",    # Delinquency Rate on Credit Card Loans, All Commercial Banks (quarterly, 1991-Q1)
    "PSAVERT",      # Personal Saving Rate
    "UNRATE",       # Unemployment Rate
    "PI",           # Personal Income
    # Contemporaneous 0m month-end financial/rate series (8)
    "NFCI", "BAA", "AAA", "GS10", "GS2", "TB3MS", "FEDFUNDS", "VIXCLS",
]

YAHOO_TICKERS = [
    # 34-Year Core Long-History Consumer Discretionary, Staples, Retail & Treasury Funds (6)
    "FSCPX",   # Fidelity Select Consumer Discretionary Portfolio (incepted Jun 1990)
    "FDFAX",   # Fidelity Select Consumer Staples Portfolio (incepted Jul 1985)
    "FSRPX",   # Fidelity Select Retailing Portfolio (incepted Dec 1985)
    "VFINX",   # Vanguard 500 Index Fund (1976)
    "VUSTX",   # Vanguard Long-Term Treasury Fund (1986)
    "VFISX",   # Vanguard Short-Term Treasury Fund (Oct 1991)
    # Separated Zero-Backfill Modern Consumer ETFs (5)
    "XLY",     # Consumer Discretionary Select Sector SPDR Fund (Dec 1998)
    "XLP",     # Consumer Staples Select Sector SPDR Fund (Dec 1998)
    "XRT",     # SPDR S&P Retail ETF (Jun 2006)
    "TLT",     # iShares 20+ Year Treasury Bond ETF (Jul 2002)
    "SHY",     # iShares 1-3 Year Treasury Bond ETF (Jul 2002)
]


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def find_sibling(filename: str) -> pathlib.Path | None:
    for d in SIBLING_DIRS:
        p = d / filename
        if p.exists() and p.stat().st_size > 200:
            return p
    return None


def fetch_fred(series: str) -> pathlib.Path:
    out = DATA_DIR / f"FRED_{series}.csv"
    if out.exists() and out.stat().st_size > 200:
        return out
    sib = find_sibling(out.name)
    if sib is not None:
        shutil.copy2(sib, out)
        return out
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
    cmd = ["curl.exe", "-4", "-sSL", "--max-time", "30", "--retry", "3", url, "-o", str(out)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not out.exists() or out.stat().st_size < 200:
        raise RuntimeError(f"FRED fetch failed for {series}: {res.stderr}")
    head = out.read_text(encoding="utf-8", errors="ignore").splitlines()[0]
    if "observation_date" not in head and "DATE" not in head:
        raise RuntimeError(f"Invalid FRED CSV header for {series}: {head[:120]}")
    return out


def fetch_yahoo(ticker: str) -> pathlib.Path:
    out = DATA_DIR / f"YAHOO_{ticker}.csv"
    if out.exists() and out.stat().st_size > 200:
        return out
    sib = find_sibling(out.name)
    if sib is not None:
        shutil.copy2(sib, out)
        return out
    p1 = 315532800
    p2 = 1770000000
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?period1={p1}&period2={p2}&interval=1mo&events=div,splits"
    )
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    result = data["chart"]["result"][0]
    ts = result["timestamp"]
    quote = result["indicators"]["quote"][0]
    adj = result["indicators"]["adjclose"][0]["adjclose"]
    rows = ["Date,Open,High,Low,Close,Adj Close,Volume"]
    for i, t in enumerate(ts):
        dt = time.strftime("%Y-%m-%d", time.gmtime(t))
        c = quote["close"][i]
        ac = adj[i]
        if c is None or ac is None:
            continue
        o = quote["open"][i] if quote["open"][i] is not None else c
        h = quote["high"][i] if quote["high"][i] is not None else c
        lo = quote["low"][i] if quote["low"][i] is not None else c
        v = quote["volume"][i] if quote["volume"][i] is not None else 0
        rows.append(f"{dt},{o},{h},{lo},{c},{ac},{v}")
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    return out


def main() -> None:
    manifest = {
        "benchmark": "BW-CONSUMER-CYCLE-PRISM",
        "authors": "Deen Aslam, Theo Coleman (BespokeWorks AI Ltd)",
        "files": {},
    }
    for s in FRED_SERIES:
        p = fetch_fred(s)
        b = p.read_bytes()
        lines = b.decode("utf-8", errors="ignore").strip().splitlines()
        manifest["files"][p.name] = {
            "source": "FRED",
            "series": s,
            "bytes": len(b),
            "rows": len(lines) - 1,
            "first_row": lines[1] if len(lines) > 1 else "",
            "last_row": lines[-1] if len(lines) > 1 else "",
            "sha256": sha256_bytes(b),
        }
        print(f"FRED  {s:12s} | rows={len(lines)-1:5d} | {lines[1][:10]}..{lines[-1][:10]}")

    for tk in YAHOO_TICKERS:
        p = fetch_yahoo(tk)
        b = p.read_bytes()
        lines = b.decode("utf-8", errors="ignore").strip().splitlines()
        manifest["files"][p.name] = {
            "source": "YahooFinance",
            "ticker": tk,
            "bytes": len(b),
            "rows": len(lines) - 1,
            "first_row": lines[1] if len(lines) > 1 else "",
            "last_row": lines[-1] if len(lines) > 1 else "",
            "sha256": sha256_bytes(b),
        }
        print(f"YAHOO {tk:12s} | rows={len(lines)-1:5d} | {lines[1][:10]}..{lines[-1][:10]}")

    mpath = DATA_DIR / "manifest_sha256.json"
    mpath.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"\nPinned {len(manifest['files'])} official files -> {mpath}")


if __name__ == "__main__":
    main()
