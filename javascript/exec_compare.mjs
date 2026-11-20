// Compare executives in a leadership frame. Costs credits per executive.
// Compare 2-10 executives in an executive (leadership / competitor-exec) frame, on sourced evidence. 5 credits per executive.
// Run: FOXAPIS_KEY=... node exec_compare.mjs   (Node 18 or newer; no packages needed)
const KEY = process.env.FOXAPIS_KEY;
const BODY = {
  "executives": [
    {
      "name": "Satya Nadella",
      "company": "Microsoft"
    },
    {
      "name": "Sundar Pichai",
      "company": "Google"
    }
  ],
  "context_note": "Which leadership record fits a platform-shift hire?"
};

async function call(method, path, body) {
  const r = await fetch("https://api.foxapis.com" + path, { method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  return { status: r.status, data: await r.json() };
}

let { status, data } = await call("POST", "/v1/exec_compare", BODY);
// Some methods are async: a 202 carries a job id; poll GET /v1/jobs/{id} until status is "done".
let job = status === 202 ? (data.job_id || data.id) : null;
while (job) {
  await new Promise((res) => setTimeout(res, 3000));
  ({ data } = await call("GET", "/v1/jobs/" + job));
  if (data.status === "done" || data.status === "failed" || data.status === "error") break;
}
console.log(JSON.stringify(data, null, 2));
