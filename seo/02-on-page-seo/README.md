# 02 · 站内 SEO（On-Page SEO）

> 面向页面自身结构、语义信号与摘要表达的优化，直接影响搜索引擎理解主题及生成式回答的片段抽取质量。

## 关联官方文档

- [Title Links（页面标题链接规范）](https://developers.google.com/search/docs/appearance/title-link)
- [Meta Descriptions / Snippets（元描述与摘要控制）](https://developers.google.com/search/docs/appearance/snippet)
- [Image SEO Best Practices](https://developers.google.com/search/docs/appearance/google-images)
- [SEO Link Best Practices（可抓取内链）](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- [Structured Data Intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Microsoft: Optimizing Your Content for Inclusion in AI Search Answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers)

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
