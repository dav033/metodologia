# REQ-033 — Exploration benchmark results (2026-11-30)

72 read-only sessions: 4 questions (m1 project resolution, m2 `repos(discover)` impact — Metodología @58d8e809f;
p1 durable spending caps, p2 `TOPE_FOTOS_POR_HORA` impact — Pictures @5f9104980) × 3 variants × 3 model settings × 2.
A = built-in tools (Grep/Glob/Read/Bash with rg, ast-grep installed); B = A + Serena v2.1.0 (LSP);
C = A + CodeGraph 1.6.2 (tree-sitter graph). Raw data: `~/dev/metodologia/evals/results/explore-REQ-033/`
(results.jsonl, streams/, summary.md). Runner: `evals/bench_explore.py`.

| model | variant | judge acc. | eye-checked acc. | median context tok | Δ vs A | median tool-result chars | median calls | median s | cost USD |
|---|---|---|---|---|---|---|---|---|---|
| sonnet-medium | A | 69% | 100% | 207,063 | — | 46,995 | 4 | 29 | 1.92 |
| sonnet-medium | B Serena | 75% | 100% | 216,397 | +5% | 42,304 | 6 | 36 | 1.92 |
| sonnet-medium | C CodeGraph | 62% | 100% | 221,793 | +7% | 79,047 | 4 | 28 | 2.20 |
| haiku | A | 56% | 100% | 202,668 | — | 33,724 | 6 | 30 | 0.09 |
| haiku | B Serena | 56% | 94% | 256,532 | +27% | 27,978 | 7 | 28 | 0.09 |
| haiku | C CodeGraph | 69% | 94% | 272,195 | +34% | 61,064 | 6 | 28 | 0.11 |
| sonnet-high | A | 75% | 100% | 225,346 | — | 51,248 | 5 | 32 | 1.91 |
| sonnet-high | B Serena | 75% | 100% | 235,052 | +4% | 47,520 | 6 | 44 | 2.02 |
| sonnet-high | C CodeGraph | 75% | 100% | 282,650 | +25% | 50,754 | 6 | 38 | 2.26 |

Eye check: every non-"correct" judge grade was read. The Haiku judge penalized true extra detail (real cap values
30/300/60/6, the HQ rule worded as "cwd inside the bitácora root"). Real misses: 2 Haiku runs left out
`/api/modulos-render` in p2 (the indirect chain fabrica → generador-flux) — one with Serena, one with CodeGraph.
"Eye-checked acc." counts those as 0.5. Fact coverage (regex on the reference's key facts) agrees: 90–100 % everywhere.

Tool use: CodeGraph was called in 24/24 C runs; Serena in only 3/24 B runs (agents preferred rg); ast-grep 0/72.

## Verdict (rule R7: ≥ baseline accuracy and ≥ 25 % fewer median context tokens)
- No variant wins for any model. B and C never reduce context; C costs +7 % to +34 %, B +4 % to +27 %.
- Built-in exploration already answers these questions correctly with Sonnet (100 % eye-checked) in ~30 s and ~4 calls.
- Consistent with the 2026-10-08 CodeGraph measurement on maros-nest (neutral accuracy, +20–60 % tokens).
- Why: loading an MCP server adds fixed prompt cost every turn; graph/LSP outputs are not smaller than targeted
  rg + partial reads; the questions that need relation-chasing were solved by rg just as well.

## Caveats
- 4 questions, 2 runs per cell: medians are noisy (± ~10 %); a 25 % effect would still show.
- Single-agent sessions. The parallel case (N agents re-exploring the same code) is not measured: a shared,
  pre-computed answer could still pay off there, but not via these MCP servers as-is.
- 1 of 72 sessions was hit by the machine-wide Stop hook (D-302) and was re-run; 10 re-runs used claude-luis,
  6 claude-work (owner request).

## Accuracy: how it is computed (definitive)
- Unit = one session answer. Per model × variant n = 8 = 4 tasks × 2 runs; the same 4 tasks and pinned snapshots in
  every variant (paired). Score: correct = 1, partial = 0.5, wrong = 0; accuracy = mean score. No infra failures,
  no excluded runs. "Judge acc." = Haiku judge; "eye-checked acc." = coordinator read of every non-correct grade.
- Status: definitive for these 4 tasks; with n = 8 per cell one partial answer moves accuracy by 6 points, so
  differences under ~10 points are noise.
- Re-runs: 16 cells re-run after a Stop-hook scare; precise detection (user turn starting "Stop hook feedback")
  shows only 1 was really affected. Originals kept: `results.before-rerun.jsonl`, `streams-contaminated/`.

## Causal analysis of the overhead (2026-11-30, `evals/explore/analyze.py`, no model calls)
Observed per API call: input, cache read, cache write, output; per run: thinking tokens. "cum input" = Σ per-call
context (what is processed and billed as input, mostly cache reads) — not the context-window size (peak ctx).

1. **Fixed context dominates.** The 1st call already carries ~30k tokens (system prompt, tool definitions, managed
   SKILL.md, hook context, task). It is re-sent on every call: fixed × calls = **64–78 % of cum input** in every
   variant. Each extra API call costs ~30k+ input tokens.
2. **Incorporating the MCP is cheap; using it is not.** Fixed context: Serena +~200 tokens (it exposes only 2 tools,
   `initial_instructions` and `serena_repl`, in v2.1's REPL interface), CodeGraph +~2,080. Paired vs A, incorporation
   explains ~3–8 % of Serena's extra input and ~20–45 % of CodeGraph's; the rest is usage: a different path and, for
   Serena, one extra call.
3. **CodeGraph returns ~26.5k chars per `codegraph_explore`** regardless of `maxFiles` (its own cap), i.e. whole
   functions; its step tokens (~15–20k per run) replace only part of the Bash exploration (~11–18k remains).
4. **Agents explore through Bash, not Read**: `cd … && rg` (35), `cat` (28), `sed` (13) in the A runs; no duplicate
   calls; Read nearly unused. Tool results are ~20–35 % of cum input.
5. **Ceiling for output compaction (variant F), offline replay of the A runs' Bash outputs**: `rtk rg` −10 % on
   search output; capping reads at 120 lines −43 % on read output; overall ≈ −30 % of tool output ≈ **−9 % of cum
   input at best**, before any extra call it might trigger (+30k each).
6. **Shrinking the fixed context is the big lever** (single-call Haiku probes, observed): default 32,883 tokens;
   `--tools Bash Read Grep Glob` 18,875 (−43 %); `--tools Bash Read` 17,315; `--disable-slash-commands` alone 25,473.
   Expected effect on cum input ≈ −30 % with no change in how agents explore (they already use only these tools).
7. Cost view: most input is cache reads (0.1× price), so billed cost moves less than tokens; time tracks the number
   of API calls (~5–7 s each).
