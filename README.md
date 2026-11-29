# warmth · Freebie Hunter / 免费羊毛巡查

A skill for AI assistants that patrols the web for genuinely free resources — and reports only **$0 offers that need no credit card and no phone number**. It also has Mode 2: a daily AI hot-news broadcast (3 AI stories from X + 2–3 hottest AI projects on GitHub, with star counts).

给 AI 助手用的 skill：每天到全网巡查真正免费的资源与羊毛，只报**不用绑卡、不用手机号**的 $0 offer。另有模式二：每天播报 AI 圈热点——X 上 3 件 AI 大事件 + GitHub 上 2 到 3 个最热 AI 项目（带星标数）。

---

## English

### What it is

A skill for your AI assistant. It patrols X, GitHub, Product Hunt, Hacker News, Reddit, official blogs, and free-resource aggregators, verifies each new free offer against the official pricing and signup pages, and reports only what passes. Anything that fails is excluded — with the reason recorded. If nothing new turns up, it stays quiet.

Mode 2 is a daily AI hot-news broadcast: 3 big AI stories from X + 2–3 hottest AI projects on GitHub, each with its star count. It comes from a daily broadcast that has run since 2026-11-23.

Built from 5 days of real patrols (2026-11-22 → 2026-11-26): 10 offers reported (Groq, Daytona, Neon, Z.AI, Gemini, InstaBox, OpenRouter, Prized, TeraBox, Google Colab) and 40+ excluded. Every pitfall hit in the field is written into the rules.

### What it does

- **Patrols 7 source types**: X / Twitter, GitHub Trending & search, Product Hunt, Hacker News, Reddit, official blogs & changelogs, free-resource aggregators & newsletters.
- **Covers 11 categories**: cloud servers / VPS, containers & PaaS, domains & DNS, GPU / AI compute, LLM APIs, databases, object storage & cloud drives, dev tools & SaaS, eSIM & data, design & media assets, courses.
- **Hard rules**: no card, no phone number, $0 only. Trials and one-off credits are fine, but always say what happens when they end. Discovery only — never register for the user.
- **Dedup**: a seen-file keeps reported and excluded items from ever being reported or re-checked.
- **Verification**: a checklist for pricing pages, signup pages, terms, validity, quotas, and card/phone checks. If it can't be verified, it isn't reported. When a blog and the official site disagree, the official site wins.
- **Mode 2 — AI hot-news broadcast**: 3 AI stories from X + 2–3 hottest AI projects on GitHub, with star counts; GitHub projects have their own dedup file.

### Install

```bash
npx skills add WanCai8908/warmth
```

Then just say to your assistant:

- "Find free stuff for me every day" — runs a full patrol.
- "Any free GPU?" — patrols one category only.
- "Check Product Hunt" — patrols one source only.
- "What's big in AI today?" — runs the Mode 2 broadcast.

Before first use, pick a seen-file path (e.g. `~/workspace/warmth/seen.md`) and create it in the format in `SKILL.md` ("Dedup" section: a reported area + an excluded area). Read it before each patrol, write new entries into it after.

### Hard rules (summary)

1. No card, no phone number — either one disqualifies an offer.
2. $0 only; trials and one-off credits are fine, but say what happens when they end.
3. Discovery only: no registering, no forms, no "claim" buttons, no logged-in actions.
4. If it can't be verified, don't report it; never invent links, numbers, or expiry dates.
5. Nothing new found → don't bother the user.
6. Mode 2: AI only, verified facts only, sent every day; GitHub star counts are the numbers on the day of the report.

Full rules: see `SKILL.md`.

---

## 中文

### 这是什么

一个给 AI 助手用的 skill：每天（或按需）到 X、GitHub、Product Hunt、Hacker News、Reddit、官方博客和免费资源聚合站巡查一遍，把新发现的免费资源核实清楚再汇报；不符合的直接排除并记下原因；没找到新的就不打扰。

另有模式二：每天播报 AI 圈热点（X 上 3 件 AI 大事件 + GitHub 上 2 到 3 个最热 AI 项目，带星标数），来自 2026-11-23 起每天跑的播报实战。

它来自 2026 年 11 月连续 5 天的实战巡查沉淀：已报 10 个项目（Groq、Daytona、Neon、Z.AI、Gemini、InstaBox、OpenRouter、Prized、TeraBox、Google Colab），排除 40 多条。实战里踩过的坑都写进了规则里。

### 能干什么

- **巡查 7 类来源**：X / Twitter、GitHub Trending 与搜索、Product Hunt、Hacker News、Reddit、官方博客与更新日志、免费资源聚合站与 Newsletter。
- **覆盖 11 个类别**：云服务器 / VPS、容器与 PaaS、域名与 DNS、GPU / AI 算力、LLM API、数据库、对象存储与网盘、开发工具与 SaaS、eSIM 与流量、设计与媒体素材、教育课程。
- **硬规则**：不绑卡、不填手机号、只报 $0、试用期到期后会怎样必须说清、只发现不注册。
- **去重**：seen-file 机制，已报过、已排除过的永不重复报、永不重复核查。
- **核实**：官方定价页 + 注册页逐项核对清单，核实不了就不报；官网说法和博客说法矛盾时以官网为准。
- **模式二：播报 AI 热点**：每天 X 上 3 件 AI 大事件 + GitHub 上 2 到 3 个最热 AI 项目，带星标数；GitHub 项目单独记一份播报去重文件，报过的不重复。

### 安装使用

```bash
npx skills add WanCai8908/warmth
```

装好后直接对助手说：

