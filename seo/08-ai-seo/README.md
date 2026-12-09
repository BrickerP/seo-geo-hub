# 08 · AI SEO（GEO / AEO / AI Search）

> 优化网站在 Google AI Overviews / AI Mode、ChatGPT Search、Microsoft Copilot、Perplexity、Claude 等 AI 回答引擎中的可抓取性、可引用性与追踪能力。

## 关联官方文档与参考

- [Google AI Optimization Guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [The AI Search Conversation (2026-12)](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation)
- [Microsoft: Optimizing Your Content for Inclusion in AI Search Answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers)
- [OpenAI Crawlers (`OAI-SearchBot` vs `GPTBot`)](https://developers.openai.com/api/docs/bots) · [Businesses in ChatGPT](https://openai.com/index/introducing-businesses-chatgpt/) · [Agentic Commerce](https://developers.openai.com/commerce)
- [Anthropic Crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) · [Applebot](https://support.apple.com/en-us/119829)
- 本仓精读：[Google Search & AI](../../docs/official-docs/google-search-and-ai.md) · [Bing & IndexNow](../../docs/official-docs/bing-and-indexnow.md) · [AI 爬虫与平台文档](../../docs/official-docs/ai-crawlers-and-platforms.md) · [开放标准](../../docs/official-docs/open-standards.md)

## 实战手册

> 想直接照做？见 [playbook.md](playbook.md)：分引擎引用逻辑、90 天落地清单、测量与工具选型、关键论文与批判（消化自社区资源 aeo-resources，纳入本仓一手核验体系）。

## 子主题目录

### AI 搜索可见度
先确保技术准入与爬虫放行：区分搜索引用爬虫（`Googlebot`、`Bingbot`、`OAI-SearchBot`、`Claude-SearchBot`、`PerplexityBot`）与训练爬虫（`GPTBot`、`ClaudeBot`、`Google-Extended`、`Applebot-Extended`），并保障无 JS 环境（SSR）下的正文可读性。

### AI 引用
在页面前段给出清晰定义、事实数据与来源归属，配合列表/表格/明确小标题提升片段抽取（snippability），服务 RAG 接地与 Query Fan-Out 子查询。

### 品牌提及
建立清晰的实体标识（品牌名、核心产品、官方档案、ChatGPT Business Hub 认领、Google Favorites 等），让模型准确把品牌与细分问题关联。

### 第三方提及
结合 Google 2026-12 提出的“AI Search Conversation”视角，在视频平台、开源社区、技术博客与专业讨论中形成真实、可验证的正面声量（拒绝低质刷量）。

### AI 内容优化
坚持一手实证、对比测试与独特数据增量，对照 Google AI Guide 避开无效黑盒套路（如仅靠 `llms.txt` 或生硬分块）。

### AI 可见度追踪
结合一手平台报告与 API 追踪效果：
- **Google Search Console**：[Search Generative AI 效果报告（AI Clicks / CTR / Query Groups / Impression Share / Platform Properties）](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)
- **Bing Webmaster Tools**：[AI Performance（Grounding Queries / Citation Share / Intents / Topics Portfolio Beta）](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/)
- **ChatGPT 归因**：追踪 `utm_source=chatgpt.com` 引荐流量及 Business Hub 28 天统计窗口
