---
req: REQ-037
status: approved
approved: 2026-12-01 (owner: «si, apoyate con subagentes para exploracion y escribir codigo»)
---
# REQ-037 — Plan

Separate organic training (D-158). Ring tool, table, dataset, exam and lane are never modified.

## M1 — Organic labelling section + queue
- T1.1 Explore the ring training section (app) and the infra pipeline (collect, dedup, import, export, train,
  benchmark) to decide what is copied or shared as library.
- T1.2 Migration: new table for organic labels (pieces with body rings and addition units: type 1–5, reference
  R5/R9/R12/R18/R24/R36, normalized point), own storage prefix, pending/confirmed, confirmer, origin.
- T1.3 API + UI: Entrenamiento › Conteo orgánico (list, label, confirm), same look as the ring tool, unit + reference
  picker, derived totals (body, additions, per reference). Tests.
- T1.4 Organic photo collection: ~300 real organic photos (web + production), dedup by sha256 + dHash (+ SIFT for
  crops) against ring training, ring exam and each other; import as pending rows (dry run first).
- T1.5 PR, CI green, merge, gated deploy, smoke. Verify the ring section is unchanged.
Acceptance: a labeller can label and confirm an organic photo in production; ring tests and exports unchanged.

## M2 — Truth
- T2.1 Agreement script: two labellers on the same 30 photos → per-type and total agreement report.
- T2.2 Freeze the organic exam (~100 first confirmed, stratified by way 1/2 and density), hashes + source pages.
Acceptance: frozen exam file with zero overlap; agreement report.

## M3 — Models (waits for ~300 confirmed)
- T3.1 Approach debate: three advocates + clean judge (LG-002), run during M1–M2.
- T3.2 Export + training for body and additions; evaluation on the organic exam vs the production blend.
Acceptance: exam report; target ≤ 12 % MAPE, median under-count ≤ 10 %.

## M4 — Proposal on upload + daily organic lane (own champion, own schedule slot).
## M5 — Contador uses the organic champion with materials by reference, only if it beats the blend.
