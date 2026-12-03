# FoxAPIs examples

Sourced answers about people and companies from one API: 99 operations, one key. These quick-starts use the six lead methods and only the standard library of each language.

## Your first successful call in 60 seconds

1. Get a free key (100 free credits, no card): https://foxapis.com/trial?ref=gh-examples
2. `export FOXAPIS_KEY=fxp_live_...` (your own key; never commit it)
3. Run the cheapest example (2 credits):

```bash
bash curl/score_intent.sh
```

You get back a score, a tier, the reasons and a suggested angle, for example `{"score":65,"tier":"high",...,"credits_used":2}` (checked 2026-11-18).

## The lead methods

| What it does | Call | Examples | From the API description |
|---|---|---|---|
| Score the buyer intent of a post | `POST /v1/score_intent` | [curl](curl/score_intent.sh) [python](python/score_intent.py) [javascript](javascript/score_intent.mjs) | Score the buyer intent of a social post. 2 credits. |
| Compare two people side by side on sourced evidence | `POST /v1/compare_subjects` | [curl](curl/compare_subjects.sh) [python](python/compare_subjects.py) [javascript](javascript/compare_subjects.mjs) | Compare 2-10 real people/subjects side by side on sourced evidence, context-aware. 5 credits per subject. (The MCP `compare_subjects` method |
| Compare executives in a leadership frame | `POST /v1/exec_compare` | [curl](curl/exec_compare.sh) [python](python/exec_compare.py) [javascript](javascript/exec_compare.mjs) | Compare 2-10 executives in an executive (leadership / competitor-exec) frame, on sourced evidence. 5 credits per executive. |
| Check a person's stated claims against public registers | `POST /v1/vet_person` | [curl](curl/vet_person.sh) [python](python/vet_person.py) [javascript](javascript/vet_person.mjs) | Check a person's stated claims against the public registers that settle them. Returns one verdict per claim with the register that decided i |
| Evaluate a candidate against a role | `POST /v1/candidate_evaluate` | [curl](curl/candidate_evaluate.sh) [python](python/candidate_evaluate.py) [javascript](javascript/candidate_evaluate.mjs) | Evaluate a candidate against a role. Free if the person is unfindable. Always async (202 + poll). |
| Resolve a named person to a verified contact | `POST /v1/find_contact` | [curl](curl/find_contact.sh) [python](python/find_contact.py) [javascript](javascript/find_contact.mjs) | Resolve a named person to a reachable, verified contact (identity, role, email/social). 100 credits on a real resolution; 0 when the person  |

## Good to know

- Auth is a Bearer key. Credits per call are in the API description of each method; prices are only on https://foxapis.com/pricing?ref=gh-examples .
- Async methods answer 202 with a job id; poll `GET /v1/jobs/{job_id}` until `status` is `done`. The examples do this for you.
- Full reference: https://foxapis.com/docs/?ref=gh-examples . Machine-readable: https://foxapis.com/openapi.json . MCP server for AI clients: https://foxapis.com/mcp . A tiny SDK generated from the spec lives in ../foxapis-sdk.

Generated 2026-11-18 from the public spec (v1.5.0).
