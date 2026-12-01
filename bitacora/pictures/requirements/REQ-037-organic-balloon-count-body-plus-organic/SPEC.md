---
id: REQ-037
status: ready
created: 2026-12-01
track: deep
---
# REQ-037 — Organic balloon count: body plus organic additions by tie unit

<!-- status: clarifying → ready → planned → in-progress → done | dropped -->

## Problem & goal
Phase 1 (REQ-026/029, daily ring training) counts classic columns and arches as rings × 4 with 5.13 % MAPE on the
frozen exam. Organic pieces are still counted by the generic blend (detector + CountGD + CountGD++), which converged
after 13 lab rounds at ~13.6 % in-domain and 25.2 % on web_dev overall, with organic arches over-counted by +11 %. The lab showed that
"visible + hidden" methods, 3D-trained heads and VLM totals do not transfer to real photos; what worked for classics
was team labels on a structural unit plus an exact rule.

Owner model (2026-12-01): every organic piece is built on a classic structure, in one of two ways:
1. a classic body whose rings alternate sizes / inflation;
2. a classic body with balloons tied on top, in tie units (single, duo, trio, quartet, quintet) of different sizes.

So **total = body (rings × 4|5) + Σ organic additions (unit size)**, and the labels also give the bill of materials
by Sempertex reference.

**Success looks like:** on a frozen organic exam labelled by the team, organic total MAPE ≤ 12 % and at most 10 %
under-count per photo on the median; beats the production blend on the same exam; daily training + promotion like
phase 1.

## Users / actors / stakeholders
- Labelling team (Carmen, Leonar) — mark body rings and addition units in the training tool.
- Contador customers — receive the organic count and per-reference materials list.
- Owner (David) — approves the catalogue and promotion rule; William copied on the daily benchmark mail.

## Scope (in)
### US-1 (P1, Must) — Label organic pieces by tie unit
As a labeller, in a new, separate training section (Entrenamiento › Conteo orgánico, own table), I mark one point per body ring
(4|5, reference) and one point per addition unit (type 1–5, reference) so a photo yields body + additions without a
point per balloon.
**Acceptance:**
- Given an organic photo, when I save body rings and addition units, then the row stores per-unit type and
  reference and the derived total = Σ unit balloons.
- Given the ring training section, when the organic section ships, then the ring tool, table, export and lane are
  untouched (D-158).

### US-2 (P1, Must) — Organic photo queue and frozen exam
Collect ~300 real organic photos (web + production, same dedup as the dense set: sha256 + dHash + SIFT against all
training and both exams) into the pending queue; the first ~100 team-confirmed, stratified by way 1/2 and density,
become the frozen organic exam.
**Acceptance:** exam file frozen once with zero overlap with training (hash + source page); never trained on.

### US-3 (P1, Must) — Labelling agreement check
Before training, two labellers mark the same 30 organic photos.
**Acceptance:** report per-unit-type agreement and total agreement; unit types whose agreement is poor are merged
before training (the agreement is the realistic ceiling for the AI).

### US-4 (P1, Must) — Organic counting model
Body: a new detector trained only on organic body-ring labels (not fine-tuned from the ring champion, D-158),
robust to rings hidden under additions. Additions: detector of
addition units with type and reference. Total = rings × balloons per ring + Σ additions.
**Acceptance:** measured on the frozen organic exam against the production blend; per-reference error reported.

### US-5 (P2, Should) — Model proposes, team corrects
The upload proposal (REQ-029) also proposes addition units for organic photos so labelling becomes correction.

### US-6 (P2, Should) — Daily training + benchmark lane for organics
A new organic lane, separate from the ring lane (D-158): own champion, own exam, own schedule slot, benchmark on
advin, mail, automatic promotion only if it wins.

### US-7 (P3, Could) — Contador uses the organic champion
Production Contador answers organic pieces with body + additions and the materials list by reference, only when
the organic champion beats the blend on the exam.

## Out of scope
- Photos with a known real balloon total (none available now).
- Colour per unit (later phase).
- Foil, letters, numbers, twisting (260) balloons, walls and figures.
- Generated images as truth unless team-confirmed; never in validation or exam (existing rule).
- Changing the classic ring lane or its champion.

## Requirements
- R1. Tie units are: single (1), duo (2), trio (3), quartet (4), quintet (5).
- R2. References are exactly R5, R9, R12, R18, R24, R36 (no R6, no R40). The labeller marks the exact reference.
- R3. A unit has one reference; a rare mixed unit is marked with its dominant reference.
- R4. Body rings are quartets or quintets laid along the piece path; the labeller marks them also where additions
  cover them, following the path.
