import assert from "node:assert/strict";
import { isSameOriginRequest } from "./src/lib/auth/request";
const req = (origin: string) => new Request("http://internal:3000/api/x", { method: "POST", headers: { origin } });
(process.env as Record<string, string>).NODE_ENV = "production";
process.env.APP_ORIGINS = "https://a.example.com; https://b.example.com\nhttps://c.example.com  https://d.example.com,https://e.example.com ;; not a url";
for (const o of ["https://a.example.com", "https://b.example.com", "https://c.example.com", "https://d.example.com", "https://e.example.com"])
  assert.equal(isSameOriginRequest(req(o)), true, o);
assert.equal(isSameOriginRequest(req("https://evil.example.com")), false);
console.log("h2 OK");
