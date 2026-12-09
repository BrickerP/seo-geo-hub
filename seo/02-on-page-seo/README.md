# 02 · 站内 SEO（On-Page SEO）

> 面向页面自身结构、语义信号与摘要表达的优化，直接影响搜索引擎理解主题及生成式回答的片段抽取质量。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 关联官方文档

- 📖 [Title Links](https://developers.google.com/search/docs/appearance/title-link) — 说明 Google 搜索结果标题链接如何自动生成（综合 `<title>`、主视觉标题、`<h1>`、`og:title`、大字号显著文本、页内/入站锚文本与 `WebSite` 结构化数据 9 类来源）；标题直接决定点击意愿且系统会在半空、年份过期、与正文不符、微模板重复、主标题不明确、语种/文字系统与正文不一致或站名重复时自动改写。每页写唯一简洁的 `<title>`、让首个可见 `<h1>` 视觉最突出、不用 `robots.txt` 挡抓（否则退回站外锚文本，挡索引用 `noindex`），机票页避免写易变价格。〔文档 2025-12-10，核验 2026-12-09〕
- 📖 [Meta Descriptions / Snippets](https://developers.google.com/search/docs/appearance/snippet) — 说明搜索结果摘要的生成与控制机制；摘要主要由页面正文按查询自动抽取，仅当 `<meta name="description">` 比正文片段更准确概括页面时才采用，无固定字数上限（按设备宽度截断）。控制展示用 `nosnippet`、`max-snippet:[number]` 与局部 HTML `data-nosnippet`；每页写唯一且含关键事实（作者/日期/价格等）的描述（大站可程序化生成，勿堆关键词），要争取 "Read more" 深链需保证正文默认可见且首屏 JS 不劫持滚动或清除 URL hash。〔文档 2026-04-20，核验 2026-12-09〕
- • [Image SEO](https://developers.google.com/search/docs/appearance/google-images) — 图片抓取、索引与图片搜索
- 📖 [Crawlable Links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) — Google 能稳定抽取的是带 `href` 的 `<a>`；`<span href>`、只有 `onclick`、`javascript:` URL 都不可靠。锚文本要脱离上下文也能看懂。不信任的外链才用 `nofollow`，付费链用 `sponsored` 或 `nofollow`，用户能插入的链用 `ugc` 或 `nofollow`。〔文档 2025-12-10，核验 2026-12-09〕
- • [Structured Data Intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) — 结构化数据入门
- 📖 [Optimizing Your Content for Inclusion in AI Search Answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers) — Microsoft Advertising 发布的 AI 搜索答案内容优化指南；指出 AI 助手不会像人一样通读整页，而是将页面拆解（parse）成可评估、可组合的模块化语义块（snippability）。保持 `<title>`/`H1`/description 一致，用 H2/H3 问句配合列表、表格、Q&A 与 JSON-LD Schema，避免文字墙及把关键信息藏在标签页、折叠菜单、PDF 或纯图片中。〔文档 2025-10-08，核验 2026-12-09〕

## 子主题目录

### 标题
保持 `<title>` 唯一、简洁、准确概括页面核心价值，避免关键词堆砌与模板化重复导致搜索引擎重写标题。

### 元描述
编写高相关性摘要说明，吸引点击并配合 `nosnippet` / `data-nosnippet` / `max-snippet` 精细控制展示边界。

### 标题标签优化
构建清晰的单 `H1` 与有序 `H2` / `H3` 层级，用自然问句或明确主题标题组织段落，便于用户扫读与 AI 解析（parsing）。

### URL 优化
保持简短、可读、语义稳定且结构扁平的 URL 规范，避免无意义参数与频繁改路径。

### 内链建设
使用可正常解析的 `<a href>` 与描述性锚文本（Anchor Text），把站内权重与抓取预算引导至核心支柱页。

### 图片 SEO
提供高相关图文上下文、描述性 `alt` 文本、现代格式（WebP/AVIF）、显式尺寸与可索引的清晰图片 URL（及商家/AI 生成图片的规范元数据）。

### 内容优化
在首屏前段清晰给出结论与定义，辅以对比表格、步骤列表与可验证数据，消除冗长铺垫。

### 结构化标记
使用 JSON-LD 部署与页面可见内容严格一致的 Schema.org 标记，并以 Google Search Gallery 为富媒体支持基准。

### 精选摘要
针对明确问题提供直接、结构化且自洽的答案块（定义、列表或对比表），兼顾经典精选摘要与 AI 摘要抽取。
