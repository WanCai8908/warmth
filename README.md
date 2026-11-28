# warmth · 免费羊毛巡查 skill

每天到全网巡查真正免费的资源与羊毛，只报**不用绑卡、不用手机号**的 $0 offer。另有模式二：每天播报 AI 圈热点——X 上 3 件 AI 大事件 + GitHub 上 2 到 3 个最热 AI 项目（带星标数）。

## 这是什么

一个给 AI 助手用的 skill：每天（或按需）到 X、GitHub、Product Hunt、Hacker News、Reddit、官方博客和免费资源聚合站巡查一遍，把新发现的免费资源核实清楚再汇报；不符合的直接排除并记下原因；没找到新的就不打扰。

另有模式二：每天播报 AI 圈热点（X 上 3 件 AI 大事件 + GitHub 上 2 到 3 个最热 AI 项目，带星标数），来自 2026-11-23 起每天跑的播报实战。

它来自 2026 年 11 月连续 5 天的实战巡查沉淀：已报 10 个项目（Groq、Daytona、Neon、Z.AI、Gemini、InstaBox、OpenRouter、Prized、TeraBox、Google Colab），排除 40 多条。实战里踩过的坑都写进了规则里。

## 能干什么

- **巡查 7 类来源**：X / Twitter、GitHub Trending 与搜索、Product Hunt、Hacker News、Reddit、官方博客与更新日志、免费资源聚合站与 Newsletter。
- **覆盖 11 个类别**：云服务器 / VPS、容器与 PaaS、域名与 DNS、GPU / AI 算力、LLM API、数据库、对象存储与网盘、开发工具与 SaaS、eSIM 与流量、设计与媒体素材、教育课程。
- **硬规则**：不绑卡、不填手机号、只报 $0、试用期到期后会怎样必须说清、只发现不注册。
- **去重**：seen-file 机制，已报过、已排除过的永不重复报、永不重复核查。
- **核实**：官方定价页 + 注册页逐项核对清单，核实不了就不报；官网说法和博客说法矛盾时以官网为准。
- **模式二：播报 AI 热点**：每天 X 上 3 件 AI 大事件 + GitHub 上 2 到 3 个最热 AI 项目，带星标数；GitHub 项目单独记一份播报去重文件，报过的不重复。

## 目录结构

```
warmth/
├── README.md                  仓库首页（本文件）
├── SKILL.md                   skill 主文件：铁律、巡查范围、工作流、去重、汇报格式
├── references/
│   ├── sources.md             各来源怎么查、入口链接
│   ├── verification-checklist.md   核实清单：定价页、注册页、条款、有效期、额度、绑卡/手机号检查点
│   ├── exclusion-guide.md     常见排除情形与话术（来自实战排除记录）
│   └── hot-broadcast-guide.md 模式二实操手册：关键词、热度判断、核实、GitHub 项目挑选、播报去重
├── examples/
│   ├── sample-report.md       样例汇报（Groq / Neon / Colab 三条真实已报项目）
│   └── sample-broadcast.md    样例播报（2026-11-28 当天真实播报的 X 3 件 + GitHub 3 个项目）
└── scripts/
    └── check_seen.py          小工具：查一个项目是否已在 seen-file 里
```

## 安装使用

```bash
npx skills add WanCai8908/warmth
```

装好后直接对助手说：

- “每天帮我找免费羊毛”——按工作流跑一次完整巡查。
- “有没有免费的 GPU？”——只巡查指定类别。
- “巡查一下 Product Hunt”——只巡查指定来源。
- “今天 AI 有什么大事？”——跑一次模式二播报。

第一次使用前，先定一个去重文件（seen-file）的存放路径，例如 `~/workspace/warmth/seen.md`，按 `SKILL.md` 里“去重机制”一节的格式建好（已报区 + 已排除区）。巡查开始前先读它，巡查结束时把新条目写进去。

## 跨平台安装

本 skill 用的是开放标准 SKILL.md 格式（2026-10-22 已捐给 Linux 基金会），内容不用改，各家只是安装位置不同：

| 工具 | 安装方法 |
| --- | --- |
| Claude Code | `npx skills add WanCai8908/warmth` |
| Codex | 把 skill 文件夹拷到项目 `.agents/skills/warmth/`，或用户级 `~/.agents/skills/warmth/` |
| 反重力 Antigravity | `npx skills add WanCai8908/warmth -a antigravity`，或拷到 `.agents/skills/`；全局 `~/.gemini/config/skills/` |
| Gemini CLI | 拷到 `~/.gemini/skills/` 或 `~/.agents/skills/` |
| WorkBuddy（腾讯） | 把 skill 文件夹拷到 `~/.workbuddy/skills/` 后重启，或打 ZIP 从侧边栏“Expert-Skill Connector”上传 |
| 豆包 MarsCode | 不原生支持 SKILL.md：在 `.marscode/rules/warmth.md` 里加一行指针规则，让它在相关话题时读 `skills/warmth/SKILL.md` |
| DeepSeek | 没有自己的 skill 系统；把 DeepSeek 模型接进 Claude Code / Codex 等支持 skill 的宿主里用 |

## 硬规则（摘要）

1. 不绑卡、不填手机号——违反任何一条就不能报。
2. 只报 $0；试用期、一次性额度可以报，但到期后会怎样必须说清。
3. 只发现、不注册：不替用户注册、不填表单、不点领取按钮、不做需要登录的操作。
4. 核实不了就不报；不编造链接、不编造数字、不猜有效期。
5. 没找到新的就不打扰用户。
6. 模式二：只报 AI、只报核实过的真事、每天都发；GitHub 项目星标数写汇报当天的数字。

完整规则见 `SKILL.md`。

## 致谢与来源说明

- 巡查方法沉淀自 2026-11-22 至 2026-11-26 的每日 X 免费羊毛巡查实战。
- 免费资源线索来源包括各厂商官方页面、GitHub、Product Hunt、Hacker News、Reddit 与 free-for.dev 等聚合站；汇报中每条均附官方链接，以官方实时条款为准。
- 本 skill 只做发现与汇报，不替用户注册任何服务；领取免费资源前请自行阅读官方条款。
