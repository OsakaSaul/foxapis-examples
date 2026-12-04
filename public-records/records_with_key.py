"""New Form D raises, layoff notices and one vendor check, with your key.
Needs FOXAPIS_API_KEY in the environment (https://foxapis.com/trial/?ref=cursor ; never write a key into a file).
Uses credits as listed at https://foxapis.com/pricing . Run: python public-records/records_with_key.py   (standard library only)
Output on 2026-12-04:
    Form D raises: 2 rows
       2026-12-03 MemVerge, Inc. https://www.sec.gov/Archives/edgar/data/2168575/000216857526000001/primary_doc.xml
       2026-12-03 Smart Society Ventures Fund LLC - Series 8 https://www.sec.gov/Archives/edgar/data/2168515/000216851526000001/primary_doc.xml
    Layoff notices: 2 rows
       2026-12-02 Chapala Berry Farms, Inc. https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx
       2026-12-02 Menzies Aviation https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx
    Vendor check: 3 of 5 checks run, 5 dated records
       2026-11-16 https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx
       2026-11-16 https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx
"""
import json
import os
import urllib.request

KEY = os.environ["FOXAPIS_API_KEY"]


def call(path, body=None):
    req = urllib.request.Request("https://api.foxapis.com" + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "foxapis-examples"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


raises = call("/v1/raises/form-d/list?limit=2")
print("Form D raises:", len(raises["rows"]), "rows")
for row in raises["rows"]:
    print("  ", row["filed"], row["issuer"], row["source_url"])

layoffs = call("/v1/layoffs/list?source=warn&state=CA&limit=2")
print("Layoff notices:", len(layoffs["rows"]), "rows")
for row in layoffs["rows"]:
    print("  ", row["date"], row["company"], row["source_url"])

check = call("/v1/vendor_risk", {"domain": "intel.com"})
print("Vendor check:", check["checks_run"], "of", check["checks_total"], "checks run,", len(check["signals"]), "dated records")
for item in check["signals"][:2]:
    print("  ", item["date"], item["source_url"])
