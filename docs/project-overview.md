---
title: AI Dialogue Style Evaluation Portfolio
subtitle: HR-friendly and developer-friendly public overview
lang: zh-CN
---

~~~actions
[
  {
    "label": "复制中文简历 bullet",
    "primary": true,
    "copy": "构建隐私保护的 LLM 对话风格评估流水线，完成脱敏样例构建、多版本 Prompt 对照、Memory Card 设计、hard-negative smoke test 与交互式 HTML 报告。"
  },
  {
    "label": "Copy English resume bullet",
    "copy": "Built a privacy-preserving LLM dialogue-style evaluation pipeline with replay cases, multi-version prompt comparisons, memory-card prompting, hard-negative smoke tests, and interactive HTML reports."
  }
]
~~~

~~~hero
{
  "id": "hero",
  "span": 12,
  "kicker": "AI internship portfolio project",
  "title": "AI 对话风格评估与记忆增强 Prompt 系统",
  "body": "这是一个面向 AI 实习求职的公开作品集项目：它把“AI 回复像不像真人/像不像某个人”这个主观问题，拆成数据清洗、对照评估、记忆增强和误差分析流程。公开版只保留脱敏/合成样例，不包含真实聊天隐私。",
  "tags": [
    "AI实习",
    "LLM应用",
    "评估系统",
    "Prompt工程",
    "Memory/RAG"
  ]
}
~~~

~~~metrics
{
  "id": "metrics",
  "span": 12,
  "title": "HR 和面试官能一眼看到的能力证明",
  "items": [
    {
      "label": "Replay eval",
      "value": "40-case",
      "note": "私有项目中完成 corrected 对照评估"
    },
    {
      "label": "Prompt variants",
      "value": "A/B/C/G/H",
      "note": "不是单条 demo，而是多版本比较"
    },
    {
      "label": "Memory cards",
      "value": "5 types",
      "note": "关系、任务、事实、状态、交付"
    },
    {
      "label": "Smoke tests",
      "value": "10-case",
      "note": "用失败样例做下一轮验证"
    },
    {
      "label": "Public data",
      "value": "sanitized",
      "note": "公开仓库不含真实聊天"
    },
    {
      "label": "Reports",
      "value": "HTML",
      "note": "HR 和开发者都能读懂"
    }
  ]
}
~~~

~~~splitPanel
{
  "id": "why",
  "span": 12,
  "variant": "quote",
  "quote": "项目重点不是“做一个聊天机器人”，而是建立一个可信的评估闭环：AI 是否真的理解关系、历史、事实和短微信语境。",
  "attribution": "project positioning"
}
~~~

~~~flow
{
  "id": "flow",
  "span": 7,
  "title": "项目流程：从主观体验到可评估实验",
  "nodes": [
    {
      "label": "1. 清洗对话数据",
      "note": "公开版只放脱敏/合成样例"
    },
    {
      "label": "2. 构造 replay cases",
      "note": "把聊天场景变成可测试样本"
    },
    {
      "label": "3. 对比多种方案",
      "note": "prompt-only vs state vs memory"
    },
    {
      "label": "4. 分析失败原因",
      "note": "太客服、太任务化、缺少记忆"
    },
    {
      "label": "5. 构建记忆卡片",
      "note": "Person / Task / Fact / Self / Deliverable"
    },
    {
      "label": "6. 生成 smoke tests",
      "note": "用 hard negatives 继续迭代"
    }
  ]
}
~~~

~~~matrix
{
  "id": "reader",
  "span": 12,
  "title": "不同读者能看懂什么",
  "search": true,
  "sortable": true,
  "columns": [
    {
      "key": "reader",
      "label": "读者",
      "minWidth": "160px"
    },
    {
      "key": "what",
      "label": "能看懂的价值",
      "minWidth": "430px"
    },
    {
      "key": "evidence",
      "label": "仓库里的证据",
      "minWidth": "360px"
    }
  ],
  "rows": [
    {
      "reader": "HR / 招聘同学",
      "what": "这是一个有问题定义、实验数字、可视化报告的 AI 项目。",
      "evidence": "README、项目级 HTML、简历 bullet。"
    },
    {
      "reader": "AI 产品/PM",
      "what": "能把主观用户体验转成评估样本和迭代决策。",
      "evidence": "case study、failure analysis、smoke test 设计。"
    },
    {
      "reader": "技术面试官",
      "what": "有可运行的 demo 脚本、JSONL 样例和 memory card schema。",
      "evidence": "examples/ 和 scripts/ 文件夹。"
    },
    {
      "reader": "数据/算法方向",
      "what": "体现数据质量、泄漏边界、hard negatives、实验评估意识。",
      "evidence": "隐私边界、脱敏样例、评分脚本。"
    }
  ]
}
~~~

~~~matrix
{
  "id": "resume",
  "span": 12,
  "title": "可直接放进简历的中文 bullets",
  "columns": [
    {
      "key": "bullet",
      "label": "Bullet",
      "minWidth": "780px"
    }
  ],
  "rows": [
    {
      "bullet": "构建隐私保护的 LLM 对话风格评估流水线，覆盖对话样本清洗、多版本 Prompt 对照、交互式 HTML 报告和误差归因。"
    },
    {
      "bullet": "设计 PersonCard、TaskThread、FactCard、SelfState、DeliverableCache 等结构化记忆抽象，用于验证 Memory/RAG 对短消息生成的影响。"
    },
    {
      "bullet": "将模型失败输出沉淀为 hard negatives 与 smoke-test 请求，用于迭代优化“太客服、太任务化、不像真人”等问题。"
    }
  ]
}
~~~

~~~variantGrid
{
  "id": "repo",
  "span": 12,
  "title": "这个公开仓库怎么用",
  "items": [
    {
      "label": "HR",
      "title": "先看 index.html",
      "body": "项目级 HTML 用非技术语言讲清楚项目为什么有价值。",
      "score": 95
    },
    {
      "label": "技术面",
      "title": "看 README + scripts",
      "body": "README 解释项目边界，scripts 展示可复现 demo。",
      "score": 88
    },
    {
      "label": "隐私",
      "title": "只看 examples",
      "body": "examples 是脱敏/合成样例，不包含真实微信内容。",
      "score": 92
    }
  ]
}
~~~

~~~kanban
{
  "id": "privacy",
  "span": 5,
  "title": "公开版边界",
  "columns": [
    {
      "title": "包含",
      "tone": "success",
      "items": [
        "脱敏样例",
        "demo 脚本",
        "项目 HTML",
        "简历 bullet"
      ]
    },
    {
      "title": "不包含",
      "tone": "danger",
      "items": [
        "真实微信原文",
        "个人姓名",
        "API key",
        ".env 文件",
        "私有完整报告"
      ]
    },
    {
      "title": "下一步",
      "tone": "warning",
      "items": [
        "开启 GitHub Pages",
        "补更多脱敏样例",
        "做私有 demo"
      ]
    }
  ]
}
~~~

~~~promptEditor
{
  "id": "pitch",
  "span": 7,
  "title": "60 秒面试讲法",
  "prompt": "我做的是一个 LLM 对话风格评估项目。和普通 prompt 调参不同，我不是只看单条输出，而是搭了一个流程：先清洗聊天数据，构造 replay cases，再比较多种 prompt 和记忆方案，最后分析模型为什么会太客服、太任务化或不像真人。基于失败样例，我又构建 hard negatives 和 smoke test。这个项目证明我能做 AI 应用从数据准备、评估设计、prompt/memory 方案到结果展示的闭环。"
}
~~~