- “每天帮我找免费羊毛”——按工作流跑一次完整巡查。
- “有没有免费的 GPU？”——只巡查指定类别。
- “巡查一下 Product Hunt”——只巡查指定来源。
- “今天 AI 有什么大事？”——跑一次模式二播报。

第一次使用前，先定一个去重文件（seen-file）的存放路径，例如 `~/workspace/warmth/seen.md`，按 `SKILL.md` 里“去重机制”一节的格式建好（已报区 + 已排除区）。巡查开始前先读它，巡查结束时把新条目写进去。

### 硬规则（摘要）

1. 不绑卡、不填手机号——违反任何一条就不能报。
2. 只报 $0；试用期、一次性额度可以报，但到期后会怎样必须说清。
3. 只发现、不注册：不替用户注册、不填表单、不点领取按钮、不做需要登录的操作。
4. 核实不了就不报；不编造链接、不编造数字、不猜有效期。
5. 没找到新的就不打扰用户。
6. 模式二：只报 AI、只报核实过的真事、每天都发；GitHub 项目星标数写汇报当天的数字。

完整规则见 `SKILL.md`。

---

## What's inside / 目录结构

```
warmth/
├── README.md                  This file / 仓库首页（本文件）
├── SKILL.md                   Main file: iron rules, patrol scope, workflow, dedup, report format / 主文件：铁律、巡查范围、工作流、去重、汇报格式
├── references/
│   ├── sources.md             How to check each source, with entry links / 各来源怎么查、入口链接
│   ├── verification-checklist.md   Verification checklist: pricing, signup, terms, validity, quota, card/phone checks / 核实清单：定价页、注册页、条款、有效期、额度、绑卡/手机号检查点
│   ├── exclusion-guide.md     Common exclusion cases and wording (from real exclusion records) / 常见排除情形与话术（来自实战排除记录）
│   └── hot-broadcast-guide.md Mode 2 handbook: keywords, heat judgment, verification, GitHub picks, broadcast dedup / 模式二实操手册：关键词、热度判断、核实、GitHub 项目挑选、播报去重
├── examples/
│   ├── sample-report.md       Sample report (Groq / Neon / Colab — three real reported offers) / 样例汇报（Groq / Neon / Colab 三条真实已报项目）
│   └── sample-broadcast.md    Sample broadcast (real 2026-11-28 broadcast: X 3 stories + GitHub 3 projects) / 样例播报（2026-11-28 当天真实播报的 X 3 件 + GitHub 3 个项目）
└── scripts/
    └── check_seen.py          Tool: check whether an offer is already in the seen-file / 小工具：查一个项目是否已在 seen-file 里
```

## Install on other tools / 跨平台安装

This skill uses the open SKILL.md standard (donated to the Linux Foundation on 2026-10-22). The content stays the same everywhere — only the install location differs.

本 skill 用的是开放标准 SKILL.md 格式（2026-10-22 已捐给 Linux 基金会），内容不用改，各家只是安装位置不同：

| Tool / 工具 | Install / 安装方法 |
| --- | --- |
| Claude Code | `npx skills add WanCai8908/warmth` |
| Codex | Copy the skill folder to `.agents/skills/warmth/` in the project, or `~/.agents/skills/warmth/` for your user account / 把 skill 文件夹拷到项目 `.agents/skills/warmth/`，或用户级 `~/.agents/skills/warmth/` |
| Antigravity / 反重力 | `npx skills add WanCai8908/warmth -a antigravity`, or copy to `.agents/skills/`; global: `~/.gemini/config/skills/` / 或拷到 `.agents/skills/`；全局 `~/.gemini/config/skills/` |
| Gemini CLI | Copy to `~/.gemini/skills/` or `~/.agents/skills/` / 拷到 `~/.gemini/skills/` 或 `~/.agents/skills/` |
| WorkBuddy （腾讯） | Copy the skill folder to `~/.workbuddy/skills/` and restart, or upload a ZIP from the sidebar "Expert-Skill Connector" / 把 skill 文件夹拷到 `~/.workbuddy/skills/` 后重启，或打 ZIP 从侧边栏“Expert-Skill Connector”上传 |
| MarsCode / 豆包 | SKILL.md is not natively supported: add a pointer rule in `.marscode/rules/warmth.md` so it reads `skills/warmth/SKILL.md` on related topics / 不原生支持 SKILL.md：在 `.marscode/rules/warmth.md` 里加一行指针规则，让它在相关话题时读 `skills/warmth/SKILL.md` |
| DeepSeek | No skill system of its own; plug the DeepSeek model into a host that supports skills (Claude Code / Codex, etc.) / 没有自己的 skill 系统；把 DeepSeek 模型接进 Claude Code / Codex 等支持 skill 的宿主里用 |

## Acknowledgements / 致谢与来源说明

- Patrol methods distilled from daily X freebie patrols, 2026-11-22 → 2026-11-26. / 巡查方法沉淀自 2026-11-22 至 2026-11-26 的每日 X 免费羊毛巡查实战。
- Leads come from vendors' official pages, GitHub, Product Hunt, Hacker News, Reddit, and aggregators like free-for.dev; every reported offer links to its official page, and the official terms at the time apply. / 免费资源线索来源包括各厂商官方页面、GitHub、Product Hunt、Hacker News、Reddit 与 free-for.dev 等聚合站；汇报中每条均附官方链接，以官方实时条款为准。
- This skill only discovers and reports — it never registers for any service on your behalf. Read the official terms before claiming a free offer. / 本 skill 只做发现与汇报，不替用户注册任何服务；领取免费资源前请自行阅读官方条款。
