# 09 · SEO 分析（SEO Analytics）

> 通过站长平台与网站分析工具建立“收录 → 曝光/AI 引用 → 点击 → 转化”的端到端度量闭环。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 关联官方文档

- 📖 [Performance Report 指南](https://support.google.com/webmasters/answer/7576553) — Search Console 搜索结果效果报告配置与口径说明，涵盖 Clicks / Impressions / CTR / Average position 四指标、六维度及文本/多模态/图片/视频/新闻搜索类型；图表与查询/国家/设备按属性聚合，页面/搜索外观按页面聚合，排查合计数差异时需核对聚合口径。〔文档日期未见，核验 2026-12-09〕
- 📖 [Using Search Console and GA4 Data for SEO](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console) — 联合 GSC（点击前搜索真相源）与 GA4（站内行为真相源）的指南及 Looker Studio 模板，系统解释点击数与会话数大差异的 8 类主因（部署、Consent、GSC 固定 PT 时区、归因、规范 URL、分类口径、非 HTML 页、机器人过滤）；深度归因建议两者均导出至 BigQuery 合并。〔文档 2026-01-07，核验 2026-12-09〕
- 📖 [Deeper insights into your Search generative AI and property group performance](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 扩展四项 GSC 能力：Insights 中的 **AI Query Groups 与 Impression Share**（曝光 >100 的词组按 5 档 20% 区间展示）、生成式 AI 报告的 **AI Clicks & CTR**、**Platform Properties**（YouTube / Instagram / TikTok / X）AI 效果报告，以及 **Property Groups** 跨渠道统一总览；用于定位话题缺口与品牌跨平台 AI 流量归因。〔文档 2026-12-01，核验 2026-12-09〕
- 📖 [New filtering and reporting capabilities in the Search Analytics API](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) — Search Analytics API 新增 `brandedClassification`（品牌/非品牌词拆分，限符合条件站点）、`type: webMultimodal`（Lens / 圈选搜索 / 传图搜索，同步支持 BigQuery 导出）与 `filterLists` 多国家/多设备单次组合筛选；用于自动化看板与跨区域监控。〔文档 2026-11-16，核验 2026-12-09〕
- 📖 [Introducing the next generation of Google Analytics (GA4 Overview)](https://support.google.com/analytics/answer/10089681) — Google Analytics 4 官方总览，说明其基于事件而非会话同时采集网站与 App 数据，内置无 Cookie 测量、关键事件建模、预测能力与媒体平台直连（标准版 UA 已于 2023-07-01 停收数据，360 版于 2024-07-01 停止）；新站按首次配置或 CMS 原生集成接入。〔文档日期未见，核验 2026-12-09〕
- 📖 [Debug Search Traffic Drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) — 自然搜索流量下跌排查指南，梳理算法更新、技术故障、安全、垃圾/人工处置、季节性/兴趣变化与改版迁移 6 类主因及数据异常；排查时先将 GSC 拉至 16 个月同比对比、拆分搜索类型与页面 Clicks Difference，再对照 Google Trends 判断是否全网波动。〔文档 2025-12-10，核验 2026-12-09〕
- 📖 [Introducing AI Performance in Bing Webmaster Tools Public Preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) — Bing Webmaster Tools 推出 AI Performance（Public Preview）的公告；展示网站在 Microsoft Copilot、Bing AI 摘要及部分合作体验中的总引用次数、日均被引用页面数、页面级引用分布、采样 **Grounding Queries** 与趋势曲线，建议配合 IndexNow 与 Bing Places 保持内容与本地信息新鲜。〔文档 2026-02-10，核验 2026-12-09〕
- 📖 [New AI Visibility Insights in Bing Webmaster Tools: Intents, Topics, Citation Share, Compare](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/) — 扩展四项全球预览能力：新增 **Intents**（意图分类）、**Topics**（将相关 Grounding Queries 聚成主题）、**Citation Share**（单查询下己方引用占全网引用比例，属观察指标非排名分数）与 **Compare**（跨时段叠加对比），用于按意图和主题评估 AI 可见度变化。〔文档 2026-06-16，核验 2026-12-09〕

## 子主题目录

### Google Analytics 4
监测自然搜索流量质量、着陆页参与度、关键事件（Key Events）以及 AI 助手引荐渠道（含 `utm_source=chatgpt.com` 等显式来源与无 Referrer 流量拆解）。

### Google Search Console
使用性能报告、Search Generative AI 效果报告、Property Groups（汇总官网与 YouTube/社媒账号表现）、URL 检查与索引覆盖报告。

### Bing 网站管理员工具
查看 Bing 经典搜索表现与 **AI Performance**（Grounding Queries、Citation Share、Compare、Topics Portfolio Beta），并管理 IndexNow 提交状态。

### 排名追踪
按设备、国家/地区与搜索意图分层追踪核心词与长尾词位置波动，同时结合 SERP 特性与 AI Overviews 触发比例评估可见度。

### 转化追踪
把自然搜索与 AI 引荐流量绑定到注册、留资、试用或下单事件，衡量商业产出而非只看表面点击。

### SEO 仪表盘
整合 GSC Search Analytics API、GA4 Data API 与 Bing Webmaster 数据，定期监控趋势异常、核心更新影响与高潜机会页面。
