# 07 · 国际 SEO（International SEO）

> 面向多语言与跨国家/地区市场的 URL 结构、本地化内容对等性与 `hreflang` 信号管理。

## 关联官方文档

- [Managing Multi-Regional and Multilingual Sites（Google Search Central）](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- [Search Analytics API（多国家/多地区分组过滤，2026-11）](https://developers.google.com/search/blog/2026/11/search-analytics-api-update)
- [区域搜索引擎官方指南（百度 / Yandex / Naver）](../../docs/official-docs/ai-crawlers-and-platforms.md)

## 子主题目录

### 多语言 SEO
为每种语言版本分配独立可抓取的 URL（子目录 `/zh/`、子域名或 ccTLD），避免依赖 Cookie/IP 自动强制跳转阻断爬虫。

### 国家定向
结合目标市场习惯设计本地化页面（货币、计量单位、合规提示、本地案例），不要混用不同地区版本的 Canonical。

### 翻译 SEO
针对目标语言真实搜索表达重写标题、正文、Alt 文本与 Slug，而非生硬机器直译关键词。

### Hreflang 标签
严格成对部署双向互指（reciprocal）与 `x-default` 兜底标记（通过 HTML `<link>`、HTTP 响应头或 XML Sitemap 三选一），并与页面 `rel="canonical"` 保持自洽。
