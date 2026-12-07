# Google Search & AI 官方文档精要

## 1. AI 搜索（AI Overviews / AI Mode）核心立场

- **主文档**：[Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)（发布公告：[A new resource for optimizing for generative AI in Google Search](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing)）
- **核心结论**：Google 明确将 AEO/GEO 视为围绕搜索体验的同一件事——底层仍基于核心搜索排序与质量系统，叠加 **RAG / Grounding** 与 **Query Fan-Out** 机制。
- **准入底线**：页面必须可抓取、可索引、允许展示摘要（snippet），且站点未在 Search Console 中排除 [Search generative AI control](https://support.google.com/webmasters/answer/16908024)。
- **官方辟谣（不需要做的事）**：
  - 不需要为 Google 搜索创建 `llms.txt`、Markdown 副本或专用 AI 文本文件（Google Search 忽略它们，既不加分也不减分）。
  - 不需要把文章人为切分成 AI 碎片（chunking）。
  - 不需要为了迎合模型而写成非自然语调，也不需要刷低质提及。
- **2026-12-01 最新实战指南**：[How to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation)
  - 指出 AI Mode 的平均查询长度已达到传统搜索的 **3 倍**；AI 回答会同时引用网页、博客、讨论帖、视频与社媒内容来呈现跨网对话。

## 2. 基础准入、内容质量与第三方工具评估

| 主题 | 核心要点 | 官方链接 |
|---|---|---|
| Search Essentials | 技术准入底线、反作弊规则与核心最佳实践 | https://developers.google.com/search/docs/essentials |
| Spam Policies | 规模化低质内容滥用（Scaled Content Abuse）与站点声誉滥用界定 | https://developers.google.com/search/docs/essentials/spam-policies |
| SEO Starter Guide | 网站结构、标题、内链、多媒体与抓取索引基础 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| Helpful Content (E-E-A-T) | **Who / How / Why** 自检：作者背景、生成方式透明度、以人为本意图 | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| AI 生成内容政策 | 允许合规使用 AI 辅助创作；用自动化规模生产低价值内容属于垃圾作弊 | https://developers.google.com/search/blog/2023/02/google-search-and-ai-content |
| 第三方 SEO/GEO 建议指南 | 第三方工具无 Google 内部排名数据，不应对 AEO/GEO 话术做不实承诺 | https://developers.google.com/search/docs/fundamentals/third-party-seo |
| 质量评估员指南 (QRG) | Google 人工评估 E-E-A-T 与 YMYL 标准的原始 PDF | https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf |

## 3. Search Console 2026 AI 报告与控制

- **Search generative AI control**：[控制站点是否参与 Search / Discover 生成式 AI 特性](https://support.google.com/webmasters/answer/16908024)（与 `Google-Extended` 训练控制互相独立）。
- **Favorites（原 Preferred Sources）**：[Guide to Favorites in Google Search](https://developers.google.com/search/docs/appearance/favorites) — 供读者收藏站点以提升在 Top Stories、AI Mode / AI Overviews 中的偏好展示。
- **Search Generative AI 效果报告**：
  - 2026-06 上线：[Introducing Search Generative AI performance reports](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)
  - 2026-12-01 扩展：[Deeper insights into your Search generative AI and property group performance](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 新增 **AI Query Groups 与 Impression Share**、**AI Clicks & CTR**、**Platform Properties**（YouTube / Instagram / TikTok / X）AI 效果以及 **Property Groups** 跨渠道汇总视图。
- **Search Analytics API 扩展**：[2026-11 API 更新](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) — 新增 `brandedClassification`（品牌词/非品牌词拆分）、`webMultimodal`（Lens / 圈选搜索等多模态数据）与多国家/多设备组合查询。
- **基础报告与流量诊断**：[Performance Report 指南](https://support.google.com/webmasters/answer/7576553) · [Search Console + GA4 联动](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console) · [Debug Traffic Drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)

## 4. 爬虫体系、User-Triggered Fetchers 与共享训练控制

- **爬虫基础设施总入口**：https://developers.google.com/crawling
- **Common Crawlers（遵守 `robots.txt`）**：[Google Common Crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)
  - `Googlebot`：决定经典搜索、AI Overviews 与 AI Mode 的抓取与索引。
  - `Google-Extended`：控制 Gemini / Vertex 模型训练与接地（grounding），**不影响**经典 Google Search 或 AI Overviews 收录。
- **User-Triggered Fetchers（用户主动触发，通常不适用常规 `robots.txt` 自动抓取拦截）**：[Google User-Triggered Fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers)（包含 `Google-Agent` 等代理浏览请求）
- **Special-Case Crawlers**：[Google Special-Case Crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers)
- **`robots.txt` 解析规范**：[How Google Interprets the robots.txt Specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)
- **共享 AI 训练控制（2026-10-30 公告）**：[Supporting a shared AI training control for websites](https://developers.google.com/search/blog/2026/10/ai-training-control) — 计划支持基于 IETF AIPREF 工作组的跨平台共享训练策略 token；未单独声明 `Google-Extended` 时按共享策略解读，预计 2027 年落地。

## 5. 技术 / 站内 / 本地 / 国际 / 电商专项入口

- 抓取与索引：[Robots.txt 指南](https://developers.google.com/search/docs/crawling-indexing/robots/intro) · [Build & Submit a Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) · [JavaScript SEO Basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Mobile-first Indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) · [Crawlable Links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) · [HTTP Status Codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)
- 呈现与结构化数据：[Title Links](https://developers.google.com/search/docs/appearance/title-link) · [Meta Descriptions / Snippets](https://developers.google.com/search/docs/appearance/snippet) · [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) · [Page Experience](https://developers.google.com/search/docs/appearance/page-experience) · [Image SEO](https://developers.google.com/search/docs/appearance/google-images) · [Video SEO](https://developers.google.com/search/docs/appearance/video) · [Structured Data Intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) · [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
- 垂直场景：[Ecommerce SEO](https://developers.google.com/search/docs/specialty/ecommerce) · [Multi-Regional & Multilingual Sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) · [Google Business Profile 本地排名技巧](https://support.google.com/business/answer/7091)
