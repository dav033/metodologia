---
id: REQ-034
status: clarifying
created: 2026-11-20
track: standard
---
# REQ-034 — Scene AI designs events from the real pool

<!-- status: clarifying → ready → planned → in-progress → done | dropped -->

## Problem & goal
Today «un salón de Halloween» is a fixed template: the model only passes {tipo_evento, tematica, alcance} to `planificar_evento`; colours come from a fixed table (`coloresDeTema`), backdrop from `POR_CELEBRACION`, entrance by hash, 1–3 library ideas by hash, always recoloured. Same request → same hall. Goal: the model designs the event with criteria, assembled from REAL pool decorations (3,320 live items, 2,727 with buildable recipes; e.g. 358 Halloween, 77 quinceañera), with the template only as fallback.

## Users / actors / stakeholders
Decorators using the Taller AI chat (web, production model gemini-3.6-flash); owner David.

## Scope (in)
### US-1 (P1, Must) — Designed hall from the pool
A themed event request yields a hall whose backdrop, entrance and dessert zones use real pool pieces chosen by the model by id and zone; the server places them inside the room.
### US-2 (P1, Must) — Palette from the pool
Without user colours, the palette comes from the pool (dominant palettes of the theme's pieces or approved celebration schemes); the fixed table only when the pool returns nothing.
### US-3 (P1, Must) — Respect original colours
Pool pieces keep their colours when they fit the palette; recolour only when the user named colours.
### US-4 (P2, Should) — Variety
Same request → different design (random seed stored in the scene); «otra opción» never repeats the main piece.
### US-5 (P1, Must) — Fallback
Pool error, too few candidates, or the model not composing → today's hall (with pool palette), stated in the answer.

## Out of scope
Streaming transport (separate live-view fix); pool centrepieces/ceiling (M4b optional); thumbnails/vision in the brief; changing the production model.

## Requirements
- R1 Two tools behind flag `TALLER_EVENTO_POOL` (default off): `disenar_evento` (builds room + placeholder, returns compact brief: free zones, 2–3 pool palettes, 24–32 candidates ≤120 chars each) and `componer_evento` ({paleta?, piezas:[{id, zona, lugar, ancho_cm?}]}).
- R2 Placement server-side by zone slots; scale clamped by category; reject (not squeeze) pieces that break ceiling/walls; ≤300 nodes with reserve.
- R3 Only pieces with a recipe accepted by `nodosDeReceta`; templates excluded in salon mode (D-098); never invent products.
- R4 Optional `salon.diseno` record (seed, palette, pool ids); old saved scenes load byte-identical.
- R5 Each placed piece publishes a partial scene (live view).
- R6 ≤40k input tokens per round; big request ≤ ~40 s on Gemini.

## Edge cases & errors
Pool down/timeout; theme with <2 principal candidates; pieces too big for the room; user colours unknown; re-composing a zone replaces it; user's own pieces never removed.

## Constraints
AGENTS.md layering; deterministic tests without paid providers; eval with local Haiku, Gemini ≤20 calls with explicit budget at the end.

## UI / design contract
No new UI; chat answer in decorator language (tone rules).

## Priorities & phases
M0 refactor → M1 brief+palette → M2 compose → M3 wiring/flag/fallback → M4 variety → M5 eval → M6 ADR/rollout.

## Timeline & dependencies
~10–11 days of agent work; depends on the live-view fix (route.ts one-line overlap).

## Assumptions
Pool metadata (celebrations, colors, scale, recipes) is good enough to rank; candidates fit in ~1.5k tokens.

## Coverage
US-1: R1,R2,R3,R5 · US-2: R1 · US-3: R2 · US-4: R4 · US-5: R1.

## Clarifications
2026-11-20 owner: (1) model designs, template fallback; (2) from real pool; palette from pool; keep original colours if they fit, recolour only when user named colours; ≤ ~40 s; different each time.
