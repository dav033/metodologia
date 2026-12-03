---
id: REQ-040
status: in-progress
created: 2026-12-03
track: agile
---
# REQ-040 — Training audit shows the ring points and lets the auditor correct them

## Problem & goal
Entrenamiento › Auditoría shows only the photo and the number the person counted. Owner: it must follow the training method — the ring
points visible on the photo and editable. Separate from REQ-039. The owner asked for it directly («hagamos una cosa»).

## Acceptance criteria
- Given a photo under audit (Corrección de conteos or Conteo de anillos), then the person's ring points (and loose balloons in
  Corrección) are drawn on it with the training editor's controls: zoom, tap a point to remove it, tap to add, drag to move.
- Given the auditor changed points, when the verdict is saved, then the training record holds the auditor's points and counts, and the
  audit row keeps what there was before and what remained (D-182).
- Given the count changed, the verdict is «error» with the right value filled from the points; given nothing changed, the current flow
  works as today.
- The person's quality figures still use the number they gave. Nobody audits their own work; a work is judged once.
- Verify: `npx tsx --conditions=react-server --test src/lib/entrenamiento/*.test.ts` plus a browser walk on a disposable database.

## Clarifications
- Q: What happens to training data when the auditor changes points? → A: «corregido y anotado en auditoria».

## Assumptions
- Positions changed with the same count: the auditor may mark it correct; the data is still updated and recorded.
- In «line» pieces of Conteo de anillos (points trace a line, count typed) the points are editable and the number is typed.
- Not deployed until the owner asks.
