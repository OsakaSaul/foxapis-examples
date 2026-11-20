#!/usr/bin/env bash
# Evaluate a candidate against a role. Always async: you get a 202 and poll the job. Free when the person cannot be found, which is what happens for this made-up name.
# Evaluate a candidate against a role. Free if the person is unfindable. Always async (202 + poll).
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial).
curl -s -X POST https://api.foxapis.com/v1/candidate_evaluate \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"candidateName":"Jane Example","company":"Example Corp","jobDescription":"Head of Growth for a B2B SaaS company, 50 to 200 people."}'
