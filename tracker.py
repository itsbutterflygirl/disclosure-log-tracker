#!/usr/bin/env python3
"""Disclosure log tracker for security researchers.

One JSON file, credit and payment tracked separately (they are different
outcomes). Statuses: draft -> sent -> replied -> fixed -> credited / closed.

Usage:
    python3 tracker.py --db log.json add --site "Vendor" --bug "Stripe bypass" --severity High
    python3 tracker.py --db log.json update 1 --status sent --date 2026-12-28
    python3 tracker.py --db log.json update 1 --credit "Changelog 2.0.1" --payment 150
    python3 tracker.py --db log.json list
    python3 tracker.py --db log.json summary
    python3 tracker.py --db log.json export   # markdown table
"""
import argparse, json, os, sys
from datetime import date

SEVERITIES = ["Critical", "High", "Medium", "Low"]
STATUSES = ["draft", "sent", "replied", "fixed", "credited", "closed"]
FIELDS = ["id", "site", "bug", "severity", "status", "date_found", "date_sent",
          "reply", "credit", "payment_usd", "route", "notes"]

def load(path):
    if not os.path.exists(path):
        return {"next_id": 1, "entries": []}
    return json.load(open(path))

def save(path, db):
    with open(path, "w") as f:
        json.dump(db, f, indent=2)

def add_entry(db, site, bug, severity, route="vendor-direct", notes=""):
    if severity not in SEVERITIES:
        raise ValueError(f"severity must be one of {SEVERITIES}")
    e = {"id": db["next_id"], "site": site, "bug": bug, "severity": severity,
         "status": "draft", "date_found": str(date.today()), "date_sent": None,
         "reply": None, "credit": None, "payment_usd": 0, "route": route, "notes": notes}
    db["entries"].append(e); db["next_id"] += 1
    return e

def update_entry(db, entry_id, **changes):
    for e in db["entries"]:
        if e["id"] == entry_id:
            for k, v in changes.items():
                if v is None:
                    continue
                if k == "status" and v not in STATUSES:
                    raise ValueError(f"status must be one of {STATUSES}")
                if k == "payment_usd":
                    v = float(v)
                e[k] = v
            if changes.get("status") == "sent" and not e["date_sent"]:
                e["date_sent"] = str(date.today())
            return e
    raise KeyError(f"no entry {entry_id}")

def summary(db):
    es = db["entries"]
    return {"total": len(es),
            "by_status": {s: sum(e["status"] == s for e in es) for s in STATUSES},
            "by_severity": {s: sum(e["severity"] == s for e in es) for s in SEVERITIES},
            "credits": sum(1 for e in es if e["credit"]),
            "payment_total_usd": sum(e["payment_usd"] for e in es)}

def export_markdown(db):
    rows = ["| ID | Site | Bug | Severity | Status | Sent | Reply | Credit | Payment (USD) |",
            "|---|---|---|---|---|---|---|---|---|"]
    for e in db["entries"]:
        rows.append("| {id} | {site} | {bug} | {severity} | {status} | {sent} | {reply} | {credit} | {pay} |".format(
            id=e["id"], site=e["site"], bug=e["bug"], severity=e["severity"],
            status=e["status"], sent=e["date_sent"] or "-", reply=e["reply"] or "-",
            credit=e["credit"] or "-", pay=e["payment_usd"] or "-"))
    s = summary(db)
    rows.append(f"\nTotal: {s['total']} | Credits: {s['credits']} | Payments: ${s['payment_total_usd']:.2f}")
    return "\n".join(rows)

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", default="disclosure-log.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("--site", required=True)
    a.add_argument("--bug", required=True); a.add_argument("--severity", required=True)
    a.add_argument("--route", default="vendor-direct"); a.add_argument("--notes", default="")
    u = sub.add_parser("update"); u.add_argument("id", type=int)
    u.add_argument("--status"); u.add_argument("--reply"); u.add_argument("--credit")
    u.add_argument("--payment", type=float, dest="payment_usd"); u.add_argument("--notes")
    sub.add_parser("list"); sub.add_parser("summary"); sub.add_parser("export")
    args = p.parse_args(argv)
    db = load(args.db)
    if args.cmd == "add":
        e = add_entry(db, args.site, args.bug, args.severity, args.route, args.notes)
        save(args.db, db); print(f"added #{e['id']}: {e['site']} — {e['bug']} ({e['severity']})")
    elif args.cmd == "update":
        e = update_entry(db, args.id, status=args.status, reply=args.reply,
                         credit=args.credit, payment_usd=args.payment_usd, notes=args.notes)
        save(args.db, db); print(f"updated #{e['id']}: status={e['status']} credit={e['credit']} payment=${e['payment_usd']}")
    elif args.cmd == "list":
        for e in db["entries"]:
            print(f"#{e['id']} [{e['severity']}] {e['site']} — {e['bug']} ({e['status']})")
    elif args.cmd == "summary":
        print(json.dumps(summary(db), indent=2))
    elif args.cmd == "export":
        print(export_markdown(db))
    return 0

if __name__ == "__main__":
    sys.exit(main())
