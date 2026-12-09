# Microsoft Bing & IndexNow 官方文档精要

> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 1. AI 搜索答案内容优化指南

- **原文**：📖 [Optimizing Your Content for Inclusion in AI Search Answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers) — Microsoft Advertising 发布的 AI 搜索答案内容优化指南；指出 AI 助手不会像人一样通读整页，而是将页面拆解（parse）成可评估、可组合的模块化语义块（snippability）。〔文档 2025-10-08，核验 2026-12-09〕
- **重点实践**：
  - 保持页面 `<title>`、`H1` 与 meta description 语义一致，用清晰的 `H2` / `H3` 标题匹配用户真实问题，配合短段落、列表、表格和问答块。
  - 语言保持精确、事实有锚点、标点简洁（避免堆叠装饰符号、慎用破折号与空洞修饰），单句可脱离上下文独立理解。
  - 部署清晰的 JSON-LD Schema 结构化标记（如 Product、Review、FAQ、Event 等）。
  - 避免四大常见失误：长段文字墙、把关键答案藏在标签页或折叠菜单内、把核心信息只放在 PDF 中、把关键信息仅写在图片里（应提供 HTML 文本与 `alt`）。

## 2. Bing Webmaster Tools AI 效果监测演进（2026）

Bing 是首个在站长工具中原生公开 AI 引用与 Grounding 查询数据的主流搜索引擎：

1. **2026-02 Public Preview**：📖 [Introducing AI Performance in Bing Webmaster Tools Public Preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) — Bing Webmaster Tools 推出 AI Performance（Public Preview）的公告；展示网站在 Microsoft Copilot、Bing AI 摘要及部分合作体验中的总引用次数、日均被引用页面数、页面级引用分布、采样 **Grounding Queries** 与趋势曲线，建议配合 IndexNow 与 Bing Places 保持内容与本地信息新鲜。〔文档 2026-02-10，核验 2026-12-09〕
2. **2026-06 洞察扩展**：📖 [New AI Visibility Insights in Bing Webmaster Tools: Intents, Topics, Citation Share, Compare](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/) — 扩展四项全球预览能力：新增 **Intents**（意图分类）、**Topics**（将相关 Grounding Queries 聚成主题）、**Citation Share**（单查询下己方引用占全网引用比例，属观察指标非排名分数）与 **Compare**（跨时段叠加对比），用于按意图和主题评估 AI 可见度变化。〔文档 2026-06-16，核验 2026-12-09〕
3. **2026-10 主题组合视图**：📖 [Introducing Topics Portfolio (Beta) in AI Performance](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/) — 上线个性化主题组合视图，按主题集群展示整体 AI 需求规模（**Topic Size**）、竞争站点数（**Sites Cited**）、查询数（**Queries**）以及竞品被引用而己方缺失的 **Opportunity Queries**（引用量以区间展示）；因属 AI 分类 Beta 版，仅作方向性规划参考并注意过滤竞品品牌词。〔文档 2026-10-13，核验 2026-12-09〕

## 3. Training vs. Grounding 分离控制（2026-10-30 重大变更）

- **原文**：📖 [Your Content, Your Choice: Clearer Preferences for Training and Grounding](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) — Microsoft 发布独立的 AI Training 与 AI Grounding 偏好控制及迁移时间表（不影响传统 Bing 搜索收录资格，未配置时两者默认 `Allow`）。〔文档 2026-10-30，核验 2026-12-09〕
- **关键机制与时间表**：
  - **AI Training**：基于 IETF AIPREF 草案的共享 `robots.txt` 训练偏好（`User-Agent: __usage_ai-training`），并支持页面级 `<meta name="Bingbot" content="ai-training:disallow">` 或 `X-Robots-Tag: Bingbot: ai-training:disallow` 覆盖 `robots.txt`。
  - **AI Grounding**：仅限页面级独立控制（无全站 `robots.txt` 开关），通过 `<meta name="Bingbot" content="ai-grounding:...">` 或 `X-Robots-Tag` 设置，支持 `Disallow`（完全禁止接地）以及新增的 **`DisallowExtended`**（`ai-grounding:disallowextended`，仅允许用于 Microsoft 自有体验如 Bing AI Mode / AI Overview / Copilot / Microsoft 365，排除面向第三方 API / Web IQ / Foundry 的接地服务）。
  - **生效与迁移节点**：
    - **2026-12-15**：Bing Webmaster Tools 开放针对既有 `NoArchive` / `NoCache` 站点的过渡接地偏好登记。
    - **2027-02-01**：Microsoft 抓取时开始按新的 AI Training 与 AI Grounding 偏好执行。
    - **2027-03-01**：若站点仍只使用旧的 `NoArchive` / `NoCache` 作为 AI 控制信号，之后将不再被读取为 AI 训练或接地偏好；既有用户需在此前发布新页面标记并在 BWT 登记过渡接地偏好（过渡设置有效期至重抓发现新标记或 **2027-09-30** 先到者为准）。

## 4. Bing 基础指南、爬虫与 IndexNow

| 文档 | 说明 | 链接 |
|---|---|---|
| 📖 Bing Webmaster Guidelines | Bing 抓取、索引、排序、Copilot 与 Grounding API 入选合规总规范；系统列出 22 条最佳实践（IndexNow 流式推送、Sitemap 仅列规范页、301 永久 / 302 限 2 天内、避免依赖客户端渲染、单页聚焦单主题且核心信息前置、明确实体定义）与违规清单（含规模化无审核自动生成及 Prompt Injection / AI 操纵）。〔文档日期未见，核验 2026-12-09〕 | https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a |
| 📖 Which Crawlers Does Bing Use | 官方爬虫清单与验证说明，列出 `Bingbot`（主抓取器，渲染引擎跟随最新稳定版 Edge）、`AdIdxBot`、`BingPreview`、`MicrosoftPreview` 与 `BingVideoPreview` 的桌面/移动 UA；真伪通过 Verify Bingbot 工具核验，抓频通过 `robots.txt` 与 BWT 按小时 Crawl control 管理。〔文档日期未见，核验 2026-12-09〕 | https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0 |
| 📖 Bing `data-nosnippet` 支持 | 控制特定 DOM 区域不参与 Bing 搜索摘要与 Copilot 生成回答，同时保持页面正常索引与参与排序；直接加在目标 HTML 元素上，与页面级 `noindex` / `nosnippet` / `max-snippet` 互补，可用 BWT URL Inspection 核对重抓时间。〔文档 2025-10-15，核验 2026-12-09〕 | https://blogs.bing.com/webmaster/2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/ |
| 📖 IndexNow 官方文档 | 实时 URL 变更推送协议官方文档，提交会被自动共享给所有参与搜索引擎；单条用 GET、批量用 POST JSON（单次上限 10,000 URL），需在站点根目录（推荐）或 `keyLocation` 托管 8–128 位 UTF-8 密钥文本文件验权，按 HTTP 200/202/400/403/422/429 处理回执。〔文档日期未见，核验 2026-12-09〕 | https://www.indexnow.org/documentation |
