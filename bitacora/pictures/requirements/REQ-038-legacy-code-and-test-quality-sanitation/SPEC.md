---
id: REQ-038
status: in-progress
created: 2026-12-03
track: standard
---
# REQ-038 — Legacy code and test-quality sanitation after P-408

## Problem & goal
P-408 (engine migration) closed at `d98f5fd3a` (tag `checkpoint-p408-cierre-20261203`). Before the user-story phase the
owner wants an aggressive but evidence-based cleanup: remove unneeded code and tests, find out what the ~2,900 engine
tests really guarantee, and prove with experiments that guarantees are kept or improved. Mandate pasted by the owner
on 2026-12-03 (session dbe5a4fe) is the approved scope; it authorises acting, not only recommending.

**Success looks like:** high-confidence dead/legacy code removed with a per-group ledger; main test families evaluated;
a frozen semantic mutation set run against the original and the sanitised suite with equal-or-better detection; the 17
quarantines individually resolved or classified; `probar-local.sh --completo` green on the final candidate; before/after
report; sanitation checkpoint tag; handoff for the user-story phase.

## Scope (in)
- Lane A: dead code and legacy across the whole repo (Knip, Vulture, jscpd + own analysis); classes DEAD, LEGACY,
  DUPLICATE, COMPAT, FUTURE, DYNAMIC, REQUIRED, UNKNOWN; delete DEAD/LEGACY, consolidate DUPLICATE, never UNKNOWN.
- Lane B: semantic audit of tests (census, smells, families, historical regressions) and changes.
- Lane C: mutation testing (StrykerJS pilot, frozen semantic mutation set, historical regressions, reusable harness).
- Lane D: the 17 quarantined tests one by one.
- Integrator: baseline and final measurements, tools evaluation summary, research digest, integration and validation.

## Out of scope
Another migration or industrialisation phase; mass architectural refactors; push/deploy; paid services.

## Requirements
- R1. A test is removed only with a declared, verifiable reason (`scripts/calidad-motor/datos/pruebas-retiradas.json`,
  enforced by `motor:no-relajar`); never because it is slow, red, quarantined or hard to maintain.
- R2. Code deletions keep the behaviour references identical; no references/goldens/snapshots are re-recorded to accept
  a change.
- R3. The same frozen mutation set is evaluated before and after; it is never edited after its first run.
- R4. Every deletion batch states what, why, evidence, guarantee kept, risk, checks run.

## Constraints
Single integrator (this session, `~/.local/state/pictures-integrador` = dbe5a4fe); local main only; no push/deploy;
remote main freeze kept; quotas via `globalusage -f`; ≤ 2 Claude lanes per account; Codex for long work, gpt-6.2-sol
max, never astra; independent worktrees; full validations one at a time; no extra spend.

## Coverage
| Topic | State |
|---|---|
| Goal & problem | Covered (owner mandate 2026-12-03) |
| Scope | Covered |
| Acceptance | Covered (§14–16 of the mandate) |
