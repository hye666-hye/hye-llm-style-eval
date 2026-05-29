#!/usr/bin/env python3
"""Build simple memory-card packs from sanitized public demo cases."""
from __future__ import annotations
import json, sys
from pathlib import Path

def build_pack(row: dict) -> dict:
    cards = row.get("memory_cards", {})
    return {"case_id": row["case_id"], "reply_mode": row["reply_mode"], "person_card": cards.get("PersonCard", []), "task_thread": cards.get("TaskThread", []), "fact_cards": cards.get("FactCard", []), "deliverable_cache": cards.get("DeliverableCache", []), "hard_negative_rules": cards.get("HardNegative", []) + cards.get("Rule", []), "fact_gate": "Only output numbers/files/deliverables when they appear in FactCard or DeliverableCache."}

def main(path: str) -> None:
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    for row in rows:
        print(json.dumps(build_pack(row), ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "examples/sanitized_replay_cases.jsonl")
