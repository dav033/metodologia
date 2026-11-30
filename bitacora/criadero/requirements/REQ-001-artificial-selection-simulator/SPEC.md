---
id: REQ-001
status: ready
created: 2026-11-28
track: standard
---
# REQ-001 — Artificial selection simulator

## Problem & goal
A playful sandbox where the owner breeds invented creatures and sees how selection changes a population over
generations, with credible genetics. Working name: `criadero`.

**Success looks like:** in a few generations of hand picking, offspring visibly drift toward what was picked; a
long automatic run shows the trait shift, the variance loss and the cost of inbreeding in charts.

## Users / actors / stakeholders
- The owner, as the breeder.

## Scope (in)
- US-1 (Must): 2D animated organic creatures drawn entirely from their genes (body, eyes, legs, antennae, tail, color, pattern).
- US-2 (Must): manual breeding — pick parents, produce the next generation.
- US-3 (Must): automatic breeder — choose trait goals and selection intensity, run many generations, pause at any time.
- US-4 (Must): intermediate genetics — diploid, sexual reproduction, dominance, polygenic traits, adjustable mutation, inbreeding with effects.
- US-5 (Must): science view — creature genotype inspector; charts of trait mean/spread, allele frequencies and mean inbreeding.
- US-6 (Must): game-like UI in Spanish.

## Out of scope
- For v1, decided as we go: family tree view, save/export, separate breeding lines, trait trade-offs.
- Linkage, chromosomes with recombination, epistasis (advanced genetics).
- Physics/locomotion evolution, backend, accounts, deploy, git remote.

## Requirements
- R1. When offspring are produced, the system shall give each locus one random allele from each parent, then apply mutation at the configured rate.
- R2. The system shall express discrete traits through dominance and continuous traits as the sum of several loci.
- R3. The system shall compute each creature's inbreeding coefficient from its pedigree; hidden harmful recessive alleles shall reduce fertility or viability when homozygous.
- R4. If the chosen parents lack a female or a male, the system shall refuse to breed and say why.
- R5. While the automatic breeder runs, the system shall keep the UI responsive and allow pausing between generations.
- R6. If a population cannot reproduce (extinction), the system shall say so and offer a new game.
- R7. Given the same seed and the same actions, the system shall produce the same population.

## UI / design contract
- UI scope / users: single screen game, desktop browser, the owner.
- Visual direction: own game UI, not `@bitacora/ui`. Proposed (confirmed by plan approval): a full-screen living
  habitat at night where creatures wander; creatures are dragged or clicked into a nest to breed; chunky rounded
  HUD panels; Catppuccin Mocha tones with mauve accent; science view as a "lab notebook" drawer.
- Accessibility or interaction constraints: Spanish copy; everything reachable with a mouse; sex shown by symbol, not color alone.

## Edge cases & errors
- No valid parents, one sex only, all offspring non-viable, mutation rate at 0 or maximum, very long auto runs (bounded history).

## Constraints
TypeScript strict, Vite, Canvas 2D, Vitest, no runtime dependencies unless needed. New local repo `~/dev/criadero`, no remote. Code in English.

## Priorities & phases
Genetics core, then creatures on screen, manual loop, auto breeder, science view.

## Timeline & dependencies
- None.

## Assumptions
- Two sexes (female/male): more credible than hermaphrodites.
- Population of about 16-24 creatures per generation, non-overlapping generations: fits on screen.
- Loci assort independently (linkage is advanced genetics).
- No persistence in v1: reloading starts over (the seed can be re-entered).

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
| UI / design direction | Partial (confirmed with plan approval) |
| Priorities & phases | Clear |
| Timeline | Clear (n/a) |

## Clarifications
### Round 1 — 2026-11-28
- Creatures → visual creatures. Selection → manual and automatic. Focus → sandbox with science. Platform → web.
### Round 2 — 2026-11-28
- Style → organic bugs. Genetics → intermediate. Extras → "go as we go". UI → completely different, game-like; no component pool.
