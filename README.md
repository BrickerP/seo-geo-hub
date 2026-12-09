# SEO / GEO Hub

> 面向传统搜索（SEO）与生成式引擎优化（GEO / AEO / Agentic Web）的一手官方文档索引、平台规则解读与实战知识库。

所有外链与平台公告均已按一手官方来源核验（最新核查日期：**2026-12-07**），不收录未经证实的第三方二手猜测或营销传闻。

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
  - `automation/self-driving-seo/`：Agent 驱动的「自动驾驶 SEO」循环（Find → Draft → 人工发布 → 14 天 Watch），含 Agent Skill、零依赖 Python 脚本与 Automation 模板。通过 `git subtree` 并入上游 [KylonAI/self-driving-seo](https://github.com/KylonAI/self-driving-seo)，可随时同步上游更新（见文末「同步上游」）。

---

## 二、核心官方文档清单

### A. 基线 8 篇核心文档（已清洗短链并核对规范 URL）

| # | 文档名称 | 领域 | 规范官方链接 | 备注 |
|---|---|---|---|---|
| 01 | Google AI 搜索优化指南 | Google AI Overviews / AI Mode | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | 原文明确“优化生成式 AI 搜索本质仍是 SEO”，并列出官方辟谣清单 |
| 02 | Microsoft AI 搜索答案优化指南 | Bing / Copilot 引用优化 | https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers | 强调结构化模块（列表/表格/问答）、可解析性与避免隐藏在折叠/重 JS 内 |
| 03 | Bing AI Performance 报告 | Bing Webmaster Tools | https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ | 原 `/February-2026/...` 已重定向至此规范地址；首家提供 Grounding Queries 与页面引用数据 |
| 04 | ChatGPT Business Hub | ChatGPT 品牌/商家生态 | https://openai.com/index/introducing-businesses-chatgpt/ | 认领商家档案、商品目录同步、Business Agents 与 28 天曝光洞察 |
| 05 | OpenAI 爬虫官方文档 | OpenAI Bots | https://developers.openai.com/api/docs/bots | 区分 `GPTBot`（训练）、`OAI-SearchBot`（ChatGPT 搜索引用）、`ChatGPT-User`（用户触发）与 `OAI-AdsBot` |
| 06 | Anthropic 爬虫官方文档 | Claude Bots | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | 区分 `ClaudeBot`、`Claude-SearchBot` 与 `Claude-User`；已公布 [IP 列表 JSON](https://claude.com/crawling/bots.json) |
| 07 | Perplexity 爬虫官方文档 | Perplexity Bots | https://docs.perplexity.ai/docs/resources/perplexity-crawlers | 原 `/guides/bots` 已重定向至此地址；区分 `PerplexityBot` 与 `Perplexity-User` |
| 08 | Google SEO 入门指南 | Google Search 经典入门 | https://developers.google.com/search/docs/fundamentals/seo-starter-guide | Google 搜索原理、抓取索引与站点结构基础最佳实践 |

### B. 补全漏掉的重要官方文档

除上述 8 篇外，以下一手官方文档直接决定收录资格、AI 训练/引用拆分控制、效果归因与新兴 Agent 交互，已全部补入 `docs/official-docs/`：

1. **Google Search Central（规则、E-E-A-T 与 2026 下半年 AI 重要更新）**
   - 基础准入与质量：[Google Search Essentials](https://developers.google.com/search/docs/essentials) · [Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) · [Creating Helpful, Reliable, People-First Content (Who/How/Why)](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) · [Search Quality Rater Guidelines (PDF)](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf)
   - AI 内容与第三方建议：[Google Search's guidance about AI-generated content](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content) · [Guidance on Third-Party SEO Tools & Advice (含 AEO/GEO)](https://developers.google.com/search/docs/fundamentals/third-party-seo)
   - AI 控制与 GSC 新报告（2026）：[Search generative AI control (GSC 开关)](https://support.google.com/webmasters/answer/16908024) · [Guide to Favorites (原 Preferred Sources)](https://developers.google.com/search/docs/appearance/favorites) · [Search Generative AI Performance Reports (2026-06)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) · [Deeper Insights: AI Clicks / CTR / Query Groups / Property Groups (2026-12-01)](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) · [How to be heard within the AI search conversation (2026-12-01)](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) · [Search Analytics API Update (2026-11)](https://developers.google.com/search/blog/2026/11/search-analytics-api-update)
   - 爬虫与共享训练控制：[Supporting a shared AI training control (IETF AIPREF, 2026-10-30)](https://developers.google.com/search/blog/2026/10/ai-training-control) · [Google Crawling Infrastructure](https://developers.google.com/crawling) · [Common Crawlers (`Googlebot` / `Google-Extended`)](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) · [User-Triggered Fetchers (`Google-Agent` 等)](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers) · [Google robots.txt 解析规范](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)
2. **Microsoft Bing & IndexNow（指南 + 2026 指标扩展与 2027 生效的 Grounding 控制）**
   - [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) · [Which Crawlers Does Bing Use](https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0) · [IndexNow Documentation](https://www.indexnow.org/documentation)
   - [New AI Visibility Insights: Intents, Topics, Citation Share, Compare (2026-06)](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/) · [Topics Portfolio Beta (2026-10)](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/)
   - [Clearer Preferences for Training and Grounding (2026-10-30)](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/)（2027-02-01 生效，2027-03-01 后取代 `NoArchive`/`NoCache`）
3. **OpenAI / ChatGPT 搜索与商业接入补全**
   - [Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt) · [Agentic Commerce Overview](https://developers.openai.com/commerce) · [Agent Access（防误拦 ChatGPT 云浏览器）](https://developers.openai.com/commerce/agent-access) · [ChatGPT Site Tools / WebMCP](https://learn.chatgpt.com/docs/webmcp)
4. **其他主流平台爬虫与边缘控制（原清单完全空白）**
   - Apple：[About Applebot (`Applebot` vs `Applebot-Extended`)](https://support.apple.com/en-us/119829)
   - Meta：[Meta Web Crawlers (`Meta-ExternalAgent` / `Meta-ExternalFetcher` / `FacebookBot`)](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers)
   - Amazon：[Amazonbot 官方文档](https://developer.amazon.com/docs/amazonbot/amazonbot)
   - Cloudflare：[Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) · [AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) · [Web Bot Auth](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/)
   - 区域引擎：[百度搜索学堂](https://ziyuan.baidu.com/college/index) · [Yandex Webmaster Guide](https://yandex.com/support/webmaster/en/) · [Naver Search Advisor](https://searchadvisor.naver.com/guide)
5. **开放 Web 与 Agentic 标准协议**
   - [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/info/rfc9309/) · [Sitemaps.org Protocol](https://www.sitemaps.org/protocol.html) · [Schema.org Documentation](https://schema.org/docs/documents.html) · [Lighthouse Overview](https://developer.chrome.com/docs/lighthouse/overview)
   - [Universal Commerce Protocol (UCP)](https://ucp.dev/) · [Agentic Commerce Protocol (ACP)](https://www.agenticcommerce.dev/) · [W3C WebMCP Draft](https://webmachinelearning.github.io/webmcp/) · [Content Signals](https://contentsignals.org/) · [RSL 1.0](https://rslstandard.org/) · [`/llms.txt`](https://llmstxt.org/)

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

本仓库以「知识索引」为入口，以「自动化执行」为出口。`automation/self-driving-seo/` 把上游 [KylonAI/self-driving-seo](https://github.com/KylonAI/self-driving-seo)（MIT）以 `git subtree` 并入，形成一条 **human-in-the-loop 的 SEO 闭环**：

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
