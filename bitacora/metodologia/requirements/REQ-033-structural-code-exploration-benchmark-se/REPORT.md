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
