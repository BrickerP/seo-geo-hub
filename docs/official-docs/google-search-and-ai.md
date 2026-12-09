# Google Search & AI 官方文档精要

> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 1. AI 搜索（AI Overviews / AI Mode）核心立场

- **主文档**：📖 [Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) — Google 搜索生成式 AI 特性（AI Overviews / AI Mode）官方优化指南；底层仍依托核心搜索排序与质量系统，叠加 **RAG / Grounding** 与 **Query Fan-Out** 机制。专注非同质化一手内容与清晰技术结构，避免迎合式改写或围绕 fan-out 词批量造页。〔文档 2026-12-02，核验 2026-12-09〕
  - **准入底线**：页面必须可抓取、可索引、允许展示摘要（snippet），且站点未在 Search Console 中排除 📖 [Search generative AI control](https://support.google.com/webmasters/answer/16908024)（〔文档日期未见，核验 2026-12-09〕，详见第 3 节）。
  - **官方辟谣（不需要做的事）**：
    - 不需要为 Google 搜索创建 `llms.txt`、Markdown 副本或专用 AI 文本文件（Google Search 本身不使用它们）。
    - 不需要把文章人为切分成 AI 碎片（chunking）。
    - 不需要为了迎合模型而写成非自然语调，也不需要刷低质虚假提及。
    - 结构化数据并非生成式 AI 搜索的强制要求，也没有专用 schema.org 标记，但仍有助于获取搜索富结果。
- **发布公告**：📖 [A new resource for optimizing for generative AI in Google Search](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing) — Google AI Optimization Guide 的发布公告；说明新指南旨在澄清 AEO/GEO 常见误区、强调 SEO 仍是生成式 AI 搜索基石。用于快速掌握指南框架（非同质化内容、本地/购物/图文视频、辟谣清单、初步 AI Agent 建议），具体实操看指南正文。〔文档 2026-05-15，核验 2026-12-09〕
- **2026-12-01 最新实战指南**：📖 [How to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) — Google 关于对话式 AI 搜索生态的实战指南；指出 AI Mode 的平均查询长度已达到传统搜索的 **3 倍**、全球每 5 次 AI Mode 查询中有 1 次使用语音/图片/文档等多模态输入，AI 回答会同时引用网页、博客、讨论帖、视频与社媒内容来呈现跨网对话。用 GSC 新指标找话题缺口，补充一手实证与图文视频，绑定 Platform Properties（YouTube / Instagram / TikTok / X），真实参与社区讨论并接入 Favorites 按钮。〔文档 2026-12-01，核验 2026-12-09〕

## 2. 基础准入、内容质量与第三方工具评估

| 主题 | 核心要点 | 官方链接 |
|---|---|---|
| 📖 Search Essentials | Google Search 准入总纲（原 Webmaster Guidelines），涵盖技术要求、垃圾内容政策与核心最佳实践三支柱；免费收录但满足要求不保证必被抓取或展示，建站与排障先对齐此底线。〔文档 2025-12-10，核验 2026-12-09〕 | https://developers.google.com/search/docs/essentials |
| 📖 Spam Policies | 界定隐藏伪装、门页、过期域名滥用、链接垃圾、规模化低质内容滥用（Scaled Content Abuse）与站点声誉政策（Site reputation policy，EEA 外可能人工处置、EEA 内改为独立于主域评估）；用于合规红线自查，商业链接须标 `rel="nofollow"` 或 `rel="sponsored"`。〔文档 2026-11-23，核验 2026-12-09〕 | https://developers.google.com/search/docs/essentials/spam-policies |
| 📖 SEO Starter Guide | 覆盖爬虫发现、目录与 URL 组织、重复内容合并、锚文本、标题摘要、图文视频与推广；明确 meta keywords 无效、无理想字数、标题层级顺序不影响排名、E-E-A-T 不是直接排名因素，新站先用 `site:` 与 URL Inspection 排查可见性。〔文档 2026-12-01，核验 2026-12-09〕 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| 📖 Helpful Content (E-E-A-T) | 以人为本内容自评指南，阐述 E-E-A-T（信任最核心，YMYL 要求更高，本身非单一排名因素）、主体内容四维度（投入/原创性/技能/准确性）与 **Who / How / Why** 自检；补充真实作者署名（禁用伪造资历），大幅使用自动化或 AI 时透明披露方式与动机。〔文档 2026-10-05，核验 2026-12-09〕 | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| 📖 AI 生成内容政策 | 明确排序奖励高质量、符合 E-E-A-T 的内容而不论生产方式，允许合规使用 AI 辅助创作；以操纵排名为主要目的的自动化生产属于垃圾作弊并由 SpamBrain 等系统打击，建议按 Who/How/Why 披露而非把 AI 署名为作者。〔文档 2023-02-08，核验 2026-12-09〕 | https://developers.google.com/search/blog/2023/02/google-search-and-ai-content |
| 📖 第三方 SEO/GEO 建议指南 | Google 不评审或背书第三方服务，第三方工具无 Google 内部排名数据且无法保证排名或 AEO/GEO 效果；采纳外部工具或建议时须对照官方文档核验，警惕夸大承诺。〔文档 2026-06-05，核验 2026-12-09〕 | https://developers.google.com/search/docs/fundamentals/third-party-seo |
| • 质量评估员指南 (QRG) | Google 人工评估 E-E-A-T 与 YMYL 标准的原始 PDF | https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf |

## 3. Search Console 2026 AI 报告与控制

- **Search generative AI control**：📖 [控制站点是否参与 Search / Discover 生成式 AI 特性](https://support.google.com/webmasters/answer/16908024) — Search Console 中的生成式 AI 纳入开关（2026-08-31 起全球开放），控制 AI Overviews、AI Mode 与 Discover 生成式 AI 特性，与经典搜索排名及 `Google-Extended` 训练控制互相独立；支持 Include / Exclude / Inherit from parent，子属性默认继承最近已配置父属性，排除通常 1–2 天生效。〔文档日期未见，核验 2026-12-09〕
- **Favorites（原 Preferred Sources）**：📖 [Guide to Favorites in Google Search](https://developers.google.com/search/docs/appearance/favorites) — 供读者收藏站点以提升在 Top Stories、AI Mode / AI Overviews 中带 Favorite 徽章展示的几率（仅限主域或子域，子目录不适用，AI 展示需开启 GSC 生成式 AI 纳入）；推荐嵌入官方 2 行 JS 按钮（`google-favorites-btn`），亦可用 JS SDK（ESM/IIFE）或 deeplink 接入。〔文档 2026-12-04，核验 2026-12-09〕
- **Search Generative AI 效果报告**：
  - 2026-06 上线：📖 [Introducing Search Generative AI performance reports](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) — Search Console 首次推出独立的 Search 与 Discover 生成式 AI 曝光报告；支持按页面、国家、设备（Search）与小时/日/周/月粒度监测 AI Overviews 与 AI Mode 中的曝光表现。〔文档 2026-06-03，核验 2026-12-09〕
  - 2026-12-01 扩展：📖 [Deeper insights into your Search generative AI and property group performance](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 扩展四项 GSC 能力：Insights 中的 **AI Query Groups 与 Impression Share**（曝光 >100 的词组按 5 档 20% 区间展示）、生成式 AI 报告的 **AI Clicks & CTR**、**Platform Properties**（YouTube / Instagram / TikTok / X）AI 效果报告，以及 **Property Groups** 跨渠道统一总览；用于定位话题缺口与品牌跨平台 AI 流量归因。〔文档 2026-12-01，核验 2026-12-09〕
- **Search Analytics API 扩展**：📖 [2026-11 API 更新](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) — Search Analytics API 新增 `brandedClassification`（品牌/非品牌词拆分，限符合条件站点）、`type: webMultimodal`（Lens / 圈选搜索 / 传图搜索，同步支持 BigQuery 导出）与 `filterLists` 多国家/多设备单次组合筛选；用于自动化看板与跨区域监控。〔文档 2026-11-16，核验 2026-12-09〕
- **基础报告与流量诊断**：
  - 📖 [Performance Report 指南](https://support.google.com/webmasters/answer/7576553) — Search Console 搜索结果效果报告配置与口径说明，涵盖 Clicks / Impressions / CTR / Average position 四指标、六维度及文本/多模态/图片/视频/新闻搜索类型；图表与查询/国家/设备按属性聚合，页面/搜索外观按页面聚合，排查合计数差异时需核对聚合口径。〔文档日期未见，核验 2026-12-09〕
  - 📖 [Search Console + GA4 联动](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console) — 联合 GSC（点击前搜索真相源）与 GA4（站内行为真相源）的指南及 Looker Studio 模板，系统解释点击数与会话数大差异的 8 类主因（部署、Consent、GSC 固定 PT 时区、归因、规范 URL、分类口径、非 HTML 页、机器人过滤）；深度归因建议两者均导出至 BigQuery 合并。〔文档 2026-01-07，核验 2026-12-09〕
  - 📖 [Debug Traffic Drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) — 自然搜索流量下跌排查指南，梳理算法更新、技术故障、安全、垃圾/人工处置、季节性/兴趣变化与改版迁移 6 类主因及数据异常；排查时先将 GSC 拉至 16 个月同比对比、拆分搜索类型与页面 Clicks Difference，再对照 Google Trends 判断是否全网波动。〔文档 2025-12-10，核验 2026-12-09〕

## 4. 爬虫体系、User-Triggered Fetchers 与共享训练控制

- • [Google 爬虫基础设施总入口](https://developers.google.com/crawling) — Google 各产品爬虫与抓取控制文档目录
- **Common Crawlers（遵守 `robots.txt`）**：📖 [Google Common Crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) — Google 通用自动爬虫清单，涵盖 `Googlebot`、`Googlebot-Image`/`Video`/`News`、`Google-InspectionTool`、`GoogleOther*`、`Google-CloudVertexBot` 与 `Google-Extended`，来源通过 `common-crawlers.json` 与 `*.googlebot.com` 反向 DNS 验证；日志匹配需对 `Chrome/W.X.Y.Z` 版本号用通配符。〔文档 2026-12-04，核验 2026-12-09〕
  - `Googlebot`：影响 Google Search（含 Discover 与 AI Overviews / AI Mode 等搜索特性）以及图片、视频模式与新闻抓取。
  - `Google-Extended`：无独立 HTTP User-Agent，仅作 `robots.txt` 控制 token 管理 Gemini / Vertex 等生成式模型训练与非搜索接地，**不影响** Google Search 收录或排名。
- **User-Triggered Fetchers**：📖 [Google User-Triggered Fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers) — 由用户主动发起的抓取器清单，涵盖 `Google-Agent`（Google 基础设施托管的网页代理）、`Google-GeminiNotebook`（原 `Google-NotebookLM`）、`FeedFetcher-Google`、`Google-Site-Verification`、`Google-Lens`、`Google-Read-Aloud`、PageSpeed Insights 等；因由用户触发，通常忽略 `robots.txt`，验真须单独查 `user-triggered-fetchers*.json` 与 `user-triggered-agents.json`。〔文档 2026-11-27，核验 2026-12-09〕
- **Special-Case Crawlers**：📖 [Google Special-Case Crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-special-case-crawlers) — 适用于站点与特定产品存在协议的特殊爬虫清单，含 `AdsBot-Google*`、`Storebot-Google`（Merchant Center）、`Mediapartners-Google`（AdSense/Ad Manager）、`Google-Safety`、`pageburst`、`PlayStore-Google`、`GoogleDocs` 等；可能忽略 `*` 通用组或全部 `robots.txt` 规则，来源用 `special-crawlers.json` 核验，拦截 `AdsBot`/`Mediapartners` 须显式指名。〔文档 2026-12-04，核验 2026-12-09〕
- **`robots.txt` 解析规范**：📖 [How Google Interprets the robots.txt Specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) — Google 对 RFC 9309 的具体解析细则：仅对同主机/协议/端口根目录生效、上限 500 KiB、仅支持 `user-agent`/`allow`/`disallow`/`sitemap`（不支持 `crawl-delay`）、约缓存 24 小时，4xx（除 429）视为无限制、5xx/429 先停抓 12 小时再沿用缓存最长 30 天；按「最具体 UA 组生效且不与 `*` 合并、最长路径优先、冲突取最宽松」匹配，支持 `*` 与 `$`。〔文档 2026-12-04，核验 2026-12-09〕
- **共享 AI 训练控制（2026-10-30 公告）**：📖 [Supporting a shared AI training control for websites](https://developers.google.com/search/blog/2026/10/ai-training-control) — 宣布计划支持基于 IETF AIPREF 工作组草案的跨平台共享 `robots.txt` 训练策略 token（符合欧盟 AI 法案 GPAI 行为准则，目标 2027 年落地）；未单独声明 `Google-Extended` 时按共享拒训偏好等效于禁用 `Google-Extended`，显式放行 `Google-Extended` 仍保留 Gemini Apps 接地资格。〔文档 2026-10-30，核验 2026-12-09〕

## 5. 技术 / 站内 / 本地 / 国际 / 电商专项入口

- 抓取与索引（2026-12-09 精读）：
  - 📖 [Robots.txt 指南](https://developers.google.com/search/docs/crawling-indexing/robots/intro) — 管理抓取流量的文件，不是把网页挡出 Google 的手段；Disallow 的网页仍可能只凭外链被索引且没有摘要，挡索引用 `noindex` 或鉴权，媒体文件才可以用它阻止出现在搜索结果。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [Build & Submit a Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) — 列出你希望被当成规范 URL 的地址；提交只是提示，不保证抓取。单文件上限 50MB（未压缩）或 50,000 URL，未通过 Search Console 提交时只覆盖所在目录的下级，所以放站点根目录。Google 忽略 `priority` 和 `changefreq`；`lastmod` 必须对得上真实更新，只写日期视为 UTC 午夜，写了时间就必须带时区。〔文档 2026-12-07，核验 2026-12-09〕
  - 📖 [Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) — 给重复 URL 指定首选版本。影响力排序是重定向、`rel="canonical"`、sitemap：前两者是强信号，sitemap 是弱信号，可以叠加，都不是指令；不指定时 Google 自己选。不要用 `robots.txt` 或站内 `noindex` 代替 canonical，规范页要自指，用绝对 URL，`hreflang` 的 canonical 必须是同语言或最佳替代语言。〔文档 2026-07-10，核验 2026-12-09〕
  - 📖 [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) — 永久重定向让搜索结果显示目标页，临时重定向仍显示来源页。301/308 以及 0 秒 meta refresh 是永久；302/303/307 以及延迟 meta refresh 是临时，Googlebot 会跟，但不把目标当规范。优先服务器端跳转，JavaScript `location` 只在服务器端和 meta refresh 都做不到时再用。〔文档 2026-11-16，核验 2026-12-09〕
  - 📖 [JavaScript SEO Basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) — Google 分抓取、渲染、索引三阶段处理 JS；`robots.txt` 挡住的页面不会执行 JS，非 200 可能跳过渲染。规范链接优先写在原始 HTML 里，不要用 JS 改成另一个 URL。单页应用不要用 hash 路由承载内容；软 404 要跳到服务器返回 404 的 URL，或加上 `noindex`。〔文档 2026-03-04，核验 2026-12-09〕
  - 📖 [Mobile-first Indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) — 索引用的是智能手机抓到的移动版。响应式是同一 URL、同一 HTML，Google 推荐这种。动态提供和独立 URL 必须让移动版与桌面版的正文、标题、结构化数据和 robots 规则等价；独立 URL 时桌面版做 canonical，移动版做 alternate。移动版若 `noindex` 或内容更少，索引就按移动版缩水。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [Crawlable Links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) — Google 能稳定抽取的是带 `href` 的 `<a>`；`<span href>`、只有 `onclick`、`javascript:` URL 都不可靠。锚文本要脱离上下文也能看懂。不信任的外链才用 `nofollow`，付费链用 `sponsored` 或 `nofollow`，用户能插入的链用 `ugc` 或 `nofollow`。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [HTTP Status Codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) — 2xx 才进入后续处理，但不保证收录。3xx 默认最多跟 10 跳（Google Inspection Tools 不跟）；301/308 是强规范信号，302/307 是弱信号。4xx（除 429）的正文丢弃，已索引 URL 会被移除；429 和 5xx 会降低抓取，持续 5xx 最终掉出索引。〔文档 2026-02-04，核验 2026-12-09〕
- 呈现与结构化数据：
  - 📖 [Title Links](https://developers.google.com/search/docs/appearance/title-link) — 说明 Google 搜索结果标题链接如何自动生成（综合 `<title>`、主视觉标题、`<h1>`、`og:title`、大字号显著文本、页内/入站锚文本与 `WebSite` 结构化数据 9 类来源）；标题直接决定点击意愿且系统会在半空、年份过期、与正文不符、微模板重复、主标题不明确、语种/文字系统与正文不一致或站名重复时自动改写。每页写唯一简洁的 `<title>`、让首个可见 `<h1>` 视觉最突出、不用 `robots.txt` 挡抓（否则退回站外锚文本，挡索引用 `noindex`），机票页避免写易变价格。〔文档 2025-12-10，核验 2026-12-09〕
  - 📖 [Meta Descriptions / Snippets](https://developers.google.com/search/docs/appearance/snippet) — 说明搜索结果摘要的生成与控制机制；摘要主要由页面正文按查询自动抽取，仅当 `<meta name="description">` 比正文片段更准确概括页面时才采用，无固定字数上限（按设备宽度截断）。控制展示用 `nosnippet`、`max-snippet:[number]` 与局部 HTML `data-nosnippet`；每页写唯一且含关键事实（作者/日期/价格等）的描述（大站可程序化生成，勿堆关键词），要争取 "Read more" 深链需保证正文默认可见且首屏 JS 不劫持滚动或清除 URL hash。〔文档 2026-04-20，核验 2026-12-09〕
  - 📖 [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals) — Google 用真实用户体验衡量加载、响应与视觉稳定性的三项核心指标，与核心排序系统奖励良好页面体验的目标一致。良好阈值标准为 **LCP ≤ 2.5 秒**（加载）、**INP < 200 毫秒**（交互响应）、**CLS < 0.1**（视觉稳定性）；通过 Search Console 的 Core Web Vitals 报告与 web.dev 测量工具持续监控并定位退化页面。〔文档 2025-12-10，核验 2026-12-09〕
  - • [Page Experience](https://developers.google.com/search/docs/appearance/page-experience) — 页面体验指南入口
  - • [Image SEO](https://developers.google.com/search/docs/appearance/google-images) — 图片抓取、索引与图片搜索
  - • [Video SEO](https://developers.google.com/search/docs/appearance/video) — 视频被发现与展示的条件
  - • [Structured Data Intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) — 结构化数据入门
  - 📖 [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) — Google Search 当前支持的富媒体结果结构化数据总目录（共 25 项），决定哪些 Schema.org 类型真正能触发搜索富结果而非只做语义标注。覆盖 `Article`、`Breadcrumb`、`Carousel`（须搭配 Recipe/Course list/Restaurant/Movie）、`Dataset`、`Discussion forum`、`Event`、`Job posting`、`Local business`、`Organization`、`Product`、`Profile page`、`Q&A`、`Recipe`、`Review snippet`（限 Book/Recipe/Movie/Product/Software App/Local business）、`Software app`、`Subscription and paywalled content`、`Video` 等（注：`FAQ`、`HowTo`、`TechArticle` 等不在当前有效富结果目录内）；部署 JSON-LD 前先对照此清单选型。〔文档 2026-10-16，核验 2026-12-09〕
- 垂直场景：
  - • [Ecommerce SEO](https://developers.google.com/search/docs/specialty/ecommerce) — 电商站点专项指南
  - 📖 [Multi-Regional & Multilingual Sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) — 多语言与多地区站点的 URL 架构、语种识别与地理定向官方指南；Google 仅依据页面可见文本判断语种（忽略 HTML `lang` 属性与 URL），且忽略 `geo.position` 等地理 meta 标签，Googlebot 通常从美国抓取且不发 `Accept-Language`。各语言/地区须用独立 UTF-8 URL（按需选 ccTLD、子域或子目录，不推荐 `?loc=` 参数，注意 `.ai`/`.co`/`.io`/`.me`/`.tv`/`.eu`/`.asia` 等按 gTLD 处理），禁用按 IP/语言自动跳转、提供手动切换链接，同语种多地区重复页配合 `hreflang` 与 `rel="canonical"`。〔文档 2026-12-07，核验 2026-12-09〕
  - • [Google Business Profile 本地排名技巧](https://support.google.com/business/answer/7091) — 商家资料的本地排名说明（Support 文档，不是 Search Central）
