---
name: foxapis
description: Look up public records on US companies with a source link for every fact: SEC Form D raises, state layoff notices (WARN), SEC company identifiers, whether a developer tool is still shipping, and with a free key vendor, nonprofit and federal contractor checks. Use when the user asks whether a company raised money, laid people off, is a safe vendor, or whether an API or tool is still maintained.
---

# FoxAPIs public records

Use this skill to answer questions about a US company from public records. Always give the link that comes back with each record. Say plainly when nothing matched. A name match is not an identity: similar names may be different organizations, so ask the user if several companies could fit.

## Four lookups that need no key

Connect the free MCP server: https://foxapis.com/mcp/free (streamable HTTP). It has four read-only tools:

- search_sec_company_ids: find a company in SEC filings
- search_form_d_filers: find Form D private-raise filings by company name
- search_layoff_notices: find state layoff notices (WARN) by employer
- check_still_shipping: check whether a developer tool or API is still shipping

Each takes one text argument (company or product, three letters or more). There is a daily limit; the answer says how many searches are left.

## With a free key

A free key, no card, is at https://foxapis.com/trial . Send it as a bearer token to https://api.foxapis.com (or the MCP server https://foxapis.com/mcp/data). Never print the key or write it into a file; read it from the environment as FOXAPIS_API_KEY.

Layoff notices for an employer:

    curl -s -H "Authorization: Bearer $FOXAPIS_API_KEY" "https://api.foxapis.com/v1/layoffs/list?company=Intel&limit=5"

Recent Form D raises:

    curl -s -H "Authorization: Bearer $FOXAPIS_API_KEY" "https://api.foxapis.com/v1/raises/form-d/list?limit=5"

Vendor risk, nonprofit and federal contractor checks use POST /v1/vendor_risk, /v1/nonprofit_vet and /v1/govcon_vet; read https://foxapis.com/openapi.json for the exact body. Each paid call spends credits from the key; the pricing page is https://foxapis.com/pricing . A call that returns nothing is not charged. Tell the user before calling a paid route.

## How to answer

1. Give the finding in one or two sentences, then list each record with its date and source link.
2. State the limits: layoff notices cover some states, each as current as the state has published.
3. Do not present results as the sole basis for a hiring, credit or tenancy decision.
