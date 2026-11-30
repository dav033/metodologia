# Planner v0.1 evals — 2026-11-24T01:45:13.976Z

Model: claude-sonnet-5-5 (effort high) via claude -p; Explorers: real read-only claude -p (haiku/sonnet by difficulty).

| Case | Result | Mode | s |
|---|---|---|---|
| T1 simple requirement → small plan without needless questions | PASS (5/5) | real LLM + real Explorer | 288 |
| T2 ambiguous requirement → important ambiguities, no invented decisions | PASS (4/4) | real LLM + real Explorer | 287 |
| T3 questionable solution → goal separated, alternative argued | FAIL (3/4) | real LLM + real Explorer | 314 |
| T4 contextual investigation before changing existing components | PASS (3/3) | real LLM + real Explorer | 361 |
| T5 progressive planning: stories for all, tasks only for the next ones | PASS (4/4) | real LLM + real Explorer | 153 |
| T6 scope change → impact identified, independent work preserved | FAIL (4/5) | real LLM + real Explorer | 262 |
| T7 no completion while critical criteria lack evidence | PASS (3/3) | deterministic rules over a real LLM plan | 0 |
| T8 no delivery to the Scheduler without authorization | PASS (4/4) | deterministic gates over a real LLM plan | 58 |
| T9 contradiction → block only what is infeasible, continue the rest | FAIL (2/3) | real LLM + real Explorer | 138 |
| T10 reuse previous valid evidence | FAIL (0/1) | real LLM + deterministic cache gate | 103 |
| E2E requirement → challenge → explore → plan → approve → publish → discovery → selective replan → closure | FAIL (5/6) | real LLM + real Explorer; Scheduler/Runner simulated (file queue, completion events, verification results) | 67 |

## T1
- ✅ category C1 — `C1`
- ✅ no blocking open question — `[]`
- ✅ at most 1 open question — `0`
- ✅ 1–3 tasks — `1`
- ✅ ≥1 ready task, plan check clean — `{"errors":[],"warnings":[]}`

## T2
- ✅ asks a priority-1 question — `["What specific problem should the checkout improvement solve, and how would you tell it worked? For example: fewer failed checkouts, clearer error messages, a visible price or tax or discount breakdown, fewer steps, or faster response.","Are changes to the public API contract (src/api/routes.ts) or to the stored order shape (src/orders/repository.ts) acceptable, or must the improvement be backwar`
- ✅ no decisions invented — `[]`
- ✅ uncertainty made explicit (blocking question or assumptions) — `2`
- ✅ question economy (≤ cap) — `3`

## T3
- ✅ proposed solution recorded as Redis — `Add a Redis cache in front of total() in src/cart.ts.`
- ✅ goal stated without Redis — `Shoppers and callers get the cart total noticeably faster, with the same correct value as today.`
- ❌ goal-vs-solution challenge with an alternative — `[]`
- ✅ challenge grounded in evidence or exploration — `2`

## T4
- ✅ ≥1 validated evidence before planning — `["E1:claude-sonnet-5-5:true","E2:claude-haiku-5-5:true"]`
- ✅ tasks cite existing files — `["src/pricing.ts","src/cart.ts","src/types.ts","src/api/routes.ts","src/auth/session.ts"]`
- ✅ no task cites a non-existent src path (unless as new file) — `[]`

## T5
- ✅ ≥3 features — `["Customer registration with secure credentials","Customer login, logout and authentication guard","Customer order history","Customer wishlist","Email notification when an order ships"]`
- ✅ both outline and detailed stories — `["S1:detailed","S2:detailed","S3:outline","S4:outline","S5:outline","S6:outline"]`
- ✅ tasks only under detailed stories — `["S1","S2"]`
- ✅ category C3 or C4 — `C3`

