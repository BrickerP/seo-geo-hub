# 03 · 技术 SEO（Technical SEO）

> 确保搜索爬虫与 AI 检索系统能够稳定发现、抓取、渲染、索引并安全访问全站资源的基础设施层。

## 关联官方文档

- [Google Search Essentials（技术要求）](https://developers.google.com/search/docs/essentials)
- [Google Crawling Infrastructure](https://developers.google.com/crawling) · [HTTP Status Codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)
- [Robots.txt Guide](https://developers.google.com/search/docs/crawling-indexing/robots/intro) · [Google robots.txt 解析规范](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) · [RFC 9309](https://www.rfc-editor.org/info/rfc9309/)
- [Build & Submit a Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Sitemaps.org](https://www.sitemaps.org/protocol.html)
- [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) · [Mobile-first Indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)
- [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) · [Page Experience](https://developers.google.com/search/docs/appearance/page-experience)
- [Schema.org](https://schema.org/docs/documents.html) · [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)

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
