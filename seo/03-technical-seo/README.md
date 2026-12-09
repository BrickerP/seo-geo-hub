# 03 · 技术 SEO（Technical SEO）

> 确保搜索爬虫与 AI 检索系统能够稳定发现、抓取、渲染、索引并安全访问全站资源的基础设施层。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 关联官方文档

- 📖 [Google Search Essentials](https://developers.google.com/search/docs/essentials) — Google Search 准入总纲（原 Webmaster Guidelines），涵盖技术要求、垃圾内容政策与核心最佳实践三支柱；免费收录但满足要求不保证必被抓取或展示，建站与排障先对齐此底线。〔文档 2025-12-10，核验 2026-12-09〕
- • [Google Crawling Infrastructure](https://developers.google.com/crawling) — Google 各产品爬虫与抓取控制文档目录
- 📖 [HTTP Status Codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) — 2xx 才进入后续处理，但不保证收录。3xx 默认最多跟 10 跳（Google Inspection Tools 不跟）；301/308 是强规范信号，302/307 是弱信号。4xx（除 429）的正文丢弃，已索引 URL 会被移除；429 和 5xx 会降低抓取，持续 5xx 最终掉出索引。〔文档 2026-02-04，核验 2026-12-09〕
- 📖 [Robots.txt 指南](https://developers.google.com/search/docs/crawling-indexing/robots/intro) — 管理抓取流量的文件，不是把网页挡出 Google 的手段；Disallow 的网页仍可能只凭外链被索引且没有摘要，挡索引用 `noindex` 或鉴权，媒体文件才可以用它阻止出现在搜索结果。〔文档 2025-12-10，核验 2026-12-09〕
- 📖 [How Google Interprets the robots.txt Specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) — Google 对 RFC 9309 的具体解析细则：仅对同主机/协议/端口根目录生效、上限 500 KiB、仅支持 `user-agent`/`allow`/`disallow`/`sitemap`（不支持 `crawl-delay`）、约缓存 24 小时，4xx（除 429）视为无限制、5xx/429 先停抓 12 小时再沿用缓存最长 30 天；按「最具体 UA 组生效且不与 `*` 合并、最长路径优先、冲突取最宽松」匹配，支持 `*` 与 `$`。〔文档 2026-12-04，核验 2026-12-09〕
- 📖 [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/info/rfc9309/) — `robots.txt` 正式 IETF 互联网标准，定义 `/robots.txt` ABNF 语法、UTF-8/`text/plain` 要求、至少 500 KiB 解析下限、最长 24 小时缓存、3xx 至少跟 5 跳、4xx 视为无限制、5xx 视为完全禁止；明确其不是访问授权手段，命中具名 `User-agent` 组后忽略 `*`（同名多组合并），路径匹配按最长字节优先、同长 `Allow` 优先，支持 `*` 与 `$`。〔文档 2022-09-09，核验 2026-12-09〕
- 📖 [Build & Submit a Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) — 列出你希望被当成规范 URL 的地址；提交只是提示，不保证抓取。单文件上限 50MB（未压缩）或 50,000 URL，未通过 Search Console 提交时只覆盖所在目录的下级，所以放站点根目录。Google 忽略 `priority` 和 `changefreq`；`lastmod` 必须对得上真实更新，只写日期视为 UTC 午夜，写了时间就必须带时区。〔文档 2026-12-07，核验 2026-12-09〕
- 📖 [Sitemaps.org Protocol](https://www.sitemaps.org/protocol.html) — XML 网站地图 0.9 通用协议，定义必填 `<urlset>`/`<url>`/`<loc>`（< 2,048 字符）及可选 `<lastmod>`/`<changefreq>`/`<priority>`、实体转义、`<sitemapindex>` 与 RSS/Atom/纯文本格式；单文件上限 50,000 URL 或 50MB 未压缩，URL 须同协议同主机并受所在目录层级约束，跨主机托管可通过源站 `robots.txt` 的 `Sitemap:` 声明归属。〔文档 2016-11-21，核验 2026-12-09〕
- 📖 [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) — 给重复 URL 指定首选版本。影响力排序是重定向、`rel="canonical"`、sitemap：前两者是强信号，sitemap 是弱信号，可以叠加，都不是指令；不指定时 Google 自己选。不要用 `robots.txt` 或站内 `noindex` 代替 canonical，规范页要自指，用绝对 URL，`hreflang` 的 canonical 必须是同语言或最佳替代语言。〔文档 2026-07-10，核验 2026-12-09〕
- 📖 [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) — 永久重定向让搜索结果显示目标页，临时重定向仍显示来源页。301/308 以及 0 秒 meta refresh 是永久；302/303/307 以及延迟 meta refresh 是临时，Googlebot 会跟，但不把目标当规范。优先服务器端跳转，JavaScript `location` 只在服务器端和 meta refresh 都做不到时再用。〔文档 2026-11-16，核验 2026-12-09〕
- 📖 [JavaScript SEO Basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) — Google 分抓取、渲染、索引三阶段处理 JS；`robots.txt` 挡住的页面不会执行 JS，非 200 可能跳过渲染。规范链接优先写在原始 HTML 里，不要用 JS 改成另一个 URL。单页应用不要用 hash 路由承载内容；软 404 要跳到服务器返回 404 的 URL，或加上 `noindex`。〔文档 2026-03-04，核验 2026-12-09〕
- 📖 [Mobile-first Indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) — 索引用的是智能手机抓到的移动版。响应式是同一 URL、同一 HTML，Google 推荐这种。动态提供和独立 URL 必须让移动版与桌面版的正文、标题、结构化数据和 robots 规则等价；独立 URL 时桌面版做 canonical，移动版做 alternate。移动版若 `noindex` 或内容更少，索引就按移动版缩水。〔文档 2025-12-10，核验 2026-12-09〕
- 📖 [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) — Google 用真实用户体验衡量加载、响应与视觉稳定性的三项核心指标，与核心排序系统奖励良好页面体验的目标一致。良好阈值标准为 **LCP ≤ 2.5 秒**（加载）、**INP < 200 毫秒**（交互响应）、**CLS < 0.1**（视觉稳定性）；通过 Search Console 的 Core Web Vitals 报告与 web.dev 测量工具持续监控并定位退化页面。〔文档 2025-12-10，核验 2026-12-09〕
- • [Page Experience](https://developers.google.com/search/docs/appearance/page-experience) — 页面体验指南入口
- • [Schema.org](https://schema.org/docs/documents.html) — Schema.org 结构化数据词表与文档目录
- 📖 [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) — Google Search 当前支持的富媒体结果结构化数据总目录（共 25 项），决定哪些 Schema.org 类型真正能触发搜索富结果而非只做语义标注。覆盖 `Article`、`Breadcrumb`、`Carousel`（须搭配 Recipe/Course list/Restaurant/Movie）、`Dataset`、`Discussion forum`、`Event`、`Job posting`、`Local business`、`Organization`、`Product`、`Profile page`、`Q&A`、`Recipe`、`Review snippet`（限 Book/Recipe/Movie/Product/Software App/Local business）、`Software app`、`Subscription and paywalled content`、`Video` 等（注：`FAQ`、`HowTo`、`TechArticle` 等不在当前有效富结果目录内）；部署 JSON-LD 前先对照此清单选型。〔文档 2026-10-16，核验 2026-12-09〕

## 子主题目录

### 抓取
管理抓取预算、服务器响应码（避免软 404 与 5xx）、无限参数 URL 陷阱与非 JS 爬虫的 SSR 可见性。

### 索引
区分 `robots.txt`（控制抓取，非访问控制）与 `noindex` / HTTP 状态码（控制索引），定期核查 GSC 索引覆盖状态。

### XML 网站地图
仅收录规范（canonical）、返回 200 且允许索引的 URL，维护准确的 `<lastmod>`，并在 Bing/Yandex 场景搭配 IndexNow。

### RobotsTXT
严格遵循 RFC 9309 分组匹配原则（具名 `User-agent` 组会覆盖 `*` 组），区分搜索爬虫与训练爬虫规则。

### 规范标签
在重复页、参数页或跨端页面上显式配置自指向或指向主版本的 `rel="canonical"`，与 Sitemap 及内链目标保持一致。

### 重定向
避免多跳重定向链（redirect chains）与循环跳转，永久迁移优先使用 301/308，并同步更新站内链接与 Sitemap。

### 页面速度
持续监测核心 Web 指标（LCP、INP、CLS —— 注意 INP 已取代 FID），兼顾实验室测试（Lighthouse）与真实字段数据（CrUX）。

### 移动端友好性
遵守 Mobile-first Indexing 规范：确保移动端与桌面端拥有等价的主体内容、元数据、结构化数据与可交互性。

### 结构化数据
部署 JSON-LD 并通过结构化数据测试工具校验，留意已废弃/受限类型（如不依赖已退场的富媒体形态）。

### HTTPS / 安全
全站强制 HTTPS、保持证书有效、清理混合内容与恶意脚本风险，并用服务端鉴权（而非 `robots.txt`）保护私有路径。
