---
title: AI Dialogue Style Evaluation
subtitle: Project overview
lang: en
---

~~~actions
[
  {
    "label": "Copy project summary",
    "primary": true,
    "copy": "AI Dialogue Style Evaluation is a reproducible LLM application project for testing short-message reply style with replay cases, structured memory packs, hard negatives, and privacy-aware reports."
  },
  {
    "label": "Copy demo command",
    "copy": "python scripts/evaluate_replies.py examples/sanitized_replay_cases.jsonl"
  }
]
~~~

~~~hero
{
  "id": "hero",
  "span": 12,
  "kicker": "LLM application project",
  "title": "AI Dialogue Style Evaluation & Memory-Augmented Prompting",
  "body": "This project builds an evaluation-and-iteration loop for short-message LLM replies. It uses sanitized replay cases, explicit memory cards, fact gates, hard negatives, and readable reports to diagnose whether a generated reply is grounded, context-aware, and stylistically close to the target rhythm.",
  "tags": [
    "LLM evaluation",
    "Prompt engineering",
    "Memory packs",
    "Hard negatives",
    "Privacy-aware demo"
  ]
}
~~~

~~~metrics
{
  "id": "metrics",
  "span": 12,
  "title": "The project is organized as a reproducible evaluation loop",
  "items": [
    {
      "label": "Replay cases",
      "value": "JSONL",
      "note": "context + reference + generated replies"
    },
    {
      "label": "Memory cards",
      "value": "6 types",
      "note": "person, task, fact, self, deliverable, gate"
    },
    {
      "label": "Evaluator",
      "value": "Python",
      "note": "small inspectable demo scripts"
    },
    {
      "label": "Hard negatives",
      "value": "sampled",
      "note": "failure cases become rules"
    },
    {
      "label": "Public data",
      "value": "sanitized",
      "note": "no private chat data"
    },
    {
      "label": "Report",
      "value": "HTML",
      "note": "readable project overview"
    }
  ]
}
~~~

~~~splitPanel
{
  "id": "position",
  "span": 12,
  "variant": "quote",
  "quote": "The core artifact is the loop: cases → replies → scores → failures → prompt and memory revision.",
  "attribution": "project principle"
}
~~~

~~~flow
{
  "id": "workflow",
  "span": 7,
  "title": "Workflow: turn dialogue failures into prompt and memory updates",
  "nodes": [
    {
      "label": "1. Prepare replay cases",
      "note": "sanitized dialogue situations"
    },
    {
      "label": "2. Generate replies",
      "note": "baseline vs memory-augmented"
    },
    {
      "label": "3. Score and inspect",
      "note": "similarity, length, mode fit"
    },
    {
      "label": "4. Diagnose failures",
      "note": "too formal, too task-like, missing context"
    },
    {
      "label": "5. Update memory pack",
      "note": "facts, task state, deliverables, relationship rhythm"
    },
    {
      "label": "6. Add hard negatives",
      "note": "block plausible but wrong next-step behavior"
    }
  ]
}
~~~

~~~matrix
{
  "id": "cards",
  "span": 12,
  "title": "Memory-card design separates relationship rhythm, facts, and task state",
  "search": true,
  "sortable": true,
  "columns": [
    {
      "key": "card",
      "label": "Card",
      "minWidth": "180px"
    },
    {
      "key": "purpose",
      "label": "Purpose",
      "minWidth": "420px"
    },
    {
      "key": "example",
      "label": "Example",
      "minWidth": "320px"
    }
  ],
  "rows": [
    {
      "card": "PersonCard",
      "purpose": "Relationship tone, familiarity, and joke threshold.",
      "example": "short teasing allowed"
    },
    {
      "card": "TaskThread",
      "purpose": "What has already been discussed, agreed, completed, or blocked.",
      "example": "draft already sent"
    },
    {
      "card": "FactCard",
      "purpose": "Grounded facts that can be safely used in the reply.",
      "example": "confirmed_word_count=1600"
    },
    {
      "card": "SelfState",
      "purpose": "Current availability or constraints when explicitly provided.",
      "example": "cannot take photos now"
    },
    {
      "card": "DeliverableCache",
      "purpose": "Ready-to-send text or file references.",
      "example": "relay template ready"
    },
    {
      "card": "FactGate",
      "purpose": "Blocks unsupported numbers, files, or deliverable claims.",
      "example": "use only allowed facts"
    }
  ]
}
~~~

~~~matrix
{
  "id": "files",
  "span": 12,
  "title": "Public package contents",
  "columns": [
    {
      "key": "path",
      "label": "Path",
      "minWidth": "280px"
    },
    {
      "key": "description",
      "label": "Description",
      "minWidth": "620px"
    }
  ],
  "rows": [
    {
      "path": "examples/sanitized_replay_cases.jsonl",
      "description": "Synthetic/redacted replay cases for demonstrating the workflow."
    },
    {
      "path": "examples/memory_cards_sample.json",
      "description": "Schema-style examples for memory-card prompting."
    },
    {
      "path": "examples/hard_negatives_sample.jsonl",
      "description": "Plausible-but-wrong replies and their correction rules."
    },
    {
      "path": "scripts/evaluate_replies.py",
      "description": "Lightweight heuristic evaluator for demo cases."
    },
    {
      "path": "scripts/build_memory_pack.py",
      "description": "Converts demo cases into simple memory packs."
    }
  ]
}
~~~

~~~kanban
{
  "id": "privacy",
  "span": 5,
  "title": "Privacy boundary is part of the project design",
  "columns": [
    {
      "title": "Included",
      "tone": "success",
      "items": [
        "sanitized examples",
        "demo scripts",
        "project overview",
        "simple evaluator"
      ]
    },
    {
      "title": "Excluded",
      "tone": "danger",
      "items": [
        "raw chat exports",
        "personal identifiers",
        "API keys",
        ".env files",
        "private reports"
      ]
    },
    {
      "title": "Can be extended",
      "tone": "warning",
      "items": [
        "larger synthetic set",
        "web replay UI",
        "rubric evaluator",
        "controlled ablations"
      ]
    }
  ]
}
~~~

~~~promptEditor
{
  "id": "summary",
  "span": 7,
  "title": "Short project description",
  "prompt": "This project builds a reproducible evaluation loop for LLM short-message reply style. It uses sanitized replay cases, compares baseline and memory-augmented replies, represents context with explicit memory cards, and turns failure cases into hard negatives for the next prompt iteration."
}
~~~
