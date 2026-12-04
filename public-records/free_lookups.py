"""The four public-record lookups that need no key, through https://foxapis.com/mcp/free.
Run: python public-records/free_lookups.py   (standard library only; daily limits apply)
Output on 2026-12-04:
    search_sec_company_ids -> 1 rows
       AXON ENTERPRISE, INC. 2026-11-25 https://www.sec.gov/edgar/browse/?CIK=1069183
    search_form_d_filers -> 5 rows
       On Deck Flexport Rolling Fund, LP - A1 2024-03-29 https://www.sec.gov/Archives/edgar/data/2017612/000201761224000001/primary_doc.xml
       Flexport Sept 2023 a Series of Stonks SPVs LLC 2023-12-21 https://www.sec.gov/Archives/edgar/data/2004911/000200491123000001/primary_doc.xml
    search_layoff_notices -> 10 rows
       Intel Corporation (SC-12) 2026-11-16 https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx
       Intel Corporation (SC-11) 2026-11-16 https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx
    check_still_shipping -> 5 rows
        2026-12-01 https://supabase.com/changelog/object-versioning-lifecycle-policies
        2026-12-01 https://supabase.com/changelog/supabase-kt-v4-alpha
"""
import json
import urllib.request

LOOKUPS = [
    ("search_sec_company_ids", {"company": "Axon Enterprise"}),
    ("search_form_d_filers", {"company": "Flexport"}),
    ("search_layoff_notices", {"company": "Intel"}),
    ("check_still_shipping", {"product": "Supabase"}),
]


def lookup(name, arguments):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments}}
    req = urllib.request.Request("https://foxapis.com/mcp/free", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "foxapis-examples"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())["result"]


for name, arguments in LOOKUPS:
    result = lookup(name, arguments)
    data = result.get("structuredContent") or {}
    rows = data.get("results") or data.get("entries") or []
    print(name, "->", len(rows), "rows" + (" (error)" if result.get("isError") else ""))
    for row in rows[:2]:
        print("  ", row.get("name") or "", row.get("date") or "", row.get("link") or "")
