"""Compare two people side by side on sourced evidence. Costs credits per subject (see the description in the spec).
Compare 2-10 real people/subjects side by side on sourced evidence, context-aware. 5 credits per subject. (The MCP `compare_subjects` method, now on REST.)
Run: FOXAPIS_KEY=... python compare_subjects.py   (no packages needed; standard library only)
"""
import json, os, time, urllib.request

KEY = os.environ["FOXAPIS_KEY"]
BODY = {
  "subjects": [
    {
      "name": "Satya Nadella",
      "company": "Microsoft"
    },
    {
      "name": "Sundar Pichai",
      "company": "Google"
    }
  ],
  "context": "general"
}
BODY = json.loads(json.dumps(BODY))


def call(method, path, body=None):
    req = urllib.request.Request("https://api.foxapis.com" + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode())


status, data = call("POST", "/v1/compare_subjects", BODY)
# Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
job = data.get("job_id") or data.get("id") if status == 202 else None
while job:
    time.sleep(3)
    _, data = call("GET", "/v1/jobs/" + str(job))
    if data.get("status") == "done" or data.get("status") in ("failed", "error"):
        break
print(json.dumps(data, indent=2))
