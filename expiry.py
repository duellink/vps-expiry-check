#!/usr/bin/env python3
"""Warn before VPS expiry. Usage: expiry.py servers.json [--warn-days N]"""
import argparse, json, sys
from datetime import date

def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--warn-days", type=int, default=30)
    a = p.parse_args()
    servers = json.load(open(a.file, encoding="utf-8"))
    today, bad = date.today(), False
    for s in sorted(servers, key=lambda x: x["expiry"]):
        days = (date.fromisoformat(s["expiry"]) - today).days
        flag = "EXPIRED" if days < 0 else "WARN" if days <= a.warn_days else "ok"
        if flag != "ok":
            bad = True
        print(f"{flag:7} {s['name']:20} {s.get('provider',''):15} expires {s['expiry']} ({days} days) {s.get('price','')}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()

# v0.2: --json output and monthly cost summary planned
