#!/usr/bin/env bash
# Compare two people side by side on sourced evidence. Costs credits per subject (see the description in the spec).
# Compare 2-10 real people/subjects side by side on sourced evidence, context-aware. 5 credits per subject. (The MCP `compare_subjects` method, now on REST.)
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial).
curl -s -X POST https://api.foxapis.com/v1/compare_subjects \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"subjects":[{"name":"Satya Nadella","company":"Microsoft"},{"name":"Sundar Pichai","company":"Google"}],"context":"general"}'
