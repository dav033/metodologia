#!/usr/bin/env python3
"""Offline replay of real Claude Code session transcripts (no model calls) to bound context-management ideas.

For each session it rebuilds the sequence of API calls (observed per-call usage) and the tool observations that
entered the context, then simulates — keeping the agent's behaviour FIXED, which is the main limitation:
  masking  keep the last M tool observations, replace older ones by a ~25-token placeholder (Observation Masking)
           · sliding: re-mask at every call  · batched: mask only when ≥ T maskable tokens have accumulated
  cache    billed-equivalent input with Claude prices relative to base input: cache read 0.1, 1 h cache write 2.0,
           uncached input 1.0. A changed token invalidates the cache from that position on (prefix caching).
  redundancy  Read of the same file with no Edit/Write/MultiEdit of it in between; identical Bash commands.
Token sizes of observations are estimated (chars × per-session tokens/char calibrated on observed context growth).
Sessions are split at compactions (context drop > 40 %).

  python evals/context/trace_replay.py <transcript.jsonl>... [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

PRICE = {"read": 0.1, "write": 2.0, "input": 1.0}
PLACEHOLDER = 25
IMAGE_CHARS = 1600 * 4  # ≈1,600 tokens per screenshot (estimate), expressed in chars before calibration


def ctx(u: dict) -> int:
    return int(u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0))


def load(path: Path) -> dict:
    calls, order = {}, []
    obs = []  # dicts: call index after which it appears, chars, kind, key
    reads, bash = {}, {}
    red = {"reread_n": 0, "reread_chars": 0, "bash_dup_n": 0, "bash_dup_chars": 0}
    pending = {}
    for line in path.read_text(errors="replace").splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        msg = e.get("message") if isinstance(e.get("message"), dict) else None
        if e.get("type") == "assistant" and msg and msg.get("usage"):
            if msg.get("id") not in calls:
                calls[msg["id"]] = msg["usage"]
                order.append(msg["id"])
            for c in msg.get("content") or []:
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    inp = c.get("input") or {}
                    pending[c.get("id")] = (c.get("name"), inp)
                    if c.get("name") in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
                        reads.pop(inp.get("file_path"), None)
        elif e.get("type") == "user" and msg and isinstance(msg.get("content"), list):
            for c in msg["content"]:
                if not (isinstance(c, dict) and c.get("type") == "tool_result"):
                    continue
                body = c.get("content")
                images = 0
                if isinstance(body, list):  # images are billed by size, not by base64 length: count them apart
                    images = sum(1 for b in body if isinstance(b, dict) and b.get("type") == "image")
                    text = "".join(b.get("text", "") for b in body if isinstance(b, dict) and b.get("type") == "text")
                else:
                    text = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
                name, inp = pending.get(c.get("tool_use_id"), ("?", {}))
                o = {"after": len(order) - 1, "chars": len(text) + images * IMAGE_CHARS, "name": name}
                obs.append(o)
                if name == "Read":
                    key = (inp.get("file_path"), inp.get("offset"), inp.get("limit"))
                    if key in reads:
                        red["reread_n"] += 1
                        red["reread_chars"] += len(text)
                    reads[key] = True
                    reads[inp.get("file_path")] = True
                elif name == "Bash":
                    cmd = inp.get("command", "")
                    if cmd in bash and bash[cmd] == text:
                        red["bash_dup_n"] += 1
                        red["bash_dup_chars"] += len(text)
                    bash[cmd] = text
    seq = [calls[i] for i in order]
    return {"seq": seq, "obs": obs, "red": red}


def calibrate(seq: list, obs: list) -> float:
    by_step = {}
    for o in obs:
        by_step[o["after"]] = by_step.get(o["after"], 0) + o["chars"]
    ratios = []
    for k, chars in by_step.items():
        if 0 <= k < len(seq) - 1 and chars > 2000:
            grow = ctx(seq[k + 1]) - ctx(seq[k]) - int(seq[k].get("output_tokens", 0))
            if grow > 0:
                ratios.append(grow / chars)
    return statistics.median(ratios) if ratios else 0.27


def segments(seq: list) -> list[tuple[int, int]]:
    cuts, start = [], 0
    for k in range(1, len(seq)):
        if ctx(seq[k]) < 0.6 * ctx(seq[k - 1]):
            cuts.append((start, k))
            start = k
    cuts.append((start, len(seq)))
    return cuts


def billed(u: dict) -> float:
    return (u.get("cache_read_input_tokens", 0) * PRICE["read"] + u.get("cache_creation_input_tokens", 0) * PRICE["write"]
            + u.get("input_tokens", 0) * PRICE["input"])


def simulate(seq: list, obs: list, tpc: float, keep: int, batch: int | None) -> dict:
    """Return cumulative input and billed-equivalent input for a masking policy (batch=None → sliding)."""
    base_cum = sum(ctx(u) for u in seq)
    base_bill = sum(billed(u) for u in seq)
    cum = bill = 0.0
    for s, e in segments(seq):
        seg_obs = [dict(o, tok=o["chars"] * tpc, start=None) for o in obs if s <= o["after"] < e - 1]
        for o in seg_obs:  # approximate token position where the observation starts in the original prompt
            o["start"] = max(0, ctx(seq[o["after"] + 1]) - o["tok"] - int(seq[o["after"]].get("output_tokens", 0)))
        masked: set[int] = set()
        pending_tok = 0.0
        prev_prompt = None
        for k in range(s, e):
            visible = [i for i, o in enumerate(seg_obs) if o["after"] < k]
            eligible = visible[:-keep] if keep and len(visible) > keep else ([] if keep else visible)
            new = [i for i in eligible if i not in masked]
            if batch is None:
                apply = new
            else:
                pending_tok = sum(seg_obs[i]["tok"] for i in new)
                apply = new if pending_tok >= batch else []
            removed_before = sum(seg_obs[i]["tok"] - PLACEHOLDER for i in masked)
            changed_at = None
            if apply:
                changed_at = min(seg_obs[i]["start"] for i in apply)
                masked.update(apply)
            removed = sum(seg_obs[i]["tok"] - PLACEHOLDER for i in masked)
            removed = min(removed, 0.9 * max(0, ctx(seq[k]) - ctx(seq[s])))  # never more than what was added
            prompt = max(0.0, ctx(seq[k]) - removed)
            u = seq[k]
            if changed_at is None:
                # same cached prefix as observed, shrunk by what was already masked inside it
                read = max(0.0, u.get("cache_read_input_tokens", 0) - removed_before)
                write = max(0.0, prompt - read - u.get("input_tokens", 0))
            else:
                masked_before_pos = sum(seg_obs[i]["tok"] - PLACEHOLDER for i in masked
                                        if seg_obs[i]["start"] < changed_at and i not in apply)
                read = max(0.0, min(changed_at - masked_before_pos, prev_prompt or 0))
                write = max(0.0, prompt - read - u.get("input_tokens", 0))
            cum += prompt
            bill += read * PRICE["read"] + write * PRICE["write"] + u.get("input_tokens", 0) * PRICE["input"]
            prev_prompt = prompt
    return {"cum": cum / base_cum - 1 if base_cum else 0, "bill": bill / base_bill - 1 if base_bill else 0}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()
    rows = []
    for p in args.paths:
        d = load(p)
        seq, obs = d["seq"], d["obs"]
        if len(seq) < 20:
            continue
        tpc = calibrate(seq, obs)
        cum = sum(ctx(u) for u in seq)
        obs_tok = [o["chars"] * tpc for o in obs]
        row = {"session": p.stem[:8], "calls": len(seq), "segments": len(segments(seq)), "tok_per_char": round(tpc, 3),
               "cum_input": cum, "peak": max(ctx(u) for u in seq), "obs_tokens": round(sum(obs_tok)),
               "cache_read_share": sum(u.get("cache_read_input_tokens", 0) for u in seq) / cum,
               "reread_tok": round(d["red"]["reread_chars"] * tpc), "reread_n": d["red"]["reread_n"],
               "bash_dup_tok": round(d["red"]["bash_dup_chars"] * tpc), "bash_dup_n": d["red"]["bash_dup_n"]}
        for keep in (10, 30):
            row[f"slide{keep}"] = simulate(seq, obs, tpc, keep, None)
            row[f"batch{keep}"] = simulate(seq, obs, tpc, keep, 40_000)
        rows.append(row)
        print(f"{row['session']} calls {row['calls']:5} seg {row['segments']:2} cum {cum / 1e6:6.1f}M peak {row['peak']:7,} "
              f"read-share {row['cache_read_share']:.0%} reread {row['reread_n']}/{row['reread_tok']:,}tok "
              f"bashdup {row['bash_dup_n']} | " + " ".join(
                  f"{k}: cum {row[k]['cum']:+.0%} bill {row[k]['bill']:+.0%}"
                  for k in ("slide10", "batch10", "slide30", "batch30")), flush=True)
    if args.json:
        args.json.write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
