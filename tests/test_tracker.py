import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tracker import add_entry, update_entry, summary, export_markdown

def fresh():
    return {"next_id": 1, "entries": []}

def test_add_and_ids():
    db = fresh()
    a = add_entry(db, "Vendor", "XSS", "Medium")
    b = add_entry(db, "Vendor2", "IDOR", "High")
    assert (a["id"], b["id"]) == (1, 2) and a["status"] == "draft"

def test_bad_severity_rejected():
    try:
        add_entry(fresh(), "V", "bug", "Severe"); assert False
    except ValueError:
        pass

def test_update_sent_sets_date():
    db = fresh(); add_entry(db, "V", "bug", "High")
    e = update_entry(db, 1, status="sent")
    assert e["date_sent"]

def test_credit_and_payment_separate():
    db = fresh(); add_entry(db, "V", "bug", "High")
    update_entry(db, 1, status="credited", credit="Changelog", payment_usd=100)
    s = summary(db)
    assert s["credits"] == 1 and s["payment_total_usd"] == 100

def test_export_markdown():
    db = json.load(open(os.path.join(os.path.dirname(__file__), "..", "examples", "log.json")))
    md = export_markdown(db)
    assert "Example Vendor" in md and "Credits: 1" in md