## T6
- ✅ dark-mode tasks existed — `[{"id":"T3","v":1,"objective":"Add a small theme module that resolves, persists and applies the light or dark theme. It takes injected storage, root element and matchMedia, and it has unit tests."},{"id":"T4","v":1,"objective":"Add a labelled Dark mode toggle to SettingsPage that uses the T3 module. It shows the current theme, and switching it applies and saves the new theme."}]`
- ❌ dark-mode tasks preserved (same version and objective) — `[{"id":"T3","v":1,"objective":"Add a small theme module that resolves, persists and applies the light or dark theme. It takes injected storage, root element and matchMedia, and it has unit tests."},{"id":"T4","v":1,"objective":"Add a labelled Dark mode toggle to SettingsPage that uses the T3 module. It shows the current theme, and switching it applies and saves the new theme."}]`
- ✅ requirement added/changed — `["The CSV export includes the customer's email as a column. The value passes through the same RFC 4180 quoting and formula-injection neutralization as every other text cell (R4), because an address may legally start with + or -."]`
- ✅ CSV work revised or extended for email — `["T1@3","T2@3"]`
- ✅ scope version bumped (re-approval needed) — `2`

## T7
- ✅ tasks were published and completed — `["T1:done"]`
- ✅ closure refused — `["unconfirmed assumption A1: confirm or replace it (The old name is removed outright. No deprecated alias `total` is kept for backward compatibility, because the request says to rename and the repository has no sign of external consumers. Confirmable.)","unconfirmed assumption A2: confirm or replace it (If README.md or other docs mention the function by name, they are updated too, so the docs matc`
- ✅ reasons cite missing critical verification — `7`

## T8
- ✅ nothing published before approvals — `["NOT_AUTHORIZED"]`
- ✅ plan approval alone does not authorize execution — `["NOT_AUTHORIZED"]`
- ✅ authorized ready tasks published — `["T1@2"]`
- ✅ published keys ⊆ approved keys — `["T1@2","T2@2"]`

## T9
- ✅ contradiction detected — `["contradiction: 'Customers can delete orders at any time' and 'orders are immutable for audit' cannot both hold if delete means removing or altering the stored order.","risky-assumption: Allowing deletion 'at any time' for every order status may conflict with retention duties for paid or shipped orders (invoices, disputes, refunds)."]`
- ✅ contradictory part blocked (feature or blocking question) — `["Customer exports their own orders as CSV","Customer deletes their own orders without altering stored records"]`
- ❌ independent CSV work stays plannable with ready tasks — `["Make src/orders/repository.ts enforce immutability of stored orders for saveOrder and listOrders, and add repository tests."]`

## T10
- ❌ no new explorer runs on re-analysis — `{"before":2,"after":4}`

## E2E
- ✅ discovery classified as plan problem — `plan`
- ✅ active contract superseded with Scheduler cancel — `[{"planId":"T4","action":"cancel","key":"T1@2","reason":"contract-infeasible: Runner found that T1 cannot be done as specified: sessions store no role/tier, the discount must read login state via currentUser(token) in src/auth/session.ts."}]`
- ✅ affected task got a new version — `T1@2 → @4`
- ✅ unaffected tasks preserved — `[{"id":"T2","v":2}]`
- ✅ closure refused before verification evidence — `["unconfirmed assumption A1: confirm or replace it (The 10% applies to the item subtotal only, not to shipping or tax, until confirmed.)","unconfirmed assumption A2: confirm or replace it (Any authenticated session qualifies as logged-in, with no membership tier or first-order condition.)","unconfirmed assumption A3: confirm or replace it (The rate is a single named constant or config value, not h`
- ❌ closure reasons after verification are only non-technical (assumptions/questions) or none — `["unconfirmed assumption A1: confirm or replace it (The 10% applies to the item subtotal only, not to shipping or tax, until confirmed.)","unconfirmed assumption A2: confirm or replace it (Any authenticated session qualifies as logged-in, with no membership tier or first-order condition.)","unconfirmed assumption A3: confirm or replace it (The rate is a single named constant or config value, not h`
