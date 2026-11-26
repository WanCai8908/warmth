# 巡查来源手册（sources）

每个来源怎么查、入口在哪、注意什么。巡查时按优先级从上往下走，不用每个来源都翻到底。

## 1. X / Twitter（优先级最高，爆料最快）

- **入口**：网页搜索为主。X 不在多数搜索工具的覆盖范围内，直接搜帖子经常搜不到。
- **查法**：用网页搜索搜 `site:x.com` 或 `site:twitter.com` + 类别关键词（中英文都搜），时间范围限定在过去 24 小时左右。
- **常用搜索词**：
  - 中文：免费 VPS、免费服务器、免费 GPU、免费域名、免费 AI、免费 eSIM、免绑卡、不用绑卡、不用手机号
  - 英文：free VPS, free tier, free credits, free GPU, free domain, free AI credits, no credit card, no phone verification, free trial no card
- **注意**：
  - 搜索引擎很少返回 x.com 的帖子直链。**搜不到直链不要编造帖子链接**，以官方页面链接为准汇报。
  - 帖子本身只是线索，必须到官方页面核实（见 `verification-checklist.md`）。
  - 优先看官方账号、可信博主的帖子；匿名小号、无头像、无历史的账号发的要多留个心眼。

## 2. GitHub Trending 与搜索

- **入口**：
  - Trending：https://github.com/trending（可按语言和时间范围 Today / This week / This month 筛）
  - 搜索：https://github.com/search?q=free+tier&type=repositories
- **查法**：用类别关键词 + `free` / `free-tier` / `free-tier` 搜索仓库；看 Trending 里新上榜的工具类项目，很多会在 README 里写免费档或免费额度。
- **注意**：
  - GitHub 项目本身是开源代码，不是“免费 offer”；要报的是项目提供的免费服务/额度，不是项目本身。
  - 有些项目是免费额度聚合清单（如 free-for.dev 的仓库），可以顺着清单再挖。

## 3. Product Hunt

- **入口**：https://www.producthunt.com（Today / 搜索 `free`）
- **查法**：看当日和当周新品，重点看带 `Free` 标签、写着 free tier / free credits 的产品；也可以直接搜 `free`。
- **注意**：Product Hunt 上的产品很多是“免费试用 + 付费订阅”，要到官网定价页核实是不是真免费、要不要绑卡。

## 4. Hacker News

- **入口**：https://news.ycombinator.com（首页、Show HN：https://news.ycombinator.com/show）
- **查法**：浏览 Show HN 和首页；用站内搜索搜 `free tier`、`free credits`、`free VPS` 等。
- **注意**：HN 讨论质量高，评论区经常有人指出“其实要绑卡”“额度很小”等坑，值得看评论再下结论。

## 5. Reddit

- **入口**：各版块的新帖与热帖。
- **相关版块**：
  - r/Freebies —— 免费东西汇总
  - r/selfhosted —— 自托管与免费服务
  - r/cloudcomputing —— 云服务免费档讨论
  - r/opensource —— 开源项目
  - r/Frugal —— 省钱技巧与免费资源
  - r/eSIM —— eSIM 免费试用与优惠
  - r/LocalLLaMA、r/StableDiffusion 等 AI 版块 —— 免费算力与 API
- **查法**：按版块看当日新帖，用类别关键词站内搜索。
- **注意**：Reddit 帖子里的推荐链接要到官网核实；版块里常有推广帖和钓鱼链接，域名要看清楚。

## 6. 官方博客与更新日志

- **入口**：各大厂商的 blog / changelog 页面。
- **重点厂商**（举例，按需补充）：
  - AI：OpenAI、Anthropic、Google AI、Z.AI、Groq、OpenRouter、Mistral
  - 云与开发：Cloudflare、GitHub、Vercel、Netlify、Render、Fly.io、Supabase、Neon
  - 其他：Kaggle、Hugging Face、Daytona
- **查法**：定期扫一遍这些厂商的博客首页和 changelog；也可以用网页搜索搜 `site:厂商域名 blog free`。
- **注意**：厂商自己发布的免费档、限时免费、额度赠送最可信，是核实环节的最终依据。

## 7. 免费资源聚合站与 Newsletter

- **free-for.dev**：https://free-for.dev —— 开发者免费档清单（GitHub 仓库：github.com/ripienaar/free-for.dev），按类别整理了很多免费服务，是挖新资源的好起点。注意清单本身可能过时，照着清单找到的项目仍要到官网核实。
- **TLDR Newsletter**：https://tldr.tech —— 每日科技简报，常有新工具和免费档消息。
- **Console.dev**：https://console.dev —— 每周开发者工具简报。
- **Bytes**：https://bytes.dev —— JavaScript 生态简报，偶有免费工具。
- **其他聚合**：免费资源合集类 GitHub awesome 清单（如 awesome-free、awesome-selfhosted），顺着清单挖。
- **注意**：聚合站和 Newsletter 只是线索入口，照样要到官网核实；清单里的项目可能已经改条款或下线。
