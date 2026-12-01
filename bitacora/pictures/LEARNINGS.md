# Learnings

## Confirmed

_None._

## Candidates

- **L-001 · pitfall** A pending item written from a test's assumption (P-042 'undo') can describe a feature that does not exist in the UI: check for the consumer before planning files, and decide the entry point instead of escalating on tier alone.
  - 2026-10-13T15:24:46.148088-05:00 · REQ-016/T1: REQ-016 T1: no undo existed in the guided UI; the haiku attempt escalated, the standard attempt designed «Deshacer» (D-045) in one session

- **L-002 · pitfall** Global colour-card priority can change after a partial replacement, so last-order replay must preserve resolution for originally selected untouched pieces as well as changed pieces.
  - 2026-10-13T18:32:27.705325-05:00 · REQ-016/M2-audit: REQ-016 M2 audit regression test-ultima-orden-color-replay-selection.ts fails: identical rosado to rojo reflex order first replaces 009, then untouched 011; independent antagonist confirms P-082.

- **L-003 · pitfall** Colour replay regressions must thread returned signed history; a green unknown-history property test can miss drift caused by removing exact-card colours on other selected pieces.
  - 2026-10-13T18:51:37.389893-05:00 · REQ-016/M2-audit: REQ-016 M2: old gate passed while P-082 changed 011 to 915; fb872bce registers the failing reproduction and adds returned-history property coverage, seed 20261009/40 green.

- **L-004 · pitfall** Scripts that run git checkout/bisect must use set -euo pipefail, create their throwaway worktree under flock, and assert git rev-parse --show-toplevel equals that worktree before any checkout; parallel git worktree add can fail silently and leave the script in the working tree.
  - 2026-11-30T21:28:59.040436-05:00 · session 2b1396b0: 2026-11-30 phase-0 bisect: parallel worktree adds failed, bisect ran in feat/motor-fase0 (cache keyed by its HEAD 0ff0519aa); saved only because uncommitted changes made checkouts abort; results invalid, rerun hardened.

- **L-005 · tooling** tsx --test fails with a socket error when TMPDIR is long: its IPC pipe path must stay under the 108-char Unix socket limit; keep the system TMPDIR for tsx runs.
  - 2026-11-30T21:29:03.897419-05:00 · session 2b1396b0: 2026-11-30: tsx-1000/<pid>.pipe under the session scratchpad TMPDIR → every test run aborted (exit 125 in bisect).

## Rejected

_None._
