# pictures — Decision log

## D-135 — Product MCP direction; omit curator and PostgreSQL gateway from the target view
- **Date:** 2026-11-27 · **Status:** Accepted
- **Owner direction:** PostgreSQL gateway and Curador are not needed in the intended architecture; omit them from the diagram. MCP is intended to become part of the product at a later stage, rather than merely a personal support tool.
- **Current action:** diagram-only removal of gateway/curator and their incident edges; MCP labeled as currently separate with future product integration. No deployed service disabled or removed. The preview worker remains while its purpose is explained from code.
- **Deferred:** MCP integration timing, packaging, user-facing tool scope and account/resource authorization. No integration implementation inferred from this direction. Diagram rollback is regeneration from the prior version.

## D-134 — Plan removal of the obsolete hosting-timeout workaround
- **Date:** 2026-11-27 · **Status:** Accepted
- **Owner direction:** Netlify/Vercel long-request limits no longer justify the delegation mechanism. Budget its removal; do not include it as a required component of the target backend diagram.
- **Scope:** `enServidor`, its browser polling, request-forwarding endpoints and executor-only configuration/deployment. Inventory consumers and shared responsibilities first. Preserve genuine domain/render jobs and their lifecycle; this decision does not remove all asynchronous work.
- **Execution:** deferred, tracked by P-381. No service stopped and no application source changed. Preliminary complexity M; hours/cost require the consumer inventory. Rollback when implemented must restore the previous route/client/configuration revision together.

_Append-only. Newest at the bottom. Never delete or rewrite an entry: when a decision changes, add a new one
with `Supersedes: D-xxx` and edit only the old entry's `Status` line to `Superseded by D-yyy`._

<!-- Entry format:
## D-001 — <short title>
- **Date:** YYYY-MM-DD · **Status:** Accepted | Superseded by D-xxx | Reverted
- **Context:** why this came up
- **Decision:** what we chose
- **Alternatives:** option — why rejected
- **Consequences:** + good / − cost or risk
- **Source:** [day log](YYYY-MM/Wn/YYYY-MM-DD.md) · REQ-xxx (if any)
-->