- R5. Total per photo = Σ over body rings and addition units of the unit's balloon count.
- R6. The organic exam is frozen once and is never used for training or model selection beyond the final check.
- R7. A candidate is promoted only if it beats the champion on the organic exam under the phase 1 rule
  (coverage ≥ 0.9, lower MAPE, no group with n ≥ 10 worse by > 2 pp).
- R9. Label format (D-159): per photo way (alternada|con_adiciones|ambas), mounting (pared|exenta|no_se), probable back
  additions, complete piece; per piece type and segments; per segment visible ends and rings ordered along the path,
  each ring with 4|5|unknown, reference|unknown and covered state (visible|partial|covered); per addition unit point,
  type 1–5|unknown, reference|unknown, mixed flag and radius. Unknown is stored as unknown, never defaulted.
- R8. The organic training is completely separate (D-158): own table, queue, exam, models and lane; nothing organic
  is written to the ring table, dataset, exam or lane, and the ring pipeline is not modified.

## UI (only if there is user-facing UI)
- Users and primary task: labellers marking units on a photo in a new Entrenamiento › Conteo orgánico section.
- Visual direction / existing design system or brand: same look and interaction as the ring tool, plus a unit-type
  and reference picker; nothing new in style.
- States, breakpoints and accessibility constraints: same as the current tool (desktop first).

## Edge cases & errors
- Way 1 piece (no additions): body only, additions = 0; no need to classify the photo.
- Heavily covered body: body rings inferred along the path; measured separately on the exam (main risk).
- Free-standing piece with additions on the hidden back: assumption below; flagged in the photo label.
- Unit type unsure to the labeller: marks what is seen; agreement check (US-3) decides merges.

## Constraints
- New production table for organic labels (confirmed rows only are truth); `entrenamiento_anillos` is not changed.
- GPU: RTX A3000 6 GB under `flock ~/.cache/presentaciones/gpu.lock`; server benchmark one model at a time.
- Labelling time of two people is the bottleneck.
- Infra code in `~/dev/pictures-infra/conteo/`; app changes through worktrees and PRs.

## Priorities & phases
- M1 (Must): catalogue in glossary + labelling tool with units/references + organic queue (~300).
- M2 (Must): agreement check on 30 photos + frozen organic exam (~100).
- M3 (Must): models (body + additions), judged on the exam vs the production blend; model approach decided by a
  three-advocate debate + judge (LG-002) run during M1–M2.
- M4 (Should): proposal on upload + daily organic lane.
- M5 (Could): production Contador with materials list.

## Timeline & dependencies
- Depends on team labelling throughput; M3 waits for ≥ ~300 confirmed organic photos.
- Phase 1 ring lane keeps running in parallel.

## Assumptions
- Additions on wall-mounted pieces are on the visible front/sides; for free-standing pieces a back factor is
  measured later — not modelled in the MVP.
- Every organic piece has a body; a piece without rings is labelled as additions only.
- A duo of R5 tucked in a gap is one duo unit (2 balloons), not two singles.

## Coverage
| Topic | State |
|---|---|
| Goal & problem | Clear |
| Users / actors | Clear |
| Scope | Clear |
| Out of scope | Clear |
| Flows & behavior | Clear |
| Edge cases | Partial (free-standing back additions: assumption) |
| Acceptance criteria | Clear |
| Constraints | Clear |
| UI / design direction | Clear |
| Priorities & phases | Clear |
| Timeline | Partial (labelling throughput unknown) |

## Clarifications
### Round 1–6 — 2026-12-01
- Q: Next phase target? → A: organics; think carefully about how.
- Q: Organic photos with known totals? → A: not available now.
- Q: How is an organic built? → A: two ways, both on a classic structure: alternate sizes/inflation, or tie balloons
  of different sizes on top.
- Q: How to model it? → A: two concepts: body and organic additions.
- Q: One point per added balloon? → A: no — inefficient and structurally wrong; additions are organic
  substructures.
- Q: Which units? → A: single, duo, trio, quartet, quintet, plus define sizes.
- Q: One reference per unit? → A: usually yes (dominant if mixed).
- Q: Exact reference or relative to the body? → A: exact reference.
- Q: R6, R40? → A: do not exist; references are R5, R9, R12, R18, R24, R36.
- Q: Agreement check on 30 photos before training? → A: agreed.
- Q: Extend the ring tool/lane? → A: no — completely new training, do not poison the ring count (D-158).
