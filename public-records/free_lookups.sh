#!/usr/bin/env bash
# The four public-record lookups that need no key, through https://foxapis.com/mcp/free (MCP over HTTP, so plain curl works).
# Run: bash public-records/free_lookups.sh      Daily limits apply.
# Output on 2026-12-04 (cut for length):
#   1 rows; first: {"name": "AXON ENTERPRISE, INC.", "cik": 1069183, "date": "2026-11-25", "state": null, "link": "https://www.sec.gov/edgar/browse/?CIK=1069183"}
#   5 rows; first: {"name": "On Deck Flexport Rolling Fund, LP - A1", "accession": "0002017612-24-000001", "date": "2024-03-29", "state": "WA", "link": "https://www.sec.gov/Archives/edgar/data/2017612/000 ...
#   10 rows; first: {"name": "Intel Corporation (SC-12)", "notice_id": 59025, "date": "2026-11-16", "state": "CA", "link": "https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx"}
#   5 rows; first: {"date": "2026-12-01", "link": "https://supabase.com/changelog/object-versioning-lifecycle-policies"}
ask() {
  curl -s https://foxapis.com/mcp/free \
    -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" \
    -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"$1\",\"arguments\":$2}}"
  echo
}
ask search_sec_company_ids '{"company":"Axon Enterprise"}'
ask search_form_d_filers '{"company":"Flexport"}'
ask search_layoff_notices '{"company":"Intel"}'
ask check_still_shipping '{"product":"Supabase"}'
