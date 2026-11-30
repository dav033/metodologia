#!/usr/bin/env python3
"""Deterministic context pack (REQ-034 variant E): no model calls, only rg + regex over the repository.

From the task text it takes explicit identifiers/paths (backticked, snake_case, camelCase, CONSTANTS, file paths)
and the content words; it finds definitions and references with ripgrep, attaches the enclosing symbol of each hit,
ranks files by evidence, and renders `path:line  [enclosing] code` lines until the token budget (≈ 4 chars/token,
an estimate) is used. Every line is copied from the repository; nothing is summarized.

  python evals/explore/context_pack.py <repo> <budget_tokens> "<question>"
"""
from __future__ import annotations

import functools
import operator
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

EXCLUDE = ["!node_modules", "!.git", "!bitacora", "!.codegraph", "!.serena", "!dist", "!build", "!*.min.*",
           "!package-lock.json", "!*.lock", "!*.svg", "!*.map", "!public", "!evals/results"]
STOP = {"para", "porque", "donde", "cuando", "cuales", "sobre", "entre", "desde", "hasta", "este", "esta", "estos", "estas", "como", "cada", "todas", "todos", "other", "which", "where", "there", "their", "about", "qué", "cómo", "dónde", "cuál", "cuáles", "quién", "quiénes", "explica", "describe", "lista", "indica", "brevemente", "completo", "completa", "pasa", "queda", "quedan", "llama", "llaman", "función", "funciones", "archivo", "archivos", "línea", "líneas", "repositorio", "proyecto", "cambio", "cambia", "cambian", "afectadas", "afectados", "rutas", "ruta", "petición", "peticiones", "alguna", "algún", "mayor", "menor", "orden", "hace", "hacen", "tiene", "tienen", "están", "está", "usado", "usan", "entorno", "entornos", "dentro", "fuera", "través", "parece", "relacionada"}
IDENT = re.compile(r"`([^`]+)`|\b([A-Za-z_][A-Za-z0-9_]*(?:_[A-Za-z0-9_]+|[a-z][A-Z][A-Za-z0-9]*)+)\b|\b([A-Z][A-Z0-9_]{3,})\b")
PATH = re.compile(r"\b[\w./-]+\.(?:py|ts|tsx|js|json|md|toml|ya?ml)\b|\b(?:src|skill|evals|scripts)/[\w./-]+")
DEF = re.compile(r"^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?(?:def|class|function|interface|type|const|let|var)\s+"
                 r"([A-Za-z_$][\w$]*)")


def rg(repo: Path, *args: str) -> list[str]:
    cmd = ["rg", "--no-heading", "-n", "--max-columns", "220", "--max-filesize", "300K",
           "-g", "*.{py,ts,tsx,js,mjs,cjs,sh,toml,yml,yaml}", *functools.reduce(operator.iadd, (["-g", g] for g in EXCLUDE), []), *args, "."]
    res = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, timeout=30, check=False, stdin=subprocess.DEVNULL)
    return res.stdout.splitlines()


def terms(question: str) -> tuple[list[str], list[str], list[str]]:
    idents, paths = [], PATH.findall(question)
    for a, b, c in IDENT.findall(question):
        for t in (a, b, c):
            t = t.strip().rstrip("()")
            if t and not PATH.fullmatch(t) and re.fullmatch(r"[\w.$]+", t):
                idents.append(t.split(".")[-1])
    words = [w.lower() for w in re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]{5,}", question)]
    words = [w for w in dict.fromkeys(words) if w not in STOP and w not in {i.lower() for i in idents}]
    return list(dict.fromkeys(idents)), list(dict.fromkeys(paths)), words


def enclosing(repo: Path, rel: str, line: int, cache: dict) -> str:
    if rel not in cache:
        try:
            cache[rel] = (repo / rel).read_text(errors="replace").splitlines()
        except OSError:
            cache[rel] = []
    for i in range(min(line, len(cache[rel])) - 1, -1, -1):
        m = DEF.match(cache[rel][i])
        if m and (i == line - 1 or not cache[rel][i].startswith((" ", "\t")) or "def " in cache[rel][i]):
            return m.group(1)
    return ""


def build(repo: Path, budget: int, question: str) -> str:
    idents, paths, words = terms(question)
    hits: dict[tuple[str, int], tuple[str, float, str]] = {}  # (file, line) -> (code, score, why)
    file_score: Counter = Counter()

    def add(line: str, score: float, why: str) -> None:
        m = re.match(r"([^:]+):(\d+):(.*)", line)
        if not m:
            return
        key = (m.group(1), int(m.group(2)))
        if re.search(r"(^|/)(tests?|__tests__|vendor|fixtures)/|\.(test|spec)\.|/test-", key[0]):
            score *= 0.2  # tests and vendored code rarely answer "where/what": keep them, ranked last
        if key not in hits or hits[key][1] < score:
            hits[key] = (m.group(3).strip(), score, why)
        file_score[m.group(1)] += score

    # Content words → identifiers in the code that contain them (e.g. "durable" → topeDurable). Ranked by how many
    # different question words an identifier covers, then by frequency.
    found: Counter = Counter()
    cover: dict[str, set] = defaultdict(set)
    for w in words[:8]:
        stem = w.removesuffix("s")
        for line in rg(repo, "-o", "-i", "-w", rf"[A-Za-z_]*{re.escape(stem[:7])}[A-Za-z0-9_]*"):
            ident = line.rsplit(":", 1)[-1]
            if len(ident) > 4 and ident.lower() != stem[:7]:
                found[ident] += 1
                cover[ident].add(w)
    derived = sorted(found, key=lambda i: (-len(cover[i]), -found[i]))[:6]
    for ident in list(dict.fromkeys(idents + derived))[:12]:
        weight = 3.0 if ident in idents else 1.5
        for line in rg(repo, "-w", rf"(def|class|function|const|let|var|interface|type)\s+{re.escape(ident)}")[:4]:
            add(line, weight * 2, f"def {ident}")
        for line in rg(repo, "-w", re.escape(ident))[:25]:
            add(line, weight, f"ref {ident}")
    for p in paths:
        for f in subprocess.run(["rg", "--files", "-g", f"*{Path(p).name}"], cwd=repo, capture_output=True, text=True,
                                check=False).stdout.split()[:3]:
            file_score[f] += 5
    cache: dict = {}
    by_file: dict[str, list] = defaultdict(list)
    for (f, n), (code, score, why) in hits.items():
        by_file[f].append((n, code, score, why))
    out, used = [f"# Contexto precalculado (rg determinista; presupuesto ≈{budget} tokens; puede estar incompleto)"], 0
    limit = budget * 4
    for f in sorted(by_file, key=lambda x: -file_score[x]):
        rows = sorted(by_file[f], key=lambda r: (-r[2], r[0]))[:8]
        block = [f"{f}"] + [f"  {n}  [{enclosing(repo, f, n, cache) or '-'}] {code[:150]}"
                             for n, code, _, _ in sorted(rows)]
        size = sum(len(x) + 1 for x in block)
        if used + size > limit:
            room = limit - used
            if room > 200:
                keep = [block[0]] + [x for x in block[1:] if (room := room - len(x) - 1) > 0]
                out += keep
            break
        out += block
        used += size
    return "\n".join(out)


if __name__ == "__main__":
    print(build(Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3]))
