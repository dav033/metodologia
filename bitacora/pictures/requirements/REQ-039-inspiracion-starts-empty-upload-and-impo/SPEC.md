---
id: REQ-039
status: in-progress
created: 2026-12-03
track: standard
---
# REQ-039 — Inspiracion starts empty: upload and import, then the new Free gallery and idea view live

<!-- status: clarifying → ready → planned → in-progress → done | dropped -->

## Problem & goal
Owner, on the approved Free Inspiración proposal (http://localhost:3000/inspiracion-free/): implement it in production. Inspiración must
be empty by default; as content is added, its information and relations are built. The way to upload or import that information comes
first.

**Success looks like:** an administrator loads a set of decorations (photos and data), reviews and publishes them, and they appear in the
new gallery and idea view with their filters and similar ideas, with nothing shown before that.

## Findings (read on 2026-12-03, main at 4b7fdf9e9)
- The wall `/inspiracion` shows 1,252 `pool_items` (production, read-only count); 592 of them have no recipe and no colours.
- `pool_items` is also read by the Taller, the scene AI, the Boceto base structures and `/3d/decoraciones`; deleting or deactivating
  rows would affect them.
- A curated-card system already exists (REQ-035): table `inspiracion_items` (migration 093, starts empty; 0 rows today), admin UI in
  `src/components/inspiracion/admin/`, API `/api/inspiracion`, MCP `inspiracion_*`; permission `gestionar_catalogo`. It stores a photo,
  alt text, an optional linked pool item, celebrations, topics and colour families. One photo at a time; no name, description, balloon
  quantities, sizes or dimensions; no bulk import.
- `inspiracion_favoritos` (by `pool_item_id`) has 0 rows.
- Reusable: S3-compatible image storage with signature checks (`manejadores-foto.ts`, JPEG/PNG/WebP, 4 MiB); photo-to-Sempertex colour
  measurement (`src/lib/ia/amaterasu/color-sempertex.ts`); balloon counting (`/api/contador`). No endpoint classifies occasion, type or
  style from a photo.

## Users / actors / stakeholders
- Accounts with `gestionar_catalogo` (internal employees and administrators) load and publish. (assumption)
- Free users browse the published ideas.

## Scope (in)
### US-1 (P1, Must) — Load ideas from a screen in the app
As an administrator, I drop many photos at once; each becomes a draft that I complete in a form, and I publish one or many.
**Acceptance:**
- Given N valid photos dropped on `/inspiracion/cargar`, then N drafts exist and none is visible to users.
- Given a draft with photo, name and at least one occasion, when I publish it, then it appears in the wall; otherwise publishing is
  refused naming what is missing.
- Given the optional link to a catalogue decoration, then its name, colours, quantities and dimensions can be copied into the draft
  without any AI call.
### US-2 (P1, Must) — The wall shows only what was published, in the approved design
- Given no published idea, then users see an empty state pointing to the Boceto and administrators see «Cargar ideas».
- Given published ideas, then occasion tiles, counts, type and colour filters, text search, similar ideas and saved ideas are computed
  from them alone.
### US-3 (P1, Must) — Idea view
- The large view approved in the proposal, showing only the data the idea has; «Usar en el Boceto» brings its colours and structure.
### US-4 (P1, Must) — Free navigation
- Free accounts land on `/inspiracion` with the minimal sidebar; «Mis proyectos» and WhatsApp are inside «Mi cuenta». Other plans keep
  their navigation.

## Out of scope
- Any AI call (owner), Excel/CSV or bulk data import (owner chose screen only), importing or deleting the 1,252 catalogue ideas, search
  by photo (needs embeddings), prices, passing the list into the Calculadora.

## Requirements
- R1. Only accounts with `gestionar_catalogo` can create, edit, publish or delete ideas; every input is validated server-side.
- R2. Colours are Sempertex references; quantities are per colour and size; all fields beyond photo, name and occasion are optional.
- R3. `pool_items` is neither deleted nor modified.
- R4. New interface text exists in Spanish and English; content is entered in Spanish.

## UI (only if there is user-facing UI)
- Users and primary task: administrators load ideas; Free users find one and take it to the Boceto.
- Visual direction / existing design system or brand: the approved proposal (D-179, D-180); `@bitacora/ui` components.
- States, breakpoints and accessibility constraints: empty, loading, error; 1876×1002, 1280×800, 390; keyboard and focus.

## Edge cases & errors
- Wrong type or over 4 MiB photo: refused with the reason, other photos continue. Concurrent edit: 409 and reload (existing rule).
- Deleted or unpublished idea: leaves the wall, similar and saved lists.

## Constraints
- Local app uses the single production database: write tests run against a disposable local database.
- Production migration only after a backup; rollback tag before deploy.

## Priorities & phases
- M1 loading screen (live first), M2 new wall and idea view, M3 Free navigation.

## Timeline & dependencies
- No date given.

## Assumptions
- `gestionar_catalogo` accounts (internal employees and administrators) load and publish.
- Uploaded ideas live in the Inspiración tables, not in `pool_items`, so the Taller and the AI are unchanged.
- «Mis proyectos» and WhatsApp move inside «Mi cuenta» (D-179 left this open).
- The existing «Selección del equipo» cards (0 today) become the wall.

## Coverage
| Topic | State |
|---|---|
| Goal & problem | Clear |
| Users / actors | Clear |
| Scope | Clear |
| Out of scope | Clear |
| Flows & behavior | Clear |
| Edge cases | Clear |
| Acceptance criteria | Clear |
| Constraints | Clear |
| UI / design direction | Clear (approved proposal) |
| Priorities & phases | Clear |
| Timeline | Deferred |

## Clarifications
### Round 1 — 2026-12-03
- Q: What does «empty by default» mean? → A: start at zero without deleting the catalogue.
- Q: How is information loaded? → A: only from a screen in the app.
- Q: Should AI fill data from the photo? → A: no AI.
- Q: Who sees the new design? → A: new gallery for everyone, new menu and landing only for Free.
