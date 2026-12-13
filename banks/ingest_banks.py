"""POST one or more Bank Pulse week reports (JSON files) to the site ingest function (category=banks -> category_reports).
Env: INGEST_URL, INGEST_TOKEN. Usage: python banks/ingest_banks.py banks/backfill/2026-W45.json ... Never logs secrets."""
import json, os, sys, urllib.request
for path in sys.argv[1:]:
    rep = json.load(open(path))
    req = urllib.request.Request(os.environ["INGEST_URL"], method="POST",
        data=json.dumps({"category": "banks", "week": rep["week"], "report": rep}, ensure_ascii=False).encode(),
        headers={"x-ingest-token": os.environ["INGEST_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r: print("banks", rep["week"], r.status)
