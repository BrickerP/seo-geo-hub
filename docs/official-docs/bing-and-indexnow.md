# Microsoft Bing & IndexNow 官方文档精要

## 1. AI 搜索答案内容优化指南

- **原文**：[Optimizing Your Content for Inclusion in AI Search Answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers)（2025-10）
- **核心思路**：AI 助手不是从头到尾阅读整页，而是将页面拆解（parse）成可检索、可引用的语义块（snippability）。
- **重点实践**：
  - 使用语义清晰的 `H1` / `H2` / `H3` 标题匹配用户真实问题，配合短段落、列表、表格和问答块。
  - 语言保持精确、事实明确，减少空洞修饰与冗长排版。
  - 部署清晰的 Schema 结构化标记（如 Product、Review、FAQ 等）。
  - 避免把关键信息藏在标签页、折叠面板、复杂 JS 渲染或纯图片文本中，并确保未误封 `Bingbot`。

## 2. Bing Webmaster Tools AI 效果监测演进（2026）

Bing 是首个在站长工具中原生公开 AI 引用与 Grounding 查询数据的主流搜索引擎：

1. **2026-02 Public Preview**：[Introducing AI Performance in Bing Webmaster Tools Public Preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)
   - 展示网站在 Copilot 与 Bing AI 生成答案中的总引用次数、每日平均被引用页面数、页面级引用分布以及触发引用的 **Grounding Queries**。
2. **2026-06 洞察扩展**：[New AI Visibility Insights in Bing Webmaster Tools: Intents, Topics, Citation Share, Compare](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/)
   - 新增 **Intents**（意图分类）、**Topics**（主题聚拢）、**Citation Share**（在特定 Grounding 查询下的引用份额占比）与 **Compare**（对比分析）。
3. **2026-10 主题组合视图**：[Introducing Topics Portfolio (Beta) in AI Performance](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/)
   - 按主题集群展示整体 AI 需求规模（Topic Size）、竞争站点数（Sites Cited）与竞品被引用而己方缺失的机会查询。

## 3. Training vs. Grounding 分离控制（2026-10-30 重大变更）

- **原文**：[Your Content, Your Choice: Clearer Preferences for Training and Grounding](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/)
- **关键机制与时间表**：
  - **AI Training**：基于 IETF AIPREF 方向的共享 `robots.txt` 训练偏好，并支持页面级覆盖 `robots.txt`。
  - **AI Grounding**：页面级独立控制内容是否用于生成式回答接地，支持 `Disallow`（完全禁止接地）以及新增的 **`DisallowExtended`**（仅允许用于 Microsoft 自有体验如 Bing AI Mode / AI Overview / Copilot / Microsoft 365，排除面向第三方 API / Foundry 的接地服务）。
  - **生效与迁移节点**：
    - **2027-02-01**：Microsoft 抓取时开始按新偏好执行。
    - **2027-03-01**：若站点仍只使用旧的 `NoArchive` / `NoCache` 作为 AI 控制信号，之后将不再被读取为 AI 训练或接地偏好；需要使用新控制或先在 Bing Webmaster Tools 登记过渡设置。

## 4. Bing 基础指南、爬虫与 IndexNow

| 文档 | 说明 | 链接 |
|---|---|---|
| Bing Webmaster Guidelines | Bing 抓取、索引、排序与合规总规范 | https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a |
| Which Crawlers Does Bing Use | 官方爬虫清单与验证说明 | https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0 |
| Bing `data-nosnippet` 支持 | 控制特定 DOM 区域不参与摘要/引用片段 | https://blogs.bing.com/webmaster/2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/ |
| IndexNow 官方文档 | Bing / Naver / Yandex 等支持的实时推送协议（注：Google 不使用 IndexNow） | https://www.indexnow.org/documentation |
