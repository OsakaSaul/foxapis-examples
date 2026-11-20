"""Score the buyer intent of a post. Works with the trial key and answers in about a second. Checked 2026-11-18: score 65, tier high, 2 credits.
Score the buyer intent of a social post. 2 credits.
Run: FOXAPIS_KEY=... python score_intent.py   (no packages needed; standard library only)
"""
import json, os, time, urllib.request

KEY = os.environ["FOXAPIS_KEY"]
BODY = {
  "text": "Anyone know a cheaper alternative to Mailchimp for a 2,000 subscriber newsletter? Our renewal is next week.",
  "platform": "reddit"
}
BODY = json.loads(json.dumps(BODY))


def call(method, path, body=None):
    req = urllib.request.Request("https://api.foxapis.com" + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode())


status, data = call("POST", "/v1/score_intent", BODY)
# Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
job = data.get("job_id") or data.get("id") if status == 202 else None
while job:
    time.sleep(3)
    _, data = call("GET", "/v1/jobs/" + str(job))
    if data.get("status") == "done" or data.get("status") in ("failed", "error"):
        break
print(json.dumps(data, indent=2))
