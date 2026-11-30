---
id: REQ-036
status: done
created: 2026-11-30
track: quick
---
# REQ-036 — Customer Journey redesign of public landing, sign-in and sign-up

## Problem & goal
Owner request (2026-11-30): remove the existing landing, sign-in and sign-up designs and implement the ones in
`~/dev/pictures-infra/customer-journey-landing/maqueta-aprobada.html`. Login and sign-up must be there.

## Requirements
- R1. Public and access pages follow the mockup; the design-preview bar is not shipped.
- R2. Real behaviour stays: DB plan catalogue and checkout, authentication, e-mail code, recovery, Google rules, ES/EN.
- R3. Sign-in and sign-up are visible in the header at every width (the mockup hides them on phones).
- R4. The mockup's usage limits are not published: it labels them a proposal and the catalogue defines none.
- R5. Sample figures stay labelled as examples.

## Out of scope
Signed-in tools and account pages, e-mail templates, social cards (`og-*.jpg`), WhatsApp greeting text.

## Verification
Branch `feat/landing-acceso`, commit `5c36b4e97`. Screenshots and walk scripts in
`~/dev/pictures-infra/customer-journey-landing/`.

Published 2026-11-30: `main` 5c36b4e97 (previous 021c6bd02), owner approved after review on :3030.
