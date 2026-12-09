# 官方文档总索引与关键时间线

> 本目录汇总传统 SEO 与生成式搜索（GEO / AEO / Agentic Web）的一手官方文档。所有 URL 均已于 **2026-12-07** 实测核验可访问（HTTP 200）。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 分平台文档入口

- [Google Search & AI](google-search-and-ai.md) — Search Central 基础规范、AI Overviews / AI Mode、GSC 生成式 AI 效果报告、IETF AIPREF 共享训练控制、爬虫与 User-Triggered Fetchers
- [Microsoft Bing & IndexNow](bing-and-indexnow.md) — AI 搜索答案指南、Bing Webmaster Guidelines、AI Performance / Citation Share / Topics Portfolio、Training vs Grounding 偏好控制、IndexNow
- [AI 爬虫与平台文档](ai-crawlers-and-platforms.md) — OpenAI（Crawlers / Business Hub / Commerce / Agent Access / WebMCP）、Anthropic、Perplexity、Apple、Meta、Amazon、Cloudflare 与区域搜索引擎
- [开放 Web 与 Agentic 标准](open-standards.md) — RFC 9309、Sitemaps.org、Schema.org、UCP、ACP、W3C WebMCP、Content Signals、RSL 1.0、`/llms.txt`、Lighthouse

---

## 2025–2026 官方关键动态时间线（已核验）

| 日期 | 平台 / 标准 | 核心变更 | 一手来源 |
|---|---|---|---|
| 2025-10 | Microsoft Advertising | 发布《Optimizing Your Content for Inclusion in AI Search Answers》，提出 AI 解析、Snippability 与结构化块建议〔文档 2025-10-08，核验 2026-12-09〕 | 📖 [Microsoft Ads Blog](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers) |
| 2025-10 | Microsoft Bing | 支持 HTML `data-nosnippet` 属性〔文档 2025-10-15，核验 2026-12-09〕 | 📖 [Bing Webmaster Blog](https://blogs.bing.com/webmaster/2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/) |
| 2025-12 | RSL Collective | 发布 RSL 1.0 机器可读 AI 授权标准〔文档日期未见，核验 2026-12-09〕 | 📖 [rslstandard.org](https://rslstandard.org/) |
| 2026-02 | Microsoft Bing | Bing Webmaster Tools 上线 **AI Performance（Public Preview）**，首次提供 Grounding Queries 与引用页面数〔文档 2026-02-10，核验 2026-12-09〕 | 📖 [Bing Webmaster Blog](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) |
| 2026-05 | Google | 推出 **AI Optimization Guide**，明确优化生成式 AI 特性仍是 SEO，并给出官方辟谣清单〔文档 2026-05-15，核验 2026-12-09〕 | 📖 [Google Search Central Blog](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing) |
| 2026-06 | Google | Search Console 上线 **Search Generative AI performance reports**〔文档 2026-06-03，核验 2026-12-09〕 | 📖 [Google Search Central Blog](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) |
| 2026-06 | Microsoft Bing | AI Performance 扩展 **Intents、Topics、Citation Share、Compare**〔文档 2026-06-16，核验 2026-12-09〕 | 📖 [Bing Search Blog](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/) |
| 2026-10 | Microsoft Bing | AI Performance 上线 **Topics Portfolio (Beta)**〔文档 2026-10-13，核验 2026-12-09〕 | 📖 [Bing Webmaster Blog](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/) |
| 2026-10-30 | Google | 宣布支持基于 IETF AIPREF 的跨平台 **共享 AI 训练控制 token**（与 `Google-Extended` 并行，目标 2027 落地）〔文档 2026-10-30，核验 2026-12-09〕 | 📖 [Google Search Central Blog](https://developers.google.com/search/blog/2026/10/ai-training-control) |
| 2026-10-30 | Microsoft Bing | 发布 **AI Training 与 AI Grounding** 分离控制（含 `DisallowExtended`，2027-02-01 生效，2027-03-01 后取代 `NoArchive`/`NoCache`）〔文档 2026-10-30，核验 2026-12-09〕 | 📖 [Bing Search Blog](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) |
| 2026-11-16 | Google | Search Analytics API 新增 `brandedClassification`、`webMultimodal` 与多国家/多设备组合筛选〔文档 2026-11-16，核验 2026-12-09〕 | 📖 [Google Search Central Blog](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) |
| 2026-12-01 | Google | Search Console 扩展生成式 AI 报告：**AI Query Groups 与 Impression Share、AI Clicks & CTR、Platform Properties 报告、Property Groups 统一视图**〔文档 2026-12-01，核验 2026-12-09〕 | 📖 [Google Search Central Blog](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) |
| 2026-12-01 | Google | 发布《How to be heard within the AI search conversation》，解释长对话式查询（AI Mode 平均长度达传统搜索 3 倍）与跨媒介引用策略〔文档 2026-12-01，核验 2026-12-09〕 | 📖 [Google Search Central Blog](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) |
