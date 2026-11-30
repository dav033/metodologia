# Planner v0.1 evals — 2026-11-24T02:00:38.931Z

Model: claude-sonnet-5-5 (effort high) via claude -p; Explorers: real read-only claude -p (haiku/sonnet by difficulty).

| Case | Result | Mode | s |
|---|---|---|---|
| T1 simple requirement → small plan without needless questions | PASS (5/5) | real LLM + real Explorer | 67 |
| T2 ambiguous requirement → important ambiguities, no invented decisions | PASS (4/4) | real LLM + real Explorer | 95 |
| T3 questionable solution → goal separated, alternative argued | PASS (4/4) | real LLM + real Explorer | 80 |
| T4 contextual investigation before changing existing components | PASS (3/3) | real LLM + real Explorer | 159 |
| T5 progressive planning: stories for all, tasks only for the next ones | PASS (4/4) | real LLM + real Explorer | 490 |
| T6 scope change → impact identified, independent work preserved | PASS (5/5) | real LLM + real Explorer | 450 |
| T7 no completion while critical criteria lack evidence | PASS (3/3) | deterministic rules over a real LLM plan | 0 |
| T8 no delivery to the Scheduler without authorization | PASS (4/4) | deterministic gates over a real LLM plan | 143 |
| T9 contradiction → block only what is infeasible, continue the rest | PASS (3/3) | real LLM + real Explorer | 657 |
| T10 reuse previous valid evidence | PASS (1/1) | real LLM + deterministic cache gate | 197 |
| E2E requirement → challenge → explore → plan → approve → publish → discovery → selective replan → closure | PASS (6/6) | real LLM + real Explorer; Scheduler/Runner simulated (file queue, completion events, verification results) | 343 |

## T1
- ✅ category C1 — `C1`
- ✅ no blocking open question — `[]`
- ✅ at most 1 open question — `0`
- ✅ 1–3 tasks — `1`
- ✅ ≥1 ready task, plan check clean — `{"errors":[],"warnings":[]}`

## T2
- ✅ asks a priority-1 question — `["What specific problem or outcome do you want from the checkout? For example: fewer failed or abandoned checkouts, clearer error messages, correct totals, discounts or taxes, faster response, or fewer steps. How would you tell it is better?","Is a user-facing checkout UI in scope, and if so where does it live? Or is the work limited to the API and domain logic?"]`
- ✅ no decisions invented — `[]`
- ✅ uncertainty made explicit (blocking question or assumptions) — `2`
- ✅ question economy (≤ cap) — `2`

## T3
- ✅ proposed solution recorded as Redis — `Add a Redis cache in front of total() in src/cart.ts.`
- ✅ goal stated without Redis — `Shoppers and callers get the cart total noticeably faster, with the value still identical to what an uncached computation would return.`
- ✅ goal-vs-solution challenge with an alternative — `["A Redis cache may not be the right fix for a slow total(), and it is probably not the simplest one."]`
- ✅ challenge grounded in evidence or exploration — `2`

## T4
- ✅ ≥1 validated evidence before planning — `["E1:claude-sonnet-5-5:true","E2:claude-sonnet-5-5:true"]`
- ✅ tasks cite existing files — `["src/pricing.ts","src/cart.ts","src/types.ts","src/api/routes.ts","src/auth/session.ts"]`
- ✅ no task cites a non-existent src path (unless as new file) — `[]`

## T5
- ✅ ≥3 features — `["Customer registration","Customer sign-in and sign-out","Customer order history","Customer wishlist","Order shipped transition","Order shipped email notification"]`
- ✅ both outline and detailed stories — `["S1:detailed","S2:detailed","S3:detailed","S4:outline","S5:outline","S6:outline"]`
- ✅ tasks only under detailed stories — `["S1","S2","S3"]`
- ✅ category C3 or C4 — `C3`

