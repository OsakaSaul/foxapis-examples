#!/usr/bin/env bash
# New SEC Form D notices of private raises, newest first.
# Needs your key in the environment: export FOXAPIS_API_KEY=...   (https://foxapis.com/trial/?ref=cursor ; never write a key into a file)
# Uses credits as listed at https://foxapis.com/pricing . Run: bash public-records/new_form_d_raises.sh
# Output on 2026-12-04 (cut for length):
#   2 rows; first: {"city": "MILPITAS", "filed": "2026-12-03", "state": "CA", "issuer": "MemVerge, Inc.", "signed": "2026-12-03", "sec_cik": "2168575", "industry": "Other Technology", "sold_usd": 30499999 ...
: "${FOXAPIS_API_KEY:?Set FOXAPIS_API_KEY first}"
curl -s "https://api.foxapis.com/v1/raises/form-d/list?limit=2" \
  -H "Authorization: Bearer $FOXAPIS_API_KEY"
echo
