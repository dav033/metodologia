NAME = algorithms. Deterministic retrieval mechanisms runnable locally without AI inference, and their trade-offs
(speed, memory, precision, recall, incremental update, robustness to edits/worktrees/branches): inverted indexes,
BM25/BM25F with code tokenization (camelCase/snake splitting), trigram indexes (zoekt, Google Code Search / Russ Cox),
suffix arrays, symbol indexes (ctags, LSIF/SCIP), AST/tree-sitter chunking, import/dependency graphs, call graphs,
PageRank-style ranking (Aider), personalized PageRank from query seeds, ranking fusion (RRF), query expansion from
identifiers, progressive retrieval (outline → symbol → body), lossless compression/deduplication of results
(e.g. showing only enclosing-symbol skeletons, collapsing repeated matches), result budgeting.
Also do a SMALL local measurement (no model calls): on ~/.cache/metodologia-bench/REQ-033/pictures (read-only;
copy to /tmp if you need to write an index) and ~/dev/metodologia, time `rg` cold/warm for typical identifier
queries vs an index you can build with tools already installed (check `which zoekt ctags universal-ctags ast-grep
tantivy`; do not install system packages; pip/uv into a /tmp venv is allowed for pure-python libs like rank_bm25,
tree-sitter wheels). Report repo sizes, rg latency, whether an index is even needed at this scale.
Conclude which mechanisms could cut agent *calls* (the dominant cost) rather than just bytes.
