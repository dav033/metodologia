#!/usr/bin/env python3
"""REQ-034 paired comparison of each variant against baseline A of the same batch, model, task and run.

total tokens = cumulative input (Σ per-call context) + output, observed. time = wall seconds of the session plus
preparation (context pack). Ratios are per pair (variant / A); medians with a bootstrap 90 % interval over pairs.
accuracy = judge score (correct 1, partial .5) and fact coverage (regex on each reference's key facts).

  python evals/explore/compare.py evals/results/lean-REQ-034-pilot
"""
from __future__ import annotations

import json
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze import run_metrics

FACTS = {
    "m1-project-resolution": [r"resolve_project", r"bt_core", r"BITACORA_PROJECT", r"sessions\.json|binding|_load_bindings",
                              r"\bHQ\b|in_hq|hq_project", r"repos\.json|project_for_path", r"\.bitacora", r"remote|origin",
                              r"hook_start", r"hook_stop"],
    "m2-repos-discover-impact": [r"install\.py", r"dirty_since_log", r"\bmissing\b", r"clone_missing", r"reindex",
                                 r"save_migrated", r"workdir", r"project_index", r"global_index", r"_commits", r"describe",
                                 r"_scan_for|scan", r"_remember|paths\.json"],
    "p1-durable-caps": [r"fotos_hora", r"costeo_idea_hora", r"escena_ia_hora", r"escena_ia_similitud_hora",
                        r"imagenes_navegador", r"memoria|memory", r"1[\._ ]?500|1,5 ?s|1\.5 ?s", r"30[\._ ]?000|30 ?s",
                        r"300[\._ ]?000|5 ?min", r"DATABASE_URL", r"TOPES_DURABLES", r"42P01"],
    "p2-photo-cap-impact": [r"\b30\b", r"foto-realista", r"render-3d-imagen", r"guiada/motor/imagen", r"modulos-render",
                            r"generador-flux|generarRenderFlux", r"fabrica|servicioRenders", r"editar"],
    "m3-secret-scan": [r"scan_staged", r"bt_secrets", r"gitleaks", r"--redact", r"bt_vcs|_commit_locked", r"reset",
                       r"secret-alert\.txt", r"hook_start|SessionStart", r"hook_stop|Stop", r"block",
                       r"no est[aá] instalado|missing|skip|omit|limpio|clean"],
    "p3-auth-barrier": [r"proxy\.ts", r"APP_PASSWORD", r"sha256|sessionToken", r"DEV_REQUIRE_LOGIN|loginOmitidoEnDesarrollo",
                        r"503|AUTH_NOT_CONFIGURED", r"auth-config", r"matcher", r"api/login", r"happie", r"shopify",
                        r"CRON_SECRET", r"isAuthenticatedRequest", r"isSameOriginRequest|Origin"],
}
SCORE = {"correct": 1.0, "partial": 0.5}


def ci(values: list[float], reps: int = 2000) -> tuple[float, float]:
    if len(values) < 2:
        return (values[0], values[0]) if values else (0.0, 0.0)
    rng = random.Random(7)
    meds = sorted(statistics.median(rng.choices(values, k=len(values))) for _ in range(reps))
    return meds[int(0.05 * reps)], meds[int(0.95 * reps)]


def main() -> None:
    out = Path(sys.argv[1])
    rows = [json.loads(x) for x in (out / "results.jsonl").read_text().splitlines() if x.strip()]
    for r in rows:
        m = run_metrics(out / "streams" / f"{r['cell']}.jsonl")
        r["total"] = m["cum_input"] + m["output"]
        r["calls"], r["fixed"], r["peak"] = m["calls"], m["fixed_ctx"], m["peak_ctx"]
        r["time"] = r["seconds"] + r.get("prep_s", 0)
        r["judge"] = SCORE.get((r["verdict"] or {}).get("grade"), 0.0)
        pats = FACTS.get(r["case"], [])
        r["facts"] = sum(bool(re.search(p, r["answer"], re.IGNORECASE)) for p in pats) / len(pats) if pats else 0.0
    base = {(r["model"], r["case"], r["run"]): r for r in rows if r["variant"] == "A-builtin"}
    groups = defaultdict(list)
    for r in rows:
        groups[(r["model"], r["variant"])].append(r)
    lines = [("| model | variant | n | judge acc | facts | Δacc (judge, pts) | tokens/run (med) | Δ tokens [90% CI] | "
             "Δ time [90% CI] | calls | fixed ctx | cost | cost/correct | tokens/correct | s/correct |"),
             "|" + "---|" * 15]
    per_task = ["", "Per task (median Δ tokens / Δ time vs A, judge acc variant vs A):", ""]
    for (model, variant), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1] != "A-builtin", kv[0][1])):
        pairs = [(r, base[(r["model"], r["case"], r["run"])]) for r in rs if (r["model"], r["case"], r["run"]) in base]
        dt = [r["total"] / a["total"] - 1 for r, a in pairs]
        dtime = [r["time"] / a["time"] - 1 for r, a in pairs]
        acc = statistics.mean(r["judge"] for r in rs)
        acc_a = statistics.mean(a["judge"] for _, a in pairs) if pairs else acc
        correct = sum(r["judge"] for r in rs) or float("nan")
        lo, hi = ci(dt)
        tlo, thi = ci(dtime)
        lines.append(
            f"| {model} | {variant} | {len(rs)} | {acc:.0%} | {statistics.mean(r['facts'] for r in rs):.0%} | "
            f"{(acc - acc_a) * 100:+.0f} | {statistics.median(r['total'] for r in rs):,.0f} | "
            f"{statistics.median(dt):+.0%} [{lo:+.0%}, {hi:+.0%}] | {statistics.median(dtime):+.0%} [{tlo:+.0%}, {thi:+.0%}] | "
            f"{statistics.median(r['calls'] for r in rs):.0f} | {statistics.median(r['fixed'] for r in rs):,.0f} | "
            f"{sum(r['cost'] for r in rs):.3f} | {sum(r['cost'] for r in rs) / correct:.4f} | "
            f"{sum(r['total'] for r in rs) / correct:,.0f} | {sum(r['time'] for r in rs) / correct:.0f} |")
        if variant != "A-builtin":
            tasks = defaultdict(list)
            for r, a in pairs:
                tasks[r["case"]].append((r["total"] / a["total"] - 1, r["time"] / a["time"] - 1, r["judge"], a["judge"]))
            per_task.append(f"- {model} {variant}: " + "; ".join(
                f"{c[:12]} {statistics.median(x[0] for x in v):+.0%}/{statistics.median(x[1] for x in v):+.0%} "
                f"acc {statistics.mean(x[2] for x in v):.0%} vs {statistics.mean(x[3] for x in v):.0%}"
                for c, v in sorted(tasks.items())))
    text = "\n".join(lines + per_task)
    (out / "compare.md").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