## D-001 — Sempertex ideas are built lazily
- **Date:** 2026-10-08 · **Status:** Accepted
- **Context:** importing the Library evaluated and built all 393 ideas: 18.6 s of pure JS; /3d froze ~20 s in production.
- **Decision:** every idea computes its content on first access (memoized getter); `BIBLIOTECA_FABRICA` never touches `contenido`; Library index runs in a Web Worker; `test-carga-3d` fails over 500 ms.
- **Alternatives:** precompute a static JSON index at build time — deferred, still an option for the Library counts.
- **Consequences:** + /3d loads in ~2 s / − heavy ideas (e.g. #471, ~6 s) show "Armando…" when opened.
- **Source:** [day log](2026-10/W2/2026-10-08.md) · commit ef70eb7e

## D-002 — Viewer draws by batches and only on change
- **Date:** 2026-10-08 · **Status:** Accepted
- **Context:** every edit rebuilt all meshes (one LatheGeometry + material per balloon) and it rendered 60 fps idle.
- **Decision:** instanced batches per (geometry, material), per-node fingerprints for incremental rebuild, render on demand, shadow map only on scene change; lower detail in editor, high quality kept for capture.
- **Consequences:** + 536→36 draw calls, select ~800→60–90 ms / − clear balloons look more opaque in the editor.
- **Source:** commit 7b168359

## D-003 — Keep FLUX.2 /edit for the 3D photo; closed inventory in the prompt
- **Date:** 2026-10-08 · **Status:** Accepted
- **Context:** FLUX invented pieces (extra tree, tables, second pumpkin). Experiment (US$0.52 of 0.60 cap) compared FLUX.2 edit vs FLUX.1 i2i 0.35/0.55 vs ControlNet canny+depth.
- **Decision:** keep FLUX.2 with "Igual al visor" room, closed per-piece inventory and organic silhouettes; FLUX.1 variants stay only in `scripts/exp/render-fiel.ts`.
- **Alternatives:** FLUX.1 i2i / ControlNet — faithful (IoU 0.91–0.97) but do not look like photos.
- **Consequences:** + no invented objects / − colors drift (ΔE ~23); next: photoreal 3D or post color correction.
- **Source:** commits 84d04b70, 761bc2dc · `pictures-workspace/render-fiel/`

## D-004 — Editor redesign: rail + panels, full viewer, right inspector, solo editor
- **Date:** 2026-10-08 · **Status:** Accepted
- **Context:** owner found the editor's UX poor: 9 mixed tabs, endless left column, no selection inspector.
- **Decision:** approved mockups https://claude.ai/artifact/2JLXNGsiCaEukgh5KV3Scq; the 9 generator tabs become the solo editor of each type.
- **Consequences:** + one mental model (scene editor) / − large refactor of `Taller3D.tsx` and panels.
- **Source:** [day log](2026-10/W2/2026-10-08.md)

## D-005 — Idea digitization loop paused for performance/UX work
- **Date:** 2026-10-08 · **Status:** Accepted
- **Context:** owner: «pausemos el resto, centrémonos en rendimiento».
- **Decision:** stop the 10-minute loop after lot 26; state documented in repo `SEGUIMIENTO.md` (pause section).
- **Source:** [day log](2026-10/W2/2026-10-08.md)

## D-006 — FLUX color text uses official balloon hex and neutral light
- **Date:** 2026-10-08 · **Status:** Accepted
- **Context:** FLUX.2 warmed/darkened the whole photo and turned «Fashion Azul Caribe» (named "turquoise") green.
- **Decision:** every color goes with its `hexGlobo` («light aqua blue (#4BBBCF)»), room tones with hex and without "warm", plus color-fidelity and neutral white-balance sentences; MAX_DESCRIPCION 1400 → 1800.
- **Alternatives:** post-correct colors per piece — kept as next step if residual drift matters.
- **Consequences:** + mean per-piece ΔE ~25 → ~15 (experiment US$0.096) / − longer prompt (~2.6k chars).
- **Source:** commit c25490f1 · `scripts/exp/render-color.ts`

## D-007 · Parametric organic pieces keep their generator · 2026-10-08
Context: the owner finds structures rigid; photo garlands need any silhouette and must stay editable.
Decision: `organico` pieces may carry `generador` (today `trazo`); editors and the AI change the generator and
re-derive `opciones` (`piezaDeGenerador`). Recolor writes both. Organic-column question round answered with the
recommended defaults (three types: classic / irregular / freeform; to be built in REQ-001 step 2).
Alternatives: new piece type (touches every switch) · keep raw tramos (not editable). Source: REQ-001.

## D-008 · Photo → scene through a structured reading · 2026-10-08
Context: the owner wants the AI to recreate a Pinterest photo autonomously.
Decision: the model only READS the photo into `LecturaFoto` (catalog pieces in image coordinates, silhouettes with
thickness, decorator colour names + finish, sizes, foliage, backdrops, scale reference); `compilarLectura` builds the
scene deterministically (testable). The 13 owner photos are read by hand with the same format as the benchmark.
Alternatives: free-form tool calling from the image (untestable, drifts) · generating images (forbidden for Gemini).

## D-009 · Scene agent: stay on Gemini Flash, invest in tools and rules · 2026-10-08
Context: the AI changed whole pieces when asked for "the link-o-loons of Ramas" or "the colours of one size".
Decision: keep Flash; give it sight inside pieces (parts contract, `ver_pieza`, `buscar_en_escena`), a trade glossary,
selector-based precise edits verified by rebuild, layout/group tools, selection context, ask-when-ambiguous and an
evaluation bank. Every piece must be made of identifiable balloon types/products by parts. Source: owner, REQ-003.

## D-010 · Library RAG architecture · 2026-10-08
Decision: Neon Postgres + pgvector; embeddings for everything (text fichas + item photos + standard 3D renders);
Python does batch work (embeddings, analysis, rerank), Next does the online hybrid query (FTS + trigram + vectors, RRF,
hard filters) with in-memory fallback; code stays source of truth for factory items; owner items move to the DB;
taxonomy of ~60 celebrations + ~50 themes first. Alternatives: query through Python (extra hop to a hand-deployed VPS);
DB as editable source (later, with an admin). Source: owner, REQ-002.

## D-011 · Library classification by Claude subagents, not paid API calls · 2026-10-08
Context: REQ-002 step 1 planned a Gemini pass (cap US$1.00) to tag every item with celebrations and themes.
Decision: rules first (free), then Claude Sonnet 5.5 subagents at medium effort read batches of fichas and assign
celebraciones/temáticas with confidence and reason; output stored as versioned JSON; rule/model disagreements listed
for owner review. No paid Gemini calls for classification. Embeddings themselves still need the embedding API
(paid, capped, after REQ-004's spend ledger). Source: owner.

## D-012 · Photo → scene: measure with detection, never settle for the tools · 2026-10-08
Context: Gemini's eyeballed reading of a photo gets scale, balloon sizes, thickness and zones wrong (83 sparse balloons).
Decision: Gemini reads WHAT and WHERE (pieces, axis); a second Gemini pass detects every balloon (tiled box_2d + colour)
and backdrops; deterministic code measures scale, tier formats (by ratio, anchored on mediums), per-segment thickness/mix,
colours per tier/zone and anchors giants. Claude renders a reference first; missing engine capabilities are built, not
worked around. A colour is never changed to keep a format (drop the format instead). Source: owner.

## D-013 · Antagonistic review gates and the orphan-property rule · 2026-10-08
Decision: every branch and plan passes hostile senior reviewers (architecture, correctness, orphan properties, separation,
performance) before merge; every contract field must have a declared consumer (typed ledger test) or an explicit
"ignored" reason. Source: owner ("agentes antagónicos por donde haya", "propiedades que se pierden").

## D-014 · REQ-007 plan v1 rejected · 2026-10-08
Context: 3 antagonistic architects: customer already has the designer engine (Python ports, golden vectors, the SVG the
customer approves); Escena-as-API freezes the workshop; separation cosmetic; shadow in request path unsafe (9.3 s for
1 483 balloons). Decision: PLAN v2 (ADR on canonical engine first, real product separation, contracts in
contracts/domain/v1, offline shadow, versioned approvals). Owner decisions D1–D5 pending.

## D-015 · Automatic photo refinement stays OFF until owner-labelled calibration · 2026-10-08
Context: calibration over 4 owner photos × 28 known perturbations: capture/embedding noise is 0, but image-embedding
cosine does not separate small changes (moving 50 cm improved similarity in 2/4 photos). Decision: MARGEN_MEJORA 0.02,
RONDAS_AUTOMATICAS = 0; enable only after ~30 owner-labelled A/B rounds give a threshold that rejects bad rounds.

## D-016 · Merge order of the four review branches · 2026-10-08
e4m (refine) → e4q (materials, based on e4m) → e4p (furniture) → e4n (photo fidelity, last). Hand-resolve: `ambiente` in
e4m's `esquema-escena.ts`; per-viewer scenery caches in escena-globos.ts (no module-level env/material maps).

## D-017 · Viewer resources are per viewer, never module-level · 2026-10-09
Context: three branches independently re-introduced module-level caches holding GPU resources (env map, scenery
materials/geometries); a second viewer (capture, library thumbnail) disposing them turned metals/foil black.
Decision: every cache holding a GPU resource lives inside the viewer (`crearEscena` closure / per-viewer factories such
as `escenografia-visor.ts`) and is released in `destruir`; enforced by test-foil-visor (no module-level env) and
test-escenografia-visor (two viewers share nothing).

## D-018 · Bundled script font for text signs: Great Vibes (SIL OFL 1.1) · 2026-10-09
Context: system cursive fonts don't join letters and change text size per OS → non-deterministic captures.
Decision: bundle Great Vibes (woff2, OFL.txt included), loaded before rasterising; no silent fallback. Reversible:
another OFL script (Sacramento, Alex Brush) can be added per sign later if the owner prefers.

## D-019 · REQ-007 owner rulings: the 3D engine becomes canonical; two products, one engine · 2026-10-09
Context: REQ-007 PLAN v2 asked D1–D5. Owner (2026-10-09): "el motor 3D es el que va a [reemplazar] el Python, [que] no
nos sirve para nada… la pregunta es A y B"; "el chat normal todavía usa el motor viejo… lo 2D es básicamente el 3D del
plan modificado ligeramente; el 3D y el chat normal van a ser productos diferentes"; "el chat… es otro producto, va a
utilizar el motor, pero no se lo va a mostrar al usuario… podrá modificar cositas puntuales, pero no el nivel de
control del motor pro".
Decision: D1 = target (a) — globos3d is the canonical geometry/quantity engine — reached through (b): the customer chat
keeps its current (Python/designer) engine until each structure type passes parity with golden vectors, then switches
to globos3d. The customer "2D" view is the plan's 3D render lightly modified (not a separate drawing). Two products:
Taller 3D pro (full engine control) and the customer chat (engine hidden, a short list of point edits). D2–D5 still
use the PLAN recommendations unless the owner says otherwise; D4 (the exact edit list) still needs the owner.

## D-020 · REQ-007 D4: what the customer can edit · 2026-10-09
Context: D4 asked which edits the customer chat exposes. Owner: the customer asks the AI for changes and "más o menos
lo haga"; can change colours (colour references and colour proportions) and size proportions; cannot drag things,
create pieces or any fine control that depends on the browser 3D environment ("lo bonito del otro motor"). Later the
customer-side AI will be limited so it doesn't do "pro" things ("tiempo al tiempo").
Decision: customer edits = (1) natural-language requests to the AI, (2) colour references, (3) colour proportions,
(4) size proportions. No direct manipulation (drag/move/create/select-in-viewer) in the customer product. A future
capability limit for the customer AI is a separate, later item (not now).

## D-021 · Taller AI UX: direction B (side assistant with per-turn change cards) · 2026-10-09
Context: AI-UX audit of the Taller (10 ranked problems) and two directions (artifact Nuv9GST6YR9HmGgAMoDdMr). Owner:
"Me gusta la B".
Decision: build B — AI tab in the right panel ("Pieza | ✦ IA"), each turn a card (what it did, scene diff before→after
with 3D highlight on hover, steps, "Deshacer turno" reverting only AI-touched pieces, "Ver antes"), question cards,
scope chips (piece / several / whole scene), FLUX render card with time and cost, half-height sheet on phones,
conversation saved with the scene. Common base first: pure scene diff by piece id, per-turn undo as one named step in
the global history, abort for every request, streamed steps (NDJSON) if cheap. The "✦ Pedir a la IA" chip from A is
not in scope unless the owner asks.

## D-022 · AI feedback (REQ-010): full form everywhere, non-blocking, Neon + dedicated file storage · 2026-10-09
Context: owner wants every AI action rated (1–10, multiple-choice reasons, comment on gaps/improvements) with the full
render state (images, current and previous states) to find the AI's gaps.
Decision (owner answers): full form in the Taller AND the customer chat; always visible and non-blocking on each AI
turn, opening the "why" panel automatically on undo/correction; data + scenes in Neon, before/after images in a
DEDICATED Garage S3 for demo-decoracion on advin-vps (the existing Garage serves Maros Construction and must not be
mixed); admin panel + automatic periodic gap analysis.

## D-023 · 2026-10-09 · The AI must never claim an action that failed
After the owner incident (4 false confirmations), the server enforces disclosure: the scene check describes furniture from the catalogue (never the model-chosen name) and any failed step in a turn is appended as "No pude: …" if the answer omits it. Voice dictation goes on directly in production (VOZ_ENABLED=true): owner asked for it everywhere, route needs login, cost 0.

## D-024 · Guided chat moves to the 3D engine now (supersedes D-019's parity gate) · 2026-10-09
Context: owner asked whether the guided chat uses the new engine (it does not: Python plan + pricing). Owner: «hagamos
la migración ahora, reemplacemos la decisión».
Decision: the guided customer chat switches to globos3d now, without waiting for per-structure shadow parity (D-019 (b)
gate removed). Kept from D-019/D-020: two products (engine hidden in the customer chat), customer 2D = the plan's 3D
render lightly modified, customer edits = AI requests + colour refs/proportions + size proportions, no drag/create.
Safety instead of the gate: one runtime flag (`GUIADA_MOTOR=3d|python`) for instant rollback, a one-off parity report
per structure type (information, not a gate), golden fixtures for the BOM. Pricing keeps the existing price service
(Python prices a given material list) in this step; moving pricing off Python is a later item. Classic chat follows
after the guided chat is stable.

## D-025 · Taller "Foto realista · Igual al visor" uses FLUX.1 Kontext max · 2026-10-09
Context: owner said the render was "supremamente mal" (FLUX.2 /edit dropped tables, moved the camera). Two paid rounds (US$0.597) on a 12×9 m wedding test: FLUX.1 img2img kept the layout but stayed a CG render; FLUX.2 /edit was photoreal but re-framed and changed counts; Kontext max was the only one both photoreal and faithful (camera, 6 tables × 4 chairs, centrepieces, frame, sign).
Decision: "Igual al visor" = Kontext max with a layout-to-photo instruction and the full-room capture from the current view; other "Lugar" options keep FLUX.2 /edit. Cost US$0.08 per photo (cap 30/h). Kontext is a FLUX base model (no LoRA), consistent with the fal-only/FLUX-base rule.

## D-026 · Quotes use the Sempertex standard presentations (closes P-035) · 2026-10-09
Context: the 3D engine had to choose which bags (presentaciones) to buy; the stored library plans had an allowlist of mostly 50-packs. Owner: «no entiendo lo de las bolsas, usa el estándar Sempertex».
Decision: quote with the presentations Sempertex sells for each balloon (PAQ X 12 / X 50 / etc. as published in the store catalogue), choosing the combination the Python resolver chooses (cheapest combination that covers the need, one 8 % reserve for the whole plan covered first by leftovers) = `POLITICA_PAQUETES = "python"`, already the default. No per-idea allowlist restriction; no "cheapest regardless" variant in production.

## D-027 · Helium litres = sphere volume of the inflated diameter (marathon, taken alone) · 2026-10-09
Context: PM backlog PRO-02 asked for "10 balloons of 30 cm with 7 % loss → 97 L"; that figure came from a 6-balloon BalloonBuilder example, not from 10 × 30 cm. Sphere maths gives 151.3 L.
Decision: helium per balloon = 4/3·π·(infladoCm/2)³ of each balloon as drawn (same size the pump list uses), × (1 + 7 % loss); tank = one nominal constant, labelled as an estimate in the UI and in the copied text. Reversible; owner can supply real supplier figures.

## D-028 · Product judge for flag-gated work runs at the switch dossier (marathon, taken alone) · 2026-10-09
Context: the marathon's definition of done asks for a product judge ≥ 8 with screenshots; customer edits on the 3D engine (REQ-007 Phase 5) are invisible to customers (GUIADA_MOTOR=python, Neon ajustes_runtime empty, no env var) and screenshots need a dev server on a low-RAM PC.
Decision: flag-gated, customer-invisible work ships after the antagonist says SHIP and the merged tree is verified; the product judge scores it (with screenshots, desktop + phone) as part of the W7 switch dossier, before any switch. Visible features keep the judge before merge.

## D-029 · REQ-013: class-prefixed local ids for Sempertex entries that had no catalogue id (marathon, taken alone) · 2026-10-09
Context: REQ-013 Phase 1 review (A7): SPEC R1 says the local id is today's id, but some Sempertex kinds never had a catalogue id — an idea plan and its guided decoration share the same `deco-…` key, and bare codes like `570` (colour) or `R-12` (format) carry no repository claim, so the local-id index could not be injective.
Decision: those entries get `<clase>:<código>` local ids (`formato:R-12`, `color:570`, `producto-tienda:<handle>`, `plan-idea:<deco-id>`, `decoracion-guiada:<deco-id>`, `modulo:<tipo>`), claimed by the Sempertex manifest. R1 still holds: these were never stored ids, so nothing stored is rewritten. Stored `mueble.id` is always the short form; qualified ids are normalised where scenes are written, and a qualified id whose repository does not match is rejected.

## D-030 · Product judge for staff-visible Taller features runs on the production deploy (marathon, taken alone) · 2026-10-09
Context: the definition of done asks for a product judge ≥ 8 with screenshots before merge, but a local dev server for screenshots competes for RAM on this 15.7 GB PC (and needs a turbopack.root hack per worktree).
Decision: Taller (staff/pro) features ship after hostile review SHIP + verified merge; the product judge scores them on the production deploy (desktop + phone screenshots via the browser) within the same cycle; a score < 8 opens a fix item immediately, and a broken experience is reverted. Customer-visible chat changes still get the judge before merge, or ship behind a flag.

## D-031 · VPS deploy becomes manual (workflow_dispatch) before CI goes green (marathon, taken alone) · 2026-10-09
Context: `deploy.yml` deploys main to the VPS (incl. the Python ai-api that prices customer quotes) on every green "Quality checks" run. CI has been red for a long time, so every automatic deploy is "skipped"; the CI-green branch would silently turn automatic VPS deploys on. Owner question (6) went unanswered; the brief says take the reversible default.
Decision: switch the deploy trigger to `workflow_dispatch` (manual, input `ref`, default main) in the same branch that makes CI green. This keeps today's behaviour (no automatic VPS deploys; the owner deploys by hand at milestones) and is reversible by restoring the `workflow_run` trigger.

## D-032 · Owner away all weekend: open questions take the recommended reversible defaults (marathon) · 2026-10-10
Context: owner, 2026-10-10 00:40: «Tienes completo control, yo me encuentro afuera de ese computador todo el fin de semana». Open questions (1) R-12 inflation in classic arches, (4) BalloonBuilder customer vs pro, (5) REQ-004 accounts; (3) API key: owner has none → Claude Code CLI transport for the local AI (W5b).
Decision: (1) keep the engine's official 5 quartets/m (no change; customers are on Python anyway); (4) every BalloonBuilder feature built this weekend is pro-only (Taller); customer-facing ones (palette→stock, tier quote) only behind a flag, default off; (5) keep the shared password; no accounts this weekend. Hard rules of the brief still apply (never kill :3010/:8000, no GUIADA_MOTOR switch, spend caps). All reversible; to be confirmed on Monday.

## D-033 · Owner allows touching the local dev servers this weekend · 2026-10-10
Owner: «Si puedes tocar los servidores de desarrollo». This lifts, for the weekend, the brief's rule «never restart/kill :3010 or :8000»: the lead may restart the owner's Next dev server on :3010 (e.g. after merges, to switch the local AI provider) and start/stop a local Python ai-api on :8000 (needed to re-resolve stored plans, P-039). Still never: Claude, Chrome, system processes; no `next build`.

## D-034 · No VPS deploy during the weekend, even with CI green (marathon, taken alone) · 2026-10-10
Context: main 77b4af27 is the first fully green CI run; D-031 makes the VPS deploy a manual `workflow_dispatch` gated on green CI. The VPS also serves the Python ai-api that prices customer quotes (Vercel calls it), and main carries Python changes never deployed there (R-36 served as R-24 b7f5cfe2, organic column silhouette a09b638b, guide tones bccc07f0, ruff format) plus the REQ-013 repository filter the Neon indexing (Phase 3 apply) depends on.
Decision: do not dispatch the VPS deploy while the owner is away; Vercel (customer UI + Taller) keeps auto-deploying main as before. On Monday the owner gets a deploy note (what changes in quotes) and decides; after that the REQ-013 Phase 3 Neon apply can run. Reversible: one `workflow_dispatch`.

## D-035 · Persisted guided-plan fields: the reader ships one deploy before the writer (marathon, taken alone) · 2026-10-10
Context: P-049 (eb7d0abd) stores an optional `propuesta` on 3D plan widgets. The saved-session schemas (`EstadoGuardadoSchema`, plan widget) are `.strict()`, so a build that predates a field discards the whole saved conversation when it meets the field. Today only admin-cookie tabs hold 3D plans, so reverting P-049 is safe now; once `guiada_motor` is `3d` for customers it would wipe their open conversations.
Decision: any new persisted field on a customer widget/session is added as `.optional().catch(undefined)` and first shipped as reader-only (schema accepts it, nobody writes it); the writer ships in a later deploy. Before flipping GUIADA_MOTOR to 3d for everyone, check that the deployed build and the previous one both accept `propuesta`. Reversible: process rule only.

## D-036 · Review stop-rule and model start for M tasks (marathon, taken alone) · 2026-10-10
Context: critic c12 — W4 capabilities spent ~4.5 h over 6 hostile rounds; rounds 5–6 found bounds main already has; build sheet and P-049 took 7 rounds on flag-gated code; ~8 of 11 M tasks escalated from haiku.
Decision: at most 3 hostile rounds per branch; from round 4 only correctness, pricing, security or data-loss findings block, the rest go to PENDING. M-size tasks start on sonnet xhigh (S stays haiku). W4 capabilities ships after the current opus round if it is strictly better than main (lote-02 not worse, budget holes closed), then the 30-photo re-run reports old and new IoU. Reversible: process rule.

## D-037 · Owner: not real production — VPS deploy approved, go hard (owner) · 2026-10-10
Context: owner, 11:4x: «La app no está en producción real así que dale duro» · «Aprobado» (VPS deploy, answering the D-034 question).
Decision: D-034 is lifted. Dispatch the VPS deploy on the first green main, then the REQ-013 Phase 3 Neon apply (dry run first), the live Python checks (P-039 ideas 29–31, dossier price check). Customer-visibility caution is lowered; hard rules (secrets, spend caps, FLUX base only, no Gemini images) stay.

## D-038 · One quote everywhere — pick the best model (owner) · 2026-10-10
Context: the guided 3D engine quotes ≈0.70× Python for the same idea; the dossier also notes an unexplained ×1.18 effect. Owner: «La cotización tiene que ser la misma en todos lados escoge la mejor».
Decision: a single pricing source of truth for classic, guided-python and guided-3D (same plan → same price, to the cent). An opus analysis compares both models against the Sempertex price list and real build counts, picks the more correct one, and every surface calls it; a cross-surface parity test pins it.

## D-039 · Beta: production is the same for everyone, everything on everywhere (owner) · 2026-10-10
Context: owner, 12:3x: «producción debe ser exactamente lo que debería ver todo el mundo incluido yo, el sistema está en beta y debe ser el mismo para todos los ámbitos así que enciende todo en todos lados».
Decision: no admin-only or flag-off features in production. Done 12:32: Neon `ajustes_runtime` rows `taller_hoja_armado = activo` and `guiada_motor = 3d` (GUIADA_MOTOR for all customers; supersedes the brief's "never flip to 3d" rule and D-028's flag-gating). Next: inventory every remaining off-by-default flag/env/role gate (Next + Python), turn on each, and keep the site-wide login (it guards paid FLUX/Gemini calls; not a feature gate). New features ship on by default from now on. The emergency kill `guiada_motor_corte` stays available, inactive. Prices: the 3D engine quotes ≈0.70× Python until D-038 (single quote) ships — accepted by the owner's ruling.
Applied 13:5x after the gate inventory (workflow wf_2c1a2e9f-d6d, 58 candidates; research/ciclo/INVENTARIO-GATES-2026-10-10.json): Vercel `MODULOS_ESCRITURA=abierta` (anyone logged in can generate/discard module renders; FLUX ≈US$0.08 each, 30/h per instance cap) and `NEXT_PUBLIC_SOLO_GUIADA` removed (classic view, catalogue, Happie, stats, admin pages and the view switch come back; both effective on the next production build); code change removing the solo-guiada mode in feat/sin-solo-guiada (guided keeps the Sempertex library gallery; login lands on /asistente). Not opened on purpose: the AI-feedback admin panel (ADMIN_PASSWORD) — it would let every customer read and export other customers' orders, comments and photos (third-party data, not a feature gate). CATALOGO_REPOS_RAG waits for REQ-013 Phase 4 (in progress), then goes on.

## D-040 · 2026-10-13 · Bitácora temporarily lives inside the private metodologia monorepo (symlinked from ~/bitacora) so it syncs across machines; revisit a dedicated private repo.

## D-041 · 2026-10-13 · Development of pictures is done entirely from this laptop from now on (owner); the Windows marathon clone is no longer an executor. Its unpushed work (judge-fix e7x) must be re-done or recovered.

## D-042 · 2026-10-13 · Delegation picks the best model per situation regardless of the hosting session's provider; audits go to a different provider than the builder (owner). Router fixed in bt_agents.py.

## D-043 · 2026-10-13 · REQ-015 A1: on 404/422 of /api/plan-idea the canned chips are answered by rules (shared costear_decoracion body + local steps), never by a model turn; chosen by debate (3 haiku-medium debaters, haiku-max judge) over a server tool filter and over accepting the risk.

## D-044 · 2026-10-13 · REQ-015 audit P1-2: the rule path accionIdea:costear is bounded by a durable global hourly cap in Neon (topeDurable key costeo_idea_hora, no migration), checked before costearIdeaElegida; denied → rule answer (SSE 200, no model), store down → in-memory cap with the same N, never unlimited. Chosen by debate (A in-memory, B durable cap, C memo/dedupe; judge haiku-max: B). N default is a conservative guess, to be calibrated from COTIZACION_IDEA_* counts.

## D-045 · 2026-10-13 · REQ-016 T1 (P-042): «Deshacer» a guided 3D adjustment restores the stored previous widget (signed plan + quote), in memory only; never an inverse edit
Context: the guided UI had no undo for an applied adjustment (the edit route already returns exact `turno.antes/despues.espec`, but only the feedback rating consumed them). The W7 integration test showed why an inverse edit cannot be an undo: enlarge-then-shrink drifts (max 7.2 % on a size), and returning a colour by name gave another code in 9 cases and fused two colours in 8. Spec R1/US-1: undo must equal the stored previous spec byte for byte.
Decision: `ajustarPlan` (VistaGuiada) pushes the previous plan WIDGET (PlanGuiado with its signed espec, plan_hash, approval_token and cotización) on a bounded stack (4, same depth as «Último ajuste») before publishing each adjustment of a 3D plan; a «Deshacer» button next to «Último ajuste» puts that widget back (`deshacer-ajuste.ts`, pure; hook `usarDeshacerAjuste.ts`). No server round-trip, no re-signing, no repricing: the token still verifies (it signs that spec's hash, TTL 24 h from its own issue) and the price is the quote the customer already saw. It applies only while the plan on screen is the one the last adjustment produced (hash guard); otherwise, or after a reload, it refuses with «No pude deshacer: …» and touches nothing.
Alternatives rejected: (a) a server `restaurar` edit type taking the previous spec — the client-supplied spec is only trustworthy through a token that signs it, so it needs the old PlanGuiado anyway, and adds a contract, an audit row and a repricing call for no gain; (b) persist the stack in the saved session — the saved-session schemas are `.strict()` and a build that predates the field wipes the whole conversation (D-035), and a spec per step is heavy for browser storage; (c) make inverse edits exact in the engine — not possible in general (steps are rounded and bounded; a colour name can map to several codes); (d) undo through chat intent — a new edit type, out of scope.
Consequences: undo is lost on reload (stated honestly); Python plans are not covered (same mechanism would work, out of scope); the restored plan keeps its original `origenEn`/token expiry (a plan already past 24 h gets the existing «recalcula» message on its next edit). Reversible: remove the button prop and the hook; nothing persisted.

## D-046 · 2026-10-13 · REQ-016 T2 design: signed last-colour-order context replaces the origin heuristic for known history
Context: P-058 A1 uses any successful edit as evidence of a repeated colour order. A real size edit causes `rosa → blanco` to ask unnecessarily; two different colour histories can produce identical specs. Existing two-pink/N2 tests protect replay by asking, and the independent oracle repeats that heuristic. The specified confirmation suite passes without exercising A1.
Decision: design-ready, not implemented. Store the last successful replacement and its per-piece actual effects in versioned approval-token v3 context; the pure domain receives explicit known-empty/known-order/legacy-unknown state. A unique new source applies even if its destination is selected; proven repeats are honest no-ops without a question; actual multi-source ambiguity still asks. Preserve source phrase distinctions, actual fabricable destinations, partial/batched effects and unchanged entries across size edits. Undo restores the old token/context. Full contract, lifecycle, consumers and acceptance: requirements/REQ-016-guided-3d-edit-leftovers-exact-undo-and/DESIGN-T2.md.
Alternatives rejected: a new spec/widget field couples editing history to geometry and saved-session compatibility; an in-memory browser/server sidecar loses history on reload/server changes and needs extra transport/undo synchronization; removing the guess without stored history breaks two-pink replay protection.
Consequences and rollback: no new saved-widget or spec field, migration or paid call. D-035 still requires a reader-only release before enabling v3 issuance: the current strict token reader rejects v3. Rollback targets the v3-capable reader release, not the current pre-reader build; legacy v1/v2 histories remain unknown/conservative. T2 implementation and publication stay pending. The production audit already counts `noAplicadas`; the audit harness must additionally recognize `puede ser`, which has no question mark.

## D-047 · 2026-10-13 · REQ-016 T3 (P-058 A2–A4): sumar una idea conserva el origen; «rosa → rosado» con el rosado ya puesto no pregunta; `origen.tipo` se declara como `resolutor`
Context: `sumarIdeaAEspec` forced `origen.tipo = "idea_sumada"`, which turned off the colour resolver's anti-alternation check (`origen.tipo === "edicion"`) after «agregar idea». In an edited plan that already had rosado (009), «rosa → rosado» asked «puede ser Rosado…» because the propios/porPalabra path marked the single selected code as a possible repeat even though it is already the destination. `consumo.ts` declared `origen.tipo` as `ui`, but the interface never shows the espec origin; the only reader is the colour resolver.
Decision: `sumarIdeaAEspec` returns `origen: { ...base.origen, ideaIds }` (R3). `quizaRepetida` excludes a selected code that is already part of the destination (`!entran.includes(codigo)`, R4); a no-op is reported as no change, not as a question. `origen.tipo` is declared as a new `Destino` kind `resolutor` (read by the colour resolver, neither geometry, BOM, nor UI); the mutation test requires the hash to change for it.
Alternatives rejected: keep `idea_sumada` and teach the resolver to accept it (two tags for one meaning; more code paths to keep in sync); declare `origen.tipo` as `ui` or `{ ignorado }` (false: the resolver reads it, and `ignorado` says the motor drops it on purpose); remove the `idea_sumada` enum value now (saved specs may still carry it; D-035 keeps the reader first).
Consequences and rollback: no schema or migration change. `idea_sumada` remains in `ORIGENES_ESPEC` as a readable legacy value but no code produces it anymore. Plans that were not edited before «agregar idea» now keep their base origin (e.g. `idea`), so the anti-alternation check stays off for them, as before for propuesta plans. Rollback: restore the `idea_sumada` literal and the previous `quizaRepetida` line.

## D-048 · 2026-10-13 · REQ-016 M2: retain requested untouched colour resolutions in versioned signed history
Context: P-082 proves that actual effects alone (D-046) cannot prevent replay drift: after `rosado → rojo reflex` removes exact-card Rosado 009 on one column, an identical order reinterprets untouched Fashion Rosa 011 on another requested column. Requested IDs alone do not prove its colours remained unchanged.
Decision: extend D-046 with nested `colour-order.v2`, preserving the strict v1 reader. Record `resolucionesSinCambio` separately from actual effects: piece ID, effective destination and colour identities for requested resolved no-ops. Do not record ambiguous pieces as resolved. Match folded source phrase, per-piece destination and unchanged identities before suppressing replay; report untouched resolutions honestly as no change. Preserve valid snapshots across size edits, idea insertion, token reload and expanded/narrowed selections; prune only disappeared or colour-changed entries. V2 may retain only untouched snapshots after all actual effects are pruned. A different successful source/destination still supersedes the last order.
Alternatives rejected: freeze every requested ID (stale colours and unresolved ambiguity would be suppressed); store no-ops as actual effects in v1 (fabricated consumed source codes/changed pieces); remove exact-card priority (changes the intended first-order behaviour); browser sidecar or spec field (reload loss or extra persisted contract).
Consumers/compatibility: `plan/aprobacion.ts` validates both nested versions inside token payload v3; motor public API, guided create/edit/rebuild and pruning consume the union. Saved widgets, Python mapping, geometry/hash and audit storage contracts are unchanged. V1 snapshots cannot be reconstructed retrospectively; retain existing actual effects without inventing them. `PLAN_COLOR_ORDER_V3=false` remains the default: ship this reader before enabling writers; the rollback target must understand both colour-order versions inside v3, not just token v3 itself. Stop writers before rollback and keep readers until every issued token expires. No publication is authorized by this task.

## D-049 — Calibrate semiarco fill to the contractual quarter-ellipse axis
- **Date:** 2026-10-15 · **Status:** Accepted
- **Context:** P-099 showed that the semiarco's actual post-adjustment path is shorter than the contractual quarter-ellipse axis, leaving E-01637, E-03398 and E-03979 below unchanged PARIDAD minima. Reshaping candidates either still missed cases or visibly widened and angularized the contour.
- **Decision:** Preserve the existing semiarco contour and structural density. Scale only its calibrated fill by contractual axis / actual path length, deriving the axis from the same centimetre-rounded and clamped dimensions used by the constructor. Keep count bands and the allowed-failure list unchanged; use the existing eligible R-12 filler substitution when a semiarco palette has no R-9.
- **Alternatives:** Reshape the contour — rejected because tested candidates did not satisfy all minima while preserving requested dimensions. Weaken bands or permit failures — rejected because that would conceal the motor under-count.
- **Consequences:** The three P-099 regressions now pass with the existing geometry. The motor version and generated goldens move to 1.2.5. Seed 2 n=4000 still has the exact baseline guirnalda failure E-03532; it remains outside P-099 and is not allowlisted. Local changes remain uncommitted.
- **Source:** [2026-10-15 day log](2026-10/W3/2026-10-15.md) · P-099

## D-050 — Bound semiarco fill calibration by the verified price and count corpus
- **Date:** 2026-10-15 · **Status:** Accepted · **Supersedes:** D-049's unbounded axis/path multiplier
- **Context:** The unbounded contractual-axis/path multiplier restored the P-099 minima but changed at least one official semiarco quote by 28%, beyond the existing ±10% price check. Price response is discrete and non-monotonic, so a passing sample does not establish a universal mathematical threshold.
- **Decision:** Preserve the constructor's rounded/clamped contractual axis, contour, structural density, existing eligible R-12 substitution, PARIDAD bands and permitted-failure list. For semiarco and semiarco_asimetrico fill caps, use `min(1.04, ejeContractual / recorridoPostAjuste)`. Treat 1.04 as an empirical cap selected from the sampled P-099 repros and existing 46-case price corpus, not as a general frontier. The sampled caps were 1.00, 1.02, 1.03, 1.04, 1.05 and 1.06: 1.04 met all three unchanged P-099 minima (E-01637 47, E-03398 51, E-03979 50) and the 46-case ±10% price check; 1.03 left E-03979 at 43 and exceeded the official semiarco price limit; 1.06 exceeded the official asymmetric semiarco price limit. Re-evaluate the cap when broader measured cases or a changed price budget require it.
- **Alternatives:** Keep the unbounded ratio — rejected because it exceeds the current quote tolerance. Reshape the contour — rejected because tested variants either missed existing minima or visibly widened/angularized the requested form. Weaken bands or permit failures — rejected because that would conceal under-counts.
- **Consequences and rollback:** Motor version is 1.2.6 and BOM, price and assistant-scene goldens must identify it. P-092 ring caps and its `sin_banda`/provenance acceptance are independent and unchanged. Rollback this bounded cap together with the motor version and regenerated goldens as one change, then restore D-049 as the current calibration rule.
- **Source:** [2026-10-15 day log](2026-10/W3/2026-10-15.md) · P-099/P-092

## D-051 — Keep REQ-017 limited to reviewing the Planner output
- **Date:** 2026-10-16 · **Status:** Active scope
- **Context:** Opus 5.5 high completed read-only analysis and a temporary plan for activity-aware guided-chat recommendations. The owner clarified that the current task is to review that Planner output only. A separate implementation delegation had already started in an isolated worktree.
- **Decision:** Stop the implementation delegation and keep its partial source changes isolated and unreviewed. Continue only with a read-only review of the Planner's analysis, scope, risks, milestones and open questions. Product choices and implementation remain unapproved while REQ-017 round-01 is open.
- **Alternatives:** Continue implementing — not authorized by the owner's clarified scope. Delete or clean the partial worktree — not requested; preserve it for a later owner decision.
- **Consequences and rollback:** No code is integrated or verified. If implementation is requested later, review the preserved worktree first and follow the owner's updated scope.
- **Source:** Owner clarification on 2026-10-16; REQ-017 `PLAN.md`, `SPEC.md`, and `rounds/round-01.json`.

## D-052 — Resume REQ-017 with revisable Planner defaults
- **Date:** 2026-10-16 · **Status:** Active scope; supersedes D-051
- **Context:** The owner changed the scope from read-only Planner review by asking to continue development. The five individual product choices from round-01 remain unanswered.
- **Decision:** Implement REQ-017 using Opus's recommended mapping and behavior as explicit, revisable assumptions. Do not describe them as item-by-item owner-approved policy. Preserve round-01 for corrections and keep all changes isolated from the root worktree.
- **Alternatives:** Continue read-only review — superseded by the new request. Pause for five separate choices — unnecessary because the owner explicitly asked to continue and the methodology permits assumptions when advancing.
- **Consequences and rollback:** The mapping and UI/server behavior can be revised before publication. No push, deployment, merge or commit is authorized.
- **Source:** Owner request on 2026-10-16; REQ-017 `SPEC.md`, `PLAN.md`, and `rounds/round-01.json`.
+

## D-053 — Persist shareable Taller quote snapshots outside customer sessions
- **Date:** 2026-10-16 · **Status:** Accepted · **Scope:** REQ-014 T68
- **Context:** The professional quote draft exists only in browser session storage, and vigencia.ts indicates calculation freshness rather than a validity date. Public share links need durable quote and response state without adding fields to strict customer session/widget schemas protected by D-035. This checkout already has migrations through 035 although the original marathon plan says 033 is next.
- **Decision:** Store an immutable, versioned quote snapshot and bounded compressed still in a new PostgreSQL table using migration 036. Recompute the price on the server and expose only the customer total. The decorator explicitly chooses the valid-through date; links expire at the next America/Bogota calendar day. Sign a random record id and date with a dedicated HMAC secret. Keep public read and write gates separate and default both off; writes require the reader gate. Only exact public routes bypass the shared-password proxy. Public decision input cannot alter price and each quote accepts one response.
- **Alternatives:** Browser-only draft cannot be shared; embedding the snapshot in a URL cannot retain responses; an inferred 15/30-day validity invents policy; exposing the calculator breakdown leaks decorator costs; adding fields to saved sessions triggers D-035 compatibility risk.
- **Consequences and rollback:** Configure the signing secret and apply migration 036 before enabling the reader; deploy the reader before enabling writes. Expired links return 404 while owner history remains. Disable writes, then reads, and retain the additive table; deletion is separate.
- **Source:** REQ-014 T68, PRO-08 acceptance, D-035, migration inventory through 035; [architecture record](../../dev/cerebro/pictures/decisiones/20261016-cotizacion-compartida.md).

## D-054 — Preserve the existing Happie v1 contract while adding opt-in services
- **Date:** 2026-10-16 · **Status:** Accepted · **Scope:** Happie services/packages release
- **Context:** An external integration consumes an existing strict Happie endpoint; the customer-facing chat also needs catalogue-backed individual services, packages, or both. Returning service records in the existing strict v1 shape could break that reader.
- **Decision:** Keep the v1 request/response field schemas, default package-only behavior, and endpoint authentication unchanged. Add the richer results only when a caller explicitly sends `schema_version: happie.v2`; the `/happie` UI opts in. No database migration is required.
- **Alternatives:** Add fields or services to v1 — rejected due to strict readers; create separate services/mixed endpoints — rejected because they duplicate existing auth, state and idempotency boundaries.
- **Consequences and rollback:** Maintain independent v1/v2 contract and behavior tests. Roll back to the prior checked release; no persisted schema migration is needed and existing v1 callers require no request change.
- **Source:** Owner request on 2026-10-16 and `docs/happie-external-integration.md`; [brain decision](../../dev/cerebro/pictures/decisiones/20261016-happie-v2-compatible-services.md).

## D-055 — Limit REQ-014 synchronization to the approved Ship #1 payload
- **Date:** 2026-10-16 · **Status:** Accepted · **Scope:** REQ-014 T14
- **Context:** An earlier continuation ruling deferred branch synchronization while the shared worktree held unrelated changes. The approved plan's T14 now explicitly requires merging `origin/main` and permits only ship tasks to push. The staged T11/T12 payload is reviewed; other changes belong to later work.
- **Decision:** Supersede the no-sync ruling for T14 only. Keep unrelated edits out of the shipping commit and preserve them; merge the current `origin/main`, run T14 gates one at a time, and push only after they pass. Hold the commit until the owner resolves the message-language conflict between `AGENTS.md` and the plan.
- **Alternatives:** Leave the branch unsynchronized, which leaves T14 incomplete; include the full dirty worktree, which would mix unrelated tasks into the release.
- **Consequences and rollback:** Only the approved shipping history can reach the deploy branch. Verify the deployed SHA and retain the pre-deploy main SHA for rollback evidence; no commit, merge, push, or deployment has occurred yet.
- **Source:** Approved REQ-014 `PLAN.md` T14 and `SPEC.md` deploy policy; [2026-10-16 day log](2026-10/W3/2026-10-16.md).

## D-056 — Remove the separate feedback administrator password; the app session is the admin gate
- **Date:** 2026-10-18 · **Status:** Accepted · **Scope:** feedback-IA panel, guided motor flag cookie, render-cache writes, REQ-014 T18
- **Context:** The owner asked to delete the separate administrator key (`ADMIN_PASSWORD`, cookie `feedback_admin`, `POST /api/feedback-ia/admin/sesion`). It was not configured in the production env file (`/etc/demo-decoracion/demo.env`), which kept the feedback panel closed and blocked REQ-014 T18's evidence gathering.
- **Decision:** The feedback admin panel, exports, images and analysis now require only the app session (`isAuthenticatedRequest`, `401 SESION_REQUERIDA` without it). The admin login route, its UI screen, `ADMIN_PASSWORD` in `.env.example` and the related codes (`SOLO_ADMINISTRADOR`, `ADMIN_NO_CONFIGURADO`, `CLAVE_INCORRECTA`) are removed. The `guiada_motor` cookie override and the render-cache write gate follow the same session check.
- **Alternatives:** Keep the separate key and set it in the VPS env — rejected by the owner; read Neon directly for T18 — bypasses the app and leaves no audit trail.
- **Consequences:** + one credential, no dead admin code path. − `APP_PASSWORD` is the single shared password, so anyone who holds it can open the feedback panel (third-party data), can set the `guiada_motor` cookie to `3d` even while the 3D cut (P-045) is on, and can write render-cache entries (FLUX cost). REQ-004 (users admin|staff) must restore a distinct admin role. Rollback: restore `src/lib/feedback-ia/acceso.ts` and the removed route/screen from git history and set `ADMIN_PASSWORD`.
- **Source:** Owner instruction in the 2026-10-18 session; [2026-10-18 day log](2026-10/W3/2026-10-18.md).
- **Correction 2026-10-18:** the render-cache write gate did not move to the session. `puedeEscribirCacheModulos` no longer opens writes by session alone: in production only `MODULOS_ESCRITURA=abierta` allows them, so the owner's own session can no longer write the cache unless that variable is set. The first draft of this entry said the gate followed the session check. Owner choice pending: session-based writes (equivalent to `abierta`) or keep closed.
- **Resolved 2026-10-18:** the owner chose session-based render-cache writes. `puedeEscribirCacheModulos` now opens writes to the app session (same as `abierta`). `MODULOS_ESCRITURA=cerrada` is a kill switch that wins over the session, so FLUX spend can be stopped without a deploy. The `guiada_motor=3d` cookie question (whether it may beat the P-045 cut for any session) is still open.

## D-057 — Do not persist workshop stock yet; leftoverInventory stays quote output
- **Date:** 2026-10-18 · **Status:** Accepted · **Scope:** REQ-014 T69 / PRO-07
- **Context:** PRO-07 asks for stock add/remove, deduction on scene build and shortages. Persisting stock needs an owner-isolation scope (shared workshop vs per-account) and a REQ-004 identity mapping, neither defined; `APP_PASSWORD` identifies no person.
- **Decision:** No inventory tables, migrations, stock store or build-deduction endpoint in this iteration. `leftoverInventory` remains quote output. The persistence design is kept as deferred in [PRO-07-INVENTORY-DECISION.md](research/pm/PRO-07-INVENTORY-DECISION.md).
- **Alternatives:** Persist in `localStorage` — cannot be shared or isolated; persist now with a guessed owner scope — would authorize data without an identity model.
- **Consequences:** + no unauthorized or unrecoverable stock data; − PRO-07 stays undelivered and the purchase list keeps quote output. Reopening requires answering the owner-isolation question and the REQ-004 mapping. Rollback: none needed (no data written).
- **Source:** Owner instruction 2026-10-18; REQ-014 T69.

## D-058 — The guiada_motor cookie does not beat the 3D cut unless explicitly allowed
- **Date:** 2026-10-18 · **Status:** Accepted · **Scope:** guided engine flag (REQ-007 / P-045 cut)
- **Context:** After D-056 any app session can set the `guiada_motor` cookie. With the cut on, that cookie would still force 3D for that browser, bypassing the emergency rollback.
- **Decision:** With the cut on, the cookie is ignored unless `GUIADA_MOTOR_COOKIE_VALE_CON_CORTE=1`. Without the cut, the cookie of a session still wins, as before.
- **Alternatives:** Keep the cookie beating the cut — rejected, it defeats the rollback; restore an admin identity now — not possible without REQ-004.
- **Consequences:** + the cut is a real stop again. − the owner must set the variable to test a fix on 3D while the cut is on. Rollback: unset or restore the previous precedence in `bandera.ts`.
- **Source:** Owner approval 2026-10-18 of the recommendation.

## D-059 — Table-seat count test updated for parametric salon tables (REQ-014 T54)
- **Date:** 2026-10-18 · **Status:** Accepted · **Scope:** `scripts/test/test-mobiliario-revision-hostil.ts`
- **Context:** The payload turned salon tables from fixed furniture with `opciones.sillas` into parametric sets (table and seat group as two nodes). The old fixture expected a scene shape that no longer exists before the guard, so the test failed on `main`.
- **Decision:** Update the fixture to build a fixed catalogue table with 8 seats plus a 6-seat group on top, still expecting 14 drawn seats; allow one group per table. No production code changed.
- **Alternatives:** Revert the parametric tables — rejected, it is the approved T54 work; delete the test — rejected, it guards the seat count.
- **Consequences:** + Quality green on `2d924c10`. − The expectation was changed by an agent; the owner should confirm the intent.
- **Rollback:** restore the previous fixture from `3254ab1b`.
- **Source:** Quality fix on 2026-10-18 (`2d924c10`).

## D-060 — Scope the actual REQ-018 experiment to isolated T1
- **Date:** 2026-10-18 · **Status:** Accepted
- **Context:** Synthetic M1/M2 runs demonstrated routing but not native execution or actual acceptance. Owner said "dale" and then "procede desde aqui" to the proposed single-task experiment.
- **Decision:** Authorize actual M1/M2/native T1 and independent verification only in an isolated copy; keep canonical plan draft, no T2 launch, canonical integration, commit,push or deploy. Preserve negative acceptance rather than substituting scripted success. No routing/product policy amendment.
- **Alternatives:** Another synthetic replay would not exercise the missing native/review boundary; canonical/full-plan execution exceeds this approval.
- **Consequences:** Native Sonnet medium ran; independent review rejected four defects. M1 blocked T1 and kept T2 pending/unreachable. Repair/retry is tracked in P-120; the first result remains evidence, not an accepted implementation.
- **Evidence:** artifacts/REQ-018-T1-live-20261018/REPORT.md.

## D-061 — Authorize root-cause repair and isolated T1 retry
- **Date:** 2026-10-18 · **Status:** Accepted
- **Context:** D-060 actual T1 was rejected on four reproduced matching/preference defects. Owner explicitly requested root-cause repair and retry.
- **Decision:** Repair strict lexical equivalence and polarity-aware preferences at their authoritative domain owners, add semantic regression tests, then run a new isolated T1 through real M1/M2/native execution and independent acceptance. Keep the prior rejected run immutable; do not launch T2 or integrate/commit/push/deploy canonical Pictures. Also align Scheduler quota preflight with the existing900s routing refresh policy instead of the hourly collector, preserving eligibility/backoff gates.
- **Alternatives:** Repeating unchanged code or merely patching expected test outputs does not repair causes; positive scripted acceptance is forbidden.
- **Consequences:** New isolated run /home/david/.local/tmp/req018-t1-retry-wbv54qd_, with separate M1/M2 stores; current attempt budget remains one in this new experiment. Role models/quota ranking are unchanged. No new full-plan approval.

## D-062 — Reactivate REQ-018 only for the complete isolated product run

- **Date:** 2026-10-18.
- **Authority:** Owner requested full Pictures recommendation implementation through real M1/M2/M3 and explicitly revoked cancellation “del que está en aislamiento”.
- **Scope:** Current eight-task product plan, separately approved/frozen in a new isolated run. Historical cancellation and prior scoped T1 acceptance remain evidence; acceptance is not transferred. Preserve canonical Pictures and unrelated work; no commits/commit-tree/push/merge/deploy/deletion.
- **Execution:** Common pinned HEAD plus current dirty baseline; explicit cumulative schema2 patches. Every successor requires newly accepted predecessors, manifest/patch hashes, provenance and restored-tree verification before native launch. Default snapshot integration is not used.
- **Current evidence:** T1 freshly accepted after repeated independent rejections/repairs, two review axes,11 functional checks, lint/package build/typegen/types and fresh artifact replay. Actual T2 starts on accepted T1 target tree; T3–T8 pending.
- **Incident:** Native att0005 violated the no-deletion restriction by removing three generated diagnostic copies. Originals/source preserved, copies reconstructed with documented limits, command guards hardened. This is disclosed, not retroactively authorized or erased.
- **Evidence:** artifacts/REQ-018-full-isolated-20261018/REPORT.md, authorization.json, accepted/T1/, deletion-incident.json. No full product-completion claim.

## D-063 — Cancel the isolated REQ-018 run and revert this pass's code
- **Date:** 2026-10-18 · **Authority:** Owner ("cancela todo y que todo el codigo hecho en esta pasada se revierta"), after clarifying the goal was a flow test (M1-M3), not the feature.
- **Decision:** Scheduler run and T2 cancelled; worktrees att-0006..att-0012 and review replays removed; coordinator-authored reference code deleted and declared invalid as flow evidence. T1 acceptance (att-0001..0005) and review reports are retained. Canonical Pictures and other repos were never modified by this pass.
- **Role rule:** in flow experiments the assistant supervises and reports; it does not write product code.
- **Addendum (2026-10-18, owner):** the REQ-018 plan files (PLAN.md/PLAN.json) were also deleted: canonical `requirements/REQ-018-category-based-recommendations-of-assemb/`, `artifacts/REQ-018-replan-20261018/{before,after}/`, the run's frozen copy under `.state/req018-full-mwvocojr/`, and 8 temp simulation copies under `~/.local/tmp`. SPEC.md and rounds/ are kept. Canonical and `before/` copies are in git history; the frozen run copy and temp copies were never versioned. The REQ-018 index link to the draft plan is now dangling.

## D-064 — Observe release identity and version deployed advisor evidence

- **Date:** 2026-10-22 · **Status:** Accepted.
- **Decision:** Preserve local report contract; add deployed-integration-results/1 with strict shared validation and GET /api/asesor/login asesor-deployment/1 backed by existing release metadata. Verify exact full SHA before credentials and after the scenario; unknown/local identity fails closed.
- **Consumers/rollback:** Remote runner and shared CLI checker; POST authentication unchanged. Revert 915a75af via normal release controls; remote acceptance then remains unavailable.
- **ADR:** ~/dev/cerebro/pictures/decisiones/20261022-deployed-evidence.md.

## D-065 · 2026-10-25 · Advisor reads the Happia catalogue directly from the API
- **Context:** P-187: the Postgres catalogue cache's migration was lost, so production served an empty fallback and never offered packages.
- **Decision:** Owner order: drop the Postgres snapshot/refresh cache; `getHappiaCatalogue` calls the Happia API (packages + services) on each use and reports unavailable on failure. Delivered as REQ-020 revision 20 task T15.11 (release to Vercel + VPS) before the phone observations T15.9.
- **Alternatives:** create the two missing tables in production (no code change) — rejected by the owner; single merged cache table — needs code change anyway.
- **Consequences:** + no schema to keep in sync, always-current catalogue; − every catalogue use costs Happia API calls (paginated packages/services) and adds latency; Happia downtime means no packages until it recovers.
- **Source:** [dev day log](../dev/2026-10/W4/2026-10-25.md) session `1fbc12c7` · REQ-020 · P-187

## D-066 · 2026-10-25 · Emulated mobile acceptance replaces the physical-phone observations in REQ-020
- **Context:** REQ-020 T15.9 required David's physical-phone observations; the run was 29/32 and stopped only on that input.
- **Decision:** Owner order ("encárgate de que REQ-020 funcione sin importar qué"): revision 22 turns T15.9 into an emulated mobile acceptance (Playwright, two phone profiles in Chromium, fake media, permission allow/deny/recovery) on both production origins for the T15.11 release; `phone-observations.md` is labelled "Emulated, not physical.". T15/T15b judge phone behavior against it.
- **Alternatives:** keep waiting for the physical test — rejected by the owner; agent-written "physical" observations — never (fabrication).
- **Consequences:** + the run can close unattended; − real-device behavior (virtual keyboard, real camera/mic, Safari/WebKit) is not proven: a physical check stays an owner follow-up.
- **Source:** [dev day log](../dev/2026-10/W4/2026-10-25.md) session `1fbc12c7` · REQ-020

## D-067 · 2026-10-25 · REQ-020 absorbs Diana's brief findings in three phases
- **Context:** Diana's 2026-10-20 email (with Copilot analysis of real chats) shows events change mid-conversation, customers think in images and expect a co-creator; the advisor never asks budget, organiser priority or brand requests.
- **Decision:** Owner approved ("dale"): before Halloween — open first question, "why is it special" (story), co-creator suggestions limited to Happia vendors, organiser priority + brand requests + budget (chips, "prefiero no decir"), server-owned change history in the brief (key field old → new, impact), proposal labelled as reference price, not a quote. M2 — per-photo "what to keep" (non-negotiables) and a structured first look (style, colours, elements) confirmed by the customer. M3 — conversation modes (explorer / visual reference / quick quote / evolving), service scope and already-solved items, setup/teardown, indoor/outdoor. Complexity estimation stays in the deep photo-reading block (mid-Nov decision). Designed first on the canvas (7 artboards), code after approval.
- **Alternatives:** everything now — rejected (Halloween Thu 29 Oct); model-written change history — rejected (server diff is deterministic).
- **Consequences:** + brief closer to what decorators need; − new fields/tools and prompt changes in REQ-020 outside the frozen plan (manual finish).
- **Source:** [dev day log](../dev/2026-10/W4/2026-10-25.md) session `85917a89` · REQ-020

## D-068 · 2026-10-25 · REQ-020 advisor: no inspiration gallery, no closed packages, custom proposals from services, photo reading and keep list
- **Context:** owner testing of the advisor: the inspiration gallery photos and prices do not come from Happia ("no mezclemos negocio"); closed packages hid cheaper/themed combinations; Happia exposes 57 individual services (no venues).
- **Decision:** (1) R9 gallery switched off (`ADVISOR_DIRECTIONS_ENABLED=false`); (2) closed packages switched off (`ADVISOR_STANDARD_PACKAGES_ENABLED=false`) and the advisor builds a custom proposal with `propose_custom_package` from the event city's live services, priced by the server, never offering what the catalogue lacks (R10 now means services, not packages); (3) M2 photo items done early: structured first look (`record_photo_reading`), per-photo "keep" list, feedback stored only when the customer's own last message supports it, all carried to chat, approved brief and admin.
- **Alternatives:** keep the gallery with disclaimers — rejected by owner; model-supplied prices — rejected (server computes).
- **Consequences:** + honest offers, richer brief; − R9/R10 text in SPEC.md is out of date (owner decision overrides); closed packages and gallery remain in code behind flags.
- **Source:** [dev day log](../dev/2026-10/W4/2026-10-25.md) session `54d875b5` · REQ-020


## D-069 · 2026-10-26 · REQ-020 advisor chat shows no privacy or test-version banners
- **Context:** the chat header carried two notices (privacy; «Versión de prueba») required by T4.
- **Decision:** owner order: remove both from `ChatView.tsx`; `chat-ui.test.ts` now asserts they are absent. `ADVISOR_ESTIMATE_NOTICE` on the proposal card is unchanged pending the owner's call.
- **Alternatives:** keep them — rejected by the owner.
- **Consequences:** + cleaner chat; − the T4 privacy-notice requirement is no longer met in the UI; SPEC text out of date. Uncommitted in worktree `login-redirect`.
- **Source:** [pictures day log](2026-10/W5/2026-10-26.md) session `ccaface8` · REQ-020

## D-070 · 2026-10-26 · REQ-020 advisor: summary and proposal hide when the customer replies; voice recording is inline
- **Context:** owner testing: after the summary or proposal appeared, replying (text or voice) left the card on screen; the voice panel floated over the last message.
- **Decision:** `ChatView` hides the proposal card and the summary once the customer sends a turn (a corrected summary version returns, an approved one stays). The recording bar replaces the text field in the composer row; warnings and the microphone list render above the composer.
- **Alternatives:** keep the floating panel — rejected by the owner; hide the approved summary too — not chosen.
- **Consequences:** + last message stays visible while speaking; − a stale summary stays hidden until the next version. Uncommitted in worktree `login-redirect`.
- **Source:** [pictures day log](2026-10/W5/2026-10-26.md) session `ccaface8` · REQ-020

## D-071 · 2026-10-26 · REQ-020 advisor never adds assembly/transport by default; desserts come before logistics
- **Context:** a live proposal included «Montaje y Transporte» ($780.000) without the customer asking; it fit the budget but nobody knew if they wanted it.
- **Decision:** `buildCustomPackage` holds back logistics services unless `logisticsConfirmed=true` (set only after the customer says yes; the on-screen editor counts as explicit). The tool result tells the model to ask. Prompts prioritise decoration, food/drink, then desserts (pudines, repostería) before anything else.
- **Alternatives:** prompt-only rule — rejected (the model already ignored the implicit expectation; the server default is deterministic).
- **Consequences:** + no surprise logistics lines; − the match is by service name, so a differently named logistics service would still pass. Uncommitted in worktree `login-redirect`.
- **Source:** [pictures day log](2026-10/W5/2026-10-26.md) session `ccaface8` · REQ-020

## D-072 · REQ-021 pilot: one plan with everything, written by a dedicated Planner; cut order if time is short · 2026-10-26
Context: three weeks to pilot production (about 2026-11-16) for real external users; nine capabilities (accounts/roles, AI spend, saved projects and decorations, rectangular tables, Blender export, Backing, EN/ES for everything, editable modules, assisted-chat split with chat↔3D integration). The owner chose one plan with everything and asked that it be written by a dedicated Opus 5.5 high Planner session, not by the HQ session.
Decision: one plan covers all. If time is short the work moves out of the pilot in this order: (1) language — Taller 3D and navigation first, the rest after; (2) editable quartets/modules beyond colours; (3) chat improvements beyond the split and reliability. Never cut: accounts, roles and permissions, saved projects and decorations, spend per user, rectangular tables, Blender export, Backing. Out of this plan: 3D space, vector export for Illustrator, AI spend caps. Roles are created by the administrator from the pilot (owner: nobody knows which roles will be wanted).
Alternatives: split into several plans — rejected by the owner for now.
Source: owner, REQ-021 rounds 1–3.

## D-073 · REQ-021 accounts model and account rules (SP-1/SP-2, rounds 6–8) · 2026-10-26
- Access plans are roles: Usuario · Plan 1/2/3, Empleado interno, Administrador; one role per account; system roles read-only in the pilot, administrators create custom roles (at least one permission).
- Session 30 days; password ≥ 8 characters; 5 failures/15 min lock that email 15 min; invitation link 7 days, reset 24 h, both copied by the administrator; a new link invalidates older unused ones; activation signs in directly.
- Only accounts without saved work can be deleted (others are deactivated); AI spend is kept without personal data as «Cuenta eliminada». Data notice v1 (ES/EN, Ley 1581) approved with placeholders; a new version must be re-accepted.
- Pilot production = demo-decoracion.vercel.app from pilot day (no new domain); the owner creates the first administrator with a one-time command, or locally with AUTH_LOCAL_SIN_RESTRICCIONES against the production database.

## D-074 · REQ-021 SP-2 sign-in refusal, password-session continuity and safe fallback · 2026-10-26
- Complements D-073; source: Planner rulings Q6–Q8 at 2026-10-26T16:02, reflected in PLAN.md/PLAN.json and cuentas-admin@v1 draft.
- Wrong password, unknown email, deactivated and locked accounts receive one generic refusal, always including a neutral hint to wait 15 minutes after several failures. No distinct locked-message fixture or account-state disclosure.
- Own-password change ends all sessions at the service and opens a new session for the requesting browser; other browsers sign in again. Admin-generated resets end all sessions.
- Login uses a safe permitted requested destination, otherwise Taller 3D, chat, catalogue, then /cuenta when none is permitted. Activation opens a session directly and uses the permitted-tool or /cuenta fallback.

## D-075 · REQ-021 SP-2 selected visual direction: Parte de acceso (a) · 2026-10-27
- Source: owner CLI selection, as supplied in finalization delegation D-20261027-070214-1740. Finalize cuentas-admin@v1 from r10.dir-a; preserve its production call-sheet composition and kinetic-registration motion. Other explorations remain immutable.
- Selection is not contract or plan approval: canonical Markdown/HTML stay draft; only an independently approved snapshot may feed T2.1. Existing D-074 session continuity and T1.2's single Taller permission remain authoritative over exploration defects.


## D-076 · REQ-021 SP-14 selected visual direction: Pliegues de consulta (c) · 2026-10-27
- Source: owner web selection supplied in finalization delegation D-20261027-140046-e9a4. Canonical planes@v1 retains four continuous cumulative-tool bands, independent folds, wrapping index, Pictures tokens/shell and tactile registration motion from r1.dir-c.
- Selection is not contract/plan approval: canonical Markdown/HTML remain draft; T14.1 may copy only an independently approved exact snapshot. Catalogue content stays owned by SP-1 plan-catalogue@1; current SPEC/T1.2 confirm the Catálogo row.
- One verified behavioral correction cancels residual in-flight list motion when Quieto is selected, without resetting folds; applied only in memory while rebuilding canonical HTML. Exploration/shared runtime remain unchanged; exact transform and evidence are in contract §11, upstream follow-up P-208.
- Source: 2026-10/W5/2026-10-27.md, session 01a17ebc; requirements/REQ-021-pilot-release-bilingual-ui-rectangular-t/design/planes@v1.md.

## D-077 — CG-9 keeps both interface translations and product-name translations · 2026-10-30

- **Context:** REQ-021 r25 rejected CG-9/C6 with `git_text_conflict` in Biblioteca.tsx and Taller3D.tsx. The composer recorded requests `4378ebb94f72d6922c89d601ee5db484` and `cacb3537cd9925be000ff500ae8a572c`; no agent retry could change those immutable inputs. There was no open task decision.
- **Decision:** record the reviewed union in both `.resolved` files. SP-9's exact blobs already retain all SP-8 interface-language changes and add the product/decoration contexts, translated names and provider. Keep those additions and the existing language providers, messages and language props. Reopen CG-9 through `bt-durable retry-task pictures REQ-021 T99`.
- **Consequences:** the live engine composed C7 (`8eac39c768bbf05a0afbee29270d81af508391ab`) without conflicts and started T99. No product implementation or methodology code was edited; no main integration or deployment was performed. T99 still owns functional integration acceptance.
- **Rule:** keep interface-language propagation and catalog-name translation together. Reuse the recorded full-file resolution only for its exact base/ours/theirs blobs (including reversed sides, metodologia D-174); changed blobs require review again. Do not broaden textual superset merging to assume semantic compatibility of replaced expressions or signatures.
- **Source:** Solucionador session `20261030-051648-0278`, two resolution triggers for CG-9.
- **Evidence:** the session's `verify_resolutions.py` reproduces exactly the two unresolved conflicts, then proves zero conflicts and exact reviewed blobs in both merge orderings; 20 existing `test_compose_conflicts` tests pass; both resolved TSX files have zero TypeScript syntax diagnostics. C7's two blobs exactly match the published resolutions (`evidence/candidate-validation.json`). Reports and evidence paths are in the session REPORT.md.


## D-078 — SP-10 keeps real-provider observation separate from complete deterministic coverage · 2026-10-30

- **Context:** REQ-021 r25 T10.5:d1@k1 waits for MANUAL_EVIDENCE_REQUIRED. Attempt pictures-REQ-021-r25-T10.5-a1-098ef7ce ran idioma:test-integracion-resto successfully, but snapshot b9b6b6157255e4853742a4f7e79bcc838afd3ad2 truthfully records partial coverage and no live-provider observation. Source inspection confirms missing guided chat/gallery/projects/personal-library flows, wrong-role home/counter coverage, and a literal Spanish query assertion rather than observed provider arguments.
- **Decision:** the Solucionador requested one bounded SP-10 repair from its Planner; the Planner prepared T10.45 harness corrections and fresh-evidence consumption in T10.5/T10.6/T100. T10.5 remains command-only and its acceptance criteria/checks are unchanged. This records the diagnosis and proposed repair, not owner approval: SP-10 requires owner reconfirmation before freeze/join. No product code, runtime receipt, retry, stop, or main integration was performed by the Solucionador.
- **Consequences:** r25 remains on its frozen revision and T10.5:d1@k1 stays open. Gemini is configured locally; no live request was sent because the solver's explicit spending boundary requires owner authorization. The repair and real-provider observation are both still pending; neither can stand in for the other.
- **Rule:** a passing harness command does not establish omitted screen/role criteria; capture controlled-provider catalogue requests and reject missing coverage. A fixture cannot attest a live provider. Mint a manual receipt only after the actual observation, bound to the current verification attempt; a new attempt requires fresh attestation. Preserve existing manual-evidence guards rather than retrying or weakening them.
- **Source:** Solucionador session 20261030-061755-9e0a; Planner handoff at 2026-10-30T06:21:45-05:00; frozen PLAN.r25 T10.45/T10.5; explicit solver instructions on spending and owner confirmation.
- **Evidence:** session evidence.json and final-status.json; existing guard test test_durable_attestations.test_a_missing_receipt_is_a_decision_and_attesting_it_passes_the_same_snapshot (identified, not run in this documentation-only investigation). Compared draft against r25: only T10.45/T10.5/T10.6/T100 changed; T10.5 criteria and verification objects equal. Planner reports stages/check publishable and whitespace clean; no amended revision frozen or joined.


## D-079 — Recomposition preserves accepted usage refinements and the tool home · 2026-10-30

- **Context:** REQ-021 r26 rejected CG-6 through CG-9 on the same three immutable conflicts. The recorded fold uses base 7042b3ba, composed SP-5 side 7514afd0 and inherited SP-6 snapshot 217e5e50. Both spend files are absent in that base; their two added versions differ only in the return label. The adapter base predates usage forwarding, so the inherited original conflicts with its later accepted refinement. Retrying an agent cannot change these inputs.
- **Decision:** publish exact reviewed resolutions 33917a4fe713f9d06f614144e4061848, 95e324edf1c0f6a2dfa846402a03e8fd and ae405794f9e8c98682e388a7740da9f6. Keep T6's staff authorization, usage envelope and body hashing; keep T7.4's contextoUsoDeOperacion policy (ambient context by default, omission for caller-owned capture), T7.5's return to the tool home, and T10.3's chat-language forwarding. Provenance confirms that the composed side already contains this union. Recompose T96/T97/T98/T99 once per gate request, explicitly by solver; no task decision was open to answer.
- **Consequences:** CG-6/7/8/9 composed C7/C8/C9/C10 with no conflicts. All four candidates contain the exact three reviewed blobs. T95 remains running and the gate tasks retain functional acceptance ownership. No product source or methodology code was edited, no main merge/deployment was needed, and no owner approval was supplied.
- **Rule:** preserve an accepted refinement when recomposing its earlier producer snapshot; for these exact base/ours/theirs blobs, reuse the recorded full-file resolutions in either orientation (metodologia D-174). Changed blobs require a new review. Do not generalize semantic replacements into an unconditional textual merge rule. The session's replay asserts conflict-free, identical trees and exact reviewed file contents in both orientations; omitting the resolutions reproduces all three conflicts.
- **Source:** Solucionador session 20261030-085358-d06c, three CG-9 resolution triggers; frozen PLAN.r26 T6.3/T6.4/T7.4/T7.5/T10.3, snapshot provenance 845deca4/b506a9a7/7749636e.
- **Evidence:** RUN.solver/20261030-085358-d06c/verify_resolutions.py (baseline exit 1, --reviewed exit 0); 20 existing test_compose_conflicts tests pass, all three TypeScript syntax parses clean; evidence/candidate-validation.json confirms live C7 51575ed3, C8 c0ea8168, C9 9f986e4e and C10 4216b76e with exact reviewed blobs; evidence/post-retry-status.json has no rejected gates or open decisions.


## D-080 — Account-menu resolutions retain plans and permission-gated administration · 2026-10-30

- **Context:** r27 T2.55:d1@k1 passed verification but could not integrate with the SP-14 line: MenuCuenta.tsx and textos-cuenta.ts independently add plans navigation and administration navigation. Eight recorded variants cover first/second task snapshots and earlier/current lines; retries cannot alter those immutable blobs.
- **Decision:** publish exact full-file resolutions for 28ce5f3ce2ffed34d3931537b375238d, 3782dc2de506bca88a314cb269b4d4cf, 408be1e42340abed0caf33cf67f92f90, 7b573948067deb96eb32f5090f0a5ede, 2c510cd9ea8fff4f4b2c17c43817b574, a1ae427c4b7190229c90c2c26ad89adf, da8e22c1661eee03419204fe5ee2978f and e2664fad7b125a80de13dc152c0d6a91. Preserve both additions: plans link/ES-EN keys, existing language selector, and administration/roles links guarded by their respective permissions. No product repository code is committed by the solver.
- **Consequences:** exact recorded conflicts can now settle in either orientation under methodology D-174. T2.55 retains functional acceptance ownership; the solver requests same-snapshot re-verification/integration only while its exact round is open. Additional late requests remain separately queued and are not claimed resolved.
- **Rule:** use the reviewed union only for these exact blobs; do not drop plans, language selection or permission gates to settle navigation conflicts. Changed blobs need review again.
- **Source:** Solucionador 20261030-100736-d494; frozen r27 T2.55 navigation contract and T14 plans entry point.
- **Evidence:** working-folder resolve_additive.py reads all three blobs, reproduces the exact conflicted additions with git merge-file, requires empty-base independent additions and proves both additions survive; eight TypeScript/TSX syntax parses pass. Session resolution-evidence.json records each exact key. No paid call or manual-provider attestation.


## D-081 — Recorded unions preserve the tool home, bilingual rendering and shared session resolution · 2026-10-30

- **Context:** REQ-021 r27's Solucionador received 17 exact composition resolution requests: six historical SP-7/SP-8 folds and eleven variants of the bilingual line versus T2.55's two local-session snapshots. Retrying the task cannot change these blobs. Methodology D-213 separately defers foreign-subplan line conflicts to their composition gate; it does not make incompatible file contents disappear.
- **Decision:** publish all 17 full-file unions listed in RUN.solver/20261030-120814-28ad/resolution-evidence.json. Keep T7.5's PortadaHerramientas home and retirement of classic chat, use T2.55's shared server-session resolver for home/login/guided page/current account, preserve language propagation and getRequestLanguage's account/cookie/browser order, and retain permission gates on remaining internal navigation. Keep decoration input/authorization, NODE_ENV test correction, the updated library selectors/working-copy handling and the saved-project deletion refusal assertion. The obsolete getAccountLanguage helper stays deleted as on the bilingual side.
- **Consequences:** all 17 assigned paths resolve to the exact reviewed content in both merge orientations. Both T2.55/bilingual folds become conflict-free with previously recorded menu resolutions. The older SP-7/SP-8 replay still contains seven other conflicts outside these 17 requests; no claim of a clean historical tree or functional acceptance is made. The historical CG-2 evidence remains blocked and keeps the self-test observation under previousObservations alongside the real failed-build observation; it never becomes a passing receipt. No product source is committed or deployed by the solver.
- **Rule:** reuse only the exact base/ours/theirs blob unions, in either orientation under metodologia D-174. Preserve a later accepted replacement of an earlier producer's surface; do not restore retired classic chat or obsolete duplicate navigation while composing session and language work. Evidence from two executions remains separate and truthful, never a fabricated combined pass. Changed blobs require review again.
- **Source:** Solucionador 20261030-120814-28ad; frozen PLAN.r27 T7.5/T8.1/T2.55; operator notice metodologia-90 on D-213.
- **Evidence:** working-folder verify_resolutions.py reproduces every assigned conflict without the new resolutions (exit 1), then verifies exact reviewed contents in both orientations (exit 0, reviewed-replay.json). validate_resolutions.cjs parses 16 TS/TSX files without syntax diagnostics and validates both blocked evidence observations. Methodology D-221 addresses the separate cached-integration defect before answering the live decision.

- **Verification addendum (same session):** a full disposable merged-tree TypeScript check exposed the two synthetic local-account objects missing bilingual OwnAccountRecord.language (TS2322). Their exact resolutions now set language:null; this keeps account preference absent and the cookie/browser fallback available. After including the tree's configuration, package source and JSON inputs, full `tsc --noEmit --incremental false` passes (exit 0). All 17 orientation/conservation checks and 16 syntax parses pass again; previous/final account-resolution digests are retained in resolution-evidence.json.


## D-082 — A remaining-language harness failure repairs its photo-control producer · 2026-10-30

- **Context:** REQ-021 r28 T10.45:d1@k1 exhausted its attempts. Snapshot 681bdc1f5368cfa18223a828e39087b1b532c9b9 shows the literal Spanish photo-control label in FotosEjemploGuiada.tsx on English /asistente; the existing producer regression omits that component. The harness-only task cannot change this producer. A newly proposed legacy presentation check also has a preexisting obsolete source regex that rejects the current development-plus-permission gate.
- **Decision:** request one bounded SP-10 Planner amendment: new T10.441 after accepted T10.44 and before T10.45, with explicit photo-component/dictionary/rendered-regression ownership plus the proven stale TEST-only oracle. Keep the Spanish compatibility export, photo semantics, exact current herramientas_internas authorization, every legacy case and all frozen acceptance/checks. The validated draft changes only T10.45.after among existing tasks and declares existing T10.5 as checkpoint. Only SP-10 requires owner reconfirmation; this is a recorded diagnosis and prepared repair, not owner approval or an integrated fix.
- **Consequences:** r28 remains frozen and active; T10.45:d1@k1 stays open and unanswered. No identical retry or stop, product/runtime commit, stage confirmation, freeze/join, paid call or manual-provider attestation was performed. Owner reconfirmation is the next required action; then the authorized flow can freeze/join and the run can implement/verify the producer before its dependent harness.
- **Rule:** route a concrete rendered translation failure to its declared producer, with a real component EN/ES regression; never exempt the control or retry an incapable consumer. Check newly required legacy commands on the accepted candidate first; explicitly own any demonstrated stale oracle correction, preserve actual authorization and all checks, and prove negative cases. A passing dictionary/greeting-only regression does not establish the full screen is translated.
- **Source:** Solucionador 20261030-183605-d727; frozen r28 task ownership; Planner notes 18:38–18:42; explicit solver boundary forbidding owner confirmation by the agent.
- **Evidence:** RUN.solver/20261030-183605-d727/REPORT.md. Working-folder producer-repro.json records real component render exit 1 (Spanish retained in EN); old producer regression exits 0; unchanged legacy presentation suite exits 1 at line 189 after seven passing cases. An in-memory diagnostic correcting only the obsolete regex passes eight cases, not an implemented fix. Plan check/stages/scoped whitespace exit 0; semantic comparison conserves every old criterion/check and gate. final-status.json confirms live r28 and the open exact decision. Commits/main merge: none.


## D-084 — Preserve the producer repair and isolated harness prerequisites without bypassing stage confirmation · 2026-10-31

- **Context:** REQ-021 r29 T10.45:d1@k1 exhausted four attempts. Earlier snapshots expose TS2769 in the photo-language fixture and an untranslated English fifteenth-birthday label; the latest verifier diagnostic exposes ai_usage_account_id_fkey. The harness omits migration 040 and explicit Python routing. The prepared draft had also changed an inherited objective beyond methodology D-241's dependency-only allowance.
- **Decision:** the Planner restored the inherited objective and SPEC baseline, retaining new T10.442 after T10.441 and before T10.45. Keep migration040/private-schema FK isolation, build/runtime CHAT_PYTHON_ENABLED and removal of the global Quinceañera exemption as concrete later retry guidance under the unchanged harness contract. Preserve all acceptance and verification. Request explicit owner confirmation of this exact SP-10 amendment because deployed stage code lacks the accepted D-241 classifier and repair CLI.
- **Consequences:** this is a validated draft and diagnosis, not an integrated product or runtime fix. Frozen and durable revision29 remain unchanged; T10.45:d1@k1 remains needs_decision. No freeze, join, answer, retry, product edit, system code change, paid call or manual-provider attestation was performed. After owner confirmation, use the normal guarded freeze/join flow, then recheck the exact decision before retry_with_note.
- **Rule:** dependency-only producer repairs preserve inherited task objects, criteria, checks, gates and interfaces. Never suppress untranslated UI globally, fabricate private ledger isolation or synthesize owner confirmation when the deployed guard rejects publication. A recorded policy is not evidence of deployment.
- **Source:** Solucionador 20261031-094746-c7c4; Planner handoff 09:53:29; methodology D-241; frozen r29 and verifier M6 876866d06fbb5a6a665ca9d06195b04cda97d256d885a2c6b54c395552b2f520.
- **Evidence:** session REPORT.md; working-folder continuation-review.json proves all124 inherited tasks identical except T10.45.after, only +T10.442, unchanged protected revision/run files and the exact SP-10 confirmation refusal. continuation-check.log is publishable; continuation-compat.log consumer_supported true; scoped git diff --check passes. Product acceptance tests were not run; configured-provider observation stays NOT_RUN. Active methodology HEAD 05ef73a34 has no bt_planner/repairs.py or --repair-evidence/--by stage options. Commits/main merge: none.


## D-085 — Reproduce a rejected account UI on its published version and preserve the design gate · 2026-10-31

- **Context:** P-209 rejects REQ-021 SP-2 v2 (6ec74192eb0175827a9005ae2c152955cb0d220d): account menu dismissal, plan wording, name visibility and complete account/password redesign. Official --login version reproduction at 390px and 1280px confirms no outside/Escape dismissal; trigger toggle works in Chromium. Existing menu test only opens the disclosure.
- **Decision:** send one precise amendment request to the run Planner, with canonical reproduction naming T2.4 and the required repair frontier before T2.7/T2.8. Preserve authentication, authorization, password/session behavior, bilingual support, consent enforcement/storage and every check/gate. Request owner reconfirmation of SP-2 only for a new UI contract: old F7/V6 explicitly require role and notice metadata, while the new request changes that presentation. Do not classify UI work as a ui:false bounded repair.
- **Consequences:** Planner delivery succeeded (exit 0). No source edit, commit, integration, freeze/join, task retry or owner approval. SP-2 v2 remains rejected and P-209 stays open. Full UI revision waits for owner/contract approval. Nameless synthetic seed data is distinguished from loss of a named person's identity; no invented names or plans.
- **Rule:** a version rejection is reproduced on its exact commit before remediation. Real browser regression must exercise dismissal, not merely menu opening. Owner-requested UI/criterion changes keep their contract-approval gate; methodology D-241 does not permit relabeling them as bounded repair.
- **Source:** Solucionador 20261031-123425-067d, P-209 owner note; methodology D-241/D-244; frozen PLAN.r30 T2.4/T2.7/T2.8; cuentas-admin@v1 F7/V6.
- **Evidence:** requirements/REQ-021-pilot-release-bilingual-ui-rectangular-t/evidence/owner-rejected/SP-2-v2.md; session AMENDMENT.md; working-folder reproduce-sp2.cjs and reproduction.json/log (exit 1, both widths, no pageerrors), screenshots; published copy stays clean at the exact commit. Not an implemented or integrated fix.


## D-086 — Readiness falls back when an input has empty inner text · 2026-10-31

- **Context:** Inbox trigger pictures:REQ-021:r30:T10.45:T10.45:d6@k1 names a9 snapshot 7257063bf2538fef5305074cd949252c3323cca2. M6 3304f0c29bbfd9eb0faf39bfdabc970f9a1cfd18da2c860f5db4f6d8310aa812 starts the real services and fails at designer_plus_guided_chat meaningful visible readiness. The harness uses innerText().catch(aria-label/placeholder); Compositor renders an input whose innerText resolves empty, never invoking catch.
- **Decision:** answer the still-open exact round once with retry_with_note --by solver. T10.45 already owns demonstrated DOM oracle corrections. Request the first nonempty trimmed DOM text/label/placeholder and a real browser regression while preserving visible-state, exact dictionary, role, route, language, matrix, mutation, provider-capture, candidate-identity and cleanup assertions. Preserve the captured a9 translation union if retry starts from the stale base.
- **Consequences:** answer exit0; fresh status shows a10 running and no open decision. This routes a task-owned implementation correction, not an integrated fix or passing acceptance. No product/system source edit, plan amendment, paid call, manual receipt or main merge by this solver. The separately operator-assigned retry-base engine defect is not duplicated here. SP-2's distinct UI-contract question remains open under D-085.
- **Rule:** an empty successful innerText read is not an exception. For input readiness, fall back on nonempty DOM label/placeholder evidence; retain rejection of nameless empty and hidden controls. A passing mutation suite does not replace the real browser flow. Do not confuse an agent-local database refusal with a different M6 execution's demonstrated oracle defect.
- **Source:** Solucionador session 20261031-123425-067d inbox continuation; frozen PLAN.r30 T10.45; a9 handoff and M6 result; pictures day log 12:50 for the separate retry-base repair assignment.
- **Evidence:** working-folder reproduce-readiness.cjs extracts the exact captured expression (source SHA256 f1d5aac79c22478cf18bcd76c4ae87b73216f27e2bde6e508ee67390d9056aa5); real Chromium exit1, three input cases fail while heading and nameless-empty rejection agree; diagnostic nonempty fallback passes all five. readiness-reproduction.json/log, d6-verifier-manifest.json, filtered M6 excerpts, d6-answer.log and status-before/after-d6-answer.json; session D6-NOTE.md and REPORT.md. Full harness acceptance remains with the run.

## D-087 — The requested plans redesign changes the accepted comparison contract · 2026-10-31

- **Context:** P-211 rejects SP-14 v2, requesting removal of comparison logic and conventional subscription cards. The published commit 0715a331b721 displays selection/highlighting for comparison, as SPEC.md and the frozen SP-14 plan expressly require.
- **Decision:** send the Planner an SP-14 amendment request covering comparison removal and a revised subscription-card design, preserving the public, informative catalogue and account permissions. Ask the owner to reconfirm SP-14 and its revised UI contract; this is not a D-241 bounded repair.
- **Consequences:** Planner delivery succeeded. P-211 remains open. No product edit, plan freeze, join, owner approval, task decision or integration occurred.
- **Rule:** reproduce rejected versions on the published commit; an owner-requested change to approved behavior or UI needs the affected subplan and revised design contract reconfirmed, not an additive repair classification.
- **Source:** Solucionador 20261031-153033-1a41; owner P-211; methodology D-241 and D-244; SPEC.md SP-14 Pruebas and Behavior; PLAN.r30 SP-14.
- **Evidence:** requirements/REQ-021-pilot-release-bilingual-ui-rectangular-t/evidence/owner-rejected/SP-14-v2.md; session screenshots and REPORT.md. Planner delivery exit 0.

## D-088 — A later subplan's line takes SP-4's composition test and evidence when its fold meets a «deleted» file · 2026-11-01

- **Context:** r39 reconcile of SP-5 × SP-4 (triggers 43baf678…, 8ed2b4b6…): `scripts/test/test-composicion-planes.ts` and `.evidence/REQ-021/CG-4.integration.json` are modify/delete conflicts (base has them, ours `-`, theirs = SP-4's edited versions). SP-5's accumulated line (9263e355f) lacks them (and the `planes:test-composicion` script) because earlier composer merges dropped them (`compose REQ-021.bt-r25 SP-4@v1` 3aef4c5a0, `…r26 SP-4@v1` c72ce5c37, `bt: T93 starts from SP-5's line` d3c38ec06), not because SP-5 deleted them: no SP-5 task touches either file. The five merge bases (criss-cross) include snapshots that still hold them, so the virtual base resurrects them.
- **Decision:** write SP-4's current content (blobs 3b5fbb0bd / b707c5f69) as both `.resolved` files. SP-5 builds on SP-4, so its line must carry SP-4's test and evidence; the `data-account-row` selector the test now uses already exists in SP-5's `ListaCuentas.tsx`, and `package.json` merges by key.
- **Consequences:** the next engine pass folds SP-4 into SP-5's line and moves it, or opens the next round. No product commit, ref move or plan change by the solver.
- **Rule:** a modify/delete in a fold where ours lacks a file only because a historical merge dropped it (no ours-side task deleted it) takes the predecessor's version; check `git log --full-history` and the merge-base snapshots before treating absence as intent. Proposal (not done): let `bt_verification_tree._settled` take theirs automatically when the file's absence in ours is not a deletion by any non-merge commit of the line.
- **Source:** Solucionador 20261101-174230-fc8e; D-297 reconcile; earlier D-288 gutted snapshots.
- **Evidence:** ancestry walk over 565c3bf0c..9263e355f finds the drops only in `compose …`/merge commits; resolution requests under `.state/durable/composition/resolutions/`.

## D-089 — REQ-021 leaves the scheduler for the 2026-11-03 delivery · 2026-11-02

- **Context:** the owner moved the pilot up from about 2026-11-16 to real users on 2026-11-03 and ordered: «vamos a salirnos del marco de metodologia por hoy, aprueba e integra todo»; «no debe ser perfecto, todavía tenemos margen».
- **Decision:** pause run r39, record his blanket approval on the nine testable subplans, empty the stage queue, and integrate by hand on integ/req-021-pilot (r39 line + SP-10 + origin/main). SP-13 is reduced to what real users need: backup before migrating, runbook with rollback, retire the VPS web, disable previews, short smoke without paid AI. Skipped unless a fact changes that: the cleanup CLI (if no test rows reached production) and the release-receipt manifest.
- **Consequences:** T10.5:d1 stays open in the paused run; SP-10 and SP-13 stay `waiting` in the gate. The approval auto-closed P-214 without fixing it, so P-216 carries those defects.
- **Rule:** the order covers that day; check live state before assuming it still applies.
- **Source:** session 395bd6f1. Backups: requirements/REQ-021-*/.planning/owner-out-of-frame-20261102/.

## D-090 — The decoration pool is new pgvector tables filled by themed generation · 2026-11-02

- **Context:** owner: agents must reach a gigantic pool without limits so they stop being generic; discard base templates; focus on decorations, structures, columns and arches; store colours, structure type, element type and event type; define many events and themes; finer categories; a separate app to recategorize.
- **Decision:** new tables pool_items, pool_embeddings, pool_taxonomy and pool_curation_log (migration 045, gemini-embedding-2 at 768 dimensions), leaving taller_items and its search untouched. Generated items cross engine archetypes with palettes designed per theme from real Sempertex colours, so tags are inherited and variants are not noise. Recipes are scene pieces, so placing means appending. Branded characters are search synonyms of generic themes, never official categories. Curator app in its own repo, ~/dev/pictures-curador. Embedding spend capped at US$5 for this run.
- **Consequences:** chosen without the three-way design panel because the owner set a 20-minute window; reviewers run at the end instead. Not in the pilot unless verified and decided (P-219).
- **Source:** session 395bd6f1; contract at ~/dev/pictures-infra/pool/CONTRACT.md.


## D-091 — One database: the VPS Postgres, reached by Vercel through the ai-api host · 2026-11-02

- **Context:** the owner wants a single database under his control ("la base de datos del VPS ... la única base de datos para tener control todo") and the target shape Vercel → ai-api → Postgres, with the database closed to the internet. Not yet in production, so no data constraints. Next.js still opens SQL directly (74 files, through 3 pool factories), so full mediation by ai-api endpoints cannot land before the 2026-11-03 pilot.
- **Decision:** database `pictures` in the VPS container `req021-db` (Postgres 16 + pgvector), restored from Neon (56 tables, 68,441 rows, counts identical), plus migrations 037-045 and the pool taxonomy (1,532). Roles `pictures_owner` (DDL, migrations, tests' disposable schemas) and `pictures_app` (DML only; DDL denied). ai-api uses `pictures_app` over the internal Docker network. Vercel reaches it through a WebSocket bridge (`pictures-db-gateway`, neondatabase/wsproxy, only `req021-db:5432` allowed) published by Caddy at `api-decoracion…/db/v1` and gated by the `X-Db-Gateway-Key` header; port 5432 stays closed. Daily `pg_dump` (14 kept) at /root/backups/pictures/daily.
- **Alternatives:** expose 5432 with TLS (rejected: the owner wants access through the ai-api host); web back on the VPS (deferred); full ai-api mediation now (too large for the pilot).
- **Consequences:** ~30 ms Vercel→Miami per round trip; Neon stays untouched as rollback until the cut is verified; the old `req021` test database stays until then. A new REQ moves data access into ai-api endpoints module by module (accounts first) and then removes the bridge.
- **Rollback:** unset `DB_GATEWAY_URL` and point `DATABASE_URL`/`CATALOG_DATABASE_URL` back to Neon on Vercel; restore `/etc/demo-decoracion-ai/ai.env.bak-*-before-single-db` and recreate the ai container.
- **Source:** session 3ad3bcd4. Secrets in /root/secrets/pictures-db.env (VPS) and ~/.config/metodologia/pictures-db.env (local, 600).

## D-092 — Owner's category model for the decoration pool, and 3D renders as thumbnails · 2026-11-02

- **Context:** the owner dictated how decorations must be classified (structure, celebration, topic, colour, type) and said the main point is that the AI reads it correctly. Most curator items showed no thumbnail.
- **Decision:** six new facets on `pool_items` (migration 050: composition_kind, structure_category, structure_variant, celebrations, topics, color_words), plus pool_color_words and pool_celebration_schemes, derived deterministically by `pool:derive-categories` from `data/pool/categorias-v1.json`. Older facets stay, hidden from default filters and kept in the search text. Thumbnails are WebP renders on the VPS host miniaturas-decoracion.185-147-157-25.sslip.io (`render_url`, migration 046, content-addressed by recipe hash); the reference photo is kept.
- **Owner rulings:** adds to the list: Guirnalda, Piezas pequeñas, Utilería y ambientación, a wider Figura; celebrations add Día de la Madre, Baby shower, Compromiso, Aniversario, Halloween, Navidad, Inauguración de local, Bautizo, Primera comunión; "temática amor" = San Valentín + Amor y Amistad; the owner's five topics were examples, other root groups stay; organic is a separate filter.
- **Rulings taken for the owner, to review:** colour words come from the inflated balloon colour and name, not the Pantone (measured 19/70 vs 70/70 in referencia-sempertex.ts); share >= 10%; 63 draft schemes; generic = more than 5 mapped celebrations; ambiguous colours 011, 014, 060, 971, 826, 035.
- **Consequences:** search_text changed, so the pool was re-embedded (estimated US$1.22). The panel reads typed words as categories and relaxes colour, then celebration, below 5 results. The agent reads labels from the JSON, so label edits in the curator do not reach it until the JSON is regenerated.
- **Rollback:** migration 050's header; dumps /root/backups/pictures/pictures-before-050-* and pictures-before-derive-*.
- **Source:** session 62623145 (claude-luis, rule lifted temporarily by the owner), delegations D-20261102-181928-354a, -181929-31af, -173618-9017, -173618-9e98.

## D-093 — System role permissions become editable, amending D-073 · 2026-11-02

- **Decision:** administrators may edit plan and internal-employee permissions (`permissions_customized_at`, migration 048; restore to code defaults). `administrador` stays complete and immutable. Audit history in `account_audit_events` (047). Email sits behind a port, disabled until the owner picks a provider; links stay copyable.
- **Consequences:** `/planes` still reads permissions from code and will not show an edited role (see P-225).

## D-094 — The internal demo runs on the production URL without pushing main · 2026-11-02

- **Context:** the owner needs visible progress for someone internal on 2026-11-03, not a production release, and chose "el sitio de siempre".
- **Decision:** `vercel deploy --prod` from integ/req-021-pilot onto demo-decoracion.vercel.app. Production variables point at the single DB. ai-api updated by hand from the same commit; the old VPS web stays up; main is not pushed.
- **Consequences:** origin/main no longer matches production, so a push to main would redeploy. Do not redeploy old main: it cannot use the gateway.
- **Rollback:** Vercel Promote of demo-decoracion-j33441j2f; `demo-decoracion-ai-api:rollback`; `pictures-curador:rollback`.

## D-095 — A piece of a decoration is not a decoration · 2026-11-02

- **Context:** 1804 of 3160 pool items were pieces of a larger decoration (ids like `idea:lapiz-escolar~mina-1`), indexed by the old library and imported by the pool seed. The owner: hidden, agents do not take them into account, out of the vector embeddings, and the system must understand what a part of a decoration is.
- **Decision:** `pool_items.parent_item_id` (migration 051). Search, facets, the Taller panel, the agent, recommendations and pool:embed leave pieces out; their vectors were deleted, 1340 full decorations keep theirs. The curator hides them behind "Ver piezas", shows "Parte de" on a piece and lists a decoration's pieces. The agent reads how many pieces a decoration has and is told placing it brings them all. The loader refuses a `~` id without an existing parent.
- **Rollback:** migration 051's header; rebuild vectors with `pool:embed` (paid); dump /root/backups/pictures/pictures-before-parts-vectors-*.
- **Related:** agents and tests now use a separate database, pictures_test (a query for a table missing from a private test schema used to reach the real one), and base-prueba.ts refuses a target named exactly `pictures`.

## D-096 — Chat references travel as text; store products are pieces read from the catalogue · 2026-11-04

- **Context:** the owner asked for colour and structure tags in the chat box without AI, a balloon picker instead of the panel's X, hand painting, more right-click tools, and real Sempertex curtains and signs as linked 3D models. Worked directly (REQ-023 dropped at the owner's word).
- **Decision:** a tag is a marker in the plain message: `Fashion Rojo Imperial (016)`, `Arco orgánico [estructura:arco_asimetrico]`, parsed only when the code or id and the name agree with the table. No API contract change; the box became contenteditable. Painting is a `Repinte` with a normalised zone (`trazo`) or `borrar`, because organic pieces repack. The menu's scale changes real measures and counts, never a render factor. `producto_tienda` holds handle, name, measures and image; price and availability are read from the live catalogue at display time and never saved.
- **Owner rulings:** the desktop panel has no close button (mobile sheet keeps its X; decided by the coordinator); picker card for a balloon shows only product, colour and finish; tags convert always with no context check, approximate matches only suggest; paint on organic pieces and balloon walls.
- **Rulings taken for the owner, to review:** bare words map to a base (dorado 970, plata 981, morado 056, "arco orgánico" to `arco_asimetrico`, whose catalogue name it is; the server still reads it as `arco` plus `organica`). The bucket recolours that colour in the whole piece, since connected regions do not survive a rebuild. The picker opens a viewer on demand on picture-only decorations. Inflating an organic size repacks the piece, so neighbours and the count can change.
- **Rollback:** on integ/req-021-pilot only, a3706eb58 to 9fe986a32; nothing on main. Revert the commits; saved scenes with `trazo`, `borrar` or `producto_tienda` would fail validation after a revert.


## D-097 — The chat's picture adapts to the machine; the Taller stays as it was (2026-11-04)

- **Context:** the owner wants far better quality for every decoration in /asistente, with the Taller's performance untouched, and it must work with or without a graphics card, never attempting what the machine cannot do.
- **Decision:** a viewer profile (`PerfilVisor`) separates the chat's `foto` materials and frame averaging from the default, which keeps the previous materials and passes. `nivel-foto.ts` picks `ligero`, `medio` or `alto` from what the browser reports and one timed real frame; the level only goes down in a session. Time limits measure real GPU work. No WebGL 2 keeps the panel's reference text.
- **Alternatives:** path tracing (no: heavy, new dependency, and still needs a fallback); AI image pass (no: it would stop showing the exact balloons counted).
- **Rollback:** `crearEscena` without a profile restores the plain drawing in the chat; `?calidadFoto=ligero|medio|alto` forces a level to check it.


## D-098 — A base template is not published without its selectable structures (2026-11-05)

- **Date:** 2026-11-05 · **Status:** Accepted
- **Context:** the owner found that templates built from his photos do not offer structure selection in the chat as «Feliz Año» does. Checked in a browser on `:3010`: New Year shows 6 tappable structures, «Arcoíris y osito» shows one whole piece. The chat splits a template only by `recipe.estructuras` (`turno-plantilla.ts`, `estructuras-plantilla.ts`). Saving through `POST /api/plantillas` does not write that field. The limit was already in the log of 2026-11-04 («templates saved later have no structures and stay whole») and was not applied when these were published. Thirteen rows lack it: `m-7008ae5d`, `m-bb0b7693`, `m-dedc61cd`, `m-ba608aef`, `m-22d33160`, `m-4fd099b6` and the seven of `ids-plantillas.json`.
- **Decision:** a base template counts as finished only when every node belongs to one named structure in `recipe.estructuras`, and that was seen working in the chat, each structure selectable and opening its detail. Fidelity scores and the Taller opening do not prove it. The same check goes in any brief or report for building templates.
- **Also, from the same day, taken by the agent for the owner to review:** only one session writes to production at a time. Two sessions resumed from one conversation both pushed to main (`b391e8d72`, `2638a4a37`) and saved the same templates, leaving duplicates `m-0cf03b10` and `m-09600f90`. Before pushing or saving, check for other live sessions with `ListAgents`.
- **Alternatives:** relying on the instruction alone — rejected as the lasting answer, because the limit was already written down and still missed; P-241 asks for the save itself to create or demand structures.
- **Consequences:** + the chat behaves the same for all templates; − publishing takes one more check. The rows above stay without structures until P-241 is done.
- **Rollback:** none needed; this is a working rule.


## D-099 — A template cannot gain R-5 balloons in the air (2026-11-05)

- **Context:** the owner and a colleague saw R-5 balloons floating in the air. Fixed balloons in an organic piece get their depth from the piece's radius, not from what they touch, so they can end up clear of everything. Measured on 34 templates: 568 loose groups.
- **Decision:** saving refuses a template with a group of R-5 that touches no bigger balloon, stand, tube, flower, wall or floor within 0.5 cm (`GLOBOS_SUELTOS`, `src/lib/globos3d/globos-sueltos.ts`). Amended the same day at the owner's word: a group of fewer than three R-5 is refused too, since in the photos they go in tight clusters; `src/lib/globos3d/racimito-r5.ts` is the new small structure that places one. New templates allow 0; an edit allows what the saved recipe already has, so the other 33 are not blocked until their turn. `npm run plantilla:globos-sueltos -- <file>` lists them before saving.
- **Owner rulings:** a limit so this does not happen again (his request); templates are improved one at a time starting with Feliz Año; fixing means placing balloons well, never removing them.
- **Alternatives:** moving loose balloons automatically in the engine (started, dropped at the owner's word: it changes all templates at once); fixing recipes with no guard (no: it comes back).
- **Consequences:** the rule covers saving through the API and the Taller, not scenes the agents build in chat. The root cause in `organico-fijos.ts` stays, so new organic pieces can hit the refusal.
- **Rollback:** revert 6251e4bdf and the commit after it. Removal condition of the allowance: every saved template at 0.

## D-100 — A template opens in the chat from views rendered ahead of time (2026-11-05)

- **Context:** a client said the 3D models look false. The owner and a colleague agreed the first result of a request gets a serious render, in the 3D view and not as a still; modifying drops to the plain viewer. The customer's computer must not carry it: we render with our GPU and present the result. One template at a time, Feliz Año first.
- **Decision:** `recipe.presentacion` holds views rendered with Cycles and OptiX on this machine, 14 cameras at 1280 x 1024 with depth, in the object store. The chat panel shows them with `VisorPresentacion`, plain WebGL 2 and no 3D engine: the exact render at rest, neighbouring views blended on a mesh from depth while orbiting. Tapping a piece or the picker starts the live viewer, labelled «Vista de edición»; going back returns to the views. Amended the same day at the owner's word: a tap or the picker stays in the views, the camera goes to the piece; the live viewer and its label come only after the chat changes the decoration. Any chat change arrives as a decoration without views. Saving an edit rebuilds the recipe without them, so stale views cannot survive.
- **Owner rulings:** not a still image; a mode of the 3D view; approved the Feliz Año result "for now" with known flaws.
- **Alternatives:** still image as thumbnail (owner: no); baked light textures (my first recommendation, dropped: glossy balloons and chrome would not reach the Cycles look); path tracing in the browser (needs a strong GPU, D-097).
- **Consequences:** orbit limited to ±21° and elevation 3° to 11°; zoom only enlarges up to 1.8x; ghosting while moving. A change to a saved template needs views rendered again by hand: the pipeline is in `~/dev/pictures-infra/plantillas/feliz-ano/presentacion/`, not automated. Taller unchanged.
- **Rollback:** delete `recipe.presentacion` from the row to return the template to the plain viewer; code `git revert 65d946c71`. Old recipe: VPS `/root/backups/pictures/feliz-ano-receta-antes-presentacion-*.json`, and `pictures-before-estructuras-fotos-20261105T131620Z.dump`.

## D-101 — Free mode, pool replacement, single-image render and draft templates (2026-11-09)

- **Context:** owner asked for a togglable chat mode that builds decorations without templates, replacing structures in the normal chat from the pool (category + colours), a one-picture render with a base light rig, and new draft templates to accept or reject.
- **Decision:** (1) `modoLibre` flag in the chat request and `armado`; `armarLibre` runs a generator tool loop from an empty scene (receta v1 allows `piezas: []`, every generator call kept in `ediciones`); a piece outside the room is refused during the build. (2) `reemplazar_estructura_del_pool` swaps a structure through the pool port, saves the resolved item id in the edit so replay never re-ranks. (3) Render job `kind=imagen` (migration 057, own lane in the worker, priority over 14-view jobs), centered camera az 0°/el 3.5°, `render-base.py` rig with measured exposure, internal staff only (`ROLES_RENDER`). (4) Draft templates = inactive pool rows (`source=generated`), reviewed in `/3d/revision`.
- **Alternatives:** templates-as-seed for the free mode (rejected: owner wants no templates); re-ranking at replay (rejected: not deterministic).
- **Consequences:** drafts and Primera comunión have only a 1-view presentation until «Renderizar 14 vistas». Production needs migration 057 before the app.
- **Rollback:** `git revert` the four merges; 057 rollback block in the migration header; drafts `~/.local/tmp/libre/borradores/rollback-deactivate.sql`.

## D-102 — Balloon count learns from the 3D pool: visible boxes from an ID pass, total inferred by Haiku (2026-11-09)

- **Context:** the goal is the total number of balloons from one photo, including hidden ones. Only 18 real photos have (human, approximate) totals. The pool knows its exact counts.
- **Decision:** a pass that draws each balloon in a unique flat colour tells what the camera sees; those boxes train a one-class YOLO. The total comes from `armarEscena(...).materiales`, never from `globos.length` (tubes are not spheres) or the stored `balloon_count`. Haiku 5.5 at effort low, through the local CLI, infers the total with read-only tools and a tuned prompt; no weights are trained.
- **Owner rulings:** normal renders, not Cycles; one neutral frontal view per model, because that is what received photos look like; prompts and tools instead of Vertex tuning for now; no real totals available yet.
- **Alternatives:** projecting 3D boxes (rejected: boxes hidden balloons); six views per model (owner: no); Gemini tuning on Vertex (deferred by the owner).
- **Consequences:** only models whose materials equal their drawn balloons qualify (460 of 650). Accuracy is known on renders only (test: YOLO visible 3.5 %, Haiku total 17.6 %, per-type factor with known type 13.8 %); against real photos there are only human estimates.
- **Rollback:** `git revert` the commits of `feat/modo-entrenamiento-conteo`; the data lives outside the repository in `~/dev/pictures-infra/conteo/`.

## D-103 — The whole catalogue becomes an editable list; «edited by a person» is read from the curation log (2026-11-09)

- **Context:** the owner wants «Structures category» in the account menu (under Balloon count) opening /3d/decoraciones «Whole catalogue», and that view to edit type, structure + classic/organic, celebration, theme, colours and finish without moving around, with green checks where a person edited.
- **Decision:** one continuous list; each row edits in place and saves on change through `PATCH /api/pool/items/:id` over `updateItem` (one `pool_curation_log` row per changed field). A decoration counts as reviewed by a person when it has a log row from actor `cuenta:<accountId>` for a list field or for the explicit `revision` mark; scripts and the classifier use other actors, so no migration. «Acabado» is the existing finish facet `palette_family` (mate, satinado, brillante…) as one item-level multi-select, not a finish per colour (owner ruling after trying the first version). «Orgánico» is `structure_variant` (classic/organic), «tipo» is `composition_kind`.
- **Owner rulings:** the list has no animations and uses the browser's own pickers; the thumbnail opens the picture enlarged in a modal dialog (3D is a link inside it); everyone with decorations access may edit (not only `gestionar_catalogo`); the review belongs to the decoration, not to a field: editing any list field or pressing «Marcar como revisada» turns the whole row green, and reviewed decorations are hidden by default behind a «show reviewed» switch; the separate curator (`pictures-curador`) stays.
- **Alternatives:** a new `human_edited` column or table (rejected: the log already has actor and field); gating edits to `gestionar_catalogo` (the owner chose open editing).
- **Consequences:** every edit changes what the AI reads and leaves the item pending for re-embedding (`pool:embed`, paid, not run automatically). Saving the value an item already has logs nothing; marking it reviewed logs one `revision` row, so the item and its search text do not change and nothing needs re-embedding. The `exclude_human_reviewed` pool filter (`exclude_reviewed=1` in the API) drives the default view and the filter counts. Edits made before this change are neutral. :3010 reads the production database, so edits there are real.
- **Rollback:** `git revert` the commits `696773fba`, `eae23929a`, `278730628` and the follow-up fix on `integ/req-021-pilot`; no migration, nothing to undo in the schema. Log rows written by `cuenta:*` stay as history.
- **Source:** session 66dd7966.

## D-104 — The catalogue list reaches production by merging the pilot into main with main's tree as the base (2026-11-09)

- **Context:** the owner asked to send everything to main and get it to production. `origin/main` (a940c6947) and `integ/req-021-pilot` had diverged (about 2400 and 2500 commits each, base 2026-09-24), but the trees had converged: 655 files differed, 619 of them `scripts/test`, which the owner removed from main on purpose (8050aac78, «remove scripts/test and everything that depends on it»). A textual merge gave 87 conflicts, almost all of those removed tests.
- **Decision:** merge commit `b2ae69824` (strategy ours: the pilot's history is recorded, main's tree is the base) plus only what main lacked: the catalogue list sources, `tsconfig` excluding the standalone `services/whatsapp-webhook` (its `./webhook-meta.ts` sibling is copied at deploy time; the missing file had broken the Vercel build of a940c6947), and the catalogue tests where main keeps tests (colocated, `scripts/integration`; `npm run catalogo:test-lista`, `catalogo:test-lista-db`). Fast-forward push to main; backups `backup/main-20261109-pre-merge` and `backup/pilot-20261109-catalogo` on origin.
- **Production steps:** `pg_dump -n public` of `pictures` on the VPS (`/root/backups/pictures/pictures-before-057-20261109T175338Z.dump`, 45 MB, 66 tables) → `scripts/migrate.ts` with the owner role (only `057_render_job_tipo.sql` was pending) → push → Vercel built `demo-decoracion-j4a1s0u4v` (Ready, aliased to demo-decoracion.vercel.app) → render worker restarted (queue idle). The ai-api on the VPS was NOT redeployed: nothing in this change touches it.
- **Not carried over from the pilot:** `scripts/test` and its npm scripts, the `deterministic-tests` CI job that runs them, and the pilot-only helpers `scripts/cuentas/sembrar-prueba.ts`, `scripts/e2e/asesor/check-release.ts`, `scripts/exp/evaluar-escena-ia.ts`, `scripts/textos/test-textos-scripts.ts`. The pilot branch still has them.
- **Consequences:** GitHub Actions cannot run: every run since 2026-11-08 ends `startup_failure` on every branch (88 runs), so the «Quality checks» that `Deploy ai-api to VPS` requires can never be green until the owner fixes it (likely billing or the account's Actions limit; the workflow YAML parses). `npm run lint` fails on main with one error that predates this work (`Taller3D.tsx:243`, setState inside an effect).
- **Rollback:** web: Vercel «Promote» of `demo-decoracion-h9958uip8` (the previous Ready production deployment); DB: 057's rollback block (it deletes `imagen` jobs) or restore the dump above; git: `main` back to `a940c6947` (backup branch) only with the owner's say, since it rewrites a pushed branch.
- **Source:** session 66dd7966.

## D-105 — The automatic balloon count comes from an evolved detector pipeline, not from recognising the structure (2026-11-09)

- **Context:** the owner wants the count fully automatic. Structure formulas are exact on simple 3D columns but automatic recognition worsened real photos.
- **Decision:** detector t2, isolated-box filter, NMS 0.5, confidence 0.2, and a ridge + boosting model over box features. Picking a structure stays as an optional override. Selected with a fixed score over validation 3D and 17 real photos, then scored once on 43 reserved 3D scenes and 12 reserved real photos.
- **Owner rulings:** fully automatic; iterations with Sonnet medium subagents; evolve by recombining the improvements that are worth it; no human labelling campaign; Shopify orders discarded.
- **Alternatives:** Haiku type recognition, stronger retraining, hard negatives, tiling, Haiku box review: all lost and are in the lab reports.
- **Consequences:** no colours or sizes in this mode. Real-photo accuracy is only known against human estimates. Active only where `CONTADOR_FOTO_YOLO_URL` is set, with a local service; production needs a deployed service.
- **Rollback:** unset `CONTADOR_FOTO_YOLO_URL`, or `git revert` the branch.

## D-106 — The Telegram MVP counts with the web Contador's backend call, on the laptop by long polling (2026-11-09)

- **Context:** WhatsApp (REQ-024) is blocked by the phone-number problem; the owner wants an MVP assistant: send a photo, get the count and colours.
- **Decision:** new isolated package `services/telegram-globos/` (REQ-027). One adapter file calls `contarFotoConBackend`, the same function behind `/api/contador` (ai-api `contador-foto.v1`), with the experimental YOLO branch forced off. Allow-listed Telegram ids, daily per-user and global quotas, no data capture. Built manually outside the scheduler (owner ruling), no second cross-audit.
- **Alternatives:** the REQ-024 recogniser reading (a different path from /contador); calling the Vercel route (needs a session cookie); a VPS webhook (deferred).
- **Consequences:** a photo takes ~20-75 s (two Gemini calls; first live attempt hit the backend's 75 s deadline); the ai-api must run from the same commit as the bot. 42 tests; independent review found 6 defects, all fixed.
- **Rollback:** delete the package/branch; nothing else was touched.
- **Update 2026-11-09 (owner: everything in main and production):** merged to `main` (ed19cd5db) and deployed on the `advin` VPS as container `pictures-telegram-bot` next to the ai-api (docker network `stack_web`, `PYTHON_BACKEND_URL=http://demo-decoracion-ai-api:8000`, env `/etc/pictures-telegram/telegram.env`, data `/opt/pictures-telegram/data`). Root `tsconfig.json` now excludes `services/telegram-globos` (own tsconfig). Rollback: `docker rm -f pictures-telegram-bot`. Only the owner's Telegram id is allowed; more ids go in `ALLOWED_TELEGRAM_IDS`.
- **Source:** session 139244c3.

## D-107 — Every Contador photo is kept and shown to administrators in Admin › Subidas (2026-11-09)

- **Context:** the owner wants to monitor what people upload. The Contador did not keep photos; only corrections (`contador_correcciones`) and staff Balloon Count photos were stored.
- **Decision:** after each photo count, `after()` stores the image under `contador-subidas/` and a row in `contador_subidas` (migration 059: account, size, chosen structure, the result shown or a stable error code). It never delays or fails the count. Admin › Subidas (`/admin/subidas`, `/api/admin/subidas`, `/api/admin/subidas/:id/imagen`) lists counts and corrections with photo, user, total, colours and sizes, newest first.
- **Owner rulings:** only administrators (`administracion_usuarios`), no new «counter» role; keep everything; no legal or notice text in the app.
- **Consequences:** storage grows with every count; nothing deletes old uploads yet. Chat photo counts are not captured (they do not go through `/api/contador`).
- **Rollback:** revert 0ed3bde45; the table can stay (additive) or be dropped after exporting.
- **Source:** session 00431355.

## D-108 — The automatic count blends the detector with CountGD (2026-11-09)

- **Context:** round 6 of REQ-026 (owner: aggressive lanes, massive search, no permission questions). Ten Sonnet lanes searched papers, models and the web; lanes w1/w2/v collected 241 real photos with a stated total. Nothing else held on many real photos: bigger detector (26.8), seed ensembles (19.3), OWLv2 confirmation, structure formulas, amodal heads, real-trained mappers (about 1 point, noise).
- **Decision:** CountGD (MIT; Hugging Face space `nikigoli/countgd` at 6e82e595, CUDA attention switched to PyTorch), prompted with "balloon" and the detector's three most confident raw boxes, threshold 0.15, NMS 0.5, count x 1.498, blended 70/30 geometrically with the detector's total. Frozen before a single sealed check: on 75 sealed web cases MAPE 30.1 -> 28.5 % (paired 90 % [-2.4, -0.7]); on 150 dev web cases -1.3 [-2.0, -0.6]; on the 17 real dev photos 20.8 -> 15.4.
- **Deploy:** VPS image `pictures-conteo:2` (`scripts/conteo-vision/Dockerfile.countgd`), weights in `/opt/pictures-conteo/modelo/countgd/`, cpus 6, mem 6g; about 15-20 s per photo, one at a time. Web deadline `PLAZO_MS` 30 -> 60 s (a460cb883, main 6d3c084e8). If CountGD fails the service answers with the detector's total.
- **Not adopted:** CountGD alone scored better on the sealed set (26.7 %), but choosing it after reading that set would be selection on sealed data; it is the next candidate, to judge on new real photos (Contador uploads, D-107).
- **Rollback:** `/opt/pictures-conteo/compose.yml.bak-1-20261110T031805` (image `pictures-conteo:1`), `docker compose up -d`.
- **Source:** session 00431355; lab `~/dev/pictures-infra/conteo/lab` (s-, ad-sellado/, LEEME round 6).
- **Update 2026-11-10 (round 7):** 9 more Sonnet lanes (TTA, amodal CountGD head, VLM total blend, photoreal renders x2, more web cases) found nothing that holds on real photos; a second one-time sealed check (28 cases) rejected the CountGD+VLM blend (24.0-23.7 % vs 24.3 %, intervals across zero). Production unchanged. Further gains need clean real truth (P-314).
- **Update 2026-11-10 (round 8):** the detector + CountGD + CountGD++ equal-weight blend (lane ak) improved 234 real photos by 1.52 MAPE points [-2.34, -0.74] with nothing fitted on them, but on the VPS it took 37-64 s per photo (deadline 60 s); it was deployed as image :3 and rolled back to :2 the same minute. Code merged and off by default (2ec2c87d7). Unblock: a GPU host or an async count. Rollback files: `compose.yml.bak-2-20261110T130407`.

## D-109 — The Contador asks how thick the decoration is and shows a ±30 % band (2026-11-10)

- **Context:** exact-truth high-quality renders (437 views, 31 jobs) showed the photo count under-counts thick 3D decorations by about 18 % while it over-counts real photos by about 13 %; one calibration cannot fit both (lab am), and thickness cannot be read from the boxes (lab aq, ~40 % class accuracy). Owner's idea: a thickness delta.
- **Decision:** next to the structure selector, «Grosor»: delgada (default, ×0.956), normal (×1.106), gruesa (×1.357) on the automatic total; the shown tolerance is ±30 % (held the true total ~80 % of the time on both domains). Commit 10ffffd33, main a1a166fe6.
- **Evidence:** delgada is fitted on 262 real photos with grouped CV (about -1.5 MAPE points); normal/gruesa keep render-tercile ratios and are NOT validated on real photos.
- **Rollback:** revert 10ffffd33.
- **Source:** session 00431355; lab `aq-grosor/`, `am-calibrar-hq/`, `ap-densidad-plantillas/`.
- **Update 2026-11-10 (D-109):** thickness options are shown as three large cards at the top of the photo panel (Bajo/Normal/Alto, 148f75da7); Normal and Alto refitted on 40 front-view room renders (lab ar): 1.02 and 1.07 instead of 1.106 and 1.357, which came from black-background views and over-counted. Corrections route mapped to `contador_globos` (946128753): internal employees could not send corrections before (unmapped routes default to admins only).
- **Update 2026-11-10 10:25 (adopted three-way):** lane al found CountGD and CountGD++ share identical Swin-B/BERT weights; one backbone pass + two threads + per-level deformable attention gives the same counts (0 drift on 36 local and 8 VPS comparisons) at 12.7-18.3 s per photo on the VPS. Production now runs image `pictures-conteo:4`: equal-weight geometric mean of detector, CountGD and CountGD++ (234 real photos: 25.44 -> 23.92 %, paired 90 % [-2.34, -0.74]). main 56b2df20b. Rollback: `/opt/pictures-conteo/compose.yml.bak-3-*` (image :2).
- **Update 2026-11-10 14:30 (search closed):** rounds 9 (am prompts, ao tiling, ap Gemini 4th vote) found nothing beyond noise around the three-way blend; it is the final configuration for this data. Reopen with clean real truth (P-314).
- **Update 2026-11-10 16:00 (round 10):** density-dependent calibration from 3D (aq) and other counter families (ar: SAM 2.1, Qwen3-VL pointing, both Apache-2.0) did not beat the three-way blend. Final.
- **Update 2026-11-10 16:40 (fourth vote adopted):** the colour model's own total (Gemini, `contador-foto.v1`, already computed in parallel) is the fourth vote: automatic total = service^(3/4) · vision^(1/4), then the thickness factor (`conVotoVisual` in `src/lib/contador/foto-yolo.ts`, main 6e7c480ae). Frozen by lane ap before any sealed look; checked once on the 103 earlier sealed cases (never used to fit this rule): MAPE with the default thickness 24.5 -> 22.4 % (paired 90 % [-4.1, -0.3]), alta 23.0 -> 17.7 %; dev pool of 234 -2.5. If the vision call fails the service total stands; if the service fails, the vision-only answer stands, as before. Rollback: revert 6e7c480ae.
- **Update 2026-11-10 17:20 (round 11):** a second Gemini call, Claude Sonnet as a fifth vote or replacing Gemini did not beat the four-vote blend (best +0.14). Final configuration: four votes + thickness factor.
- **Update 2026-11-10 19:30 (fourth vote off by default):** the first clean in-domain truth (15 usable Contador corrections, lab lane av) favoured three votes over four: 12.6 % vs 17.7 % MAPE (paired 90 % [-6.9, -3.4]); Gemini under-counts these decorations by 23 %. The lab's 17 staff photos agreed (+1.1). Web photos had favoured the vote, but production serves Sempertex photos. The vote stays behind `CONTADOR_VOTO_VISUAL=1` (main 9cb9223f4). Caveat: n=15 and the truth is anchored to the three-vote answer people saw; re-test with 30+ corrections answered after this change. Production = three votes x thickness.
- **Update 2026-11-10 19:45 (confirmed in-domain):** on 32 in-domain photos (15 corrections + 17 staff photos) the three-vote production rule was best or tied among 10 frozen alternatives (lane aw). Final configuration for now; reopen with 30+ new corrections (P-314).
- **Update 2026-11-10 19:35 (more in-domain truth):** the Contador now asks "¿El total es correcto?" with a one-tap "Sí, es correcto" that stores the photo as a correction with the system's total (note "confirmado", main 988e690c7). A session watcher every 2 h re-runs the in-domain evaluation (lanes av/aw) once 15 new corrections or confirmations exist and publishes a winner that clears the bar.
- **Update 2026-11-10 20:05 (round 13):** weak-supervision CountGD++ head, web-learned vote weights and automatic thickness, judged on the 32 in-domain photos, did not beat production (stacked weights were clearly worse). Production unchanged.

## D-110 — Balloon photos are analysed in stages; classic columns and arches are read ring by ring, exact only by consensus (2026-11-11)

- **Context:** the owner expects exact values for geometric columns and arches (2026-11-11) and asked to modularise the analysis: one AI recognises every structure, one goes structure by structure and extracts the balloons of the body, one takes the loose balloons, each structure with its own way of extracting its balloons, plus a training that is easy, fast and reliable for the next day. The ring-density network and the length / balloon-size formulas of lane bh reached 2 to 9 exact of 19 real columns: they measure lengths, nobody counts rings one by one. REQ-029.
- **Decision:** feature `src/features/balloon-analysis` (decision record 0010 in the repository). Stage 1 lists the structures (type, box). Stage 2 marks every visible balloon of each structure crop with its part (cuerpo / remate / largo / otro), in three views (plain, mirrored, wider margin), in tiles when the piece is long. The rings are the levels of the marks along the axis (straight for a column, principal curve for an arch): an integer read. A read is exact only when a majority of the views agree, one of them passed its own geometric checks and no checked view says otherwise; anything else is a proposal to confirm. Model: `gemini-3.6-flash` only (owner rule); the reliability comes from the tooling around it.
- **Where it is used:** (1) Entrenamiento › Conteo de anillos asks for the proposal when a photo is chosen and fills the editor with one point per ring; the person confirms or corrects (tap a gap to add a ring in place, tap a point to remove it); the proposal is stored with the example (`entrenamiento_anillos.propuesta`, migration 062, applied alone; 061 of the WhatsApp work left pending for its owner). (2) The Contador, where `CONTADOR_ANALISIS_MODULAR=1` (Vercel production and local 3010): a photo made only of classic pieces read as exact is answered as rings × 4 + toppers, exact, no thickness and no band; a collar of small balloons gives ±4 instead; anything else keeps the statistical count (D-108/D-109).
- **Evidence (lab `~/dev/pictures-infra/conteo/lab/bi-modular/REPORTE.md`):** 20 labelled real pieces: 19 exact (miss: a column with two balloon sizes, flagged); synthetic columns with known rings: 83 of 84; reads called exact: 97 in lab and endpoint, none wrong. 12 arches labelled later the same day on photos 167–303 px wide (balloons of 10–20 px): 3–6 exact, never called exact. The repository's endpoint with live calls: 19 of 20, about 8 s per column photo, 28 s per large arch. Contador on local 3010 against the production services: 33 = 8 × 4 + 1, 41 = 10 × 4 + 1, 98 = 24 × 4 + 2 on labelled photos.
- **Assumptions (made without asking, owner's standing instruction):** 4 balloons per ring (a front photo cannot tell 4 from 5); the collar of small balloons under a topper is not a ring (labellers' convention); an aligned column (large clusters stacked without nesting) carries one hidden small ring per visible ring and is always shown for review; "100 %" refers to what is shown as exact.
- **Not validated:** production with a real session (needs the davidt account); arches on photos of normal size (only one labelled arch above 450 px); the Contador path on customer photos.
- **Rollback:** Contador: remove `CONTADOR_ANALISIS_MODULAR` in Vercel and redeploy (local: `~/.cache/presentaciones/pilot-3010.sh`, backup `.bak-20261111-modular`). Entrenamiento: revert main `b5051acb1` (the editor works by hand as before); the column `propuesta` is nullable (`ALTER TABLE entrenamiento_anillos DROP COLUMN propuesta` loses only the proposals).
- **Source:** session 1b10587f; main `8ee1caefc` (commits `dfcae3730` click fix from 2f5fca9a9, `b5051acb1`, `8ee1caefc`); Vercel production redeployed 2026-11-11 21:05.


## D-111 — WhatsApp becomes an assistant behind a registration gate and a daily conversation limit (2026-11-11)

- **Context:** owner's /goal (REQ-030): the live WhatsApp bot (`pictures-whatsapp-bot`, sketch mode, open to anyone) must feel like an assistant, propose several palettes like the web, honour typed backgrounds, allow 5 conversations per number per day, and require name + email linked to the number in a database before doing anything.
- **Decision:** (1) registration gate first: name then email, stored in production Postgres `whatsapp_contactos` (migration 064; phone in clear only there, hashed id unique, `account_id` linked when a Pictures account has that email; no account creation), bot role `whatsapp_bot` with least privilege, fail closed when the DB is unreachable; (2) a conversation is a session (new after 30 min of silence or a new Bogotá day), 5 per number per day, one polite message then silence, admins exempt, counted in the bot's SQLite; (3) event text at the colour step → up to 3 palettes through the web's palette-advice domain (real chart codes only); (4) free text outside a sketch → Gemini text intent + short reply, deterministic actions, menu on failure, copy rewritten warm and by first name; (5) typed place text is the description (≤300 chars), rewritten to an English scene and drawn with the bot-side prompt `wa-sketch-described.v2` (web prompt unchanged).
- **Alternatives:** registration through a signed Vercel endpoint (adds the conversation secret and a web deploy for a VPS-only bot); SQLite-only registry (not a business database, invisible to the app); counting sketches instead of sessions as «conversations».
- **Assumptions (made without asking, owner's standing instruction):** the 30-min session window; no email verification; registration messages do not count; admins exempt.
- **Rollback:** previous bot image (`pictures-telegram-bot:9cfd22763`); migration 064 is additive (`DROP TABLE whatsapp_contactos` loses the registrations).
- **Source:** session dd85eded; branches `feat/wa-puerta` (Codex Terra medium), `feat/wa-ux` (Claude Sonnet), integrated on `feat/whatsapp-asistente`.

## D-112 — Sketch cart and distributor directory: three swappable ports, orders in the shared Postgres, flags off by default (2026-11-12)

- **Context:** REQ-031. The sketch (web `/boceto` and the WhatsApp assistant) must end in a cart; there is no Shopify integration for this channel yet; the distributor and MBP directories existed only as spreadsheets (`~/recibidos/distribuidores/`). Owner rule: build by hand, no methodology flow.
- **Decision:** (1) three ports so providers can change without touching the cart: `ProductCatalogue` (today the B2B crosswalk JSON + SKU from `catalog_variants`; a real Shopify adapter later), geocoder (Nominatim/OpenStreetMap, 1 req/s, cached) and outbound message (WhatsApp within 24 h of `whatsapp_contactos.ultimo_mensaje_en` when `META_*` exists, else e-mail through Resend, PDF attached for distributor orders). (2) Carts, orders (immutable snapshot, idempotent insert that empties the cart) and order events live in production Postgres (migration 066), shared by the Vercel app and the VPS WhatsApp bot (role `whatsapp_bot`, least privilege). (3) Administration reuses the existing admin permission (`/admin/distribuidores`, `/admin/mbp`, `/admin/pedidos`); the customer side needs `taller_3d`. (4) Both channels behind flags, off by default: `CARRITO_ACTIVO=1` (web) and `WHATSAPP_CARRITO_ACTIVO=true` (bot); the owner decides when to turn them on. Nearest search covers active Colombian distributors only.
- **Alternatives:** call Shopify directly (no access); orders in the bot's SQLite (invisible to the web panel); a new admin role (no need yet).
- **Open:** distributor mailbox `PEDIDOS_DISTRIBUIDOR_CORREO` empty (orders stay `sin_destinatario`); 0/596 Colombian distributors have contacts.
- **Production (2026-11-12):** backup `/root/backups/pictures/pictures-before-066-20261112T155319Z.dump` (advin); 066 applied alone as `req021` (owner of `whatsapp_contactos`), new tables owned by `pictures_owner`; directory imported (667 distributors, 433 MBP, 86 linked); main b410c690b on Vercel; bot image `pictures-telegram-bot:b410c690b`. Flags off.
- **Rollback:** flags off (default); web: Vercel «Promote» of the previous production deployment (98566583d); bot: rerun the container with image `pictures-telegram-bot:fef54db48`; DB: 066 is additive (drop `distribuidores`, `mbp`, `carritos`, `pedidos`, `pedido_eventos`, column `whatsapp_contactos.ultimo_mensaje_en`, ledger row) or restore the dump above.
- **Source:** session afad831b; branch `feat/req-031-cart-distributors` (54dadb123..b410c690b), merged fast-forward to main.

## D-113 · 2026-11-12 · Ring reads: photo border, design gaps, second read decides exact columns
- **Context:** owner goal «100 % on geometric columns and arches»; training examples grow and the proposals barely improve. Replay of the production geometry on the marks stored with 180 confirmed pieces: 111 equal to the person; 11 of 89 own-check exact reads corrected.
- **Decision:** (1) `readLinearStructure` receives the photo border and grows a body balloon cut by it to the size of the uncut ones; (2) one or two consecutive comb levels without a balloon are not rings; (3) a column gets a second independent read (rings listed one by one from the crop, one more call) and is exact only when it equals the geometry's rings; when they differ the rings stay the geometry's. Arches unchanged apart from (1) and (2).
- **Evidence:** lab `~/dev/pictures-infra/conteo/lab/bk-anillos-exactos` (`repetir.mts`, `exp_directo.py`, `regla.py`): 123 of 180; own-check exact corrected 11 → 4; agreement of the two reads right in 74 of 76 columns (held-out half 40 of 42). Second read measured with Haiku, not with the production model; live check of two photos on local 3010.
- **Update (same day, main `20e2a4fa7`):** exact needs two independent measures: column = own checks and the direct listing; arch = own checks and the lattice read (`latticeRings`) within half a ring. Replay: 79 of 180 called exact, none corrected by a person (`cero_errores.py`).
- **Not met:** every simple column and arch exact (columns 78 %, arches 54 %).
- **Rollback:** revert main `7410e6ce5`; `ANALISIS_LECTURA_DIRECTA=0` removes only the second read. Repository record: `docs/architecture/decisions/0010-modular-balloon-analysis.md` (update of 2026-11-12 evening).

## D-114 · 2026-11-12 · WhatsApp converses through the web's guided assistant
- Problem: the WhatsApp channel felt like a bot (menus, fixed steps); people with a WhatsApp username arrive without a number, so the admin panel could not reach them.
- Decision (owner chose the recommended options): turn on conversation mode (`CONVERSATION_BASE_URL` + `BOT_SERVICE_SECRET`, same signed service as Telegram); its «Comprar los globos» on a built decoration fills the REQ-031 cart (exact format + code lines) instead of store links. Usernames: store BSUID and @username (migration 068), recognise the same person under either id, ask them to share their number (`request_contact_info`, text fallback) at registration and at most once a week after, reply from the panel through `recipient`.
- Alternatives: improve the REQ-030 own assistant (more work, duplicates the web Chat); keep the guided assistant's store-link purchase (no orders in the panel).
- Rollback: remove the two conversation variables from `/etc/pictures-whatsapp/whatsapp.env` (backup `whatsapp.env.bak-20261112T203333Z-asistente`) and recreate the container; previous image `pictures-telegram-bot:4e4d9b6ef`; 068 rollback in the file.
- **Update 2026-11-12 20:51 UTC — conversation mode reverted (owner: «no funciona bien, el bot mandaba imágenes y opciones, este no»):** the guided assistant only returns a picture when a template keeps its own colours (`imagenGuardada`); after any change the web draws it client-side in 3D, so WhatsApp got text only, and 4+ options hide behind «Ver opciones». `CONVERSATION_BASE_URL`/`BOT_SERVICE_SECRET` removed (backup `whatsapp.env.bak-20261112T205135Z-sin-asistente-web`), same image `cd2cb1e17`, start log `"conversacion":false`. Kept: the cart hook (dormant), usernames/BSUID, voice, admin «Escribir». Next: make the REQ-030 sketch assistant more conversational instead.
- **Update 2026-11-12 20:58 UTC — assistant over the sketch (owner: «asistente, no bot, pero con las opciones e imágenes del bot»):** main `71c6e99a3`; every typed message that is not a step option goes to the text model with the step, its options and the design (`wa-assistant-steer.v1`) and comes back as one action the flow executes (answer + step again with picture/options, pick by meaning, colours — redraw the finished design —, structure, place, redraw, cart, new, cancel). Failure/quota → old behaviour. Live on Gemini: 8/8 typical messages read right, 1.3–1.9 s. Bot image `pictures-telegram-bot:71c6e99a3` (previous `cd2cb1e17`). Each such message spends one assistant unit (default 40/person/day).

## D-115 · 2026-11-12 · Explicit personal-data authorization (Law 1581) on WhatsApp and for distributors
- Problem: the WhatsApp registration stored name/e-mail/number without a prior, express, informed authorization; sharing with a distributor mentioned the address; the web notice still had placeholders.
- Decision (owner: «que el tratamiento de datos sea explícito», policy URL given by the owner): notice before anything is asked — controller SEMPERTEX DE COLOMBIA SAS (NIT 890101272-1, from the public policy), data, purposes, audio not stored, rights via cumplimiento@sempertex.com, policy https://www.sempertex.com/pages/tratamiento-de-datos-personales — with «Sí, autorizo»/«No autorizo»; nothing goes on without it; authorization time + notice version `wa-1` stored (migration 069); earlier contacts asked on their next message. Distributor: explicit authorization of name, e-mail and WhatsApp only (address never shared). Web notice placeholders filled, version 2 (accounts re-accept).
- Rollback: revert main `8e25d6807`; 069 rollback in the file (backup `/root/backups/pictures/pictures-before-069-20261112T215719Z.dump`).

## D-116 · 2026-11-13 · Training sets are data over one marking store; ring canvas with zoom and fine marks
- Problem: the owner asked for training on geometric structures, decorations on them, shaped balloons, Link-O-Loon / tubitos and balloon groups, plus more ring training; and people labelling rings found the dots and lines too big to select rings.
- Decision: a set is data (`src/lib/entrenamiento/conjuntos.ts`: classes, tool `caja` / `puntos` / `linea`, questions) saved in one table (`entrenamiento_marcas`, migration 070) through one API and one editor; seven sets shipped. Conteo de anillos keeps its own table and gains `armado`, `formato`, `completa` per piece (version 3). Both editors share a canvas with zoom to 8×, hollow dots, three mark sizes (default fine), optional lines and draggable points. Repo record: `docs/architecture/decisions/0011-marking-training-sets.md`.
- Alternatives: one feature per subject (six copies of the ring feature); moving ring examples into the generic store (not now: proposal column and queue order depend on that table).
- Rollback: revert main `870125b99`; `DROP TABLE entrenamiento_marcas` (backup `/root/backups/pictures/pictures-before-070-20261113T121203Z.dump`). Ids of sets, classes, attributes and options are stored data: never rename one with saved examples.

- **Update 2026-11-13 08:15 — owner defined «estructuras geométricas»:** simple balloon columns and arches of regular construction, not rigid frames. Main `942da77b0` redefines `estructuras-geometricas` and `decoracion-sobre-estructura` and removes `remates` (folded into the second); six sets. No saved example was affected.

## D-117 · 2026-11-13 · AI model choices for WhatsApp and the event sketch move to an admin panel
- **Withdrawn (same day, main `4720a50a3`):** owner: «quita lo de modelos IA». Code removed (web and bot back to env variables / defaults), bot `pictures-telegram-bot:4720a50a3`, migration 074 dropped `ia_modelos_ajustes` (0 rows; last dump with it: `pictures-before-073-20261113T154811Z.dump`). Repo decision 0012 marked withdrawn.
- Problem: the owner asked for a control panel for the models of the WhatsApp assistant and the sketches; they were env variables or code defaults (bot: text `gemini-3.6-flash`, image `gemini-3.1-flash-image`; web sketch: palettes `GEMINI_CHAT_MODEL`, Nano Banana `GEMINI_IMAGE_MODEL`), changed only by editing env files and redeploying.
- Decision: `/admin/modelos-ia` (`administracion_usuarios`) chooses the model of four slots (`whatsapp_texto`, `whatsapp_imagen`, `boceto_web_texto`, `boceto_web_imagen`) from an allow-list (`src/features/ai-models/domain/models.ts`) that the Gemini key must also list at save time (`GET /v1beta/models`, unbilled). Stored in production Postgres `ia_modelos_ajustes` (migration 072; web writes, bot `SELECT` on two columns). Precedence panel → variable → default; web re-reads every 30 s, bot every 60 s, last value kept when the DB fails. FLUX → Antigravity → Nano Banana chain shown read-only. Repository record: `docs/architecture/decisions/0012-ai-model-choices-panel.md`.
- Production (2026-11-13): backup `/root/backups/pictures/pictures-before-072-20261113T151608Z.dump` (advin); 072 applied alone as `pictures_owner` with its ledger row; main `b9dd1b389`; bot image `pictures-telegram-bot:b9dd1b389` (reads the table, 0 rows). No choice made: everything still runs on its previous model.
- Rollback: clear the choices in the panel; bot: rerun with image `pictures-telegram-bot:95588bf69`; web: Vercel «Promote» of the previous production deployment; DB: `DROP TABLE ia_modelos_ajustes` after reverting the readers.
- Source: owner request in session 7156ce1c, built by hand (no methodology flow).

## D-118 · 2026-11-13 · Piezas 3D: which sketch pieces web and WhatsApp offer, chosen in an admin panel
- Problem: the owner's «modelos» meant the 3D pieces of the sketch, not AI models (D-117 answered the wrong question). There was no place to see them all, and both channels offered every piece in code order.
- Decision: `/admin/piezas-3d` (`administracion_usuarios`) lists all 36 pieces by structure, painted in 3D (one WebGL context, first starter palette), with a Web and a WhatsApp switch each and «Poner primero» (one per structure). Stored in `boceto_piezas` (migration 073) under stable piece ids (`pieceIdOf`). One rule in the shared sketch code (`withPieceSettings`: hidden out, first leads, never empty); the web refuses a change that leaves a channel without a piece (409 `ULTIMA_PIEZA`). `/boceto` reads the web settings per visit; the bot at start and every minute; both offer every piece if the table cannot be read. Repository record: `docs/architecture/decisions/0013-event-sketch-piece-settings.md`.
- Production (2026-11-13): backup `/root/backups/pictures/pictures-before-073-20261113T154811Z.dump`; 073 applied alone with its ledger row; main `b0a16a779` on Vercel; bot `pictures-telegram-bot:d8fd3e0ca`. Checked live: hiding `panel:arco` on WhatsApp reached the bot in under a minute (`piezas_ajustadas`, `ocultas: 1`) and was restored; hiding both pieces of `organic_half_arch_column` on the web refused the second (409). Two all-on rows remain from the check (no effect).
- Rollback: turn every piece back on (or `DELETE FROM boceto_piezas`); bot image `pictures-telegram-bot:b9dd1b389`; web: Vercel «Promote» of the previous deployment.
- Note: D-117's models panel was removed the same day (main `4720a50a3`).

## D-119 · 2026-11-13 · The catalogue is the B2C store export; the B2B catalogue is removed
- Problem: the published catalogue (`catalog_*`, crosswalk, Python prices, cart) was the B2B CDN export of 2026-09-11 (1,411 products, 1,408 `b2b-`, wholesale prices, `B2B-` SKUs). Owner: «el catálogo debe ser este … reemplaza la fuente de datos por este que es B2C y elimina el B2B», file `~/recibidos/catalogo-sempertexcolombia-2026-11-13-1104.json` (sempertexcolombia.myshopify.com, 1,752 products / 3,911 variants).
- Decision: `src/lib/rag/sources/b2c-export.ts` + `scripts/catalogo/import-b2c-catalog.ts --file` (`npm run rag:import -- --file …`) publish the export through the existing canonicalizer and staged publication; removed `import-cdn-catalog.ts`, `import-shopify-catalog.ts`, `fetch-shopify.ts`, `rag:sync`; the public `/catalogo` snapshot and live sync no longer read the B2B CDN (inventory from the export: `generar-snapshot-publico.ts --inventario`). Library kit `e-decor-verano-tropical` (B2B only) links to the store. B2B order-demand aggregates kept (statistics by SKU). Repo record: `docs/architecture/decisions/0014-b2c-catalogue-source.md`.
- Production (2026-11-13): backup `/root/backups/pictures/pictures-before-catalogo-b2c-20261113T162708Z.dump`; published `products_catalog:049200e9…` = 1,686 products / 3,755 variants (66 draft/unlisted rejected), 1,404 B2B products deleted, no `B2B-` SKU left; old snapshot marked `rejected`; crosswalk regenerated (653 pairs, 40 without cover; 19 lost / 19 gained); public snapshot 1,611 products / 3,570 variants; main `c4aad3dd4` on Vercel; bot `pictures-telegram-bot:c4aad3dd4`; ai-api `/readyz` ready (no restart). Example price R-12 ×8 printed (SKU 20015585): 6,878 → 11,100 COP.
- Rollback: restore the dump's `catalog_*` and `rag_source_snapshots`; revert `c4aad3dd4`; bot image `pictures-telegram-bot:f250d51a4`.

## D-120 · 2026-11-18 · Guided braid shapes: one shared owner for rules and ranges
- Problem: the Taller's «Forma guiada» dock (`src/lib/globos3d/forma-guiada.ts`) and the piece editor's «Nueva forma guiada» (`src/features/event-sketch/application/guided-shapes.ts`) validated independently with different ranges (arch width 30–3000 cm vs 80–600 cm; dock garland drop input 600 vs schema 1500), and the Taller's arch/column/garland sliders repeated the numbers in ParametrosPieza, InspectorPartes and PanelEscena (column minimum 40 in one, 60 in two).
- Decision: `src/lib/globos3d/forma-guiada.ts` owns shapes, formats (R-5…R-24), per-shape ranges (arch 100–500 × 100–350, half arch half of that, column 60–300, garland 100–800 long, drop 0–150, ends 60–400), spacing (braid's 0.6–1.2), inflation (40–100 % of max diameter), pattern colour count and garland floor clearance; returns error codes the consumers word. The editor's `checkGuided` delegates; the dock and the three slider panels read the same ranges. Ranges taken from the Taller sliders so a guided shape stays editable there.
- Consequence: the editor's guided arch is now 100–500 wide (was 80–600) and the column starts at 60 cm everywhere; error codes changed (`SIN_COLORES`, `COLOR_NO_FABRICADO`, `FUERA_DE_RANGO`…). Main `4e57ea302`.
- Rollback: revert `4e57ea302`.

## D-121 · 2026-11-18 · Braids of quartets only in R-5, R-9 and R-12
- Problem: owner: an arch or column made only of R-18 or R-24 quartets cannot be assembled, yet the guided shape offered R-18/R-24 and the Taller panels and AI tools offered R-18 for arches and columns.
- Decision: `FORMATOS_FORMA_GUIADA = ["R-5","R-9","R-12"]` in `src/lib/globos3d/forma-guiada.ts` is the one list for arch, half arch, column and garland; the guided shape (dock and event-sketch editor), ParametrosPieza/DockGlobosPieza/PanelEscena and `FORMATOS_POR_TIPO` (AI tools) read it. Existing pieces are not migrated.
- Note: the AI's `RANGOS.columna.alto_cm` still allows up to 500 cm (slider and guided range: 300).
- Rollback: revert the commit on main (2026-11-18, «feat(trenzas): arches, columns and garlands of quartets only…»).

## D-122 · 2026-11-18 · Inflation is a percentage, 60–100 % of the format's maximum, engine included
- Problem: inflation was chosen and validated in cm with a 40 % floor repeated in about ten places (engine clamp, selection edit, menu, sliders, guided shape).
- Decision (owner): keep inflation, but the contract is a percentage of the format's maximum diameter, 60–100 %, and the engine follows it too. `INFLADO_PORCENTAJE` + `rangoInfladoCm`/`infladoCmDePorcentaje`/`porcentajeDeInflado`/`infladoValido` in `src/lib/globos3d/formatos.ts` own it (main `766182797`). Stored data keeps `infladoCm`. UI controls show % (slice on `feat/inflado-ui-porcentaje`) and AI tools take `inflado_pct` (slice on `feat/inflado-ia-porcentaje`).
- Consequence: ~270 template literals below 60 % (cone tips, small fillers) render at 60 %; R-12 at 18 cm no longer replaces a missing R-9 filler (P-087 behaviour changes).
- Rollback: revert `766182797` (and the two slices).

## D-123 · 2026-11-18 · Braids of quartets, quintets or sextets; clusters counted and edited one by one
- Problem: owner wants the guided shape to show how many clusters it has, choose quartets/quintets/sextets, and add or remove clusters (also by right-click); the braid generator only knew quartets.
- Decision: `armarTrenza` takes `racimo` (default cuarteto; radius × sin(π/4)/sin(π/n), level turn π/n); arch/column/garland pieces and the scene schema carry it. `nivelesDeTrenza` is the single cluster count. `racimosDeFormaGuiada`/`cambiarRacimos` in forma-guiada.ts: a column changes height by one step; an arch/garland keeps its size and changes spacing (within 0.6–1.2 diameters), so ± is refused at the spacing limits.
- Not done: the Taller's ordinary braid panels and the AI tools do not offer quintets/sextets yet; materials/assembly sheet wording still says «cuartetos» for braids.
- Rollback: revert the commit on main (2026-11-18, «feat(trenzas): quintets and sextets in braids…»).

## D-124 — Quintets and sextets reach the Taller panel, the assembly sheet and the AI tools (2026-11-18)

Closes the gaps left by D-123. Cluster names (singular/plural, es/en) live in `trenza.ts` (`NOMBRE_RACIMO`, `nombreDeRacimos`) next to `RACIMOS_TRENZA`; the guided dock, the ordinary braid panel (`PanelEscena` › `Trenza`) and the sheet read them there. The sheet sizes column rings by `GLOBOS_POR_RACIMO` (a quintet column is drawn as rings of 5 instead of falling back to the tramos table) and names the trenza table, title and «Se arma … a …» text after the cluster. The scene tools take `racimo` on columna/arco/guirnalda and report it in `ver_escena` medidas; the stale «R-18» in the `formato` description was removed. Not done: `RANGOS.columna.alto_cm` in herramientas-escena is still 60–500 while `LIMITES_FORMA_GUIADA` says 60–300. Commit a54f73287. Not browser-verified; no tests run.

## D-125 — AI scene ranges for classic braids read the shared limits (2026-11-18)

`RANGOS.columna/arco/guirnalda` in herramientas-escena and the `alto_cm`/`ancho_cm`/`caida_cm` tool descriptions now come from `LIMITES_FORMA_GUIADA` (column 60–300 instead of 60–500). This also bounds `escala-pieza` scaling. Known leftover: `catalogo-fotos.ts` has a reference column at 460 cm, above the limit; left as is pending the owner's call.

## D-126 — Every braid stays joined; combinations with loose clusters are refused (2026-11-18)

Owner rule: no decoration may leave a balloon or cluster unsupported; a combination that would is not allowed. For classic braids: (1) the step is capped at `separacionMaximaUnida(racimo, grosor)` (straight-run contact, ~0.88 D at default thickness, 0.79–0.81 at grosor 0.8); (2) `armarTrenza` measures the built braid (`mayorHuecoEntreRacimos`, body centres of consecutive levels) and adds clusters until the outer side of curves closes, tolerance `HOLGURA_CONTACTO` = 1.07 D, calibrated so the approved 2.4 × 2.2 round quartet arch keeps 28 clusters (worst 1.063) while the reported sextet 20–24 case (1.13–1.3) is refused; (3) if even the minimum spacing (0.6 D) leaves a gap, `unida: false` and `trenzaSeSepara` refuses it in the guided shape (`SE_SEPARA`), the event sketch, Taller `ponNodo` (unless the piece was already open, so legacy pieces can be fixed), the panel's cluster buttons and the AI tools. Consequences: arch/garland "−" stops where clusters would part (usually at the default count); parabolic/rectangular arches whose corners had gaps now get more clusters; saved braids with wider spacing rebuild joined. Refused examples: sextets on 100×100 arches, rectangular quintet/sextet arches ≤150 wide, a 100 cm garland of sextets with 150 cm drop. Scope: braids only — not a general support check for every piece type. Commit c3f40ff93; not browser-verified, no tests run.

## D-127 — Every page and API has an explicit access policy; the build refuses one without it (2026-11-18)

Incident: ordinary users (permission `taller_3d`) could not use the sketch's palette advisor nor generate any photographic sketch (with or without a photo of their place) in production; the owner, an administrator, never saw it. Cause: `/api/boceto-evento/paleta` (since 15bd90de0, 11-11) and `/api/boceto-evento/foto` (since 79a28cd0b, 11-10) had no entry in `MAPA_PERMISOS_RUTAS`; the proxy fails closed and gives an unmapped path to `administracion_usuarios` only, answering 403 before the handler (so no function log either). The same gap affected the store cart link from the Taller and the calculator (`/api/compra/enlace-carrito`, `/api/taller/lineas-compra`, both added 11-18) and `/3d/decoraciones/plantillas` for catalogue managers; 15 files in total. Fix 16708a51f maps all 15. Prevention: `src/lib/cuentas/cobertura-mapa-rutas.ts` checks that every `src/app/**/page.tsx|route.ts` has its own entry, that its example URL resolves to that entry (no ambiguity) and that no entry points to a missing file; `npm run routes:check` runs first in `npm run build`, and the local Netlify build command (`~/dev/pictures-wt/netlify/netlify.toml`, untracked) also runs it first, so a deploy with an unmapped route fails. Unit test `cobertura-mapa-rutas.test.ts`. Rule for agents: a new route ships with its map entry in the same commit; verify features as a non-admin account, not only as the owner. Addendum (same day): `public/` files go through the proxy too — the sketch's example structure cards (shown without WebGL) and place photos returned `/sin-acceso` HTML to non-admins (owner: «no cargan las escenas»), as did the guided chat's example photos, the counter's samples and the Taller signs' font. 7ac81684e gives every `public/` folder an entry (`/fonts` public, `/happie` admin) and `routes:check` now requires every file under `public/` to resolve to one entry (`entradaDeRuta`). Second addendum: `/api/registro-cliente` (browser error/action log) was admin-only, so non-admin failures were never logged — now any validated session (b550eba16); keep observability open to every signed-in user so the owner sees what ordinary users hit.

## D-128 — Orders are self-service: «Comprar» gives the store payment link, staff are e-mailed, the link is tracked; Violeta remembers the chat (2026-11-19)

Problem: nobody prepares orders by hand (owner: «no existe tal asesor»), yet WhatsApp and the web promised an adviser's payment link; a customer waited, was told her cart was empty and ordered twice (P-00014/15). Decision: `buyWithStoreLink` (`src/features/cart-orders/application/self-service.ts`) creates the order with its Customer Journey store cart as `enlace_shopify` (`enlace_enviado`); without a store link nothing is ordered. Same products as an open order (7 days) return that order; an empty cart with an open order shows it with its link (`openOrderLink`). Each new order e-mails `PEDIDOS_AVISO_CORREOS` (default davidt@ and williamt@sempertex.com, never redirected). The link given is `/p/<numero>-<hmac16>` (`domain/tracked-link.ts`, secret `PEDIDOS_ENLACE_SECRETO` shared by Netlify, the VPS web and the bot; bot also `PEDIDOS_ENLACE_BASE`): public route, records `pedido_eventos.enlace_abierto` and e-mails the staff the first time, then 302 to the store. Payment itself is still not known: that needs Sempertex to enable an `orders/paid` webhook. Same day: the bot keeps the last 10 chat lines per person for 6 h (`services/telegram-globos/src/memoria.ts`, SQLite `memoria`, masked, no private turns) and sends them as `recent_chat` to the intent (v5) and steer (v6) prompts. Commits 99493ccfa, c2f7e6537. Rollback: bot image `pictures-telegram-bot:280d603af`, web `pictures-web:6878c14bf`, revert both commits. Addendum (same day, e7bc3ddb2): the memory grew to 20 lines over 24 h, plus a per-person card (`boceto/ficha.ts`: the event/theme and the last sketch, kept 30 days) and the live open order (`openOrderSummary`: number, status, total, link given/opened), sent as `customer_profile` (intent v6, steer v7).

## D-129 — Balloons inflate to three static variants that never overlap the next size (2026-11-23)

Owner: the continuous inflation range (60–100 % of the nominal diameter, D of 2026-11-18) let sizes overlap (R-12 18.3–30.5 cm vs R-9 up to 22.9 and R-18 from 27.4), so a balloon could look like its neighbour size. Decision: every format inflated to a diameter has exactly three inflations — «poco», «normal», «grande» — and within a family the big one of a size is always smaller than the little one of the next. Table (cm): R-5 10/12/12.7 · R-9 16/18/20 · R-12 22/25/28 · R-18 34/42/45 · R-24 48/55/60 · R-36 72/85/91 · LOL-6 10/12/14 · LOL-12 22/25/28 · C-6 12/14/15 · C-12 25/28/30; «normal» is the existing decoration inflation; tubes and LOL-660 have no variants. Saved scenes, templates and ideas snap to the nearest variant (tie → towards normal); organic size variation draws among the three variants with the same seed. Single owner: `src/lib/globos3d/formatos.ts` (`INFLADOS_POR_VARIANTE`, `infladoMasCercano`; base 8c49fb989, test `formatos-variantes-inflado.test.ts`). Out of scope: the /plan armado contracts (`services/ai-api`, factor 0.8–1.1). Work: feat/inflado-variantes (engine), feat/inflado-ui, feat/inflado-agente.

## D-130 — Detail-view groups: one size per balloon, rebuilt rings drop hand adjustments, and only what rests on an edit follows it (2026-11-23)

Owner (17:15): a quartet (pair…sextet) may mix sizes «balloon by balloon + shortcuts», and single balloons can be edited inside a group. Decisions taken building it (orchestrator, owner-approved direction): every balloon of a detail-view module carries its own format and inflation variant (D-129); the ring is rebuilt so neighbours keep touching (`modulo-mixto.ts`, `anillo-seccion.ts`); shortcuts `2+2`, `3+1`, `1+3` (quartets) and `alternado` (even groups); organic (`trazo`) groups are not rings (a size change resizes that balloon on its own centre; mixes are refused with motivo `patron`). Moving/turning one balloon keeps its group; turning pivots on its knot. A later ring rebuild (size, mix, group inflation) drops hand adjustments and returns `aviso: "ajusteManualPerdido"` (undo restores them). Re-seating after a size change moves only sections whose every support moved (`reasentar-pila.ts`): on «Columna 02» a ±3 cm group change moved 77 balloons up to 166 cm before and ≤4 balloons ≤5 cm after; so the group inflation variant re-seats again. This session (pictures-infra-cc) owns the Detalle extremo view from 2026-11-23 17:15 (owner); the other session is to commit its uncommitted view work and stop. Engine: feat/detalle-motor a4b491adf…299d33337, applied uncommitted onto pilot's working tree (on top of the other session's uncommitted view) at 18:53.

## D-131 — Ring counting hands out one photo at a time; three independent measurements per photo; training panel; trainers use the VPS host (2026-11-23)

Owner (for a training day with several people on 2026-11-24): trainers no longer browse the «Por confirmar» queue. `POST /api/entrenamiento/anillos/turno` lends each person one photo (20 min, renewed every 5 min while the page is open). Order: fewest measurements counting live loans, then the old priority (inexact arches first), newest first. A person never gets a photo they measured or skipped, and never a photo lent to someone else while measurements + loans are below 3. A transaction-level advisory lock (key 1836345459) serialises the hand-out: 10 simultaneous requests → 10 distinct photos (test). Target `MEDICIONES_OBJETIVO = 3`. A skip carries an optional reason; `SALTOS_PARA_RETIRAR = 2` takes the photo out for staff (tab «Saltadas»: back to the hand-out or delete). The photo always arrives without marks, so measurements stay independent. The first measurement also confirms `entrenamiento_anillos` (Centro and exports unchanged); later ones only go to `entrenamiento_anillos_mediciones`. «Hoy llevas N» counts measurements of every round.

Migration 095 (`entrenamiento_anillos_mediciones`, `entrenamiento_anillos_turnos`) backfilled 614 confirmed examples as first measurements (367 with a known person). Applied to production 2026-11-23 ~21:00 after the backup `pictures-infra/respaldos-db/antes-095-20261123-2054.sql.gz`. `migrate.ts --target` means «up to», so 092 (an additive widening of the `ai_call_log` provider CHECK that main expects) was applied in the same run.

Staff get `/entrenamiento/panel` with 7 KPIs, hand-out progress, measurements per day and per hour (Bogotá), and per person: total, today, average per active day and active hour, median seconds per photo (gaps over 15 min ignored), rings, skips and the photos measured. It refreshes every minute.

Capacity: Netlify answered ~1 s per warm request and 3 s median with 20 concurrent (6 s cold), even for a 401. The VPS container answered in 5–7 ms (20 concurrent: 92 ms). The DB is healthy: 99.7 % cache hits, 5/200 connections, `idle_session_timeout=90s` for `pictures_app`. Trainers therefore use `https://pictures.185-147-157-25.sslip.io`, a new Caddy site to `pictures-web:3000` with `APP_ORIGINS` extended. Backups: `/opt/edge-proxy/Caddyfile.bak-20261123-entrenamiento` and `~/.config/metodologia/pictures-web-vps.env.bak-20261123-entrenamiento`.

Commit b17f5a1fb.

## D-132 — Ring training follows the «Jornada» design: guided three-step measurement, team header, agreement panel (2026-11-24)

Owner picked direction C («Jornada») of the design canvas https://claude.ai/artifact/WsuR5aZzti1hu7DM2ks6JW and asked to ship it to main and production. Main `d8f63343c`.

- **Trainer (Medir):** the hand-out photo is measured in three steps derived from the screen state (no piece → 1 «¿Qué piezas ves?»; a piece being marked → 2 rings of that piece with a large count; all finished → 3 review, note, «Guardar y siguiente»). New `MedicionGuiada.tsx`; the old `EditorAnillos` keeps upload/queue only (its hand-out mode was removed). Staff lose «Proponer con IA» inside the hand-out (measurements must stay independent anyway).
- **Header:** team goal = Σ measurements / (3 × photos) as one stacked bar, «Hoy llevas N», place today. **Team card:** initials of people with a live loan. Both from a NEW read-only `GET /api/entrenamiento/anillos/equipo` — the hand-out answer (`TurnoAnillosSchema`, strict) was NOT changed, so trainer tabs open during the deploy keep working.
- **Panel:** headline (measurements, photos, people), team median seconds per photo, person × hour map, photos whose 3 measurements disagree with marks compared side by side (`GET /api/entrenamiento/panel/foto`), hand-out bar, «Coincide con la mayoría» per person. Agreement rule (`src/lib/entrenamiento/acuerdo.ts`): a photo is compared once it has 3 measurements; agree = all totals equal; consensus = strict majority; nobody is scored on a photo without one. Panel response gained keys (strict schema): a staff tab opened before the deploy keeps its last figures until reloaded.
- No migration. Rollback: VPS image `pictures-web:2f40391a6` (re-run `desplegar-web.sh` from that commit or revert `d8f63343c`).

## D-133 — Detalle extremo on a racimos piece edits its strip; the edits persist as an ordered list replayed by the generator (2026-11-27)

H1b (branch `feat/h1b-tira`, from `feat/arco-decorador`). On an organic piece built with clusters (`armado.modo: "racimos"`), the Detalle actions `anadir_grupo` (with `t`), `duplicar` (`racimitos`), `cambiar_modulo`, `mover` (`t` / `cm_tira`), `girar` (`grados` / `hacia`), `pintar`, `patron`, `borrar`, plus the new `pintar_bloque` and `racimitos`, act on the strip instead of freezing the piece into an escultura.

- **Persistence:** `ArmadoRacimos.ediciones` — each edit fully resolved when made (format, colour, counts) and naming its cluster by where it was tied (t, anchor, direction; a child by parent + ordinal). `armarOrganico` builds and colours the body as always, then replays the edits (`organico-armado-ediciones.ts`) and renormalises the cluster list (strip order, members, parents, child marks). A piece without edits is byte-identical (physics bench of 20 scenes identical to the base). A changed body replays them by position and says so (`huellaEdiciones`); an edit that finds no cluster is skipped and said.
- **Rejected:** freezing into an escultura with cluster metadata — loses the strip, `t`, the cluster gravity, the equilibrium's strip rule and every rebuild from parameters/pool.
- **Room:** fits as is, else the clusters in the way are pushed along the strip (each may turn a little and push the next; fillers let go and re-tied), latex may press up to the compact squash (30 %, what the settle still reads as packing); afterwards fillers tie into holes only in the stretch that changed. A full strip refuses with a clear sentence.
- Commits `af6850577`, `b92882cda`.

## D-136 — Integrate the WhatsApp channel into FastAPI
- **Date:** 2026-11-27 · **Status:** Accepted by David
- **Decision:** WhatsApp becomes a channel module in the same FastAPI backend as the web API, invoking shared use cases rather than maintaining a separate Node bot process/internal HTTP boundary. Preserve code/module separation, webhook validation, media, quotas, deduplication and durable processing/state.
- **Reason:** current direction favors fewer deployments/configuration boundaries and shared backend logic; independent scaling/releases are not a demonstrated requirement. Accepted trade-off: API and WhatsApp share process/deployment failures and must have bounded resource use.
- **Cutover:** migrate and verify behavior/state, then route the webhook to FastAPI and retire Node. Preserve the public callback if practical; changing Meta's URL is needed only if it changes. Keep previous route/image/state for rollback and prevent duplicate processors.
- **Implementation pending:** P-382. This session records the decision and updates the diagram; no application migration, production cutover or process removal.
- **Canonical ADR:** `/home/david/dev/pictures-wt/main-dc/docs/architecture/decisions/0029-whatsapp-channel-inside-fastapi.md`.

## D-137 — Plan retirement of the advisor's Supabase dependency
- **Date:** 2026-11-27 · **Status:** Accepted by David
- **Context:** inspected advisor code uses Supabase as PostgreSQL via SUPABASE_DB_URL and schema asesor; no Supabase-exclusive capability was identified in this bounded inspection. Historical separation rationale and full consumer/data inventory remain unconfirmed.
- **Decision:** move required advisor persistence to the project's PostgreSQL and remove the separate Supabase dependency after verified migration. Preserve schema/resource permissions, conversations/messages/briefs and application behavior.
- **Alternatives:** retain a separate external database or retain Supabase-specific infrastructure; no current owner requirement justifies either in the target architecture. Consolidation couples advisor availability to the shared PostgreSQL and requires connection/capacity review.
- **Execution and rollback:** P-383 (M), not implemented. Inventory/backup, migrate, reconcile counts/IDs/relationships and test consumer behavior before switching configuration. Keep source data and previous connection/configuration available for controlled rollback; deleting a Supabase project/source data requires explicit authorization.

## D-138 — Run both photo analyses before requesting structure colours from Gemini
- **Date:** 2026-11-27 · **Status:** Accepted by David · Implementation pending under P-384 (owner's first priority).
- **Decision:** Give the original photo to two parallel branches. One recognises every balloon structure and deterministic code builds a list with one entry per detected instance. The specific image analyser processes the same original independently. Wait for both outputs, then send the original photo, the structure list and the specific analysis to Gemini for colour interpretation per structure.
- **Scope:** Photo analysis. The current counter can start the provider-backed visual read alongside local inference (src/lib/contador/foto.ts). The ideal architecture diagram describes the agreed sequence; application implementation is pending.

## D-139 — Publish the ideal architecture map behind a capability URL
- **Date:** 2026-11-27 · **Status:** Accepted by David.
- **Decision:** Publish the current standalone ideal map from main at `/asesor/arquitectura-objetivo` on the production Customer Pictures domain. Access uses a random 256-bit URL token, without account login; the server checks its SHA-256 verifier before returning the HTML. Only the verifier and a versioned HTML snapshot are committed; plaintext is kept in the private local configuration referenced below.
- **Access controls:** missing, wrong, malformed or duplicated tokens return 404. Invalid verifier configuration returns 503. No public HTML alias, cache, indexing or referrer disclosure. Token rotation replaces the verifier and revokes the previous URL.
- **Scope and rollback:** isolated publication commit; preserve unrelated checkout changes. Existing Perseo deployment and rollback, or revert the publication commit. No migration, AI training or architecture implementation is authorized by publishing the map.
- **References:** ADR 0030 in the publication checkout; private capability URL in `~/.config/metodologia/pictures-architecture-link.env` (600; never commit its contents).

## D-140 — Production deploys go to perseo only; Netlify leaves the automatic deploy
- **Date:** 2026-11-28 · **Status:** Accepted by David («quitamos a Netlify del despliegue automático, solo perseo»).
- **Decision:** The normal deploy is a push to `main` → GitHub Actions «Deploy to perseo» (customer.sempertex.com). `~/dev/pictures-infra/desplegar-web.sh` (Netlify demo-decoracion + advin `pictures-web` copy) no longer runs by default: it exits unless given `solo-vps|solo-netlify|ambos`, and agents run it only when David asks.
- **State at decision:** Netlify deploy 6b0b894378a382c158816da5 and advin `pictures-web:66d89335a` were both published from 66d89335a minutes earlier; they stay as they are until asked.
- **Supersedes:** the memory rule «publish always with desplegar-web.sh» (pictures-netlify-2026-11).

## D-141 — Backend target: FastAPI + a Node «MOTOR» service on advin; perseo serves only the web
- **Date:** 2026-11-30 · **Status:** Accepted by David (direction of 2026-11-30); foundations implemented by wave W3 (`srv-frontera`).
- **Context:** the Next-to-server inventory (N-01…N-19) found jobs, webhooks, provider keys and heavy engine compute still in Next on perseo. D-A (is the backend all Python?) was open.
- **Decision:** perseo = Next.js web + thin BFF, no secrets/webhooks/crons/alerts. advin = FastAPI `ai-api` (AI, jobs, WhatsApp per D-136) + Node `pictures-motor` (no Next; reuses `src/lib`: 3D engine, calculator, cart, plans/payments logic, public webhooks) + systemd timers; one Postgres; S3. The BFF calls them with a signed, short-lived identity token (N-04): HS256, per-audience keys, bound to method/path/body hash, single use where state changes. The statement "Python is the only domain backend" is superseded; D-136 and D-134 stay but are re-ordered (P-381 waits for N-02; P-382 consumes MOTOR rather than a Python port).
- **Alternatives:** everything in Python — duplicates the 135k-line engine; keep a Next copy on advin as job server — needs the cookie/version/config of perseo and is 97 commits behind; reuse the HMAC request signature as identity — carries no account/permissions.
- **Consequences:** + keys and webhooks leave perseo, one implementation per shared route; − the perseo→advin link becomes critical, two backend languages, MOTOR single-instance until single-use ids move to Postgres.
- **Source:** ADR `docs/architecture/decisions/0040-web-on-perseo-backend-on-advin.md` (branch `feat/srv-frontera`, commit 83a655d02); report `~/dev/pictures-infra/arquitectura/resultados/srv-frontera/INFORME.md`.

## D-142 — Count-correction metrics live in a second tab of the training panel; agreement is correction vs other people's ring measurements
- **Date:** 2026-11-30 · **Status:** Accepted (owner asked for ring-count parity in the existing page; the rules below are the builder's rulings).
- **Decision:** `/entrenamiento/panel` has tabs «Conteo de anillos» and «Corrección de conteos» (`?vista=correccion`) built from the same components. A correction counts for whoever saved it (`correccion.por`) at its last save; time per photo and active day/hour follow D-132 (median gap, breaks over 15 min ignored). A pool photo belongs to one person, so agreement compares its ring points with ring measurements OTHER accounts made of the same photo; each correction is scored against the others (their only value, or their strict majority), because a two-value majority would score everybody 100 %. Extra signals: Counter exact hits and median error, detector points changed, saves without changes. «Eliminar foto» is this work's skip; migration 117 (`entrenamiento_correccion_eliminadas`) records it from 2026-11-30 on (earlier deletions left no trace). End-user corrections of the Contador (`contador_correcciones`) stay in the Centro and are not part of this tab.
- **Rollback:** revert commit 1b2a03f74; the table is additive (rollback in the migration header). Pre-migration backup on advin: `/root/backups/pictures/antes-117-metricas-correccion-20261130-1113.dump`.

## D-143 — Public and access pages take the Customer Journey design, over real data and behaviour
- **Date:** 2026-11-30 · **Status:** Accepted (owner asked to replace the designs; the rules below are the builder's rulings).
- **Decision:** the mockup replaces the landing, sign-in and sign-up designs; the shared access frame also covers the e-mail-link pages, and the new header/footer also cover `/planes` and `/aviso-datos`. «Sempertex Customer Journey» replaces «Pictures» on public and access screens only. Plan usage limits from the mockup are omitted (not in the catalogue). Header keeps sign-in/sign-up on phones. The mockup's dead «Comprar en Sempertex» button is omitted. Google keeps the existing rule: on top when configured, disabled below otherwise.
- **Rollback:** revert commit 5c36b4e97 (no schema or API change).

## D-144 — Engine audit: extract a pure, layered `@pictures/motor`; content, AI agent, raster and commerce stay outside
- **Date:** 2026-11-30 · **Status:** Accepted by David 2026-11-30 with conditions (see D-145). Phase 0 started; later phases blocked until phase 0 is a reliable validation base on main.
- **Context:** owner wants one contract with no duplicated functions for browser and backend, coherent and navigable for humans and agents, not "the same mess moved to packages/motor". Read-only audit of origin/main 5c36b4e97 (scripts in `~/dev/pictures-infra/arquitectura/auditoria-motor/`).
- **Findings:** 828 prod files/134,759 lines; 94% already transitively pure (only 21 files touch infra directly) — the problem is structure: 10 responsibilities in one flat folder, 401 upward layer edges, a 105-file type cycle (piezas.ts declares and dispatches; escena-tipos.ts imported by 810 files depends on specific types; Vec3 lives in modulos.ts), ideas content written as code (18-file cycle), the AI agent inside the engine, 1,316 symbols imported from outside vs 66 really shared, divergent business rules (P-390), module-global deadline (P-389), 374 tests outside CI (P-388). Python ports are another family (clasificador-decoraciones 2D designer); only `/plan/estimar-conteo` depends on them.
- **Decision (proposed):** package `@pictures/motor` with modules nucleo ← materiales ← piezas ← ensamblaje ← registro ← escena ← medicion ← comandos (+ fisica, entradas), enforced downward-only; JSON contracts with schema version; `ContextoMotor` injects seed/budget/clock/cache/catalogue snapshot/observer (no globals, no env). Outside: `motor-contenido` (ideas/library as validated data), `agente-escena`, `comercio` (merma, packs, price, crosswalk), raster adapters, three.js viewer. TS↔Python: share schemas always (existing Zod→JSON Schema→Python pipeline), golden vectors for BOM/quote, implementation over HTTP only for `estimar-conteo` (retire ~8k lines of Python ports + V8 math emulation), no dual implementations.
- **Migration:** phases 0 safety net (CI tests, scene/command/BOM goldens, metric ratchet) → 1 move non-engine out (270 files, 1,067 import rewrites, 114 inversions) → 2 untangle (304 upward edges) → 3 folders + facade (codemod 5,132/1,875 imports) → 4 context → 5 package → 6 Python; business fixes separate. Estimate ≈7–10 weeks of one work line, from measured counts.
- **Alternatives:** move globos3d as-is into packages/motor (keeps cycles and implicit contract); Python as the single engine (re-port 135k lines); keep dual TS/Python engines with parity tests (silent drift already happening).
- **Source:** `~/dev/pictures-infra/arquitectura/AUDITORIA-MOTOR.md`; session 2b1396b0.

## D-145 — Owner rulings on the engine migration and the phase-0 safety net
- **Date:** 2026-11-30 · **Status:** Accepted (owner rulings D-A…D-D, verbatim intent below); phase-0 design rulings by the builder.
- **Owner rulings:** (D-A) extract `@pictures/motor` as a pure package with explicit contracts, one-way dependencies, and infrastructure/AI/content/commerce separated. (D-B) one canonical source for business rules and equivalent calculations, but the Taller's current results are NOT assumed correct: document each divergence, its cause, commercial impact and candidate rules; never change production quantities without an explicit decision. (D-C) incremental migration in small, reviewable, reversible changes integrated into main after passing validations; the architecture must not degrade during the transition. (D-D) functional/commercial fixes are separate from behaviour-preserving refactors. Start with phase 0; no later phase before a reliable validation base. Goal is knowledge locality, encapsulation, agent navigability and module independence — not just moving files.
- **Phase-0 design rulings:** (1) all engine tests run in CI in their own job `motor` (4 shards, Node 22), independent of the other red jobs; (2) pre-existing failures live in an explicit, temporary quarantine `scripts/calidad-motor/datos/cuarentena-pruebas.json` — one entry per test with class (referencia-vieja/regresion/defecto-conocido/fragil/entorno), reason, bisect evidence, action, expiry and pending id; CI fails on a new failure, a quarantined test that passes, a stale/missing entry, an expired entry, or growth beyond `maximo`; (3) architecture ratchet `npm run motor:arquitectura` built on the TypeScript compiler API against a versioned baseline: no new upward layer edge, impurity, engine→app import, cycle member or unassigned file; improvements must be pinned with `--actualizar`; the layer map `datos/capas-motor.json` is the navigation map until modules exist; (4) behaviour references `npm run motor:referencias`: 405 library/preset scenes + `agregar_pieza` per type, plus cache-transparency and order-independence checks; references change only in separate behaviour commits; (5) a type-only import of a provider SDK counts as own impurity (couples the contract), inherited impurity follows runtime imports only.
- **Correction recorded:** the module-global assembly deadline (P-389) does not leak between concurrent requests (its 3 callers are synchronous; covered by `organico-empaques-plazo.test.ts`); the latent hole is an async callback losing the deadline (quarantined `defecto-conocido`), and `crearCuota` is timing-dependent by design.
- **Source:** `~/dev/pictures-infra/arquitectura/AUDITORIA-MOTOR.md` §18, branch `feat/motor-fase0`; session 2b1396b0.


## D-146 · Ring exam counts every ringed piece in the photo (2026-11-30)
- **Owner rule:** the true count of a photo includes every piece made of rings (arch plus side/door columns, several columns), not just the main piece.
- **Applied:** frozen exam `conteo/diario/prueba/v1.json` (backup `.bak-20261130-etiqueta`, synced to advin): e85c4651 53 → 75 rings / 212 → 300 balloons, with a `correccion` record. The other 3 photos where the model sees ≥10 % more rings are single arches (extra = duplicate dots), left as is. Champion anillos-20261130-1759 on the corrected exam: 5.41 → 5.13 %, 123 → 124/150 within 10 %. History before 2026-11-30 used the old label.
- **Source:** session 03319e49; report `conteo/diario/informes/examen-2026-11-30/`.

## D-146 — The engine is frozen for everyone but the migration
- **Date:** 2026-11-30 · **Status:** Accepted (owner: «ahora mismo no hay ni va a haber nadie tocándolo, solo tú»).
- **Decision:** during the engine migration (D-144/D-145) no other agent or person changes `src/lib/globos3d`; only the migration session does.
- **Consequences:** no concurrent-edit conflicts, so larger mechanical moves can land in one integration per step instead of same-day codemod windows; D-C still applies (small reviewable reversible commits, validated before main). Estimate revised down (AUDITORIA-MOTOR §18.6). If anyone else must touch the engine, they coordinate with the migration session first.

## D-147 — The October Python assembly engines are retired; the Contador uses the Taller's TS engine
- **Date:** 2026-11-30 · **Status:** Accepted (owner: «entonces es fácil, el de octubre se va»), answering D-B for this case.
- **Context:** the Python ports in `services/ai-api/app/{organico,arco,columna,columnaorg,guirnalda,motores}` (~8k lines, frozen since October, copied from clasificador-decoraciones, V8-math emulation) only serve the Contador's form/phrase estimate (`contador/contar.ts:97` → `/internal/v1/plan/estimar-conteo`). The Taller uses `globos3d`; the two disagree (e.g. R-12 28 cm vs 25 cm).
- **Decision:** the Contador estimates with the same TS engine as the Taller; the Python ports, their golden vectors (`contracts/domain/v1/golden/*`, 13.9 MB) and the endpoint's dependency on them are removed after the cut.
- **How (builder rulings):** (1) comparison table Python vs TS for a matrix of typical Contador inputs (structure × size × colours × density), balloons and pesos, so the owner sees how the numbers move before customers do; (2) TS path in Next behind a flag (in-process `armarPieza`, measured CPU; MOTOR service later if heavy); (3) cut and deletion in separate commits after the owner looks at the table — production quantities change only then (owner's D-B condition); no merge to main overnight (deploy runs without checks).
- **Supersedes:** AUDITORIA §12 option C and phase 6 sequencing for this endpoint.

## D-148 — Single source of truth first; fidelity to the old numbers is not the goal
- **Date:** 2026-11-30 · **Status:** Accepted (owner: «lo importante de ahora mismo no es mantener la fidelidad, lo importante es tener una sola fuente de verdad, es lo que hay que entender»).
- **Decision:** every duplicated rule or calculation (Python engine ports, inflated-diameter tables, merma/packs, Lab/ΔE, largest-remainder splits, colour resolvers) is resolved by keeping ONE canonical implementation and deleting or redirecting the copies — not by preserving each copy's current numbers. Default canonical owner: the TS engine (`globos3d`, later `@pictures/motor`) for geometry/counts, and one commerce module for merma/packs/prices. Numbers that change as a result are accepted; correctness improvements are made afterwards on the single source.
- **Amends:** D-145 D-B (the divergence report B-1 becomes an inventory of copies to delete with a short note of what changes, not a gate) and D-147 (the Python-vs-TS table is informative, not a precondition for the cut).
- **Owner clarification (same night):** «el motor más actualizado y con el que estamos trabajando gana, ni más ni menos». No comparisons of which copy is better: `globos3d` (the live TS engine) always wins; no comparison tables or impact studies are produced for the unification.
- **Unchanged:** behaviour-preserving refactors stay separate from these unification commits (D-D); each unification is its own reviewable, reversible commit with its reference update explained; overnight nothing is merged to main because deploy-perseo runs without checks (risk council) — branches/PRs ready for the morning.

## D-149 — Each finished phase or milestone goes to main and is tested there, also overnight
- **Date:** 2026-11-30 · **Status:** Accepted (owner: «cuando termines cada fase o hito manda a main y prueba, no tenemos a gente usándolo activamente entonces no importa»).
- **Decision:** when a phase or milestone of the engine migration passes its local validations, it is merged to main (which auto-deploys to perseo via deploy-perseo) and then tested there: CI jobs, the deploy result and a smoke check of the affected flows. This overrides the overnight «nothing to main» rule taken after the risk council (D-148 unchanged otherwise).
- **Still applies:** separate commits for refactor vs unification, reversible steps with the revert command logged in the night journal, no manual production changes beyond what the merge deploys, stop at the first unexplained red.


## D-150 — How the Contador's form/phrase maps onto the Taller's constructors (P-392)
- **Date:** 2026-12-01 · **Status:** Accepted (builder rulings under D-147/D-148; owner may overrule).
- **Decision:** the Contador estimate is the Taller's own piece: `agregar_pieza` schema → `crearPieza` → `armarPieza`, counted from the shopping-list materials (`materialesDeCatalogo`) by size. Classic quartets only for mix `clasica` with ONE size in R-5/9/12 and a structure that is not organic by definition (asymmetric, garland, half arch, hoop); otherwise the organic piece of the family with exactly the requested sizes (R-5…R-24). Walls → `pared_trenzas` in the largest classic size asked, width snapped to whole braids. Density only for organics: sencilla 0.75, media 1, lujosa 1.3. Colours go in the person's words; unknown ones get a distinct stand-in (the colour count moves organic layouts). `centro_mesa`, `techo_globos` and kits → 422 «no se puede contar por medidas» (the Taller has no measure-based constructor for them).
- **Runtime:** bounded `worker_threads` pool (shared `src/lib/trabajadores`), 2 workers, queue 4, 20 s deadline → 503 busy / 504 deadline; bundle `trabajadores-dist/contador-motor.mjs` built by `npm run build` and traced into standalone.
- **Consequences:** numbers change for Contador users (accepted, D-148); the form's «Centro de mesa» option now answers 422 (visible coverage loss — owner to decide: hide it or add a Taller centrepiece constructor). Python estimator kept until consumers cut over.
- **Source:** branch `feat/p392-contador-motor-ts`, PR #9; session a44c96c5.

## D-151 — Contador rollout: option B (form/phrase on Perseo, photos/YOLO on the VPS)
- **Date:** 2026-12-01 · **Status:** Accepted (owner).
- **Decision:** JSON form/phrase requests to `/api/contador` run on Perseo with the TS engine (PR #9 worker pool); multipart photos keep `enServidor` routing to the VPS (YOLO/CountGD in `pictures-conteo`). Option A (second Next copy on the VPS) rejected; option C (MOTOR service) remains the later target per ADR 0040.

## D-152 — Audit `feat/srv-frontera` and its consumers before merging it or retiring MOTOR
- **Date:** 2026-12-01 · **Status:** Accepted (owner). Production `pictures-motor` (4c6131c3d) runs this unmerged branch; decide merge vs retire only from the audit.

## D-153 — TypeScript is the single source of truth for prices and merma, after functional parity validation
- **Date:** 2026-12-01 · **Status:** Accepted (owner). Resolves P-390's owner question. Python `cotizacion_profesional`/`merma.py`/`lista-materiales` become consumers or are retired once a parity harness shows equal results or every difference is explained and accepted.

## D-154 — Build the Contador centrepiece by measures from engine primitives
- **Date:** 2026-12-01 · **Status:** Accepted (owner). A measure-based centrepiece constructor in the engine (reusing existing primitives), used by the Taller and the Contador; no Contador-only geometry.

## D-155 — Provisional narrow facade now; CI forbids new deep imports
- **Date:** 2026-12-01 · **Status:** Accepted (owner). Small contract entry points under the engine; the architecture ratchet fails on any new import from outside the engine that bypasses them. Existing deep imports are migrated later, after the type knot is undone.

## D-156 — Target architecture: modular monolith
- **Date:** 2026-12-01 · **Status:** Accepted (owner).
- **Decision:** one deployable app, split into functionally independent modules with explicit contracts, one-way dependencies and isolated tests, so an agent can change and test one module without understanding all of Pictures. No unnecessary microservices. Behaviour preserved, every change verified, main always deployable. Plan: `~/dev/pictures-infra/arquitectura/PLAN-MONOLITO-MODULAR.md`.

## D-157 — Interactive editing lives in the frontend; the engine stays browser-bundleable
- **Date:** 2026-12-01 · **Status:** Accepted (owner: «todo lo de arrastrar, cambios de color, etc. va a vivir en el frontend»).
- **Decision:** manual Taller edits (drag, colour, move, add piece) run in the browser through the engine (`aplicarHerramienta`), as today. The server handles saving (`/api/proyectos`), AI-driven edits, photos/YOLO, render, quotes and catalogue.
- **Consequences:** the engine and its contract must stay isomorphic (no `server-only`, `fetch`, env or DB — plan invariant 3); contract entries stay narrow subpaths (bundle size); heavy assemblies in the browser need a Web Worker and `ContextoMotor` deadlines/cancellation if the Taller computes them on the main thread (to verify). `enServidor` is retired route by route (P-381) so Perseo serves requests directly with bounded compute and the VPS Next copy goes away.

## D-158 — Organic counting is a completely separate training from the ring count
- **Date:** 2026-12-01 · **Status:** Accepted (owner: «no vamos a envenenar el conteo de anillos, va a ser un nuevo entrenamiento completamente nuevo»).
- **Decision:** REQ-037 gets its own labelling section, its own table, its own queue, its own frozen exam, its own models (not fine-tuned from the ring champion) and its own daily lane and champion. Nothing organic is written to `entrenamiento_anillos`, the ring dataset, the ring exam or the ring lane, and the ring pipeline is not changed.
- **Consequences:** organic photos found in the ring queue move to the organic queue, never the other way; shared code (export, dedup, training scripts) may be reused by copy or library, but data and models stay apart.

## D-160 — E2 is the priority: structural modularity measured on the graph, feature freeze
- **Date:** 2026-12-01 · **Status:** Accepted (owner directive, session 7e80ee5f: «la prioridad principal es alcanzar una arquitectura modular real, manteniendo la estabilidad operativa»).
- **Decision:** priorities P0 production stability → P1 untie escena-tipos/piezas/Vec3 → P2 module independence (agent, content, render out; narrow contracts; no engine→app; isolated state and tests) → P3 consolidation. New non-essential features are frozen. Progress is measured only by upward edges, engine→app imports, runtime/type cycles, deep imports and per-module tests (baseline main 8c42f7c01: 647 · 219 · 5 runtime cycles (largest 18) · type knot 106 · 1,339 deep pairs). Priorities are re-evaluated after each integration from the measured graph, not from the earlier plan. One lane (best model) owns the hub files; independent lanes run in parallel on disjoint files.
- **Consequences:** less effort on audits/docs; the coordinator merges serially with CI + gated deploy + smoke (D-149). Lanes on 2026-12-01: K (Opus: K1→K2→K3), T1 contenido (codex-1), S engine→app leaves (codex-2), M1 agente-escena (codex-luis); briefs in `pictures-infra/arquitectura/briefs/E2-*.md`.

## D-159 — Organic counting: one unit detector, fine labels, expected-value counts
- **Date:** 2026-12-01 · **Status:** Accepted (coordinator, after a three-advocate debate + clean judge, LG-002; evidence `~/dev/pictures-infra/conteo/organicos/debate/`).
- **Decision:** M3 builds first a single YOLO detector (COCO-pretrained, not from the ring champion, D-158) with classes `body-ring` + `addition`; balloons per unit by expected value given class and size ratio to the body (never argmax over 1–5); covered body rings filled by a deterministic curve + pitch rule; reference is an attribute from the size ratio, never a class. Labels are stored fine (unit type 1–5|?, reference R5…R36|?, ring 4|5|?, ring covered state visible/partial/covered, ordered rings per segment, photo way/mounting) so classes can be merged or split without relabelling.
- **Consequences:** first falsification at 100–150 confirmed photos with an oracle check (stop if oracle MAPE > 8 % or covered-ring error > 25 %) and a 3-seed grouped CV against the production blend; arm C (learned path / point head) opens only if this fails. Addition classes split only with labeller agreement ≥ 0.8 and a total-MAPE gain.

## D-161 — Migration PRs merge on fast signals; the full suite no longer blocks the merge
- **Date:** 2026-12-01 · **Status:** Accepted (owner: «podemos ignorar los tests? … 20 minutos muertos es mortal»).
- **Decision:** a refactor PR of the E2 migration merges as soon as the fast signals are green: `tsc`, the architecture ratchet, the strict references (scenes/commands/sequences) and the lane's local checks. The 4 test shards keep running on the PR and on main but do not block the merge. Production stays protected because `deploy-perseo` only deploys a main SHA whose Quality checks are fully green.
- **Amendment (same day, owner: «8 minutos para fusionar sigue siendo fricción»):** merge at PR open when the lane's local log shows `tsc`, `motor:arquitectura --base origin/main` and `motor:referencias` green; CI runs after the merge, on main.
- **Consequences:** a red main is fixed or reverted first, before any other merge. CI is restructured next (shards balanced by duration, fixed checks run once; later, affected tests only on PRs and pruning of tests with no measured value).

## D-162 — Done means internal domains, not a flat engine folder; CI speed is a parallel lane
- **Date:** 2026-12-01 · **Status:** Accepted (owner prompt, session ba9a848a: «no consideraré terminada la migración si el motor sigue siendo una carpeta plana de cientos de archivos»).
- **Decision:** the migration scope (D-156, D-160) grows. Each engine domain — geometria, materiales, piezas, ensamblaje, fisica, escena, medicion, comandos — becomes a folder `src/lib/globos3d/<dominio>/` with a responsibility, a narrow `contrato.ts` (the only entry from other domains), allowed dependencies declared in `scripts/calidad-motor/datos/dominios-motor.json` and checked by `motor:arquitectura`, explicit isolated state where it has any, tests runnable alone (`npm run motor:dominio -- <id>`) and a README good enough to work in the domain without the rest of the engine. Physical moves are generated by a re-runnable codemod so a move PR can be rebuilt on a newer main in minutes; moving files without a contract and a checked dependency rule does not count. No microservices.
- **Order:** tooling + geometria pilot first (leaf, no hub files), then materiales and fisica; piezas/ensamblaje/escena after K3c; comandos with M2. Stabilization backlog (53 quarantined tests, global state, async deadlines, load-aware time budgets, single tool registry, redundant infra, deep imports, package) stays in the plan; feature freeze holds.
- **CI:** full validation remains the production gate (deploy-perseo unchanged). The CI lane cuts its cost with persistent caches on the self-hosted runner, result reuse keyed by a test's full input closure, impact-based selection for PR/local checks, and faster slow tests, without loading advin beyond the runner's systemd limits.

## D-163 — Organic training narrowed to clusters only (duo to sextet)
- **Date:** 2026-12-01 · **Status:** Accepted (owner: «lo que queremos hacer ahora mismo es únicamente identificar clusters de globos, dúos, tríos, cuartetos, quintetos y sextetos, eso es todo, ni cuerpo completo ni nada»).
- **Decision:** the organic labelling tool marks only clusters: one point + outline per cluster, type 2–6 (sextet added). Body rings, photo-level questions (way, mounting, back additions, complete piece), reference and mixed flag leave the UI. Schema stays backward compatible: photo-level fields optional (absent = not asked), type 1 still valid in stored data but not offered; reference stored null.
- **Consequences:** REQ-037 US-1/R4/R9 body parts and D-159's `body-ring` class are on hold; the M3 detector is cluster-only (classes by type). Totals shown = Σ cluster types; untyped clusters add 0 and are flagged. Commit a34a0d0ac on `feat/req-037-organico-ux` (local, awaiting owner review on :3030).

## D-163 — CTX critical with least-capability contexts; deterministic budgets; transitional contracts; per-domain fresh-agent proof
- **Date:** 2026-12-01 · **Status:** Accepted (owner prompt, session ba9a848a).
- **Decision:** (1) CTX is critical: remove mutable module-level state and isolate concurrent executions; no omniscient `ContextoMotor` — each domain receives only the capabilities it needs (narrow per-domain context/port types). (2) Deterministic operation budgets (counts of attempts/iterations, part of the inputs/config) are separate from wall-clock cancellation; a successful run with identical inputs and config yields equivalent results on any machine; wall-clock may only abort. (3) Generated domain contracts are transitional: identify the real public capabilities and stop exposing internals, not just drop unused symbols. (4) `piezas` is split by family with automatically verified boundaries. (5) The remaining upward edges are re-measured by target and classified as real decoupling vs layer re-classification. (6) Nightly full CI without any cache/reuse is automated; changes to test selection, cache keys or core dependencies require a full no-reuse validation before production. (7) Each finished domain is proven by a real task given to a fresh agent with no prior context (log files read, tokens, duration, validation cost).
- **Scope:** the migration stays on the engine and its extracted modules; Taller UI, mcp-escenas, services, contador and ai-api become a **second phase** of architectural sanitation.

## D-164 — Migration execution: maximise integrated useful work per hour, not active agents
- **Date:** 2026-12-01 · **Status:** Accepted (owner prompt, session ba9a848a).
- **Decision:** Priorities now: P-397 (resolver perf), CTX, decoupling the piezas families. Lanes sized to real CPU/RAM/disk/quota; no extra parallelism if aggregate throughput drops. Rules: semantic changes separate from mechanical moves; no long-open mass-move PRs — deterministic codemods run on the latest main right before validate+integrate; short integration lock — full validation runs on an immutable candidate SHA in its own worktree (`pictures-wt/prueba`, `arquitectura/probar-local.sh <sha>`, nice 10, no lock) while integration continues; batch compatible changes when it removes redundant validation, keeping one commit/merge per change for traceability; correctness tests separate from load-sensitive performance tests (failures re-run alone and classified real vs load; guarantees not relaxed); record implementation, review, wait, rebase, test and integration time (`logs/tiempos-integracion.csv`, per-step times in probar-local RESUMEN); replace or reassign lanes whose progress no longer justifies the cost. No new orchestration system: existing scripts with light changes. Integration target: LOCAL `main` (origin/main frozen; nothing to production until the owner lifts it).
- **Why:** today's losses were coordination (stale move PRs regenerated 5×, 40 min suite under the integration lock, load-induced false reds at load avg 20, quota/disk stalls), not engineering.
- **Relay:** successor session on claude-luis, Opus, effort medium.

## D-165 — Closing mandate: classify every removed edge; renames followed through local main
- **Date:** 2026-12-02 · **Status:** Accepted (coordinator ruling under the owner's closing mandate, session d4fe01da).
- **Decision:** (1) Every lane reports each removed upward edge as real decoupling (D), port (P) or layer re-classification (R), with one sentence per re-classified file; R is accepted only when the file's responsibility belongs to the new layer (reviewed per lane before integration). (2) The quality gates compare against a distant ref (origin/main while main is frozen) by composing renames over ref..main and main..tree (`scripts/calidad-motor/renombres.ts`), so a file moved in local main and later slimmed is not re-judged as new; a genuinely new file still has no pairing. (3) Codex lanes never use `gpt-6.2-astra` (max `gpt-6.2-sol`, owner).
- **Why:** owner forbade cosmetic metrics; the single-hop rename failure produced 22 false findings on C-B1 and 6 on C-A3.

## D-166 — The only CI runner is the VPS one (advin-ci-1)
- **Date:** 2026-12-02 · **Status:** Accepted (owner: "el único runner debería ser el del VPS", session d4fe01da).
- **Decision:** GitHub CI for customer-pictures runs only on `advin-ci-1` (label `pictures-ci`). The laptop runners `laptop-ci-1/2` were already unregistered on GitHub; their leftovers on the laptop were removed (unit `gh-runner@.service`, backed up to `pictures-infra/arquitectura/noche/gh-runner@.service.bak`; `/var/lib/ghrunner` 5.6 GB; user `ghrunner`). `perseo` (Windows) stays: it is the production deploy runner, not CI. Local validation stays `probar-local.sh`.
- **Why:** owner choice; removes a second CI path that competed with the work machine.

## D-167 — Local main has a single integrator
- **Date:** 2026-12-02 · **Status:** Accepted (owner order, session d4fe01da).
- **Decision:** only the session named in `~/.local/state/pictures-integrador` (today `d4fe01da`) merges into local main. Enforced by a git
  `reference-transaction` hook in `~/dev/pictures/.git/hooks/` (copy: `pictures-infra/arquitectura/noche/reference-transaction.hook`) that
  rejects moving `refs/heads/main` without `PICTURES_INTEGRADOR` matching, and by a check in `integrar-local.sh` (exit 7). Other agents
  prepare, rebase and validate branches and send worktree:branch + SHA + gate results to the integrator; they do not run probar-local.sh.
- **Why:** on 2026-12-02 two sessions integrated into local main concurrently (renames fixes, B1, B2), racing the validation lock.

## D-168 — Training audit: staff-only, ring modules, annulled only marked
- **Date:** 2026-12-02 · **Status:** Accepted (owner: "implementalo en el repositorio madre"; scope answers recommended, session bd8ac40b).
- **Decision:** `/entrenamiento/auditoria` lets staff (`herramientas_internas`) review photos from `correccion` and `conteo-anillos`; nobody audits their own work (DB check + route 403); no new permission. A verdict is correct / error (reason + right count) / annulled (note, excluded from the person's quality). Quality = correct/(correct+error); thresholds 85 % and 20 photos. The hand-set phase-1 quality (91) is not touched: the audit is only a reference. Table `entrenamiento_auditorias` (migration 119), commit `1ed0cb356`.
- **Why:** owner wants people to judge what trainers did, without changing hub/training data.

## D-169 — Reconcile origin/main into local main keeping ancestry
- **Date:** 2026-12-02 · **Status:** Accepted (owner authorised integrating the 3 origin commits, session cd3410ce).
- **Decision:** origin/main commits enter local main through `integrar-local.sh` (which rebases, so they land with new SHAs), followed by
  `git merge -s ours origin/main` after checking the tree is identical, so origin/main stays an ancestor and the eventual push is a
  fast-forward. Checkpoint before reconciling: branch `checkpoint/pre-reconciliar-20261202` / tag `checkpoint-pre-reconciliar-20261202`.
- **Why:** a rebased copy alone leaves origin/main a non-ancestor and would force a rewrite of the remote branch at publication.

## D-170 — Engine owns its transcendental maths (same bits on every runtime)
- **Date:** 2026-12-03 · **Status:** Accepted (integrator, night mandate P-408; ADR 0048)
- **Context:** Node 24 (services) and browsers rounded Math.sin/cos/pow/… differently from Node 22; Chromium built 30/477 reference scenes differently, 5 with other balloon counts/materials (quote basis).
- **Decision:** fdlibm ports in `geometria/mate/` via `contrato-mate`, mechanical rewrite of the engine, `localeCompare("en")`, guard `motor:matematicas` in calidad-test (lane C-NODO, main `bdf91c7bc`).
- **Alternatives:** pin every runtime to Node 22 — impossible for customers' browsers; accept drift — BOM/price mismatch between web and bot.
- **Consequences:** + 0/477 diffs on Node 22/24, Chromium, Firefox, no reference re-recorded; − pow 59→230 ns/call (total reference time unchanged), ~359 files touched, new engine code must pass the guard.
- **Source:** [day log](2026-12/W1/2026-12-02.md) · `arquitectura/logs/C-NODO.md`

## D-171 — Layer promotions must be proven; barrels are transparent
- **Date:** 2026-12-03 · **Status:** Accepted (integrator, after adversarial audit C-AUDRECL)
- **Context:** 297 → 10 upward deps was mostly re-labelling (211 if the 116 promotions were undone; ~27 estimated illegitimate).
- **Decision:** each ledger entry declares `tipo` importacion (checker verifies the cited higher-layer import) or responsabilidad; pure barrels count as their leaf files and the flattened metric is ratcheted; illegitimate promotions fixed by moving constants/types down (lane C-HON: 116 → 92). Closing metrics are reported with the counterfactual (180 direct / 199 flattened).
- **Alternatives:** keep the free-text ledger — numbers would mislead the external architect.
- **Consequences:** + metric means what it says; − 44 responsabilidad entries remain design judgements to sample.
- **Source:** [day log](2026-12/W1/2026-12-02.md) · `arquitectura/logs/C-AUDRECL.md`, `C-HON.md`

## D-172 — Process-wide admission gate for /api/escena-ia; usage logging never fails a paid call
- **Date:** 2026-12-03 · **Status:** Accepted (integrator, B1 P1)
- **Decision:** heavy scene-AI tools take a turn at a per-process gate (ESCENA_IA_CONCURRENCIA=1, ESPERA_MS=4000, COLA_MAX=4; 503 + Retry-After when nothing applied yet); ai-api logs usage-persistence errors instead of raising, pool created once with 3 s timeouts.
- **Alternatives:** move tools to the worker pool — they take live closures (search, AbortSignal, DB port); later work.
- **Consequences:** + no stacked 15 s blocks on the single perseo Node; − compute still on the main thread; 503s under burst; spend only in logs if Postgres is down.
- **Source:** [day log](2026-12/W1/2026-12-02.md) · `pictures-infra/preparacion/B1-fix.md`

## D-173 — Fonts vendored; the build needs no network
- **Date:** 2026-12-03 · **Status:** Accepted (integrator)
- **Decision:** `next/font/local` with OFL woff2 in `src/fonts/`, eslint bans `next/font/google`.
- **Why:** two validation builds failed tonight when fonts.googleapis.com was slow under load.
- **Source:** [day log](2026-12/W1/2026-12-02.md) · `pictures-infra/preparacion/B-fuente-local.md`

## D-174 · 2026-12-03 · Declared test-removal ledger (REQ-038)
A test may leave the engine suite only if declared in `scripts/calidad-motor/datos/pruebas-retiradas.json` with an admitted
reason (dead code, removed behaviour, tautological, duplicate, substituted, consolidated, internal detail) and the guarantee
that remains; `motor:no-relajar` verifies it against the reference and lists it. Slowness, red, quarantine or maintenance
cost are not reasons. Session dbe5a4fe.

## D-175 · 2026-12-03 · Light GitHub CI; probar-local is the authoritative gate
Owner: «el CI de GitHub es obscenamente largo, no nos sirve» → option «CI ligero + probar-local manda». Quality checks ran 45 min
per push on advin-ci-1 (production VPS, 4-CPU cap, nice 15, 5 GB) and never went green (wall-clock budgets measured the shared VPS),
so every push was a full sweep. Now: job `ligero` on push (static gates, engine tests affected by the push, Python, gitleaks;
~6–8 min when no config/lockfile/workflow change widens the selection); job `todo` nightly / full_sweep only, budgets report-only.
Before any push to main, `probar-local.sh --completo <sha>` must be green on the laptop: local pre-push hook
`~/dev/pictures/.git/hooks/pre-push` (bypass `PICTURES_SIN_VALIDAR=1`, logged). Commit 8aa924689 (local main, not pushed).

## D-176 · 2026-12-03 · No CI: every push to main deploys perseo directly (supersedes D-175)
Owner: «hagamos que el CI sea inexistente, todo se sube directo a producción; estamos en desarrollo y no nos podemos permitir perder
tiempo». `checks.yml` removed; `deploy-perseo.yml` triggers on push to main (its own guards stay: commit on main, never older than
the serving one, build on perseo, health check + rollback); manual ai-api deploy no longer requires green Quality checks; local
pre-push hook retired (kept at `~/dev/pictures-infra/saneamiento/pre-push.retirado-20261203`). Local integration gates unchanged.
Commit 3d393b736 (local main). Session dbe5a4fe.

## D-177 · 2026-12-03 · Publish all of local main, sanitation commits included
Owner, asked explicitly: «Todo el main local». `d98f5fd3a..4b7fdf9e9` pushed to origin/main: the 30 unpublished REQ-038 commits
(including D-176) plus the training-tab changes, without the final full validation (gate run: npm ci, workspaces, tsc, routes:check,
training tests, next build). The REQ-038 «no push» limit ends for these commits. Rollback tag `checkpoint-pre-deploy-4b7fdf9e9`
(d98f5fd3a). Session 08b6556d.

## D-178 · 2026-12-03 · Free Inspiración screen shows no plan prompts
Owner, on the redesign proposal: they dislike its navbar and do not want the «Ver planes» prompts to appear. Removed from the
proposal: header button and plan label, the Plus card in the gallery and the Premium note in the idea panel (read as covering all
plan invitations on that screen). Three navbar options offered; the choice is open (P-423). Session 08b6556d.

## D-179 · 2026-12-03 · Free sidebar: minimal, without Mis proyectos or WhatsApp
Owner, on the Free-plan proposal: the side menu must be more minimal; remove «Mis proyectos» and «Escríbenos». Applied to the
menu and its account panel, along with section titles, step descriptions, connectors, the empty-saved hint and the avatar.
The live Free account menu offers both removed entries, so an implementation must decide where they live. Session 08b6556d.

## D-180 · 2026-12-03 · Free sidebar icons: thin line at rest, colour on hover and active
Owner: the minimal line icons are good, but hover and active must have colour. Applied in the proposal: one thin line set,
muted at rest; each destination takes its own balloon colour on hover (light tint) and when current (stronger tint):
Ideas violet, Boceto caribe, Calculadora fuchsia, Guardadas orange, Mi cuenta violet. The per-destination palette is the
agent's choice, not yet confirmed. Session 08b6556d.

## D-181 · 2026-12-03 · Inspiración in production starts empty and is loaded by hand
Owner (REQ-039): start at zero without deleting the 1,252 catalogue ideas; load only from a screen in the app (no Excel import); no AI;
the new gallery and idea view for every account, the new sidebar and landing only for Free. The loading method comes first. Session
08b6556d.

## D-182 · 2026-12-03 · Training audit corrections overwrite the training data and are recorded in the audit
Owner (REQ-040), asked what happens when the auditor moves ring points: «corregido y anotado en auditoria». The training record takes the
auditor's points; the audit row keeps the previous and resulting versions. Session 08b6556d.

## D-177 · 2026-12-03 · Night training work goes to Laura
Owner: Carmen's and Leonar's training work done 18:00–08:00 (Bogotá, any date) belongs to Laura (account «Laura», login `laura`,
a00714ad…). Reassigned in prod in one transaction: ring measurements 685, ring photo confirmations 528, count corrections 7,
1 deleted-correction record. Row backup: `~/dev/pictures-infra/entrenamiento-reasignacion-20261203/respaldo.json` (+ script).
Not automatic: future night work stays under the session's account unless Laura signs in with her own.

## D-183 · 2026-12-03 · Quota cap 80% for the sanitation lanes
Owner: a Codex account at 80% (5 h or weekly) stops only its lanes and moves them to an available Codex account; claude-luis at 80%
stops everything. No-AI watcher `~/dev/pictures-infra/saneamiento/scripts/cuota80.sh` (user unit `pictures-cuota80`). Session 26f295f7.

## D-184 · 2026-12-03 · Sanitation second pass pushed to production
Owner (~15:45): once the closing measurements finish, send it to production. Candidate `604cb20e8` (merge with origin/main `9cbb884cd`)
validated locally with `--completo` (only the known `opciones-aisladas` timeout and rendimiento reds) and pushed ~18:29; advin services
(motor, mcp-escenas, telegram-globos, paletas-preview) redeployed by hand; advin web copy and Netlify untouched; SAN-D data commits
left out pending render review. Session 26f295f7.

## D-185 · 2026-12-03 · Parallel lanes and validation levels; cold means fresh per run
`probar-local.sh` runs the same steps in lanes (static ∥ references ∥ suite→lint ∥ python; performance budgets last, alone);
serial with `PROBAR_SERIE=1` or < 12 GB available. `--completo` uses an empty per-run tsx cache instead of disabling it (nothing
from earlier runs; −5 % CPU). Levels in `arquitectura/validar.sh`: L0 (depth-1 selection, PARCIAL) and L1 (transitive) are feedback
only; publication still needs L2 `--completo` green on the exact SHA. Cold full validation 1 956 → 684 s. REQ-041, session 56036a4c.

## D-186 · 2026-12-04 · advin CI without GitHub, informational, resource-capped
Owner authorised remote CI only on advin («el CI de GitHub no va a ser tomado en cuenta»). `pictures-ci@<sha>.service` (user
`pictures-ci`, no docker) validates the exact SHA pushed by ssh to `/var/lib/pictures-ci/repo.git`
(`~/dev/pictures-infra/arquitectura/ci-advin/ci-advin.sh`), capped like gh-runner (4 CPU, 5 GB +6 swap, CPUWeight 20, IO idle,
OOM 900). Informational: it does not publish, deploy or block. Integrator 6d1fd659 raises the D-176 conflict with the owner.
REQ-041, session 56036a4c.

## D-187 · 2026-12-04 · REQ-041 phase 2 split; P3/P4 optimisations discarded with evidence
P-434 is closed by lane CIERRE-A (integrator 6d1fd659) on branch `perf/p400-ciclo-2`; P3–P6 and the report stay with 56036a4c;
only the integrator edits `probar-local.sh`. Sharing the scene arming between references and `biblioteca-barrido` saves ~1.5 % CPU
and serialises two parallel lanes: discarded. Value-only edges (−2.5 % selection) and runner-closure widening (mean 61 % → 61 %
over 40 commits) give no measurable gain: reverted. Report `~/dev/pictures-infra/arquitectura/ciclo/INFORME.md` §Fase 2.

## D-188 · 2026-12-04 · Remote CI: only GitHub stays off; the advin CI is allowed (clarifies D-176)
Owner: «el único CI remoto que no queremos activar es el de GitHub». The informative CI on advin (user pictures-ci, unit
pictures-ci@<sha>, cap 4 CPU / 5 GB, CPUWeight=20, IO idle; scripts in ~/dev/pictures-infra/arquitectura/ci-advin/) is allowed;
it publishes, deploys and blocks nothing. GitHub Actions checks stay removed (D-176). Session 6d1fd659 (built by 56036a4c).
