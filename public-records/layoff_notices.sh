#!/usr/bin/env bash
# US state layoff notices, newest first.
# Needs your key in the environment: export FOXAPIS_API_KEY=...   (https://foxapis.com/trial/?ref=cursor ; never write a key into a file)
# Uses credits as listed at https://foxapis.com/pricing . Run: bash public-records/layoff_notices.sh
# Output on 2026-12-04 (cut for length):
#   2 rows; first: {"city": "Watsonville", "date": "2026-12-02", "kind": "warn_notice", "type": "closure", "state": "CA", "county": "Santa Cruz", "company": "Chapala Berry Farms, Inc.", "employees": 228,  ...
: "${FOXAPIS_API_KEY:?Set FOXAPIS_API_KEY first}"
curl -s "https://api.foxapis.com/v1/layoffs/list?source=warn&state=CA&limit=2" \
  -H "Authorization: Bearer $FOXAPIS_API_KEY"
echo
