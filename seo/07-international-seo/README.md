# 07 · 国际 SEO（International SEO）

> 面向多语言与跨国家/地区市场的 URL 结构、本地化内容对等性与 `hreflang` 信号管理。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 关联官方文档

- 📖 [Multi-Regional & Multilingual Sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) — 多语言与多地区站点的 URL 架构、语种识别与地理定向官方指南；Google 仅依据页面可见文本判断语种（忽略 HTML `lang` 属性与 URL），且忽略 `geo.position` 等地理 meta 标签，Googlebot 通常从美国抓取且不发 `Accept-Language`。各语言/地区须用独立 UTF-8 URL（按需选 ccTLD、子域或子目录，不推荐 `?loc=` 参数，注意 `.ai`/`.co`/`.io`/`.me`/`.tv`/`.eu`/`.asia` 等按 gTLD 处理），禁用按 IP/语言自动跳转、提供手动切换链接，同语种多地区重复页配合 `hreflang` 与 `rel="canonical"`。〔文档 2026-12-07，核验 2026-12-09〕
- 📖 [New filtering and reporting capabilities in the Search Analytics API](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) — Search Analytics API 新增 `brandedClassification`（品牌/非品牌词拆分，限符合条件站点）、`type: webMultimodal`（Lens / 圈选搜索 / 传图搜索，同步支持 BigQuery 导出）与 `filterLists` 多国家/多设备单次组合筛选；用于自动化看板与跨区域监控。〔文档 2026-11-16，核验 2026-12-09〕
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
