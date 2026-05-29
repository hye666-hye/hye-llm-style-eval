#!/usr/bin/env python3
"""Tiny public demo evaluator for sanitized replay cases."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

def norm(s: str) -> str:
    return re.sub(r"\s+", "", (s or "").lower())

def bigrams(s: str):
    s = norm(s)
    return {s[i:i+2] for i in range(max(0, len(s)-1))} or ({s} if s else set())

def similarity(a: str, b: str) -> float:
    aa, bb = bigrams(a), bigrams(b)
    return len(aa & bb) / len(aa | bb) if aa and bb else 0.0

def score(reply: str, reference: str, mode: str) -> dict:
    sim = similarity(reply, reference)
    length_delta = abs(len(reply) - len(reference)) / max(1, len(reference))
    length_score = max(0, 1 - min(1, length_delta))
    mode_bonus = 0.0
    if mode in {"quick_tease", "memory_compressed_reply"} and len(reply) <= 40:
        mode_bonus += 0.25
    if mode == "direct_value" and any(ch.isdigit() for ch in reply):
        mode_bonus += 0.25
    if mode == "direct_delivery" and (reply.startswith("#") or "Relay" in reply):
        mode_bonus += 0.25
    return {"similarity": round(sim, 3), "length_score": round(length_score, 3), "mode_bonus": round(mode_bonus, 3), "total": round(sim*0.55 + length_score*0.2 + mode_bonus, 3)}

def main(path: str) -> None:
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    for row in rows:
        base = score(row["baseline_reply"], row["reference"], row["reply_mode"])
        mem = score(row["memory_augmented_reply"], row["reference"], row["reply_mode"])
        print(json.dumps({"case_id": row["case_id"], "baseline": base, "memory_augmented": mem, "delta": round(mem["total"]-base["total"], 3)}, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "examples/sanitized_replay_cases.jsonl")
