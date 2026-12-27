# disclosure-log-tracker 🦋

A tiny CLI + JSON log for tracking responsible-disclosure reports: site, bug, severity, dates, vendor reply, **credit and payment tracked separately** — because they are different outcomes and one does not imply the other.

Python 3 standard library only.

## Usage

```bash
python3 tracker.py --db log.json add --site "Vendor" --bug "Stripe payment bypass" --severity High
python3 tracker.py --db log.json update 1 --status sent
python3 tracker.py --db log.json update 1 --status credited --credit "Changelog 2.0.1" --payment 150
python3 tracker.py --db log.json list
python3 tracker.py --db log.json summary
python3 tracker.py --db log.json export   # markdown table
```

Statuses: `draft → sent → replied → fixed → credited / closed`.
Severities: Critical / High / Medium / Low.

## Demo output

```
$ python3 tracker.py --db examples/log.json export
| ID | Site | Bug | Severity | Status | Sent | Reply | Credit | Payment (USD) |
|---|---|---|---|---|---|---|---|---|
| 1 | Example Vendor | Payment bypass | High | credited | 2026-12-21 | Fixed in 2.0.1, thank you | Changelog 2.0.1 | 150 |
| 2 | Example LMS | Private course enrolment | Medium | sent | 2026-12-29 | - | - | - |

Total: 2 | Credits: 1 | Payments: $150.00
```

Keep your real log private — it contains unpublished findings. Publish only confirmed credits.

## Tests

```bash
python3 -m pytest tests/ -q
```

By [Himanshu Kumari](https://itsbutterflygirl.github.io) — cybersecurity researcher.
