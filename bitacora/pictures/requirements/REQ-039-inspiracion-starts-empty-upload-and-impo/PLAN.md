---
req: REQ-039
status: in-progress
created: 2026-12-03
---
# Plan — Inspiracion starts empty: loading screen, then the new gallery, idea view and Free menu

## Approach
Extend the existing curated-card tables (`inspiracion_items`, admin API and photo storage, REQ-035) with the idea's data, build the
loading screen and ship it first, then switch `/inspiracion` to read only published ideas in the approved design. The catalogue
(`pool_items`) is not written. Alternative rejected: creating `pool_items` rows from uploads, which would change what the Taller and the
AI see.

## Global constraints
R1–R4 of the spec. No AI calls. Backup before the production migration; rollback tag before each deploy. Writes are tested on a
disposable local database, never through the local app that uses production.

## Tasks
M1 — loading screen, live first
- [ ] T1 — Additive migration 120: idea fields on `inspiracion_items` (name, description, kind, styles, places, techniques, colours with
  quantities per size, dimensions) and a favourites table for these ideas · verify: migrate dry run + disposable DB · covers: R2, R3
- [ ] T2 — Schemas, repository and API: draft/publish rule, Sempertex code validation, derived colour words, optional copy from a
  catalogue decoration · after: T1 · verify: node tests · covers: US-1, R1
- [ ] T3 — `/inspiracion/cargar`: multi-photo drop, draft list with missing fields, edit form, publish one or many, delete; route map
  entry · after: T2 · verify: tests, `npm run routes:check`, browser walk · covers: US-1
- [ ] T4 — Lint, types, tests, build; backup, migration, deploy; confirm in production · after: T3

M2 — new gallery and idea view (empty until ideas are published)
- [ ] T5 — Wall, filters, counts, search, similar, saved and detail data from published ideas · after: T2 · covers: US-2, US-3
- [ ] T6 — Approved design: centred hero and search, occasion tiles, filter bar, grid, empty state, large idea view with store links;
  old pool wall and «Selección del equipo» block removed · after: T5 · covers: US-2, US-3
- [ ] T7 — Boceto starts from an uploaded idea (colours and structure) · after: T5 · covers: US-3

M3 — Free navigation
- [ ] T8 — Minimal sidebar and landing on `/inspiracion` for Free; «Mis proyectos» and WhatsApp inside «Mi cuenta»; others unchanged ·
  after: T6 · covers: US-4
- [ ] T9 — Full checks, screenshots at 1876×1002, 1280×800 and 390, rollback tag, deploy, production verification · after: T4, T7, T8

## Verification
On the disposable database: drop several photos, complete and publish some, check they alone appear with filters, similar and saved, and
that an unpublished one does not. In production after each deploy: pages answer, a Free test account sees the intended navigation, the
catalogue row count is unchanged.

## Rulings

## Progress log
- 2026-12-03: plan written.
- 2026-12-03: owner approved («apruebo»), accepting the recommended timing: loading screen live first; the gallery switches when the owner says.
- 2026-12-03: worktree `~/dev/pictures-wt/inspiracion-carga` (feat/inspiracion-carga) with disposable DB container `req039-db` (127.0.0.1:55439; .env.local repointed); T1–T2 delegated to a headless Sonnet on claude-personal (brief in scratchpad `req039/`).
- 2026-12-03 10:38: server side committed (7d00cc09d, branch feat/inspiracion-carga, report in scratchpad `req039/contract.md`). Three lean Sonnet agents on claude-personal started in parallel: loading screen (worktree inspiracion-carga), gallery+idea view+Boceto seed (inspiracion-galeria), Free navigation (inspiracion-menu-free); quota watcher pauses them at 75 % of claude-personal 5 h. claude-personal sign-in expires between 2026-12-09 and 12.
- 2026-12-03 10:42: gallery and Free-menu agents paused for claude-personal quota (58 %); to relaunch on claude-work after 11:19. Watcher: scratchpad `req039/vigia.sh` (72 %).
- 2026-12-03 11:12: M1 verified, migration 120 applied in production (backup first), main a42faf41e pushed; waiting for perseo deploy. Rollback: tag rollback/pre-req039-m1 (the migration is additive).
- 2026-12-03 11:25: M1 deployed to perseo (a42faf41e). M2 (ed4169b65) and M3 (1de7c3e93) committed on their branches, waiting for the owner to switch.
- 2026-12-03 12:11: owner switched M2+M3 («mandalo a prod»); with REQ-040, main aa3849069. Rollback: tag rollback/pre-req039-m2 (migrations 120/121 are additive).
