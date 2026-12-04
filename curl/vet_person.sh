#!/usr/bin/env bash
# Check a person's stated claims against public registers. Returns a verdict per claim with the register that decided it, and a list of what was not checked.
# Check a person's stated claims against the public registers that settle them. Returns one verdict per claim with the register that decided it, the exact search run against that register, the record found with its date, a confidence state, and an explicit list of what was not checked.
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial/?ref=cursor).
curl -s -X POST https://api.foxapis.com/v1/vet_person \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"Tim Cook","company":"Apple"}'
