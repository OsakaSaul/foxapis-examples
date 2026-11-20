// Compare two people side by side on sourced evidence. Costs credits per subject (see the description in the spec).
// Compare 2-10 real people/subjects side by side on sourced evidence, context-aware. 5 credits per subject. (The MCP `compare_subjects` method, now on REST.)
// Run: FOXAPIS_KEY=... node compare_subjects.mjs   (Node 18 or newer; no packages needed)
const KEY = process.env.FOXAPIS_KEY;
const BODY = {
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
};

async function call(method, path, body) {
  const r = await fetch("https://api.foxapis.com" + path, { method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  return { status: r.status, data: await r.json() };
}

let { status, data } = await call("POST", "/v1/compare_subjects", BODY);
// Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
let job = status === 202 ? (data.job_id || data.id) : null;
while (job) {
  await new Promise((res) => setTimeout(res, 3000));
  ({ data } = await call("GET", "/v1/jobs/" + job));
  if (data.status === "done" || data.status === "failed" || data.status === "error") break;
}
console.log(JSON.stringify(data, null, 2));
