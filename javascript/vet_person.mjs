// Check a person's stated claims against public registers. Returns a verdict per claim with the register that decided it, and a list of what was not checked.
// Check a person's stated claims against the public registers that settle them. Returns one verdict per claim with the register that decided it, the exact search run against that register, the record found with its date, a confidence state, and an explicit list of what was not checked.
// Run: FOXAPIS_KEY=... node vet_person.mjs   (Node 18 or newer; no packages needed)
const KEY = process.env.FOXAPIS_KEY;
const BODY = {
  "name": "Tim Cook",
  "company": "Apple"
};

async function call(method, path, body) {
  const r = await fetch("https://api.foxapis.com" + path, { method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  return { status: r.status, data: await r.json() };
}

let { status, data } = await call("POST", "/v1/vet_person", BODY);
// Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
let job = status === 202 ? (data.job_id || data.id) : null;
while (job) {
  await new Promise((res) => setTimeout(res, 3000));
  ({ data } = await call("GET", "/v1/jobs/" + job));
  if (data.status === "done" || data.status === "failed" || data.status === "error") break;
}
console.log(JSON.stringify(data, null, 2));
