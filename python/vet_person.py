"""Check a person's stated claims against public registers. Returns a verdict per claim with the register that decided it, and a list of what was not checked.
Check a person's stated claims against the public registers that settle them. Returns one verdict per claim with the register that decided it, the exact search run against that register, the record found with its date, a confidence state, and an explicit list of what was not checked.
Run: FOXAPIS_KEY=... python vet_person.py   (no packages needed; standard library only)
"""
import json, os, time, urllib.request

KEY = os.environ["FOXAPIS_KEY"]
BODY = {
  "name": "Tim Cook",
  "company": "Apple"
}
BODY = json.loads(json.dumps(BODY))


def call(method, path, body=None):
    req = urllib.request.Request("https://api.foxapis.com" + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "foxapis-examples"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode())


status, data = call("POST", "/v1/vet_person", BODY)
# Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
job = data.get("job_id") or data.get("id") if status == 202 else None
while job:
    time.sleep(3)
    _, data = call("GET", "/v1/jobs/" + str(job))
    if data.get("status") == "done" or data.get("status") in ("failed", "error"):
        break
print(json.dumps(data, indent=2))
