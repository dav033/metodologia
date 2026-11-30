---
req: REQ-001
status: draft
created: 2026-11-28
---
# Plan — Artificial selection simulator

## Approach
A pure, seeded TypeScript simulation core (no DOM) tested with Vitest; on top, a Canvas 2D habitat with a DOM HUD.
The separation keeps the genetics verifiable and lets the auto breeder run without rendering every generation.

## Global constraints
TypeScript strict; Spanish UI; code in English; no remote, no deploy; local commit per milestone.

## Tasks
- [ ] T1 — Scaffold + genetics core: seeded RNG, genome, inheritance, mutation, phenotype · verify: `npm test` · covers: R1, R2, R7, US-4
- [ ] T2 — Pedigree, inbreeding coefficient, harmful recessives, viability/fertility, extinction · after: T1 · verify: `npm test` · covers: R3, R6
- [ ] T3 — Procedural animated creatures and night habitat · after: T1 · verify: `npm run build` + screenshot review · covers: US-1, US-6
- [ ] T4 — Manual breeding loop: select, nest, next generation, validation, new game · after: T2, T3 · verify: browser walkthrough · covers: US-2, R4, R6
- [ ] T5 — Automatic breeder: trait goals, intensity, speed, pause · after: T4 · verify: `npm test` + browser · covers: US-3, R5
- [ ] T6 — Science drawer: genotype inspector and charts · after: T5 · verify: browser walkthrough · covers: US-5
- [ ] T7 — Independent review, fixes, polish, README · after: T6 · verify: `npm test && npm run build`

## Verification
Tests: Mendelian ratios (about 3:1) over large samples, known inbreeding coefficients (full siblings = 0.25),
same seed gives same population, selection shifts a polygenic mean. Browser: breed by hand, run 50 automatic
generations, check charts, screenshot review.

## Rulings

## Progress log
