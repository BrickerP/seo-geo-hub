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

> 链接权重样板：`📖` 精读 = 读过该页全文，笔记按「是什么；为什么重要；怎么用」写，并附官方文档更新日期与本仓核验日。`•` 摘要 = 只说明这篇是什么、何时打开，没有逐段精读。无标记 = 待读。等级表示本仓读到哪，不表示文档本身重不重要。第 1–4 节仍是原有精要，还没按这套标记重标。

- 抓取与索引（2026-12-09 精读）：
  - 📖 [Robots.txt 指南](https://developers.google.com/search/docs/crawling-indexing/robots/intro) — 管理抓取流量的文件，不是把网页挡出 Google 的手段；Disallow 的网页仍可能只凭外链被索引且没有摘要，挡索引用 `noindex` 或鉴权，媒体文件才可以用它阻止出现在搜索结果。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [Build & Submit a Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) — 列出你希望被当成规范 URL 的地址；提交只是提示，不保证抓取。单文件上限 50MB（未压缩）或 50,000 URL，未通过 Search Console 提交时只覆盖所在目录的下级，所以放站点根目录。Google 忽略 `priority` 和 `changefreq`；`lastmod` 必须对得上真实更新，只写日期视为 UTC 午夜，写了时间就必须带时区。〔文档 2026-12-07，核验 2026-12-09〕
  - 📖 [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) — 给重复 URL 指定首选版本。影响力排序是重定向、`rel="canonical"`、sitemap：前两者是强信号，sitemap 是弱信号，可以叠加，都不是指令；不指定时 Google 自己选。不要用 `robots.txt` 或站内 `noindex` 代替 canonical，规范页要自指，用绝对 URL，`hreflang` 的 canonical 必须是同语言或最佳替代语言。〔文档 2026-07-10，核验 2026-12-09〕
  - 📖 [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) — 永久重定向让搜索结果显示目标页，临时重定向仍显示来源页。301/308 以及 0 秒 meta refresh 是永久；302/303/307 以及延迟 meta refresh 是临时，Googlebot 会跟，但不把目标当规范。优先服务器端跳转，JavaScript `location` 只在服务器端和 meta refresh 都做不到时再用。〔文档 2026-11-16，核验 2026-12-09〕
  - 📖 [JavaScript SEO Basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) — Google 分抓取、渲染、索引三阶段处理 JS；`robots.txt` 挡住的页面不会执行 JS，非 200 可能跳过渲染。规范链接优先写在原始 HTML 里，不要用 JS 改成另一个 URL。单页应用不要用 hash 路由承载内容；软 404 要跳到服务器返回 404 的 URL，或加上 `noindex`。〔文档 2026-03-04，核验 2026-12-09〕
  - 📖 [Mobile-first Indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) — 索引用的是智能手机抓到的移动版。响应式是同一 URL、同一 HTML，Google 推荐这种。动态提供和独立 URL 必须让移动版与桌面版的正文、标题、结构化数据和 robots 规则等价；独立 URL 时桌面版做 canonical，移动版做 alternate。移动版若 `noindex` 或内容更少，索引就按移动版缩水。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [Crawlable Links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) — Google 能稳定抽取的是带 `href` 的 `<a>`；`<span href>`、只有 `onclick`、`javascript:` URL 都不可靠。锚文本要脱离上下文也能看懂。不信任的外链才用 `nofollow`，付费链用 `sponsored` 或 `nofollow`，用户能插入的链用 `ugc` 或 `nofollow`。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [HTTP Status Codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) — 2xx 才进入后续处理，但不保证收录。3xx 默认最多跟 10 跳（Google Inspection Tools 不跟）；301/308 是强规范信号，302/307 是弱信号。4xx（除 429）的正文丢弃，已索引 URL 会被移除；429 和 5xx 会降低抓取，持续 5xx 最终掉出索引。〔文档 2026-02-04，核验 2026-12-09〕
- 呈现与结构化数据（未精读，仅摘要）：
  - • [Title Links](https://developers.google.com/search/docs/appearance/title-link) — 搜索结果标题如何生成
  - • [Meta Descriptions / Snippets](https://developers.google.com/search/docs/appearance/snippet) — 搜索结果摘要与 meta description 的官方说明
  - • [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) — 核心网页指标的官方定义
  - • [Page Experience](https://developers.google.com/search/docs/appearance/page-experience) — 页面体验指南入口
  - • [Image SEO](https://developers.google.com/search/docs/appearance/google-images) — 图片抓取、索引与图片搜索
  - • [Video SEO](https://developers.google.com/search/docs/appearance/video) — 视频被发现与展示的条件
  - • [Structured Data Intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) — 结构化数据入门
  - • [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) — 富结果类型目录
- 垂直场景（未精读，仅摘要）：
  - • [Ecommerce SEO](https://developers.google.com/search/docs/specialty/ecommerce) — 电商站点专项指南
  - • [Multi-Regional & Multilingual Sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) — 多地区、多语言站点专项指南
  - • [Google Business Profile 本地排名技巧](https://support.google.com/business/answer/7091) — 商家资料的本地排名说明（Support 文档，不是 Search Central）