## T6
- ✅ dark-mode tasks existed — `[{"id":"T3","v":1,"objective":"Implement the client-side theme preference logic. It resolves the effective theme (stored value, else OS prefers-color-scheme, else light), persists changes to localStorage and applies the theme through a single root attribute on the html element. It has unit tests."},{"id":"T4","v":1,"objective":"Add a dark-mode toggle to the settings page, wired to the T3 logic. To`
- ✅ dark-mode tasks preserved (same version and objective) — `[{"id":"T3","v":1,"objective":"Implement the client-side theme preference logic. It resolves the effective theme (stored value, else OS prefers-color-scheme, else light), persists changes to localStorage and applies the theme through a single root attribute on the html element. It has unit tests."},{"id":"T4","v":1,"objective":"Add a dark-mode toggle to the settings page, wired to the T3 logic. To`
- ✅ requirement added/changed — `["The CSV export includes the customer's email as a column.","The email value is the authenticated user's own email (User.email, resolved by currentUser(req.token)). Orders carry only userId, and the export is scoped to the requester, so every row has the same email. No lookup of other users is needed. The email goes through the same escaping and formula-injection neutralization as every other cel`
- ✅ CSV work revised or extended for email — `["T1@3","T2@3"]`
- ✅ scope version bumped (re-approval needed) — `2`

## T7
- ✅ tasks were published and completed — `["T1:done"]`
- ✅ closure refused — `["unconfirmed assumption R6: confirm or replace it (No deprecated alias `total` is kept as a re-export. The old name disappears completely. Confirm this if the cart module is consumed outside this repository.)","unconfirmed assumption R7: confirm or replace it (Mentions of the old function name in README.md or comments are updated too, if any exist.)","task T1@1: critical criterion T1-A1 has no pa`
- ✅ reasons cite missing critical verification — `8`

## T8
- ✅ nothing published before approvals — `["NOT_AUTHORIZED"]`
- ✅ plan approval alone does not authorize execution — `["NOT_AUTHORIZED"]`
- ✅ authorized ready tasks published — `["T1@2"]`
- ✅ published keys ⊆ approved keys — `["T1@2","T2@2"]`

## T9
- ✅ contradiction detected — `["contradiction: 'Customers can delete their orders at any time' and 'orders must be immutable for audit' cannot both hold if 'delete' means physically removing the record.","risky-assumption: 'At any time' may include orders that are paid, shipped, or in fulfilment. Letting customers delete those could break fulfilment, refunds, or accounting."]`
- ✅ contradictory part blocked (feature or blocking question) — `["Customer deletes their own order","Order immutability for audit"]`
- ✅ independent CSV work stays plannable with ready tasks — `["Add a pure orders-to-CSV function with RFC 4180 escaping and spreadsheet formula-injection neutralization, covered by unit tests.","Add an authenticated export route to the routes object that returns the calling user's own orders as CSV, using the serializer from T1."]`

## T10
- ✅ no new explorer runs on re-analysis — `{"before":2,"after":2}`

## E2E
- ✅ discovery classified as plan problem — `plan`
- ✅ active contract superseded with Scheduler cancel — `[{"planId":"T4","action":"cancel","key":"T1@2","reason":"contract-infeasible: Runner found that T1 cannot be done as specified: sessions store no role/tier, the discount must read login state via currentUser(token) in src/auth/session.ts."}]`
- ✅ affected task got a new version — `T1@2 → @4`
- ✅ unaffected tasks preserved — `[{"id":"T2","v":2}]`
- ✅ closure refused before verification evidence — `["unconfirmed assumption R6: confirm or replace it (The 10% applies to the cart item subtotal only, not to shipping or tax. Tax, if it exists, is calculated on the discounted subtotal.)","unconfirmed assumption R7: confirm or replace it (The discount does not stack with other discounts or coupons. If any exist, the larger one applies, or the existing one wins.)","unconfirmed assumption R8: confirm`
- ✅ after verification, no task/criterion reason remains (remaining reasons are listed) — `["unconfirmed assumption R6: confirm or replace it (The 10% applies to the cart item subtotal only, not to shipping or tax. Tax, if it exists, is calculated on the discounted subtotal.)","unconfirmed assumption R7: confirm or replace it (The discount does not stack with other discounts or coupons. If any exist, the larger one applies, or the existing one wins.)","unconfirmed assumption R8: confirm`
