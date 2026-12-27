<div align="center">

# 📋 disclosure-log-tracker 🦋

### Track responsible-disclosure reports with credit and payment kept separate.

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-e63b7a?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-5_tests_passing-2dd4ee?style=flat-square)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero-7a3be6?style=flat-square)

**By [Himanshu Kumari](https://itsbutterflygirl.github.io)** · Ethical Hacker · [GitHub](https://github.com/itsbutterflygirl) · [Credits & Reviews](https://itsbutterflygirl.github.io/credits.html)

</div>

---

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

---

<div align="center">

Built by [**Himanshu Kumari 🦋**](https://itsbutterflygirl.github.io) — ethical hacker & cybersecurity researcher.
Authorized testing only · Proof, not promises.

[🌐 Portfolio](https://itsbutterflygirl.github.io) · [🏆 Credits & Reviews](https://itsbutterflygirl.github.io/credits.html) · [⭐ Work With Me](https://github.com/itsbutterflygirl/itsbutterflygirl/issues/1)

</div>
