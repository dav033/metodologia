# Index — pictures

_Generated 2026-12-04 09:26 by `bitacora.py index`. Do not edit by hand._

**Central:** [Summary](SUMMARY.md) · [Architecture](ARCHITECTURE.md) · [Decisions](DECISIONS.md) · [Pending](PENDING.md) · [Tools](TOOLS.md) · [Glossary](GLOSSARY.md)  
**Last activity:** 2026-12-04

## Workspace

- **t7** → `/home/david/dev/pictures-wt/t7` (not cloned here)
- **audit** → `/home/david/dev/pictures-wt/audit` (not cloned here)
- **t12** → `/home/david/dev/pictures-wt/t12`
- **pictures** → `/home/david/dev/pictures-wt/asesor` (not cloned here)
- **app** → `/home/david/dev/pictures`
- **infra** → `/home/david/dev/pictures-infra`

## Needs attention

- REQ-015: executor finished — review & merge
- REQ-016: executor finished — review & merge
- REQ-017: question round waiting for answers
- REQ-017: executor finished — review & merge
- REQ-021: plan waiting for approval
- REQ-022: question round waiting for answers
- REQ-026: executor finished — review & merge

## Requirements

| ID | Title | Spec | Plan | |
|---|---|---|---|---|
| [REQ-001](requirements/REQ-001-photo-to-scene/SPEC.md) | Photo to scene (Pinterest → 3D) + flexible organic structures | `approved` | [?](requirements/REQ-001-photo-to-scene/PLAN.md) |  |
| [REQ-002](requirements/REQ-002-workshop-library-rag/SPEC.md) | RAG for the 3D workshop library (decorations, structures, templates) | `draft` | [?](requirements/REQ-002-workshop-library-rag/PLAN.md) |  |
| [REQ-003](requirements/REQ-003-scene-agent-v2/SPEC.md) | Scene agent v2 (sees inside pieces, targets by format/size/part, many more tools) | `in` | — |  |
| [REQ-004](requirements/REQ-004-users-and-spend-control/SPEC.md) | Users and AI spend tracking (Gemini + fal.ai) | `cancelled (2026-10-18, owner)` | [?](requirements/REQ-004-users-and-spend-control/PLAN.md) |  |
| [REQ-005](requirements/REQ-005-decorations-from-scratch/SPEC.md) | Decorations from scratch (compose anything) + photo → model → library | `cancelled (2026-10-18, owner)` | — |  |
| [REQ-006](requirements/REQ-006-venue-photo-to-3d/SPEC.md) | Venue photo → 3D space | `cancelled (2026-10-18, owner)` | — |  |
| [REQ-007](requirements/REQ-007-engine-behind-the-customer-journey-2d-vi/SPEC.md) | The globos3d engine behind the customer journey (2D views, basic edits, two products) | `done 2026-10-11 (phases 0-6 merged, D-039 production default)` | [draft v2 — rewritten after the antagonistic architecture panel (3 reviewers: boundaries, contracts/truth,](requirements/REQ-007-engine-behind-the-customer-journey-2d-vi/PLAN.md) |  |
| [REQ-008](requirements/REQ-008-complex-event-compositions-wedding-hall/SPEC.md) | Complex event compositions ("I want a wedding") | `done 2026-10-11 (merged, 4ff9bdd4)` | [in progress 2026-10-09 — owner asked to build it now ("Gemini only put a table and a chair on the existing](requirements/REQ-008-complex-event-compositions-wedding-hall/PLAN.md) |  |
| [REQ-009](requirements/REQ-009-voice-input-whisper/SPEC.md) | Voice input everywhere there is free text (Whisper) | `done 2026-10-11 (merged fb8477b6; VOZ_* flags unconfirmed)` | — |  |
| [REQ-010](requirements/REQ-010-ai-feedback/SPEC.md) | AI feedback: rate every AI action and keep its full state | `done 2026-10-11 (merged 3a8f56e2; migration 030 status unconfirmed)` | — |  |
| [REQ-011](requirements/REQ-011-module-studio-with-cached-ai-renders/SPEC.md) | Module studio with cached AI renders | `done 2026-10-11 (merged 03049ca7)` | — |  |
| [REQ-012](requirements/REQ-012-furniture-freedom-tables-and-chairs-deco/SPEC.md) | Furniture freedom: tables and chairs decoupled | `merged to main 2026-10-10 (78638080, 386b0cdc)` | — |  |
| [REQ-013](requirements/REQ-013-catalogue-repositories/SPEC.md) | Catalogue repositories (ADR) | `cancelled (2026-10-18, owner)` | [in-progress (phases 1-5 built, 6-7 pending)](requirements/REQ-013-catalogue-repositories/PLAN.md) |  |
| [REQ-014](requirements/REQ-014-72h-marathon-autonomous-product-developm/SPEC.md) | 72h marathon — autonomous product development | `in-progress` | [cancelled](requirements/REQ-014-72h-marathon-autonomous-product-developm/PLAN.md) |  |
| [REQ-015](requirements/REQ-015-judge-fix-guided-chat-honesty-and-count/SPEC.md) | judge-fix: guided chat honesty and count/price parity (D1-D5, D8) | `cancelled (2026-10-18, owner)` | [done](requirements/REQ-015-judge-fix-guided-chat-honesty-and-count/PLAN.md) | report ✓ |
| [REQ-016](requirements/REQ-016-guided-3d-edit-leftovers-exact-undo-and/SPEC.md) | Guided 3D edit leftovers: exact undo and colour resolver (P-042, P-058) | `ready` | [done](requirements/REQ-016-guided-3d-edit-leftovers-exact-undo-and/PLAN.md) | report ✓ |
| [REQ-017](requirements/REQ-017-activity-aware-guided-chat-decoration-re/SPEC.md) | Activity-aware guided-chat decoration recommendations | `cancelled (2026-10-18, owner)` | [done](requirements/REQ-017-activity-aware-guided-chat-decoration-re/PLAN.md) | report ✓ · round open |
| [REQ-018](requirements/REQ-018-category-based-recommendations-of-assemb/SPEC.md) | Category-based recommendations of assembled decorations | `cancelled (2026-10-18, owner)` | — |  |
| [REQ-019](requirements/REQ-019-taller-3d-stuck-viewer-fix-mobile-usabil/SPEC.md) | Taller 3D stuck viewer fix, mobile usability and React Bits UI polish | `in-progress` | [launched](requirements/REQ-019-taller-3d-stuck-viewer-fix-mobile-usabil/PLAN.md) |  |
| [REQ-020](requirements/REQ-020-happia-chat-v2-event-advisor-that-ends-i/SPEC.md) | Happia chat v2 event advisor that ends in a brief | `done` | — |  |
| [REQ-021](requirements/REQ-021-pilot-release-bilingual-ui-rectangular-t/SPEC.md) | Pilot release: bilingual UI, rectangular tables, backing, 3D space, admin roles, AI spend, save projects and decorations, Blender/Illustrator export, editable quartets and modules | `ready` | [review](requirements/REQ-021-pilot-release-bilingual-ui-rectangular-t/PLAN.md) |  |
| [REQ-022](requirements/REQ-022-plans-catalogue-subscription-tiers-secti/SPEC.md) | Plans catalogue: subscription tiers section (Free, 20k, Designer, Designer Max) | `dropped` | [draft](requirements/REQ-022-plans-catalogue-subscription-tiers-secti/PLAN.md) | round open |
| [REQ-023](requirements/REQ-023-sempertex-colour-tags-in-the-chat-balloo/SPEC.md) | Sempertex colour tags in the chat, balloon picker, 3D workshop paint brush and context tools | `dropped` | — |  |
| [REQ-024](requirements/REQ-024-whatsapp-conversational-module-balloon-c/SPEC.md) | WhatsApp conversational module: balloon count and colour detection | `ready` | [draft](requirements/REQ-024-whatsapp-conversational-module-balloon-c/PLAN.md) |  |
| [REQ-025](requirements/REQ-025-gpu-render-service-14-views-and-colour-l/SPEC.md) | GPU render service: 14 views and colour layers for any chosen scene, internal staff only | `ready` | [proposed](requirements/REQ-025-gpu-render-service-14-views-and-colour-l/PLAN.md) |  |
| [REQ-026](requirements/REQ-026-balloon-count-training-mode-visible-boxe/SPEC.md) | Balloon count training mode: visible boxes for YOLO and total inference with Haiku | `in-progress` | [done](requirements/REQ-026-balloon-count-training-mode-visible-boxe/PLAN.md) | report ✓ |
| [REQ-027](requirements/REQ-027-telegram-bot-mvp-photo-to-balloon-count/SPEC.md) | Telegram bot MVP: photo to balloon count (same backend as /contador) | `ready` | [in-progress](requirements/REQ-027-telegram-bot-mvp-photo-to-balloon-count/PLAN.md) |  |
| [REQ-028](requirements/REQ-028-contador-classify-column-arch-wall-and-r/SPEC.md) | Contador: classify column/arch/wall and return the formula count | `ready` | [awaiting-approval](requirements/REQ-028-contador-classify-column-arch-wall-and-r/PLAN.md) |  |
| [REQ-029](requirements/REQ-029-modular-balloon-analysis-one-ai-per-stag/SPEC.md) | Modular balloon analysis: one AI per stage, exact rings for classic columns and arches, assisted training | `in-progress` | [in-progress](requirements/REQ-029-modular-balloon-analysis-one-ai-per-stag/PLAN.md) |  |
| [REQ-030](requirements/REQ-030-whatsapp-assistant-registration-daily-co/SPEC.md) | WhatsApp assistant: registration, daily conversation limit, palette advice, background prompts | `done` | — |  |
| [REQ-031](requirements/REQ-031-distributors-and-mbp-tables-sketch-cart/SPEC.md) | Distributors and MBP tables, sketch cart with simulated Shopify, pending orders answered by WhatsApp, nearest-distributor order e-mail with PDF | `in-progress (in production 2026-11-12, main b410c690b; flags off, awaiting owner)` | [draft](requirements/REQ-031-distributors-and-mbp-tables-sketch-cart/PLAN.md) |  |
| [REQ-032](requirements/REQ-032-conversation-problem-order-and-person-tr/SPEC.md) | Conversation, problem, order and person tracking (WhatsApp bot, web assistant, orders) | `done` | [done](requirements/REQ-032-conversation-problem-order-and-person-tr/PLAN.md) |  |
| [REQ-033](requirements/REQ-033-customer-journey-b2c-catalog-and-cart-li/SPEC.md) | Customer Journey B2C catalog and cart links | `clarifying` | — |  |
| [REQ-034](requirements/REQ-034-scene-ai-designs-events-from-the-real-po/SPEC.md) | Scene AI designs events from the real pool | `clarifying` | [proposed](requirements/REQ-034-scene-ai-designs-events-from-the-real-po/PLAN.md) |  |
| [REQ-035](requirements/REQ-035-inspiracion-muro-tipo-pinterest-con-foto/SPEC.md) | Inspiración: muro tipo Pinterest con fotos reales de decoraciones Pictures | `done (integrado en pilot f76a12560 el 23 nov 10:12; orquestado a mano, sin el proceso de la metodología)` | [?](requirements/REQ-035-inspiracion-muro-tipo-pinterest-con-foto/PLAN.md) |  |
| [REQ-036](requirements/REQ-036-customer-journey-redesign-of-public-land/SPEC.md) | Customer Journey redesign of public landing, sign-in and sign-up | `done` | — |  |
| [REQ-037](requirements/REQ-037-organic-balloon-count-body-plus-organic/SPEC.md) | Organic balloon count: body plus organic additions by tie unit | `ready` | [approved](requirements/REQ-037-organic-balloon-count-body-plus-organic/PLAN.md) |  |
| [REQ-038](requirements/REQ-038-legacy-code-and-test-quality-sanitation/SPEC.md) | Legacy code and test-quality sanitation after P-408 | `in-progress` | — |  |
| [REQ-039](requirements/REQ-039-inspiracion-starts-empty-upload-and-impo/SPEC.md) | Inspiracion starts empty: upload and import, then the new Free gallery and idea view live | `in-progress` | [in-progress](requirements/REQ-039-inspiracion-starts-empty-upload-and-impo/PLAN.md) |  |
| [REQ-040](requirements/REQ-040-training-audit-shows-the-ring-points-and/SPEC.md) | Training audit shows the ring points and lets the auditor correct them | `in-progress` | — |  |
| [REQ-041](requirements/REQ-041-validation-cycle-speed-ci-and-local-vali/SPEC.md) | Validation cycle speed: CI and local validation levels | `in-progress` | [?](requirements/REQ-041-validation-cycle-speed-ci-and-local-vali/PLAN.md) |  |

## Top pending (urgency, then complexity)

- P-187 · REQ-020 production advisor never offers Happia packages: migration `002_catalogue.sql` (ta · high/S
- P-217 · [fix e58be0423 browser-verified 2026-11-02, session 3ad3bcd4; close after the cut] /3d loo · high/S
- P-226 · [closed 2026-11-09: rotated with an overlap window; Vercel production uses the new key, th · high/S
- P-228 · Chat tags and picker on real devices: phone keyboards (Gboard composition, autocorrect), i · high/S
- P-240 · Check the six birthday templates in production with a signed-in session (`davidt@sempertex · high/S
- P-309 · GitHub Actions never starts: all 88 runs since 2026-11-08 end `startup_failure` on every b · high/S
- P-315 · fal.ai balance exhausted (403 «Exhausted balance», 2026-11-10 ~23:15): FLUX down in produc · high/S

## Recent decisions

- D-188 — 2026-12-04 · Remote CI: only GitHub stays off; the advin CI is allowed (clarifies D-176)
- D-187 — 2026-12-04 · REQ-041 phase 2 split; P3/P4 optimisations discarded with evidence
- D-186 — 2026-12-04 · advin CI without GitHub, informational, resource-capped
- D-185 — 2026-12-03 · Parallel lanes and validation levels; cold means fresh per run
- D-184 — 2026-12-03 · Sanitation second pass pushed to production

## Artifacts

- [council-report-20261127-164329](artifacts/council-report-20261127-164329.html)
- [diagram-frontend](artifacts/diagram-frontend.html)
- [diagram-server](artifacts/diagram-server.html)
- [diagram-system](artifacts/diagram-system.html)

## Timeline

- **2026-12** — [month summary](2026-12/MONTH.md)
  - [W1](2026-12/W1/WEEK.md): [04](2026-12/W1/2026-12-04.md), [03](2026-12/W1/2026-12-03.md), [02](2026-12/W1/2026-12-02.md), [01](2026-12/W1/2026-12-01.md)
- **2026-11** — [month summary](2026-11/MONTH.md)
  - [W6](2026-11/W6/WEEK.md): [30](2026-11/W6/2026-11-30.md)
  - [W5](2026-11/W5/WEEK.md): [29](2026-11/W5/2026-11-29.md), [28](2026-11/W5/2026-11-28.md), [27](2026-11/W5/2026-11-27.md), [26](2026-11/W5/2026-11-26.md), [25](2026-11/W5/2026-11-25.md), [24](2026-11/W5/2026-11-24.md), [23](2026-11/W5/2026-11-23.md)
  - [W4](2026-11/W4/WEEK.md): [21](2026-11/W4/2026-11-21.md), [20](2026-11/W4/2026-11-20.md), [19](2026-11/W4/2026-11-19.md), [18](2026-11/W4/2026-11-18.md), [17](2026-11/W4/2026-11-17.md)
  - [W3](2026-11/W3/WEEK.md): [13](2026-11/W3/2026-11-13.md), [12](2026-11/W3/2026-11-12.md), [11](2026-11/W3/2026-11-11.md), [10](2026-11/W3/2026-11-10.md), [09](2026-11/W3/2026-11-09.md)
  - [W2](2026-11/W2/WEEK.md): [08](2026-11/W2/2026-11-08.md), [07](2026-11/W2/2026-11-07.md), [06](2026-11/W2/2026-11-06.md), [05](2026-11/W2/2026-11-05.md), [04](2026-11/W2/2026-11-04.md), [03](2026-11/W2/2026-11-03.md), [02](2026-11/W2/2026-11-02.md)
  - [W1](2026-11/W1/WEEK.md): [01](2026-11/W1/2026-11-01.md)
- **2026-10** — [month summary](2026-10/MONTH.md)
  - [W5](2026-10/W5/WEEK.md): [31](2026-10/W5/2026-10-31.md), [30](2026-10/W5/2026-10-30.md), [29](2026-10/W5/2026-10-29.md), [28](2026-10/W5/2026-10-28.md), [27](2026-10/W5/2026-10-27.md), [26](2026-10/W5/2026-10-26.md)
  - [W4](2026-10/W4/WEEK.md): [23](2026-10/W4/2026-10-23.md), [22](2026-10/W4/2026-10-22.md), [21](2026-10/W4/2026-10-21.md), [20](2026-10/W4/2026-10-20.md), [19](2026-10/W4/2026-10-19.md)
  - [W3](2026-10/W3/WEEK.md): [18](2026-10/W3/2026-10-18.md), [16](2026-10/W3/2026-10-16.md), [15](2026-10/W3/2026-10-15.md), [14](2026-10/W3/2026-10-14.md), [13](2026-10/W3/2026-10-13.md)
  - [W2](2026-10/W2/WEEK.md): [11](2026-10/W2/2026-10-11.md), [10](2026-10/W2/2026-10-10.md), [09](2026-10/W2/2026-10-09.md), [08](2026-10/W2/2026-10-08.md)
