# vps-expiry-check

Tiny CLI to track VPS expiry dates and warn before renewal. No dependencies, Python 3.9+.

## Usage

Create `servers.json`:

```json
[{"name": "web-01", "provider": "DMIT", "expiry": "2027-01-02", "price": "$10.90/month"}]
```

Run:

```bash
python3 expiry.py servers.json --warn-days 30
```

Exit code 1 when any server expires within the warning window, so it can run in cron.
