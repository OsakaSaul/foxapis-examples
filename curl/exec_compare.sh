#!/usr/bin/env bash
# Compare executives in a leadership frame. Costs credits per executive.
# Compare 2-10 executives in an executive (leadership / competitor-exec) frame, on sourced evidence. 5 credits per executive.
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial).
curl -s -X POST https://api.foxapis.com/v1/exec_compare \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"executives":[{"name":"Satya Nadella","company":"Microsoft"},{"name":"Sundar Pichai","company":"Google"}],"context_note":"Which leadership record fits a platform-shift hire?"}'
