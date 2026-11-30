---
id: REQ-001
status: done
created: 2026-11-26
track: standard
---
# REQ-001 — WhatsApp assistant rework: cart helper, counter off

<!-- status: clarifying → ready → planned → in-progress → done | dropped -->

## Problem & goal
The WhatsApp assistant (Violeta, `services/telegram-globos`) led with a balloon counter. The owner wants the counter paused and a cart helper as the entry point: the customer says what they need («ocupo no sé cuántos rojos»), the assistant recognises the likely Fashion red, shows the other reds, and everything is backed by pictures.

**Success looks like:** counter not offered anywhere; welcome and menu lead with «Ayúdame con mi carrito»; a colour family request shows a numbered card of its tones plus the product photo on choice; «no sé cuántos» asks packs first.

## Users / actors / stakeholders
-

## Scope (in)
<!-- User stories, ranked. Each one independently valuable and testable.
### US-1 (P1, Must) — <title>
As a <actor>, I want <capability> so that <benefit>.
**Acceptance:**
- Given <context>, when <action>, then <result>.
-->

## Out of scope
- Real store photos for every tone (the card uses generated swatches); changes to the sketch or the calculator.

## Requirements
- R1. While `WHATSAPP_CONTADOR_HABILITADO` is not `1`, the bot shall not offer, start or promise balloon counting (menu, help, text, photo, model).
- R2. The welcome and menu shall lead with «Ayúdame con mi carrito».
- R3. When a colour family is requested, the bot shall send a numbered card with up to five tones (plain Fashion first) and the list, then the chosen product's photo.
- R4. When the customer says they do not know the quantity, the bot shall keep the colour and ask 2/5/10 packs before the tones.
<!-- EARS style, numbered so tests/plan can cite them:
- R1. When <trigger>, the system shall <response>.
- R2. If <unwanted condition>, then the system shall <response>.
- R3. While <state>, the system shall <response>.
For business processes, "the system" can be a role or the process ("the approver shall…"). -->

## UI / design contract (optional)
<!-- Include when the requirement contains user-facing UI. Record users, supported flows/views, existing design
system or visual direction and any meaningful accessibility constraints. The plan defines UI subplans; Designer
authors a versioned contract and the owner approves each version before UI implementation. -->
- UI scope / users:
- Visual direction / existing system:
- Accessibility or interaction constraints:

## Edge cases & errors
-

## Constraints
_Tech, integrations, data, security/privacy, compliance, budget, people._

## UI / design contract
_If scope includes a UI subplan: identify its users and primary task, visual direction, existing design system or
brand constraints, supported states/breakpoints, and accessibility requirements. Planner assigns a versioned
contract to Designer; the owner approves each version before UI implementation. Omit or mark not applicable when
there is no UI subplan._

## Priorities & phases
_MoSCoW + what is MVP vs later._

## Timeline & dependencies
-

## Assumptions
_Best guesses taken instead of asking, with why. Revisit if they turn out wrong._

## Coverage
| Topic | State |
|---|---|
| Goal & problem | Missing |
| Users / actors | Missing |
| Scope | Missing |
| Out of scope | Missing |
| Flows & behavior | Missing |
| Edge cases | Missing |
| Acceptance criteria | Missing |
| Constraints | Missing |
| UI / design direction | Missing |
| Priorities & phases | Missing |
| Timeline | Missing |

## Clarifications
<!-- ### Round N — YYYY-MM-DD
- Q: … → A: … -->
