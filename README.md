# vps-expiry-check

Track VPS expiry dates, monthly cost, TCP latency and traffic quota in one tiny
zero-dependency Python CLI. Built for people who run a handful of cheap VPSes
across providers and keep forgetting which one expires first.

## Features
- Expiry warnings with cron-friendly exit codes
- Monthly cost summary across providers
- TCP latency check per server
- Traffic quota remaining
- JSON output for dashboards / bots

## Usage
Create `servers.json` (see `servers.example.json`), then:

```bash
python3 expiry.py servers.json --warn-days 30
python3 expiry.py servers.json --ping --monthly
python3 expiry.py servers.json --json
```

## Roadmap
- Webhook / Telegram notifications
- Provider API sync (DMIT, Tencent, Huawei)
- HTML status page export
