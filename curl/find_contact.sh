#!/usr/bin/env bash
# Resolve a named person to a verified contact. Costs credits only on a real resolution; nothing when the person cannot be found.
# Resolve a named person to a reachable, verified contact (identity, role, email/social). 100 credits on a real resolution; 0 when the person is unfindable. (The MCP `find_contact` method, now on REST.)
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial).
curl -s -X POST https://api.foxapis.com/v1/find_contact \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"Patrick Collison","company":"Stripe","title":"CEO"}'
