import assert from "node:assert/strict";
import { topesDurablesActivos } from "./src/lib/topes/consulta-pool";
const db = { DATABASE_URL: "postgres://x" };
for (const v of ["1", "true", " TRUE ", "Yes", "on"]) assert.equal(topesDurablesActivos({ ...db, TOPES_DURABLES: v }), true, v);
for (const v of ["0", "false", "No", " OFF "]) assert.equal(topesDurablesActivos({ ...db, TOPES_DURABLES: v }), false, v);
assert.equal(topesDurablesActivos({ TOPES_DURABLES: "true" }), false, "needs DATABASE_URL");
assert.equal(topesDurablesActivos({ ...db }), false, "default outside prod");
console.log("t2 OK");
