# AI Dialogue Style Evaluation & Memory-Augmented Prompting

> A reproducible LLM application project for evaluating short-message reply style with replay cases, structured memory packs, hard-negative analysis, and privacy-aware reports.

- Project page: [index.html](index.html)
- Detailed overview: [docs/project-overview.html](docs/project-overview.html)
- Attribution notes: [NOTICE.md](NOTICE.md)

## Project overview

This project studies a practical LLM application problem:

> Given a dialogue context, how can an AI system generate a short reply that stays grounded, matches the relationship rhythm, and avoids over-explaining or inventing task progress?

The project is organized as an evaluation-and-iteration loop rather than a single chatbot demo. It converts dialogue situations into replay cases, compares baseline and memory-augmented replies, records failure modes, and feeds those failures back into prompt and memory-pack revisions.

## Approach

1. **Replay cases**: each case describes a sanitized dialogue situation, a reference-style reply, and generated replies to compare.
2. **Memory packs**: context is represented with explicit cards instead of hidden long-chat history.
3. **Fact gating**: factual claims, file names, numbers, and deliverables must come from allowed memory fields.
4. **Style diagnosis**: replies are checked for tone mismatch, excessive task completion, missing context, and unsupported claims.
5. **Hard negatives**: plausible-but-wrong replies become negative examples for the next prompt iteration.

## Memory-card schema

The current memory design uses these card types:

- `PersonCard`: relationship tone, familiarity, joke threshold, and preferred rhythm.
- `TaskThread`: what has already been discussed, agreed, completed, or blocked.
- `FactCard`: grounded facts that can be safely used in a reply.
- `SelfState`: current availability, constraints, or temporary state when explicitly provided.
- `DeliverableCache`: ready-to-send text or file references.
- `FactGate`: a rule layer that blocks unsupported numbers, file names, and deliverable claims.

## Repository structure

```text
.
|-- README.md
|-- LICENSE
|-- NOTICE.md                         # attribution and license notes
|-- index.html                        # dependency-free project overview
|-- docs/
|   |-- project-overview.md            # markdown overview
|   `-- project-overview.html          # static HTML overview
|-- examples/
|   |-- sanitized_replay_cases.jsonl   # synthetic/redacted replay cases
|   |-- memory_cards_sample.json       # sample memory-card schema
|   `-- hard_negatives_sample.jsonl    # sample hard negatives
`-- scripts/
    |-- evaluate_replies.py            # lightweight heuristic evaluator
    `-- build_memory_pack.py           # demo memory-pack builder
```

## Quick start

Run the evaluator on sanitized examples:

```bash
python scripts/evaluate_replies.py examples/sanitized_replay_cases.jsonl
```

Build demo memory packs:

```bash
python scripts/build_memory_pack.py examples/sanitized_replay_cases.jsonl
```

The scripts intentionally stay small and inspectable. They are meant to show the workflow structure, not to replace a full production evaluator.

## Current scope

This repository is a public, sanitized package of the project. It includes enough material to understand and run the evaluation loop:

- synthetic or redacted replay cases;
- sample memory-card data;
- sample hard negatives;
- small Python utilities;
- a dependency-free HTML overview.

It does **not** include raw private chat exports, API keys, local caches, full private reports, personal identifiers, or vendored third-party source code.

## Extension directions

Possible next steps include:

- expanding the synthetic replay set;
- adding a stronger rubric-based evaluator;
- building a small web UI for replay comparison;
- running controlled prompt/memory ablations;
- separating style control, factual grounding, and task-progress control into clearer modules.

## License and attribution

This repository is released under the MIT License. See [LICENSE](LICENSE).

No third-party source code is intentionally vendored in this repository. The public HTML page is dependency-free and does not load external JavaScript, CSS, fonts, CDN assets, or icon libraries. See [NOTICE.md](NOTICE.md) for attribution and compliance notes.
