---
id: REQ-035
status: done (integrado en pilot f76a12560 el 23 nov 10:12; orquestado a mano, sin el proceso de la metodología)
created: 2026-11-23
track: standard
---
# REQ-035 — Inspiración: muro tipo Pinterest con fotos reales de decoraciones Pictures

## Problem & goal
Users open Pictures and do not know where to start. The owner wants a main page, «Inspiración», at the same level as Chat, Contador,
Calculadora, Taller 3D and Boceto: a Pinterest-like wall of REAL photos of decorations curated by the administrators, filterable by
colour, celebration and style, from which a user opens the linked decoration in the Taller and adapts it.

**Success looks like:** an administrator publishes a photo card in under a minute (photo + suggested tags confirmed + linked decoration);
a user finds ideas by colour/celebration/style in two taps and opens one in the Taller with its real pieces.

## Users / actors / stakeholders
- Users with access to the studio tools (same audience as the Taller): browse, filter, open in the Taller.
- Administrators (`gestionar_catalogo`): add, edit, order, hide and delete cards, from the page itself, from the pool gallery, or through
  the agent/MCP.
- Owner (David): approved the design canvas https://claude.ai/artifact/PxR1YiyzcNphwmB6MxaPkg (23 Nov 2026), with the changes below.

## Decisions taken in the interview (owner, 23 Nov 2026, 08:45)
- D1. Main page at the level of the other studio tools (new tab in the studio bar), not inside /3d/decoraciones.
- D2. Each card = a real photo uploaded by an administrator + an optional linked decoration/scene of the pool; with a link it offers
  «Abrir en el Taller», without one it shows but does not offer to open.
- D3. Administrators add cards from (a) an admin panel on the page, (b) a «Publicar en Inspiración» action in the pool gallery,
  (c) agent/MCP tools.
- D4. Tags (celebrations, styles, colour families) are SUGGESTED from the linked decoration and confirmed/edited by the admin before
  publishing.
- D5. The wall starts EMPTY: no seeded cards; only administrators fill it.
- D6. No «Pruébala con otros colores» (images are real photos). No text under the images on the wall: only the photo; on hover/focus
  the actions «Ver idea» and «Abrir en el Taller».
- Later (noted, not now): publishing the page without login.

## Scope (in)
### US-1 (P1, Must) — Browse and filter the wall
As a user, I want a wall of real photos filterable by celebration, style and colour so that I find an idea fast.
**Acceptance:**
- Given published cards, when I open «Inspiración», then I see a masonry wall of photos only (no text under them) and the filters
  «Qué celebras», «Estilo» (first 9, «Más estilos») and «Color» (swatches), each option with its count under the other active filters.
- Given a filter combination with no cards, then I see an empty state that offers to remove the colour/style filter.
- Given no published cards, then users see an empty state that says ideas will appear here soon; administrators see «Agregar idea».
### US-2 (P1, Must) — See an idea and open it in the Taller
As a user, I want the detail of a card (big photo, celebration/style chips, what it includes from the linked decoration) and a button
that opens the linked decoration in the Taller as a new project, so that I can adapt it.
### US-3 (P1, Must) — Admin panel on the page
As an administrator, I want «Agregar idea» on the page: upload a photo, link a pool decoration (search), get suggested tags, confirm,
publish; edit, reorder, hide/show and delete cards.
### US-4 (P2, Should) — Publish from the pool gallery
As an administrator, I want «Publicar en Inspiración» on a decoration of /3d/decoraciones that opens the same form pre-linked.
### US-5 (P2, Should) — Agent/MCP tools
As an administrator, I want the agent/MCP to list, add (with a photo already uploaded or a URL I give) and edit cards.
### US-6 (P2, Should) — Mobile
The wall works at phone width: 2 columns, sliding chips and swatches (design artboard «Inspiración · móvil»).

## Out of scope
- Public page without login (later). Recolouring/palette preview. User-submitted cards. Likes/saves synced across devices (a local
  «Guardar idea» may come later).

## Requirements
- R1. The studio bar shall show «Inspiración» to users who can use the studio tools; the route renders server-side with their session.
- R2. Cards are stored in a new table (photo key/URL, width/height, linked pool item id nullable, celebrations[], topics[],
  palette_families[], order, published, created_by, timestamps, soft delete); no rows are seeded.
- R3. Only accounts with `gestionar_catalogo` can create, edit, reorder, hide or delete cards; every mutation is validated with zod and
  logged with the actor.
- R4. Photo uploads accept JPEG/PNG/WebP up to a size limit, are re-encoded/resized server-side (wall and detail sizes) and stored with
  the same storage the decoration reference images already use.
- R5. When an admin links a pool item, the system shall suggest its celebrations, topics and dominant colour families (the colour-family
  rule of inspiracion-propuesta/inventario/RESUMEN.md); the admin confirms before saving.
- R6. «Abrir en el Taller» shall open the linked decoration through the existing path that opens a pool item in the Taller.
- R7. Filters use the existing taxonomy (taxonomia-celebraciones.ts: celebrations, topics) and the 15 colour families; counts are computed
  for the current combination.
- R8. If a linked pool item is deleted or deactivated, the card stays visible without «Abrir en el Taller» and admins see a warning.
- R9. The wall loads published cards paginated (infinite scroll or «Ver más»), lazy-loading images.

## UI / design contract
- Approved direction: canvas https://claude.ai/artifact/PxR1YiyzcNphwmB6MxaPkg (artboards Main, Detalle, Movil) with D6 applied:
  neutral UI like the Taller, page title as one small grey line inside the filters panel, photos dominate.
- Accessibility: real buttons with aria-pressed for chips/swatches, alt text per photo (admin-provided or from the linked item's name),
  44 px targets on mobile, visible focus.

## Edge cases & errors
- Upload fails or wrong type → message with the reason, nothing saved. Linked item missing → card without Taller action (R8).
- Two admins editing the same card → last write wins with updated_at check (409 and reload message).

## Constraints
- Next.js app in the Pictures repo (line A integration branch `integ/req-021-pilot`; reaches main with the rest of line A, owner OK).
  Postgres migration numbered after the latest; reuse auth guards (`requireApiPermission`), storage and pool repository.
- Agent prompt has ~3 tokens of margin under the 38,500 guard: new tools need compact descriptions with detail in consultar_herramienta.

## Priorities & phases
- MVP (M1–M3): US-1, US-2, US-3, US-6. Then M4: US-4, US-5.
