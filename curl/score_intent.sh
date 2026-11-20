#!/usr/bin/env bash
# Score the buyer intent of a post. Works with the trial key and answers in about a second. Checked 2026-11-18: score 65, tier high, 2 credits.
# Score the buyer intent of a social post. 2 credits.
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial).
curl -s -X POST https://api.foxapis.com/v1/score_intent \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text":"Anyone know a cheaper alternative to Mailchimp for a 2,000 subscriber newsletter? Our renewal is next week.","platform":"reddit"}'
