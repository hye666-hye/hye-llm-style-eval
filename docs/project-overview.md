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
    "copy": "A reproducible LLM application project for evaluating short-message dialogue style with sanitized replay cases, structured memory cards, hard negatives, and interactive reports."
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
  "body": "This project explores how to evaluate and improve short-message LLM replies using replay cases, structured memory cards, hard negatives, and readable reports. The public version contains only sanitized examples and demo scripts.",
  "tags": [
    "LLM evaluation",
    "Prompt engineering",
    "Memory cards",
    "Hard negatives",
    "Privacy-aware demo"
  ]
}
~~~

~~~metrics
{
  "id": "metrics",
  "span": 12,
  "title": "Project components",
  "items": [
    {
      "label": "Replay cases",
      "value": "JSONL",
      "note": "context + reference + candidate replies"
    },
    {
      "label": "Memory cards",
      "value": "5 types",
      "note": "person, task, fact, self, deliverable"
    },
    {
      "label": "Evaluator",
      "value": "Python",
      "note": "simple inspectable heuristics"
    },
    {
      "label": "Hard negatives",
      "value": "sampled",
      "note": "turn plausible failures into rules"
    },
    {
      "label": "Public data",
      "value": "sanitized",
      "note": "no private chat data"
    },
    {
      "label": "Overview",
      "value": "HTML",
      "note": "readable project case study"
    }
  ]
}
~~~

~~~splitPanel
{
  "id": "position",
  "span": 12,
  "variant": "quote",
  "quote": "The project is about building an evaluation loop, not just showing a chatbot demo.",
  "attribution": "project principle"
}
~~~

~~~flow
{
  "id": "workflow",
  "span": 7,
  "title": "Workflow",
  "nodes": [
    {
      "label": "1. Prepare replay cases",
      "note": "sanitized dialogue situations"
    },
    {
      "label": "2. Generate or compare replies",
      "note": "baseline vs memory-augmented"
    },
    {
      "label": "3. Score and inspect",
      "note": "similarity, length, mode fit"
    },
    {
      "label": "4. Diagnose failure modes",
      "note": "too formal, too task-like, missing memory"
    },
    {
      "label": "5. Build memory cards",
      "note": "relationship, task, facts, state, deliverables"
    },
    {
      "label": "6. Create hard negatives",
      "note": "convert failures into next-iteration rules"
    }
  ]
}
~~~

~~~matrix
{
  "id": "cards",
  "span": 12,
  "title": "Memory-card design",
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
      "purpose": "Captures relationship tone, familiarity, and joke threshold.",
      "example": "close collaborator; short teasing allowed"
    },
    {
      "card": "TaskThread",
      "purpose": "Stores what has already been discussed, agreed, or completed.",
      "example": "draft already sent; do not ask again"
    },
    {
      "card": "FactCard",
      "purpose": "Stores grounded facts allowed in the reply.",
      "example": "confirmed_word_count=1600"
    },
    {
      "card": "SelfState",
      "purpose": "Stores current availability or constraints when explicitly provided.",
      "example": "cannot take photos now"
    },
    {
      "card": "DeliverableCache",
      "purpose": "Stores ready-to-send text or file identifiers.",
      "example": "relay template ready"
    },
    {
      "card": "FactGate",
      "purpose": "Prevents unsupported numbers, files, or deliverables.",
      "example": "no value unless it appears in FactCard"
    }
  ]
}
~~~

~~~matrix
{
  "id": "files",
  "span": 12,
  "title": "What is included in the public package",
  "columns": [
    {
      "key": "path",
      "label": "Path",
      "minWidth": "260px"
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
      "description": "Small synthetic/redacted replay cases for demonstrating the workflow."
    },
    {
      "path": "examples/memory_cards_sample.json",
      "description": "Schema-style examples for memory-card prompting."
    },
    {
      "path": "examples/hard_negatives_sample.jsonl",
      "description": "Examples of plausible-but-wrong replies and their correction rules."
    },
    {
      "path": "scripts/evaluate_replies.py",
      "description": "Tiny heuristic evaluator for demo cases."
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
  "title": "Privacy boundary",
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
        "more synthetic cases",
        "live demo backend",
        "full evaluation dashboard"
      ]
    }
  ]
}
~~~

~~~promptEditor
{
  "id": "pitch",
  "span": 7,
  "title": "Short project description",
  "prompt": "This project builds a small evaluation loop for LLM short-message style. It uses sanitized replay cases, compares baseline and memory-augmented replies, represents context with memory cards, and turns failure cases into hard negatives for the next prompt iteration."
}
~~~

