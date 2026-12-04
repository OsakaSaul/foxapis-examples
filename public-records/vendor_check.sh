#!/usr/bin/env bash
# Dated public records about the company behind a service you depend on.
# Needs your key in the environment: export FOXAPIS_API_KEY=...   (https://foxapis.com/trial/?ref=cursor ; never write a key into a file)
# Uses credits as listed at https://foxapis.com/pricing . Run: bash public-records/vendor_check.sh
# Output on 2026-12-04 (cut for length):
#   3 of 5 checks run, 5 dated records; first: {"type": "layoff_notice", "date": "2026-11-16", "source_url": "https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx", "sentence": "A  ...
: "${FOXAPIS_API_KEY:?Set FOXAPIS_API_KEY first}"
curl -s -X POST https://api.foxapis.com/v1/vendor_risk \
  -H "Authorization: Bearer $FOXAPIS_API_KEY" -H "Content-Type: application/json" \
  -d '{"domain":"intel.com"}'
echo
