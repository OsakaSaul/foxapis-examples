# FoxAPIs examples and the Cursor plugin

Public records about companies (SEC Form D raises, US state layoff notices, vendor, nonprofit and federal contractor checks), four lookups with no key.

Every answer carries the record's date and source link. Nothing matched means no record we hold matched, not that nothing happened.

## Cursor

One click, no key (the four free lookups): [Install foxapis-free in Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=foxapis-free&config=eyJ1cmwiOiJodHRwczovL2ZveGFwaXMuY29tL21jcC9mcmVlIn0%3D)

If your browser or this page does not open the link, paste it into the address bar:

```
cursor://anysphere.cursor-deeplink/mcp/install?name=foxapis-free&config=eyJ1cmwiOiJodHRwczovL2ZveGFwaXMuY29tL21jcC9mcmVlIn0%3D
```

This repository is also a Cursor plugin ([.cursor-plugin/plugin.json](.cursor-plugin/plugin.json), [mcp.json](mcp.json), [rules/foxapis.mdc](rules/foxapis.mdc)) with two servers:

- `foxapis-free`: `https://foxapis.com/mcp/free`, no key. Company ID (CIK) search, Form D filer search, state layoff notice search, and when a developer tool last shipped. Daily limits apply.
- `foxapis`: `https://foxapis.com/mcp/data`, with your key in the plugin variable `FOXAPIS_API_KEY` (never write the key into a file). Layoff and Form D lists, vendor, nonprofit and federal contractor checks, and more public data tools.

Get a key: https://foxapis.com/trial/?ref=cursor . Prices: https://foxapis.com/pricing . Answers carry the record's date and source link. Not for decisions about a person's credit, job or housing.

## Public-record examples

Plain files, standard library or curl only. Each one holds the output of a real run in its header.

| What it does | Key | File |
|---|---|---|
| SEC company ID search, Form D filer search, layoff notice search, still-shipping check | none | [curl](public-records/free_lookups.sh), [python](public-records/free_lookups.py) |
| New SEC Form D notices of private raises | yes | [curl](public-records/new_form_d_raises.sh) |
| US state layoff notices | yes | [curl](public-records/layoff_notices.sh) |
| Vendor check: dated records about the company behind a service you depend on | yes | [curl](public-records/vendor_check.sh) |
| The three keyed reads in one file | yes | [python](public-records/records_with_key.py) |

Nonprofit and federal contractor checks are tools on the `foxapis` server above and are in the [docs](https://foxapis.com/docs/?ref=cursor).

```bash
python public-records/free_lookups.py
export FOXAPIS_API_KEY=...   # your own key; never commit it
python public-records/records_with_key.py
```

## Other examples: posts and stated claims (need a key)

Two further calls of the same API, outside the plugin above. They read `FOXAPIS_KEY` from the environment.

| What it does | Call | Examples |
|---|---|---|
| Score how much a social post reads like someone shopping for a product | `POST /v1/score_intent` | [curl](curl/score_intent.sh) [python](python/score_intent.py) [javascript](javascript/score_intent.mjs) |
| Check a person's stated claims against the public registers that can settle them, one verdict per claim | `POST /v1/vet_person` | [curl](curl/vet_person.sh) [python](python/vet_person.py) [javascript](javascript/vet_person.mjs) |

Neither is for decisions about a person's credit, job or housing.

## Good to know

- Auth is a Bearer key. Prices: https://foxapis.com/pricing . A key: https://foxapis.com/trial/?ref=cursor
- Slower calls answer 202 with a job id; poll `GET /v1/jobs/{job_id}` until `status` is `done`.
- Full reference: https://foxapis.com/docs/?ref=cursor . Machine-readable: https://foxapis.com/openapi.json

MIT licence.

---

Part of the Fox family, made by one developer: [FoxAPIs](https://foxapis.com), [FoxPlug](https://foxplug.com), [GetFoxChat](https://getfoxchat.com) and [MentionFox](https://mentionfox.com). Every product is listed at https://github.com/OsakaSaul/OsakaSaul .
