# SEO / GEO Hub

> 面向传统搜索（SEO）与生成式引擎优化（GEO / AEO / Agentic Web）的一手官方文档索引、平台规则解读与实战知识库。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

所有外链与平台公告均已按一手官方来源核验（最新全量连通核查日期：**2026-12-07**，精读核验日期见各条目），不收录未经证实的第三方二手猜测或营销传闻。

---

## 一、仓库结构

- `docs/official-docs/`：按平台与标准整理的官方文档精读与变更记录
  - [官方文档总索引与时间线](docs/official-docs/README.md)
  - [Google Search & AI（Search Central / GSC / Crawling）](docs/official-docs/google-search-and-ai.md)
  - [Microsoft Bing & IndexNow（AI Performance / Grounding 控制）](docs/official-docs/bing-and-indexnow.md)
  - [AI 爬虫与平台文档（OpenAI / Anthropic / Perplexity / Apple / Meta / Amazon / Cloudflare）](docs/official-docs/ai-crawlers-and-platforms.md)
  - [开放 Web 与 Agentic 标准（RFC 9309 / Schema.org / UCP / ACP / WebMCP / Content Signals / RSL / llms.txt）](docs/official-docs/open-standards.md)
- `seo/`：对应下方 **12 大 SEO/GEO 知识模块** 的结构化目录骨架（每个模块包含子主题索引与对应官方文档映射）
- `automation/`：**可执行自动化层**（与上面的知识索引互补）
  - `automation/self-driving-seo/`：Agent 驱动的「自动驾驶 SEO」循环（Find → Draft → 人工发布 → 14 天 Watch），含 Agent Skill、零依赖 Python 脚本与 Automation 模板。通过 `git subtree` 并入上游 • [KylonAI/self-driving-seo](https://github.com/KylonAI/self-driving-seo)，可随时同步上游更新（见文末「同步上游」）。

---

## 二、核心官方文档清单

### A. 基线 8 篇核心文档（已清洗短链并核对规范 URL）

| # | 文档名称 | 领域 | 规范官方链接 | 备注 |
|---|---|---|---|---|
| 01 | 📖 Google AI 搜索优化指南 | Google AI Overviews / AI Mode | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | 底层依托核心搜索排序与质量系统叠加 RAG/grounding 与 Query Fan-Out，并列出官方辟谣清单（无需 `llms.txt`/Markdown/人为分块）〔文档 2026-12-02，核验 2026-12-09〕 |
| 02 | 📖 Microsoft AI 搜索答案优化指南 | Bing / Copilot 引用优化 | https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers | 强调结构化模块（列表/表格/问答）、可解析性（snippability），避免把关键信息藏在标签页、折叠菜单、PDF 或纯图片内〔文档 2025-10-08，核验 2026-12-09〕 |
| 03 | 📖 Bing AI Performance 报告 | Bing Webmaster Tools | https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ | 原 `/February-2026/...` 已重定向至此规范地址；首家在站长工具中提供 Grounding Queries 与页面级引用数据〔文档 2026-02-10，核验 2026-12-09〕 |
| 04 | 📖 ChatGPT Business Hub | ChatGPT 品牌/商家生态 | https://openai.com/index/introducing-businesses-chatgpt/ | Business Hub（Beta）：认领商家档案、提交商品 Feed（支持 Shopify 直连）、查看聚合提及/点击/发现主题洞察并上线 Business Agents〔文档 2026-12-07，核验 2026-12-09〕 |
| 05 | 📖 OpenAI 爬虫官方文档 | OpenAI Bots | https://developers.openai.com/api/docs/bots | 区分 `OAI-SearchBot`（ChatGPT 搜索索引）、`GPTBot`（基础模型训练）、`ChatGPT-User`（用户触发）与 `OAI-AdsBot`（广告质检），各项控制独立〔文档日期未见，核验 2026-12-09〕 |
| 06 | 📖 Anthropic 爬虫官方文档 | Claude Bots | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | 区分 `ClaudeBot`、`Claude-SearchBot` 与 `Claude-User`（均遵守 `robots.txt` 且支持 `Crawl-delay` 与 IETF AIPREF 拒训信号）〔文档 2026-11-04，核验 2026-12-09〕；已公布 • [Anthropic 爬虫 IP 清单](https://claude.com/crawling/bots.json) |
| 07 | 📖 Perplexity 爬虫官方文档 | Perplexity Bots | https://docs.perplexity.ai/docs/resources/perplexity-crawlers | 原 `/guides/bots` 已重定向至此地址；区分 `PerplexityBot` 与 `Perplexity-User`（均不用于基础模型训练）并附 Cloudflare/AWS WAF 配置〔文档日期未见，核验 2026-12-09〕 |
| 08 | 📖 Google SEO 入门指南 | Google Search 经典入门 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | Google 搜索原理、抓取索引、站点结构基础最佳实践与常见误区辟谣〔文档 2026-12-01，核验 2026-12-09〕 |

### B. 补全漏掉的重要官方文档

除上述 8 篇外，以下一手官方文档直接决定收录资格、AI 训练/引用拆分控制、效果归因与新兴 Agent 交互，已全部补入 `docs/official-docs/`：

1. **Google Search Central（规则、E-E-A-T 与 2026 下半年 AI 重要更新）**
   - 基础准入与质量：
     - 📖 [Google Search Essentials](https://developers.google.com/search/docs/essentials) — Google Search 准入总纲（原 Webmaster Guidelines），涵盖技术要求、垃圾内容政策与核心最佳实践三支柱；免费收录但满足要求不保证必被抓取或展示，建站与排障先对齐此底线。〔文档 2025-12-10，核验 2026-12-09〕
     - 📖 [Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) — 界定隐藏伪装、门页、过期域名滥用、链接垃圾、规模化低质内容滥用（Scaled Content Abuse）与站点声誉政策（Site reputation policy，EEA 外可能人工处置、EEA 内改为独立于主域评估）；用于合规红线自查，商业链接须标 `rel="nofollow"` 或 `rel="sponsored"`。〔文档 2026-11-23，核验 2026-12-09〕
     - 📖 [Creating Helpful, Reliable, People-First Content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) — 以人为本内容自评指南，阐述 E-E-A-T（信任最核心，YMYL 要求更高，本身非单一排名因素）、主体内容四维度（投入/原创性/技能/准确性）与 **Who / How / Why** 自检；补充真实作者署名（禁用伪造资历），大幅使用自动化或 AI 时透明披露方式与动机。〔文档 2026-10-05，核验 2026-12-09〕
     - • [Search Quality Rater Guidelines (PDF)](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) — Google 人工评估 E-E-A-T 与 YMYL 标准的原始 PDF
   - AI 内容与第三方建议：
     - 📖 [Google Search's guidance about AI-generated content](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content) — 明确排序奖励高质量、符合 E-E-A-T 的内容而不论生产方式，允许合规使用 AI 辅助创作；以操纵排名为主要目的的自动化生产属于垃圾作弊并由 SpamBrain 等系统打击，建议按 Who/How/Why 披露而非把 AI 署名为作者。〔文档 2023-02-08，核验 2026-12-09〕
     - 📖 [Guidance on Third-Party SEO Tools & Advice](https://developers.google.com/search/docs/fundamentals/third-party-seo) — Google 不评审或背书第三方服务，第三方工具无 Google 内部排名数据且无法保证排名或 AEO/GEO 效果；采纳外部工具或建议时须对照官方文档核验，警惕夸大承诺。〔文档 2026-06-05，核验 2026-12-09〕
   - AI 控制与 GSC 新报告（2026）：
     - 📖 [Search generative AI control](https://support.google.com/webmasters/answer/16908024) — Search Console 中的生成式 AI 纳入开关（2026-08-31 起全球开放），控制 AI Overviews、AI Mode 与 Discover 生成式 AI 特性，与经典搜索排名及 `Google-Extended` 训练控制互相独立；支持 Include / Exclude / Inherit from parent，子属性默认继承最近已配置父属性，排除通常 1–2 天生效。〔文档日期未见，核验 2026-12-09〕
     - 📖 [Guide to Favorites in Google Search](https://developers.google.com/search/docs/appearance/favorites) — 供读者收藏站点以提升在 Top Stories、AI Mode / AI Overviews 中带 Favorite 徽章展示的几率（仅限主域或子域，子目录不适用，AI 展示需开启 GSC 生成式 AI 纳入）；推荐嵌入官方 2 行 JS 按钮（`google-favorites-btn`），亦可用 JS SDK（ESM/IIFE）或 deeplink 接入。〔文档 2026-12-04，核验 2026-12-09〕
     - 📖 [Introducing Search Generative AI performance reports](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) — Search Console 首次推出独立的 Search 与 Discover 生成式 AI 曝光报告；支持按页面、国家、设备（Search）与小时/日/周/月粒度监测 AI Overviews 与 AI Mode 中的曝光表现。〔文档 2026-06-03，核验 2026-12-09〕
     - 📖 [Deeper insights into your Search generative AI and property group performance](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 扩展四项 GSC 能力：Insights 中的 **AI Query Groups 与 Impression Share**（曝光 >100 的词组按 5 档 20% 区间展示）、生成式 AI 报告的 **AI Clicks & CTR**、**Platform Properties**（YouTube / Instagram / TikTok / X）AI 效果报告，以及 **Property Groups** 跨渠道统一总览；用于定位话题缺口与品牌跨平台 AI 流量归因。〔文档 2026-12-01，核验 2026-12-09〕
     - 📖 [How to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) — Google 关于对话式 AI 搜索生态的实战指南；指出 AI Mode 的平均查询长度已达到传统搜索的 **3 倍**、全球每 5 次 AI Mode 查询中有 1 次使用语音/图片/文档等多模态输入，AI 回答会同时引用网页、博客、讨论帖、视频与社媒内容来呈现跨网对话。用 GSC 新指标找话题缺口，补充一手实证与图文视频，绑定 Platform Properties（YouTube / Instagram / TikTok / X），真实参与社区讨论并接入 Favorites 按钮。〔文档 2026-12-01，核验 2026-12-09〕
     - 📖 [New filtering and reporting capabilities in the Search Analytics API](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) — Search Analytics API 新增 `brandedClassification`（品牌/非品牌词拆分，限符合条件站点）、`type: webMultimodal`（Lens / 圈选搜索 / 传图搜索，同步支持 BigQuery 导出）与 `filterLists` 多国家/多设备单次组合筛选；用于自动化看板与跨区域监控。〔文档 2026-11-16，核验 2026-12-09〕
   - 爬虫与共享训练控制：
     - 📖 [Supporting a shared AI training control for websites](https://developers.google.com/search/blog/2026/10/ai-training-control) — 宣布计划支持基于 IETF AIPREF 工作组草案的跨平台共享 `robots.txt` 训练策略 token（符合欧盟 AI 法案 GPAI 行为准则，目标 2027 年落地）；未单独声明 `Google-Extended` 时按共享拒训偏好等效于禁用 `Google-Extended`，显式放行 `Google-Extended` 仍保留 Gemini Apps 接地资格。〔文档 2026-10-30，核验 2026-12-09〕
     - • [Google Crawling Infrastructure](https://developers.google.com/crawling) — Google 各产品爬虫与抓取控制文档目录
     - 📖 [Google Common Crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) — Google 通用自动爬虫清单，涵盖 `Googlebot`、`Googlebot-Image`/`Video`/`News`、`Google-InspectionTool`、`GoogleOther*`、`Google-CloudVertexBot` 与 `Google-Extended`，来源通过 `common-crawlers.json` 与 `*.googlebot.com` 反向 DNS 验证；日志匹配需对 `Chrome/W.X.Y.Z` 版本号用通配符。〔文档 2026-12-04，核验 2026-12-09〕
     - 📖 [Google User-Triggered Fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers) — 由用户主动发起的抓取器清单，涵盖 `Google-Agent`（Google 基础设施托管的网页代理）、`Google-GeminiNotebook`（原 `Google-NotebookLM`）、`FeedFetcher-Google`、`Google-Site-Verification`、`Google-Lens`、`Google-Read-Aloud`、PageSpeed Insights 等；因由用户触发，通常忽略 `robots.txt`，验真须单独查 `user-triggered-fetchers*.json` 与 `user-triggered-agents.json`。〔文档 2026-11-27，核验 2026-12-09〕
     - 📖 [How Google Interprets the robots.txt Specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) — Google 对 RFC 9309 的具体解析细则：仅对同主机/协议/端口根目录生效、上限 500 KiB、仅支持 `user-agent`/`allow`/`disallow`/`sitemap`（不支持 `crawl-delay`）、约缓存 24 小时，4xx（除 429）视为无限制、5xx/429 先停抓 12 小时再沿用缓存最长 30 天；按「最具体 UA 组生效且不与 `*` 合并、最长路径优先、冲突取最宽松」匹配，支持 `*` 与 `$`。〔文档 2026-12-04，核验 2026-12-09〕
2. **Microsoft Bing & IndexNow（指南 + 2026 指标扩展与 2027 生效的 Grounding 控制）**
   - 📖 [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) — Bing 抓取、索引、排序、Copilot 与 Grounding API 入选合规总规范；系统列出 22 条最佳实践（IndexNow 流式推送、Sitemap 仅列规范页、301 永久 / 302 限 2 天内、避免依赖客户端渲染、单页聚焦单主题且核心信息前置、明确实体定义）与违规清单（含规模化无审核自动生成及 Prompt Injection / AI 操纵）。〔文档日期未见，核验 2026-12-09〕
   - 📖 [Which Crawlers Does Bing Use](https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0) — 官方爬虫清单与验证说明，列出 `Bingbot`（主抓取器，渲染引擎跟随最新稳定版 Edge）、`AdIdxBot`、`BingPreview`、`MicrosoftPreview` 与 `BingVideoPreview` 的桌面/移动 UA；真伪通过 Verify Bingbot 工具核验，抓频通过 `robots.txt` 与 BWT 按小时 Crawl control 管理。〔文档日期未见，核验 2026-12-09〕
   - 📖 [IndexNow Documentation](https://www.indexnow.org/documentation) — 实时 URL 变更推送协议官方文档，提交会被自动共享给所有参与搜索引擎；单条用 GET、批量用 POST JSON（单次上限 10,000 URL），需在站点根目录（推荐）或 `keyLocation` 托管 8–128 位 UTF-8 密钥文本文件验权，按 HTTP 200/202/400/403/422/429 处理回执。〔文档日期未见，核验 2026-12-09〕
   - 📖 [New AI Visibility Insights in Bing Webmaster Tools: Intents, Topics, Citation Share, Compare](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/) — 扩展四项全球预览能力：新增 **Intents**（意图分类）、**Topics**（将相关 Grounding Queries 聚成主题）、**Citation Share**（单查询下己方引用占全网引用比例，属观察指标非排名分数）与 **Compare**（跨时段叠加对比），用于按意图和主题评估 AI 可见度变化。〔文档 2026-06-16，核验 2026-12-09〕
   - 📖 [Introducing Topics Portfolio (Beta) in AI Performance](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/) — 上线个性化主题组合视图，按主题集群展示整体 AI 需求规模（**Topic Size**）、竞争站点数（**Sites Cited**）、查询数（**Queries**）以及竞品被引用而己方缺失的 **Opportunity Queries**（引用量以区间展示）；因属 AI 分类 Beta 版，仅作方向性规划参考并注意过滤竞品品牌词。〔文档 2026-10-13，核验 2026-12-09〕
   - 📖 [Your Content, Your Choice: Clearer Preferences for Training and Grounding](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) — Microsoft 发布独立的 AI Training 与 AI Grounding 偏好控制及迁移时间表（不影响传统 Bing 搜索收录资格）；Training 支持共享 `robots.txt`（`User-Agent: __usage_ai-training`）与页面级覆盖，Grounding 仅限页面级 `<meta name="Bingbot">` / `X-Robots-Tag` 且新增 `DisallowExtended`。2027-02-01 起生效，2027-03-01 后 `NoArchive`/`NoCache` 不再作为 AI 偏好读取。〔文档 2026-10-30，核验 2026-12-09〕
3. **OpenAI / ChatGPT 搜索与商业接入补全**
   - 📖 [Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt) — ChatGPT 联网搜索官方帮助页，说明搜索触发、引用来源查看、查询改写与第三方搜索合作方（含 Microsoft / Shopify 隐私政策）、位置与餐饮/演出/电影场景；网站入选需在 `robots.txt` 放行 `OAI-SearchBot` 且主机/CDN 允许 `searchbot.json` IP 段（不保证排序）。〔文档日期未见，核验 2026-12-09〕
   - 📖 [Agentic Commerce Overview](https://developers.openai.com/commerce) — OpenAI Agentic Commerce 文档总地图，收口商品 Feed 规范、支付、插件、Sign in with ChatGPT、认领商家档案与 Cloud Browser 访问等指南（每页提供 `.md` 版本及单文件合集 `commerce/llms-full.txt`）。〔文档日期未见，核验 2026-12-09〕
   - 📖 [Agent Access](https://developers.openai.com/commerce/agent-access) — 确保 CDN / WAF 不误拦已验证的 ChatGPT 云浏览器访问（独立于 `OAI-SearchBot` 等爬虫）；Akamai、Cloudflare（`dots, OpenAI` / 检测 ID `129220581`）、HUMAN、Vercel 自动验签放行，其他防火墙需按 RFC 9421 校验 `Signature` / `Signature-Input` / `Signature-Agent`（ChatGPT 域名标识）与公钥目录。〔文档日期未见，核验 2026-12-09〕
   - 📖 [ChatGPT Site Tools (WebMCP)](https://learn.chatgpt.com/docs/webmcp) — ChatGPT 桌面端内置浏览器的 WebMCP 草案实现，让网页向同页协作的 ChatGPT Work / Codex 暴露客户端工具并沿用现有登录态与安全确认；在安全上下文中通过 `document.modelContext.registerTool` 或 HTML 表单属性注册，同时保留人工界面。〔文档日期未见，核验 2026-12-09〕
4. **其他主流平台爬虫与边缘控制（原清单完全空白）**
   - Apple：
     - 📖 [About Applebot](https://support.apple.com/en-us/119829) — `Applebot` 服务于 Siri、Spotlight 与 Safari 搜索；`Applebot-Extended` 是专用于退出 Apple Intelligence 等基础模型训练的 `robots.txt` 控制 token（不另行抓取、不影响搜索收录与排名）；若未单列 `Applebot` 但写了 `Googlebot`，会沿用 `Googlebot` 规则且忽略 `crawl-delay`。退出 Siri/Search 世界知识 AI 回答可用 `nosnippet`（meta 或 `X-Robots-Tag: applebot: nosnippet`）或页面级 JSON-LD `isAccessibleForFree: false`。〔文档 2026-09-04，核验 2026-12-09〕
   - Meta：
     - 📖 [Meta Web Crawlers](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) — 明确优先采用 `robots.txt` 而非 `NoAI` 等非标准标签（缓存最长 24 小时）：`FacebookExternalHit` 抓分享卡片（OG 标签须位于前 1 MB 内，安全检查时可能绕过 `robots.txt`）、`Meta-WebIndexer` 负责 AI 搜索质量与引用、`Meta-ExternalAds` 用于广告/商业、`Meta-ExternalAgent` 用于基础模型训练或产品索引、`Meta-ExternalFetcher` 为用户触发与 Agent 导航抓取（可能绕过 `robots.txt`）。〔文档日期未见，核验 2026-12-09〕
   - Amazon：
     - 📖 [Amazon Web Search Crawlers](https://developer.amazon.com/docs/amazonbot/amazonbot) — 三类独立 token（均不支持 `crawl-delay`，变更约 24 小时生效）：`Amazonbot` 用于改进产品服务且可能训练 Amazon AI 模型；`Amzn-SearchBot` 用于 Alexa 等搜索体验（不用于生成式训练，未单列时沿用其他搜索爬虫规则）；`Amzn-User` 为用户触发实时抓取（可能不遵守全部 `robots.txt`，不用于训练）。支持按主机 `robots.txt` 及页面级 meta（`noarchive` 拒训、`noindex`/`none` 禁索引）。〔文档日期未见，核验 2026-12-09〕
   - Cloudflare：
     - 📖 [Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) — 在边缘通过 HTTP 内容协商（`Accept: text/markdown`）将 HTML（解压后上限 6 MiB）实时转为含 YAML frontmatter、正文 Markdown 与 JSON-LD 代码块的响应，自动附带 `Vary: Accept`，并在源站未设 `Content-Signal` 时默认返回 `ai-train=yes, search=yes, ai-input=yes`；面向 Pro/Business/Enterprise 与 SaaS 计划免费提供，可按域名/路径启用并通过 Analytics / GraphQL 监控转换与 token 节省。〔文档 2026-11-25，核验 2026-12-09〕
     - 📖 [AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) — 原 AI Audit，所有 Cloudflare 计划零配置可用；提供 AI 爬虫访问分布监控、按单个爬虫放行或拦截策略、`robots.txt` 合规追踪及 Pay Per Crawl（私测）变现选项，用于把偏好策略落到边缘执行层。〔文档 2026-08-14，核验 2026-12-09〕
     - 📖 [Web Bot Auth](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/) — 基于 RFC 9421 HTTP Message Signatures 与 IETF 草案，用密码学签名替代易伪造的 User-Agent/IP 验证自动爬虫与 Agent，并试验用 RFC 7239 `Forwarded` 头传递中介信任链；实施步骤为生成 Ed25519 密钥、在 HTTPS `/.well-known/http-message-signatures-directory` 托管带签名的 JWKS、向 Cloudflare 登记，并在请求附带 `Signature`、`Signature-Input` 与双引号包裹的 `Signature-Agent`。〔文档 2026-10-08，核验 2026-12-09〕
   - 区域引擎：
     - • [百度搜索学堂](https://ziyuan.baidu.com/college/index) — 百度搜索官方站长文章与规则目录
     - • [Yandex Webmaster Guide](https://yandex.com/support/webmaster/en/) — Yandex 站长帮助中心与抓取索引文档目录
     - • [Naver Search Advisor](https://searchadvisor.naver.com/guide) — Naver 搜索站长指南目录（韩文）
5. **开放 Web 与 Agentic 标准协议**
   - 📖 [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/info/rfc9309/) — `robots.txt` 正式 IETF 互联网标准，定义 `/robots.txt` ABNF 语法、UTF-8/`text/plain` 要求、至少 500 KiB 解析下限、最长 24 小时缓存、3xx 至少跟 5 跳、4xx 视为无限制、5xx 视为完全禁止；明确其不是访问授权手段，命中具名 `User-agent` 组后忽略 `*`（同名多组合并），路径匹配按最长字节优先、同长 `Allow` 优先，支持 `*` 与 `$`。〔文档 2022-09-09，核验 2026-12-09〕
   - 📖 [Sitemaps.org Protocol](https://www.sitemaps.org/protocol.html) — XML 网站地图 0.9 通用协议，定义必填 `<urlset>`/`<url>`/`<loc>`（< 2,048 字符）及可选 `<lastmod>`/`<changefreq>`/`<priority>`、实体转义、`<sitemapindex>` 与 RSS/Atom/纯文本格式；单文件上限 50,000 URL 或 50MB 未压缩，URL 须同协议同主机并受所在目录层级约束，跨主机托管可通过源站 `robots.txt` 的 `Sitemap:` 声明归属。〔文档 2016-11-21，核验 2026-12-09〕
   - • [Schema.org Documentation](https://schema.org/docs/documents.html) — Schema.org 结构化数据词表与文档目录
   - 📖 [Lighthouse Overview](https://developer.chrome.com/docs/lighthouse/overview) — Google 开源网页质量自动化审计工具总览，覆盖性能、可访问性、SEO 等审计维度，支持 Stack packs 与自定义插件扩展；可通过 Chrome DevTools（含需登录页）、CLI、Node 模块、PageSpeed Insights、Chrome 扩展与 Lighthouse CI 运行，并用 Lighthouse Viewer 查看 JSON 报告。〔文档 2025-06-02，核验 2026-12-09〕
   - 📖 [Universal Commerce Protocol (UCP)](https://ucp.dev/) — 开放式 Agent 商业协议，由 Google 与旅游、餐饮、零售及支付生态伙伴共同推进，覆盖目录搜索与查询、购物车、OAuth 2.0 身份关联、预订、结账与订单管理全流程；兼容 MCP 与 A2A，结合 AP2 支付授权让商家保持 Merchant of Record 身份与客户关系。〔文档日期未见，核验 2026-12-09〕
   - 📖 [Agentic Commerce Protocol (ACP)](https://www.agenticcommerce.dev/) — OpenAI 与 Stripe 共同开发的开放式（Apache 2.0）程序化结账与 PCI 合规支付令牌（如 Stripe Shared Payment Token）流转规范，兼容 REST 与 MCP，商家继续担任 Merchant of Record；接入特定 AI 平台（如 ChatGPT）仍需按各平台流程申请。〔文档日期未见，核验 2026-12-09〕
   - • [W3C WebMCP Draft](https://webmachinelearning.github.io/webmcp/) — W3C 网页客户端工具暴露规范草案
   - 📖 [Content Signals](https://contentsignals.org/) — Cloudflare 推出的 `robots.txt` 信号实现，用 `Content-Signal` 分别声明 `search`（传统搜索索引，不含 AI 摘要）、`ai-input`（RAG / 接地等实时输入）与 `ai-train`（模型训练/微调）的 `yes`/`no` 偏好，并声明保留欧盟版权指令（EU 2019/790）第 4 条权利，支持按特定 `User-Agent` 或路径细分；页面明确提示其仅为偏好声明而非技术强制封禁，部分爬虫可能忽略。〔文档日期未见，核验 2026-12-09〕
   - 📖 [RSL 1.0 (Really Simple Licensing)](https://rslstandard.org/) — 机器可读的 AI 内容授权开放标准官网，在 `robots.txt` 用 `License:` 指向 XML 授权声明，支持针对 `ai-train`/`ai-input` 等用途配置免费署名、订阅、按量付费或集体授权条款，配套 Open License Protocol（OLP）自动签发/校验令牌、Encrypted Media Standard（EMS）保护非公开资产及 RSS/Schema.org 目录扩展。〔文档日期未见，核验 2026-12-09〕
   - 📖 [`/llms.txt`](https://llmstxt.org/) — Jeremy Howard 提出的 `/llms.txt`（当前 v2.1）规范提案，建议在站点根或子路径提供结构化 Markdown 导航（必需 H1，可选引用摘要、`Base URL:` 与 H2 文件列表），并为页面提供 `.md` 副本及 `rel="alternate" type="text/markdown"` / `rel="describedby"` 链接关系；已被 Mintlify、OpenAI / Anthropic / Gemini 文档站及 Lighthouse 代理浏览检查采用（注：Google Search 已在官方文档明确表示本身不使用该文件）。〔文档 2024-09-03，核验 2026-12-09〕

---

## 三、SEO / GEO 知识体系目录树

```text
📂 SEO
┃
┣ 📂 关键词研究
┃ ┣ 📂 关键词发现
┃ ┣ 📂 关键词难度
┃ ┣ 📂 搜索量
┃ ┣ 📂 搜索意图
┃ ┣ 📂 低竞争关键词
┃ ┣ 📂 差距分析
┃ ┗ 📂 关键词聚类
┃
┣ 📂 站内 SEO
┃ ┣ 📂 标题
┃ ┣ 📂 元描述
┃ ┣ 📂 标题标签优化
┃ ┣ 📂 URL 优化
┃ ┣ 📂 内链建设
┃ ┣ 📂 图片 SEO
┃ ┣ 📂 内容优化
┃ ┣ 📂 结构化标记
┃ ┗ 📂 精选摘要
┃
┣ 📂 技术 SEO
┃ ┣ 📂 抓取
┃ ┣ 📂 索引
┃ ┣ 📂 XML 网站地图
┃ ┣ 📂 RobotsTXT
┃ ┣ 📂 规范标签
┃ ┣ 📂 重定向
┃ ┣ 📂 页面速度
┃ ┣ 📂 移动端友好性
┃ ┣ 📂 结构化数据
┃ ┗ 📂 HTTPS / 安全
┃
┣ 📂 内容 SEO
┃ ┣ 📂 内容策略
┃ ┣ 📂 主题权威性
┃ ┣ 📂 主题集群
┃ ┣ 📂 内容缺口
┃ ┣ 📂 内容更新
┃ ┣ 📂 内容衰退
┃ ┣ 📂 程序化 SEO
┃ ┗ 📂 内容质量
┃
┣ 📂 站外 SEO
┃ ┣ 📂 外链建设
┃ ┣ 📂 数字公关
┃ ┣ 📂 客座文章
┃ ┣ 📂 失效链接建设
┃ ┣ 📂 HARO
┃ ┣ 📂 可获链资源
┃ ┗ 📂 反向链接分析
┃
┣ 📂 本地 SEO
┃ ┣ 📂 Google 商家资料
┃ ┣ 📂 本地信息引用
┃ ┣ 📂 NAP 一致性
┃ ┣ 📂 外链建设
┃ ┗ 📂 评价
┃
┣ 📂 国际 SEO
┃ ┣ 📂 多语言 SEO
┃ ┣ 📂 国家定向
┃ ┣ 📂 翻译 SEO
┃ ┗ 📂 Hreflang 标签
┃
┣ 📂 AI SEO
┃ ┣ 📂 AI 搜索可见度
┃ ┣ 📂 AI 引用
┃ ┣ 📂 品牌提及
┃ ┣ 📂 第三方提及
┃ ┣ 📂 AI 内容优化
┃ ┗ 📂 AI 可见度追踪
┃
┣ 📂 SEO 分析
┃ ┣ 📂 Google Analytics 4
┃ ┣ 📂 Google Search Console
┃ ┣ 📂 Bing 网站管理员工具
┃ ┣ 📂 排名追踪
┃ ┣ 📂 转化追踪
┃ ┗ 📂 SEO 仪表盘
┃
┣ 📂 SEO 工具
┃ ┣ 📂 Ahrefs
┃ ┣ 📂 Semrush
┃ ┣ 📂 Screaming Frog
┃ ┣ 📂 Google Analytics
┃ ┣ 📂 Keywords Everywhere
┃ ┣ 📂 SE Ranking
┃ ┣ 📂 Ubersuggest
┃ ┗ 📂 Search Console
┃
┣ 📂 SEO 自动化
┃ ┣ 📂 AI SEO 工作流
┃ ┣ 📂 自动化报告
┃ ┣ 📂 关键词聚类
┃ ┣ 📂 内容优化
┃ ┣ 📂 自动化内链建设
┃ ┣ 📂 API 集成
┃ ┗ 📂 SEO 智能体
┃
┗ 📂 SEO 成果
  ┣ 📂 SEO 技巧
  ┣ 📂 AI SEO 技巧
  ┣ 📂 关键词研究技巧
  ┣ 📂 内容优化技巧
  ┣ 📂 外链建设技巧
  ┣ 📂 流量增长
  ┗ 📂 SEO 资源
```

### 模块快速导航

| # | 模块 | 仓库入口 | 核心覆盖子主题 |
|---|---|---|---|
| 01 | 关键词研究 | [seo/01-keyword-research](seo/01-keyword-research/README.md) | 关键词发现、难度、搜索量、搜索意图、低竞争关键词、差距分析、关键词聚类 |
| 02 | 站内 SEO | [seo/02-on-page-seo](seo/02-on-page-seo/README.md) | 标题、元描述、标题标签优化、URL 优化、内链建设、图片 SEO、内容优化、结构化标记、精选摘要 |
| 03 | 技术 SEO | [seo/03-technical-seo](seo/03-technical-seo/README.md) | 抓取、索引、XML 网站地图、RobotsTXT、规范标签、重定向、页面速度、移动端友好性、结构化数据、HTTPS / 安全 |
| 04 | 内容 SEO | [seo/04-content-seo](seo/04-content-seo/README.md) | 内容策略、主题权威性、主题集群、内容缺口、内容更新、内容衰退、程序化 SEO、内容质量 |
| 05 | 站外 SEO | [seo/05-off-page-seo](seo/05-off-page-seo/README.md) | 外链建设、数字公关、客座文章、失效链接建设、HARO、可获链资源、反向链接分析 |
| 06 | 本地 SEO | [seo/06-local-seo](seo/06-local-seo/README.md) | Google 商家资料、本地信息引用、NAP 一致性、外链建设、评价 |
| 07 | 国际 SEO | [seo/07-international-seo](seo/07-international-seo/README.md) | 多语言 SEO、国家定向、翻译 SEO、Hreflang 标签 |
| 08 | AI SEO | [seo/08-ai-seo](seo/08-ai-seo/README.md) | AI 搜索可见度、AI 引用、品牌提及、第三方提及、AI 内容优化、AI 可见度追踪 |
| 09 | SEO 分析 | [seo/09-seo-analytics](seo/09-seo-analytics/README.md) | Google Analytics 4、Google Search Console、Bing 网站管理员工具、排名追踪、转化追踪、SEO 仪表盘 |
| 10 | SEO 工具 | [seo/10-seo-tools](seo/10-seo-tools/README.md) | Ahrefs、Semrush、Screaming Frog、Google Analytics、Keywords Everywhere、SE Ranking、Ubersuggest、Search Console |
| 11 | SEO 自动化 | [seo/11-seo-automation](seo/11-seo-automation/README.md) | AI SEO 工作流、自动化报告、关键词聚类、内容优化、自动化内链建设、API 集成、SEO 智能体 |
| 12 | SEO 成果 | [seo/12-seo-outcomes](seo/12-seo-outcomes/README.md) | SEO 技巧、AI SEO 技巧、关键词研究技巧、内容优化技巧、外链建设技巧、流量增长、SEO 资源 |

---

## 四、自动化执行层：`automation/self-driving-seo`

本仓库以「知识索引」为入口，以「自动化执行」为出口。`automation/self-driving-seo/` 把上游 • [KylonAI/self-driving-seo](https://github.com/KylonAI/self-driving-seo)（MIT）以 `git subtree` 并入，形成一条 **human-in-the-loop 的 SEO 闭环**：

1. **Find** — 拉 Search Console，过滤品牌词，捞出 position 4–15、曝光上升的页面。
2. **Draft** — 把安全机械修复（title/meta、canonical、FAQ/Breadcrumb JSON-LD、内链）合并成**每天一个滚动 draft**。
3. **You publish** — 人工审一次 diff，点一次 Publish；Agent 绝不碰 `robots.txt`、删线上页或动跟踪像素。
4. **Watch** — 发布后 14 天每日校验 HTTP 200 + 标签 + 流量对比基线，掉超 25% 告警回滚。

四条并行赛道（品类/竞品、模板/任务、站外引用、已排名页 4–15）分别计分，避免效果混在一起。

**内容**：

- `skills/self-driving-seo/` — 可安装的 Agent Skill（`SKILL.md` + 四赛道规则 + Keyword Desk schema）
- `scripts/weekly_scoreboard.py` — 非品牌增长曲线与四赛道拆分（纯标准库）
- `scripts/watch_guardrail.py` — 14 天发布后回归监控（HTTP 200 / 标签 / JSON-LD / 流量）
- `automations/` — 每日滚动 draft 与每周四赛道记分板的 Automation 模板
- `tests/` — 11 个单元测试：`python3 -m unittest discover -s automation/self-driving-seo/tests -v`

### 同步上游

上游更新时，在本仓库根目录执行：

```bash
git subtree pull --prefix=automation/self-driving-seo \
  https://github.com/KylonAI/self-driving-seo.git main --squash
```

> 注：上游为快速迭代仓库，README 中的效果数据为作者自述；接入自有 GSC 前请先跑 `--dry-run` 与 fixtures 验证。
