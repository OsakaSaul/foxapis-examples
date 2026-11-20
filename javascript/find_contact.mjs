// Resolve a named person to a verified contact. Costs credits only on a real resolution; nothing when the person cannot be found.
// Resolve a named person to a reachable, verified contact (identity, role, email/social). 100 credits on a real resolution; 0 when the person is unfindable. (The MCP `find_contact` method, now on REST.)
// Run: FOXAPIS_KEY=... node find_contact.mjs   (Node 18 or newer; no packages needed)
const KEY = process.env.FOXAPIS_KEY;
const BODY = {
  "name": "Patrick Collison",
  "company": "Stripe",
  "title": "CEO"
};

async function call(method, path, body) {
  const r = await fetch("https://api.foxapis.com" + path, { method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  return { status: r.status, data: await r.json() };
}

let { status, data } = await call("POST", "/v1/find_contact", BODY);
// Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
let job = status === 202 ? (data.job_id || data.id) : null;
while (job) {
  await new Promise((res) => setTimeout(res, 3000));
  ({ data } = await call("GET", "/v1/jobs/" + job));
  if (data.status === "done" || data.status === "failed" || data.status === "error") break;
}
console.log(JSON.stringify(data, null, 2));
