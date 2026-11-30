# PLAN — REQ-035 Inspiración

Branch `feat/inspiracion` from `integ/req-021-pilot`; worktree `~/dev/pictures-wt/inspiracion`. Code/commits in English, UI in Spanish.
Design source: `~/dev/pictures-infra/taller-2026-11-20/inspiracion-propuesta/project/{Main,Detalle,Movil}.dc.html` (approved canvas with
owner changes D5/D6; remove the «Pruébala con otros colores» block and every text under wall photos).

## M1 — Data, storage and API (backend)
- Migration: table `inspiracion_items` (R2) + indexes on published/order and GIN on the tag arrays.
- Repository + zod schemas; GET list (published only for users; all for admins) with filters (celebration, topic, colour family) and
  counts per option for the current combination; GET one; admin POST/PATCH/DELETE/reorder (R3), optimistic `updated_at` check.
- Photo upload endpoint reusing the decoration reference images storage; server resize (wall ~600 px wide, detail ~1600 px) (R4).
- Suggestion endpoint: given a pool item id → celebrations, topics, top-3 colour families (R5; port the rule of the inventory script).
- Tests for repository, permissions, schemas, suggestion rule.

## M2 — Wall + detail pages (users)
- Studio bar tab «Inspiración» (textos-herramientas + BarraEstudio) and route `/inspiracion` (R1).
- Wall: filters panel (one small grey title line), masonry of photos only, hover/focus actions, empty states, pagination, mobile layout.
- Detail: big photo, chips, «Qué lleva» from the linked pool item (balloon count, formats) when linked, «Abrir en el Taller» (R6, R8),
  «Más como esta» by shared tags.
- Component tests (render, filters, empty states).

## M3 — Admin panel on the page
- «Agregar idea» (gestionar_catalogo only): upload photo, alt text, search/link a pool item, suggested tags shown pre-checked,
  publish/draft; edit, hide/show, delete with confirmation, drag or arrows to reorder.

## M4 — Publish from the gallery + agent/MCP
- «Publicar en Inspiración» action in /3d/decoraciones (VistaGrande / ficha) opening the same form pre-linked.
- Agent/MCP tools: `inspiracion_listar`, `inspiracion_agregar` (photo URL or upload id + item + tags), `inspiracion_editar`; compact
  descriptions (prompt guard).

## Verification per milestone
`npx tsc --noEmit -p .`; new tests; `src/lib/globos3d` + `src/lib/mcp-escenas` folders when tools change (M4); component tests without
`--conditions=react-server`, server ones with it; screenshots of the wall/detail with seeded TEST data in a local DB only (production
starts empty: never seed real data).
