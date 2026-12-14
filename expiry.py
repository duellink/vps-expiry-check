#!/usr/bin/env python3
"""vps-expiry-check: track VPS expiry, cost, latency and traffic quota.

Usage:
  expiry.py servers.json [--warn-days N] [--json] [--ping] [--monthly]
Exit code 1 when any server expires within the warning window (cron-friendly).
"""
import argparse, json, socket, sys, time
from datetime import date

def days_left(s):
    return (date.fromisoformat(s["expiry"]) - date.today()).days

def ping(host, port=443, timeout=3):
    t = time.time()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return round((time.time() - t) * 1000)
    except OSError:
        return None

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--warn-days", type=int, default=30)
    p.add_argument("--json", action="store_true", help="JSON output")
    p.add_argument("--ping", action="store_true", help="TCP latency check (host field)")
    p.add_argument("--monthly", action="store_true", help="monthly cost summary (monthly_usd field)")
    a = p.parse_args()
    servers = json.load(open(a.file, encoding="utf-8"))
    rows, bad = [], False
    for s in sorted(servers, key=lambda x: x["expiry"]):
        d = days_left(s)
        flag = "EXPIRED" if d < 0 else "WARN" if d <= a.warn_days else "ok"
        bad = bad or flag != "ok"
        row = {**s, "days_left": d, "status": flag}
        if a.ping and s.get("host"):
            row["latency_ms"] = ping(s["host"], s.get("port", 443))
        if s.get("traffic_gb"):
            row["traffic_left_gb"] = s["traffic_gb"] - s.get("traffic_used_gb", 0)
        rows.append(row)
    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        for r in rows:
            extra = f" {r['latency_ms']}ms" if r.get("latency_ms") is not None else ""
            print(f"{r['status']:7} {r['name']:20} {r.get('provider',''):15} expires {r['expiry']} ({r['days_left']} days){extra} {r.get('price','')}")
        if a.monthly:
            total = sum(r.get("monthly_usd", 0) for r in rows)
            print(f"monthly total: ${total:.2f} across {len(rows)} servers")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
