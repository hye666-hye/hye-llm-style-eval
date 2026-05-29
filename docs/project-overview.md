# AI Dialogue Style Evaluation & Memory-Augmented Prompting

A reproducible LLM application project for evaluating short-message reply style with replay cases, structured memory packs, hard-negative analysis, and privacy-aware reports.

## Core question

Given a dialogue context, how can an AI system generate a short reply that stays grounded, matches the relationship rhythm, and avoids over-explaining or inventing task progress?

## Evaluation loop

1. Prepare sanitized replay cases.
2. Generate or compare baseline and memory-augmented replies.
3. Score and inspect similarity, length, and reply-mode fit.
4. Diagnose failure modes such as over-formality, over-tasking, missing context, or unsupported factual claims.
5. Update memory cards and prompt rules.
6. Add hard negatives so plausible-but-wrong behavior is blocked in the next iteration.

## Memory-card design

| Card | Purpose | Example |
| --- | --- | --- |
| `PersonCard` | Relationship tone, familiarity, and joke threshold. | short teasing allowed |
| `TaskThread` | What has already been discussed, agreed, completed, or blocked. | draft already sent |
| `FactCard` | Grounded facts that can be safely used in the reply. | confirmed_word_count=1600 |
| `SelfState` | Current availability or constraints when explicitly provided. | cannot take photos now |
| `DeliverableCache` | Ready-to-send text or file references. | relay template ready |
| `FactGate` | Blocks unsupported numbers, files, or deliverable claims. | use only allowed facts |

## Public package contents

| Path | Description |
| --- | --- |
| `examples/sanitized_replay_cases.jsonl` | Synthetic/redacted replay cases for demonstrating the workflow. |
| `examples/memory_cards_sample.json` | Schema-style examples for memory-card prompting. |
| `examples/hard_negatives_sample.jsonl` | Plausible-but-wrong replies and their correction rules. |
| `scripts/evaluate_replies.py` | Lightweight heuristic evaluator for demo cases. |
| `scripts/build_memory_pack.py` | Converts demo cases into simple memory packs. |
| `NOTICE.md` | Open-source compliance and attribution notes. |

## Privacy boundary

Included: sanitized examples, demo scripts, project overview, simple evaluator.

Excluded: raw chat exports, personal identifiers, API keys, `.env` files, private reports, generated caches.

## License and attribution

This repository is released under the MIT License. See `LICENSE` and `NOTICE.md`.
