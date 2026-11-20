"""Resolve a named person to a verified contact. Costs credits only on a real resolution; nothing when the person cannot be found.
Resolve a named person to a reachable, verified contact (identity, role, email/social). 100 credits on a real resolution; 0 when the person is unfindable. (The MCP `find_contact` method, now on REST.)
Run: FOXAPIS_KEY=... python find_contact.py   (no packages needed; standard library only)
"""
import json, os, time, urllib.request

KEY = os.environ["FOXAPIS_KEY"]
BODY = {
  "name": "Patrick Collison",
  "company": "Stripe",
  "title": "CEO"
}
BODY = json.loads(json.dumps(BODY))


def call(method, path, body=None):
    req = urllib.request.Request("https://api.foxapis.com" + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode())


status, data = call("POST", "/v1/find_contact", BODY)
# Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
job = data.get("job_id") or data.get("id") if status == 202 else None
while job:
    time.sleep(3)
    _, data = call("GET", "/v1/jobs/" + str(job))
    if data.get("status") == "done" or data.get("status") in ("failed", "error"):
        break
print(json.dumps(data, indent=2))
