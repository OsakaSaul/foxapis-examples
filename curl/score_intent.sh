#!/usr/bin/env bash
# Score the buyer intent of a post. Checked 2026-12-04: answers 200 with a score, a tier and the reasons.
# Score the buyer intent of a social post.
# Set FOXAPIS_KEY first (free trial key: https://foxapis.com/trial/?ref=cursor).
curl -s -X POST https://api.foxapis.com/v1/score_intent \
  -H "Authorization: Bearer $FOXAPIS_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text":"Anyone know a cheaper alternative to Mailchimp for a 2,000 subscriber newsletter? Our renewal is next week.","platform":"reddit"}'
