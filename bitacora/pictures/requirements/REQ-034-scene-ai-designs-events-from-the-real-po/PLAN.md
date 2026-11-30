---
req: REQ-034
status: proposed
created: 2026-11-20
---
# Plan — REQ-034 — Scene AI designs events from the real pool

## Approach
Two tool calls behind flag `TALLER_EVENTO_POOL`: `disenar_evento` builds the room plus today's template as a placeholder (with pool palette) and returns a compact design brief (zones, 2–3 pool palettes, 24–32 real candidates by role); the model then calls `componer_evento` choosing pool ids per zone/slot, the server places them (zone slots, measured size, room limits) and publishes each piece live. Fallback is structural: if the model never composes or the pool fails, the placeholder hall stays. Alternative considered: a server-side planner like ADR 0002 (no model criteria) and a single tool (too large a schema).

## Global constraints
AGENTS.md layering; flag default off; old saved scenes load unchanged; ≤300 nodes; nothing beyond ceiling/walls; never invent products; ≤40k tokens/round; deterministic tests, Haiku eval, Gemini ≤20 calls with budget.

## Tasks
- T1 (M0, 0.5 d) Extract `colocarRecetaPool` from `colocarDelPool`; `onProgress` in pool deps; options param in `planEventSteps`/`composicionDe` seed; golden test unchanged behaviour.
- T2 (M1, 2 d) `src/lib/globos3d/evento-pool/` candidatas.ts (score+role+seeded sampling), paleta-del-pool.ts (palettes from item colours + approved schemes, `encajaEnPaleta`), brief.ts (≤120 chars/line, ~1.5k tokens), async read via ensamble port; fixture tests.
- T3 (M2, 3 d) ranuras.ts zone slots; `componerEventoSteps` (validate, budget, remove placeholder salon pieces only, place, colour rules, recolour generated pieces, register, yield per piece, review overlaps/out-of-room/empty zones); optional `salon.diseno` record + legacy fixture test.
- T4 (M3, 1.5–2 d) Flag, declarations (compact enums), prompt variant with design criteria, fallback triggers logged, routing.
- T5 (M4, 1 d) Random seed stored; «otra opción» excludes previous main piece; variety tests.
- T6 (M5, 2 d) eval/salon-diseno: 10 requests × 3 runs, deterministic metrics + Haiku judge rubric; Gemini ≤20 calls vs flag-off baseline.
- T7 (M6, 0.5 d) ADR + rollout (flag on in 3010, then production after owner review).

## Verification
Per task: affected tests, eslint, tsc. End: eval report (pool share, theme match, palette adherence, room fit, zones complete, variety, tokens/round, seconds) and owner review on 3010 before enabling in production.

## Rulings
- 2026-11-20 owner: palette from pool; keep colours if they fit; ≤ ~40 s; different each time.

## Progress log
<!-- One line per meaningful step, so work survives a context reset. -->
