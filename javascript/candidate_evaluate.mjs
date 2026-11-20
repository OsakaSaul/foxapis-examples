// Evaluate a candidate against a role. Always async: you get a 202 and poll the job. Free when the person cannot be found, which is what happens for this made-up name.
// Evaluate a candidate against a role. Free if the person is unfindable. Always async (202 + poll).
// Run: FOXAPIS_KEY=... node candidate_evaluate.mjs   (Node 18 or newer; no packages needed)
const KEY = process.env.FOXAPIS_KEY;
const BODY = {
  "candidateName": "Jane Example",
  "company": "Example Corp",
  "jobDescription": "Head of Growth for a B2B SaaS company, 50 to 200 people."
};

async function call(method, path, body) {
  const r = await fetch("https://api.foxapis.com" + path, { method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  return { status: r.status, data: await r.json() };
}

let { status, data } = await call("POST", "/v1/candidate_evaluate", BODY);
// Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
let job = status === 202 ? (data.job_id || data.id) : null;
while (job) {
  await new Promise((res) => setTimeout(res, 3000));
  ({ data } = await call("GET", "/v1/jobs/" + job));
  if (data.status === "done" || data.status === "failed" || data.status === "error") break;
}
console.log(JSON.stringify(data, null, 2));
