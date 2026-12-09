# 08 · AI SEO（GEO / AEO / AI Search）

> 优化网站在 Google AI Overviews / AI Mode、ChatGPT Search、Microsoft Copilot、Perplexity、Claude 等 AI 回答引擎中的可抓取性、可引用性与追踪能力。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 关联官方文档与参考

- 📖 [Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) — Google 搜索生成式 AI 特性（AI Overviews / AI Mode）官方优化指南；底层仍依托核心搜索排序与质量系统，叠加 **RAG / Grounding** 与 **Query Fan-Out** 机制。专注非同质化一手内容与清晰技术结构，避免迎合式改写或围绕 fan-out 词批量造页。〔文档 2026-12-02，核验 2026-12-09〕
- 📖 [How to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) — Google 关于对话式 AI 搜索生态的实战指南；指出 AI Mode 的平均查询长度已达到传统搜索的 **3 倍**、全球每 5 次 AI Mode 查询中有 1 次使用语音/图片/文档等多模态输入，AI 回答会同时引用网页、博客、讨论帖、视频与社媒内容来呈现跨网对话。用 GSC 新指标找话题缺口，补充一手实证与图文视频，绑定 Platform Properties（YouTube / Instagram / TikTok / X），真实参与社区讨论并接入 Favorites 按钮。〔文档 2026-12-01，核验 2026-12-09〕
- 📖 [Optimizing Your Content for Inclusion in AI Search Answers](https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers) — Microsoft Advertising 发布的 AI 搜索答案内容优化指南；指出 AI 助手不会像人一样通读整页，而是将页面拆解（parse）成可评估、可组合的模块化语义块（snippability）。保持 `<title>`/`H1`/description 一致，用 H2/H3 问句配合列表、表格、Q&A 与 JSON-LD Schema，避免文字墙及把关键信息藏在标签页、折叠菜单、PDF 或纯图片中。〔文档 2025-10-08，核验 2026-12-09〕
- 📖 [Overview of OpenAI Crawlers](https://developers.openai.com/api/docs/bots) — 区分 `OAI-SearchBot`（ChatGPT 搜索索引与展示，拒抓则不出现在搜索答案但仍可作为导航链接）、`GPTBot`（基础模型训练）、`ChatGPT-User`（用户触发实时访问，`robots.txt` 可能不适用）及 `OAI-AdsBot`（广告落地页安全审核，不用于模型训练）；各项设置互相独立，`robots.txt` 变更约 24 小时生效。〔文档日期未见，核验 2026-12-09〕
- 📖 [Introducing Businesses in ChatGPT](https://openai.com/index/introducing-businesses-chatgpt/) — Business Hub（Beta，原发布 2026-11-10，11-19 开放美国以外电商与在线服务商，12-07 新增 Business Agent 分享链接）：认领商家档案、提交含价格库存的商品 Feed（Shopify 可直连）、查看达隐私阈值后的聚合提及数/官网点击/发现主题洞察，并可上线独立标识的 Business Agent 承接追问。〔文档 2026-12-07，核验 2026-12-09〕
- 📖 [Agentic Commerce Overview](https://developers.openai.com/commerce) — OpenAI Agentic Commerce 文档总地图，收口商品 Feed 规范、支付、插件、Sign in with ChatGPT、认领商家档案与 Cloud Browser 访问等指南（每页提供 `.md` 版本及单文件合集 `commerce/llms-full.txt`）。〔文档日期未见，核验 2026-12-09〕
- 📖 [Does Anthropic crawl data from the web, and how can site owners block the crawler?](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — Anthropic 官方爬虫控制说明，区分 `ClaudeBot`、`Claude-SearchBot` 与 `Claude-User`（均遵守 `robots.txt` 且支持 `Crawl-delay`）；2026-10-30 起同步支持基于 IETF AIPREF 草案的通用拒训信号（显式 `ClaudeBot` 规则优先级高于通用信号）。必须按主域及每个子域分别配置 `robots.txt`，不要直接封 IP。〔文档 2026-11-04，核验 2026-12-09〕
- 📖 [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) — Perplexity 官方爬虫与 WAF 放行指南，区分 `PerplexityBot`（搜索索引与引用，遵守 `robots.txt`）与 `Perplexity-User`（用户实时触发，通常忽略 `robots.txt`），两者均声明不用于基础模型训练；给出 Cloudflare WAF 与 AWS WAF 的 UA + 官方 IP 段联合放行配置。〔文档日期未见，核验 2026-12-09〕
- 📖 [About Applebot](https://support.apple.com/en-us/119829) — `Applebot` 服务于 Siri、Spotlight 与 Safari 搜索；`Applebot-Extended` 是专用于退出 Apple Intelligence 等基础模型训练的 `robots.txt` 控制 token（不另行抓取、不影响搜索收录与排名）；若未单列 `Applebot` 但写了 `Googlebot`，会沿用 `Googlebot` 规则且忽略 `crawl-delay`。退出 Siri/Search 世界知识 AI 回答可用 `nosnippet`（meta 或 `X-Robots-Tag: applebot: nosnippet`）或页面级 JSON-LD `isAccessibleForFree: false`。〔文档 2026-09-04，核验 2026-12-09〕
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
- **Google Search Console**：📖 [Deeper insights into your Search generative AI and property group performance](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 扩展四项 GSC 能力：Insights 中的 **AI Query Groups 与 Impression Share**（曝光 >100 的词组按 5 档 20% 区间展示）、生成式 AI 报告的 **AI Clicks & CTR**、**Platform Properties**（YouTube / Instagram / TikTok / X）AI 效果报告，以及 **Property Groups** 跨渠道统一总览；用于定位话题缺口与品牌跨平台 AI 流量归因。〔文档 2026-12-01，核验 2026-12-09〕
- **Bing Webmaster Tools**：📖 [New AI Visibility Insights in Bing Webmaster Tools: Intents, Topics, Citation Share, Compare](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/) — 扩展四项全球预览能力：新增 **Intents**（意图分类）、**Topics**（将相关 Grounding Queries 聚成主题）、**Citation Share**（单查询下己方引用占全网引用比例，属观察指标非排名分数）与 **Compare**（跨时段叠加对比），用于按意图和主题评估 AI 可见度变化。〔文档 2026-06-16，核验 2026-12-09〕
- **ChatGPT 归因**：通过站内分析监测 ChatGPT 来源引荐流量，并结合 Business Hub 聚合提及数、官网点击与发现主题洞察
