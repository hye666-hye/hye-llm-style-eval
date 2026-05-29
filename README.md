# AI 对话风格评估与记忆增强 Prompt 系统

> 面向 AI 实习求职的公开作品集项目：把“AI 回复像不像真人/像不像某个人”这个主观问题，拆成可复现的数据清洗、对照评估、记忆增强 Prompt 和误差分析流程。

[项目级 HTML 介绍（HR + 开发者友好）](docs/project-overview.html)

## 给 HR 的 30 秒解释

我做的不是一个简单聊天机器人，而是一个 **LLM 对话效果评估系统**。它展示了我如何：

- 把原始聊天场景整理成可测试样本；
- 设计多版本 Prompt / Memory 对照实验；
- 分析模型为什么会“太客服”“太任务化”“不像真人”；
- 把失败案例转成 hard negatives，继续做下一轮 smoke test；
- 用 HTML 报告把复杂实验结果讲清楚。

这个公开仓库只包含 **脱敏/合成样例** 和演示脚本，不包含真实微信数据、API key 或个人隐私。

---

# LLM Personal Dialogue Style Evaluation & Memory-Augmented Prompting

> A portfolio-ready AI internship project: turning the subjective question “Does this AI reply sound like me?” into a reproducible data, evaluation, and memory-augmented prompting workflow.

[中文/HR-friendly project overview](docs/project-overview.html)

## One-line summary

This project explores how to evaluate and improve a personal dialogue-style LLM assistant using privacy-preserving chat samples, replay evaluation, memory cards, hard negatives, and interactive HTML reports.

## Why this project matters

Most chatbots can produce plausible replies, but they often fail at:

- keeping the right relationship tone;
- remembering task history;
- using grounded facts instead of guessing;
- replying like a real person in short WeChat-style contexts.

I built a small but complete experimental pipeline to make these issues measurable and iteratively improvable.

## What is included in this public repo

This repository is a **sanitized public package**. It does not include private WeChat exports or real personal conversations.

```text
.
├─ README.md
├─ index.html                         # project-level HTML overview
├─ docs/
│  ├─ project-overview.md             # source for the HTML overview
│  └─ project-overview.html           # HR + developer friendly case study
├─ examples/
│  ├─ sanitized_replay_cases.jsonl    # fake/redacted replay cases
│  ├─ memory_cards_sample.json        # sample memory card schema
│  └─ hard_negatives_sample.jsonl     # sample hard negatives
└─ scripts/
   ├─ evaluate_replies.py             # lightweight heuristic evaluator
   └─ build_memory_pack.py            # demo memory-card builder
```

## Key capabilities demonstrated

- **Data cleaning & trustworthiness**: speaker mapping bug detection and corrected replay evaluation.
- **LLM evaluation design**: A/B/C/G/H-style comparisons instead of judging by a single cherry-picked demo.
- **Memory/RAG thinking**: PersonCard, TaskThread, FactCard, SelfState, DeliverableCache, and FactGate.
- **Error analysis**: identifying when memory helps and when it makes a model too task-oriented.
- **Product communication**: interactive HTML reports for non-technical readers.

## Resume-ready description

**AI Dialogue Style Evaluation & Memory-Augmented Prompting System**

- Built a privacy-preserving LLM evaluation pipeline for personal dialogue-style replay, including data cleaning, speaker mapping correction, multi-version prompt comparison, and interactive HTML reporting.
- Designed memory-card abstractions such as `PersonCard`, `TaskThread`, `FactCard`, `SelfState`, and `DeliverableCache` to test how structured memory affects short-message generation.
- Converted failed model outputs into hard negatives and smoke-test requests, showing an iterative workflow for diagnosing “too formal”, “too task-like”, and “not human-like” LLM replies.

## Reproduce the public demo

```bash
python scripts/evaluate_replies.py examples/sanitized_replay_cases.jsonl
python scripts/build_memory_pack.py examples/sanitized_replay_cases.jsonl
```

The demo scripts intentionally use small sanitized examples and simple heuristics so reviewers can understand the method without access to private data.

## Privacy boundary

The original working project used private local data. This public package excludes raw chat exports, personal identifiers, API keys, full private reports, and large generated caches.

## Suggested portfolio pitch

> I built an LLM dialogue-style evaluation project that turns “whether an AI reply sounds like a real person” into a measurable workflow. I cleaned noisy chat data, corrected speaker mapping issues, designed multi-version replay evaluations, built memory-card prompts, and used failure cases to generate hard negatives for the next iteration.
