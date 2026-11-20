// Score the buyer intent of a post. Works with the trial key and answers in about a second. Checked 2026-11-18: score 65, tier high, 2 credits.
// Score the buyer intent of a social post. 2 credits.
// Run: FOXAPIS_KEY=... node score_intent.mjs   (Node 18 or newer; no packages needed)
const KEY = process.env.FOXAPIS_KEY;
const BODY = {
  "text": "Anyone know a cheaper alternative to Mailchimp for a 2,000 subscriber newsletter? Our renewal is next week.",
  "platform": "reddit"
};

async function call(method, path, body) {
  const r = await fetch("https://api.foxapis.com" + path, { method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  return { status: r.status, data: await r.json() };
}

let { status, data } = await call("POST", "/v1/score_intent", BODY);
// Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
let job = status === 202 ? (data.job_id || data.id) : null;
while (job) {
  await new Promise((res) => setTimeout(res, 3000));
  ({ data } = await call("GET", "/v1/jobs/" + job));
  if (data.status === "done" || data.status === "failed" || data.status === "error") break;
}
console.log(JSON.stringify(data, null, 2));
