# AI Dialogue Style Evaluation & Memory-Augmented Prompting

> A reproducible LLM application project for evaluating and improving short-message dialogue style with sanitized replay cases, memory-card prompting, hard negatives, and interactive reports.

[Project overview HTML](docs/project-overview.html)

## Overview

This project explores a practical question in LLM applications:

> How can we evaluate whether an AI-generated short message is context-aware, relationship-aware, and close to a target communication style?

Instead of judging a single chatbot output by feeling, the project builds a small evaluation workflow:

1. convert dialogue situations into replay cases;
2. compare baseline and memory-augmented replies;
3. represent context with structured memory cards;
4. identify failure patterns such as overly formal, overly task-like, or context-missing replies;
5. turn failures into hard negatives for the next prompt iteration.

This public repository is a sanitized package. It contains demo data and scripts only, not private chat exports.

## Repository structure

```text
.
├─ README.md
├─ index.html                         # project-level HTML overview
├─ docs/
│  ├─ project-overview.md             # source for the HTML overview
│  └─ project-overview.html           # readable project case study
├─ examples/
│  ├─ sanitized_replay_cases.jsonl    # fake/redacted replay cases
│  ├─ memory_cards_sample.json        # sample memory card schema
│  └─ hard_negatives_sample.jsonl     # sample hard negatives
└─ scripts/
   ├─ evaluate_replies.py             # lightweight heuristic evaluator
   └─ build_memory_pack.py            # demo memory-card builder
```

## Core ideas

### Replay evaluation

A dialogue-style model should not be evaluated only by one cherry-picked example. This project uses replay-style cases: each case contains a context, a reference-style reply, a baseline reply, and a memory-augmented reply.

### Memory-card prompting

The project represents contextual knowledge as cards:

- `PersonCard`: relationship tone and joke threshold;
- `TaskThread`: what has already been agreed, done, or blocked;
- `FactCard`: grounded values, files, or domain facts;
- `SelfState`: current availability or constraints when provided;
- `DeliverableCache`: ready-to-send text or files;
- `FactGate`: a rule that prevents unsupported numbers, files, or deliverables.

### Hard negatives

When a model reply is plausible but wrong in style, it becomes a hard negative. For example, if a casual tease becomes a task-management reply, the next prompt iteration explicitly says not to do that.

## Demo

Run the evaluator on sanitized examples:

```bash
python scripts/evaluate_replies.py examples/sanitized_replay_cases.jsonl
```

Build demo memory packs:

```bash
python scripts/build_memory_pack.py examples/sanitized_replay_cases.jsonl
```

The scripts intentionally use small examples and simple heuristics so the workflow is easy to inspect.

## What this project demonstrates

- LLM evaluation workflow design;
- prompt and memory architecture thinking;
- privacy-aware data packaging;
- failure analysis and iteration;
- readable technical reporting.

## Privacy boundary

The original local work used private data. This public package excludes:

- raw chat exports;
- personal names and identifiers;
- API keys and environment files;
- full private evaluation reports;
- large generated caches and archives.

Only sanitized or synthetic examples are included.
