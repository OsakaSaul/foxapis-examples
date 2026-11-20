"""Evaluate a candidate against a role. Always async: you get a 202 and poll the job. Free when the person cannot be found, which is what happens for this made-up name.
Evaluate a candidate against a role. Free if the person is unfindable. Always async (202 + poll).
Run: FOXAPIS_KEY=... python candidate_evaluate.py   (no packages needed; standard library only)
"""
import json, os, time, urllib.request

KEY = os.environ["FOXAPIS_KEY"]
BODY = {
  "candidateName": "Jane Example",
  "company": "Example Corp",
  "jobDescription": "Head of Growth for a B2B SaaS company, 50 to 200 people."
}
BODY = json.loads(json.dumps(BODY))


def call(method, path, body=None):
    req = urllib.request.Request("https://api.foxapis.com" + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode())


status, data = call("POST", "/v1/candidate_evaluate", BODY)
# Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
job = data.get("job_id") or data.get("id") if status == 202 else None
while job:
    time.sleep(3)
    _, data = call("GET", "/v1/jobs/" + str(job))
    if data.get("status") == "done" or data.get("status") in ("failed", "error"):
        break
print(json.dumps(data, indent=2))
