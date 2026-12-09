# 08 · AI SEO 实战手册（GEO / AEO Playbook）

> 本页把社区精选资源 • [wespreadjam/aeo-resources](https://github.com/wespreadjam/aeo-resources)（MIT，2026-10 建库）的实战精华**翻译重写**并纳入本仓「一手核验」体系，与 [README](README.md) 的官方文档索引互补：README 讲「平台规则与合规」，本页讲「怎么真正拿到 AI 引用」。
>
> **核验声明**：下文数据点（引擎引用源占比、域名重叠率、零点击比例等）均转引自第三方 benchmark 或论文，非本仓独立复核；工具描述来自各产品公开页，非独立评测。接入生产前请按「一手来源」自行复核。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

---

## 一、核心命题

问题已从「我能不能排上搜索结果页」变成「模型回答时会不会引用我」。

- **SEO**：目标是 10 条蓝色链接里的排名。
- **GEO/AEO**：目标是**一个答案里的引用席位**。

一套生成式引擎的工作方式：接收问题 → 从多来源检索 → 用 LLM 汇总成一个答案 → 只 credit 其中一部分来源。**挤进被 credit 的集合，就是全部游戏**（与 Princeton GEO 论文 arXiv 2311.09735 的框架一致）。

---

## 二、SEO vs GEO 对照

| 维度 | SEO | GEO |
|---|---|---|
| 载体 | 10 条链接 | 一个答案 |
| 信号 | 外链、PageRank | 事实、实体、引用、时效性 |
| 指标 | 排名、点击 | 引用份额、准确性 |
| 竞争对手 | SERP 邻居 | 同一答案里的其他来源 |
| 单元 | 关键词 → 页面 | prompt → 事实 |
| 迭代周期 | 周 | 天 |

**仍然沿用**：干净 HTML、canonical、结构化数据、速度、深度与权威、外链（作为权威代理）。
**新增打法**：实体 > 关键词（schema.org / JSON-LD）、事实密度、文内引用一手来源、`llms.txt`、Reddit/HN/YouTube/GitHub 作为一等引用源。
**已失效**：关键词堆砌、门页（doorway page）、无事实的「比对手更长」、需登录/不可抓取的文档（不可抓取 = 不可引用）。

---

## 三、分引擎引用逻辑（必须分引擎优化）

各引擎引用源**几乎不重叠**（社区 benchmark 称 ChatGPT 与 Perplexity 域名重叠仅 ~11%），不能用一套内容通吃。

| 引擎 | 检索/数据基础 | 偏好来源 | 取胜要点 |
|---|---|---|---|
| **ChatGPT** | 训练数据 + Bing 检索 | Wikipedia(~48%) | 进入权威 roundup、密集文档；更新慢，引用一旦形成较稳定 |
| **Perplexity** | 实时 web 优先 | Reddit(~47%) | 新鲜日期、一手来源、真实 Reddit 存在感；每答引用 ~22 源（ChatGPT ~8） |
| **Google AI Overviews** | 接地于 Google 索引 | YouTube(~23%) | 沿用 Google SERP 排名逻辑 + 多模态；零点击严重 |
| **Claude** | 训练数据为主，可开 web search | — | 干净 Markdown 文档、结构化内容；行为接近 ChatGPT |
| **Copilot / Bing Chat** | Bing 索引 | — | Bing SEO 重新变得重要 |
| **编码 agent（Cursor / Claude Code / Devin）** | 实时拉取你的 docs 进上下文 | — | Markdown、稳定 URL、`llms.txt`、可运行代码；quickstart 跑不通就丢装机 |

> 零点击背景：社区研究（SparkToro via Search Engine Land）称 2026 年 1–4 月美国 Google 搜索 **68% 无点击**（2024 为 60%）。

---

## 四、90 天落地清单（改写自 practical.md）

### Day 1 — 建立基线
选 20 个 prompt，分四桶：
- buyer：`最佳 [品类] 给 [人群]`
- compare：`X vs Y`
- execute：`如何用 [产品] 做 [任务]`
- edge：`[产品] 是否支持 [约束]`

在 ChatGPT / Perplexity / Google AI Mode / Claude 上跑，记录：**是否出现(present) / 是否被引用(cited, 记 URL) / 是否准确(accurate)**。这是基线。

### Week 1 — 技术准入
- 根目录上线 `llms.txt`：📖 [llmstxt.org](https://llmstxt.org/) — Jeremy Howard 提出的 `/llms.txt`（当前 v2.1）规范提案，建议在站点根或子路径提供结构化 Markdown 导航（必需 H1，可选引用摘要、`Base URL:` 与 H2 文件列表），并为页面提供 `.md` 副本及 `rel="alternate" type="text/markdown"` / `rel="describedby"` 链接关系；已被 Mintlify、OpenAI / Anthropic / Gemini 文档站及 Lighthouse 代理浏览检查采用（注：Google Search 已在官方文档明确表示本身不使用该文件）。〔文档 2024-09-03，核验 2026-12-09〕
- 检查 `robots.txt`：`GPTBot`、`ClaudeBot`、`PerplexityBot`、`Google-Extended`，**有意识地**决定放行策略。
- 给 docs 与对比页加 schema.org `SoftwareApplication` + `TechArticle`。
- 文档在**无 JS 环境（SSR）**下必须可读。

> **与 Google 官方立场边界**：上述 `llms.txt` 与 `TechArticle` 建议主要服务于编码 Agent（Cursor / Claude Code 等）和社区通用语义场景；Google Search 已在 [Google Search & AI 官方文档精要](../../docs/official-docs/google-search-and-ai.md) 明确表示本身不使用 `llms.txt`、不要求为生成式 AI 搜索单独添加专用 schema，且 Google Search Gallery 仅支持通用 `Article`（不含 `TechArticle` 富结果）。落地时应按目标引擎分开权衡。

### Weeks 2–4 — 事实密度（论文第一杠杆）
每个 top-10 页面添加：
- 3 个统计数字（用「10k events/sec」而非「快」）
- 3 个一手来源引用
- 1 条具名引语

### Weeks 2–4 — 开发者工具页
1. 兼容性矩阵（表格）
2. 诚实对比页（**写出自己的局限**）
3. 用 Claude Code / Cursor 实测过的 quickstart
4. 从头部 2 个竞品出发的迁移指南
5. 带日期的 changelog

### 持续动作
- **Reddit**：找 5 个 subreddit，创始人账号每周 1 条真实回答，拒绝 spam。
- **Hacker News**：Show HN + 技术帖里有质量的评论。
- **每月**：重跑 20 个 prompt，发现事实错误 → 修源头（旧帖、过时文档、错误评论）。

### 90 天目标
- top 20 prompt 引用份额提升 2–5×
- 0 个持续性事实错误
- 1 个经 agent 实测的 quickstart
- 月度测量循环跑起来

---

## 五、测量与工具选型

**DIY 基线（前 30 天够用）**：一张表（prompt × 引擎 × 日期）+ 各家免费额度 + 每月 2 小时。规模到 ~50 prompt × 4 引擎 × 每周 时再考虑付费平台。

**选型五问**（改写自 tools.md）：
1. 要「只追踪」还是「能修复」？AI 管线营收低于 $5k/月先只追踪；以上再买修复能力。
2. 是否要单独看编码 agent？是则选能拆分 chat 与 agent 的工具，或自建 eval harness。
3. 能否看到**原始答案 + URL + prompt 变体**？不能就否决。
4. 结果能否对上你手动在 ChatGPT 的查询？对不上就否决。
5. 价格只在功能范围匹配后才考虑。

> 社区清单提及的工具（Profound / Peec / Otterly / Gauge / Jam 等）描述均来自公开页、非独立评测；其中部分清单存在自家产品倾向，选型时保持警惕。

---

## 六、关键论文与批判（勿盲信）

- **GEO: Generative Engine Optimization**（Aggarwal et al., KDD 2024，[arXiv 2311.09735](https://arxiv.org/abs/2311.09735)）：提出 geo-bench（~10k 查询 / 9 领域），针对性手法最高提升 40% 可见度；**最强 = 加统计、引用来源、加引语**，最弱 = 关键词堆砌、流畅度改写。
- **The False Promise of Source-Cited Responses**（Microsoft Research, [arXiv 2410.22349](https://arxiv.org/abs/2410.22349)）：模型会引用**并不支撑其论断**的来源 → 准确性同样重要。
- **Evaluating Verifiability in Generative Search Engines**（Stanford, [arXiv 2304.09848](https://arxiv.org/abs/2304.09848)）：跨 Bing Chat / Perplexity / YouChat 的引用 precision/recall 基准。
- **Lost in the Middle**（Stanford, [arXiv 2307.03172](https://arxiv.org/abs/2307.03172)）：模型更关注上下文首尾 → 关键事实前置。
- **方法论批判**（blckalpaca）：认为「加统计提升」部分是 prompt artifact，作为反方平衡视角。

---

## 参考

- • [wespreadjam/aeo-resources](https://github.com/wespreadjam/aeo-resources) — 社区整理的 AEO/GEO 实践与资源仓库
- • [wespreadjam/openaeo](https://github.com/wespreadjam/openaeo) — 开源 AEO 审计 Skill 与方法论仓库
- 本仓官方文档索引：[Google Search & AI](../../docs/official-docs/google-search-and-ai.md) · [Bing & IndexNow](../../docs/official-docs/bing-and-indexnow.md) · [AI 爬虫与平台文档](../../docs/official-docs/ai-crawlers-and-platforms.md) · [开放标准](../../docs/official-docs/open-standards.md)