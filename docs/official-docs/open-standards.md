# 开放 Web、AI 偏好与 Agentic 协议标准

除各厂商自有文档外，以下开放标准与工作组规范构成了技术 SEO 与 Agentic Web 的共同语言。

## 1. 传统技术 SEO 底层标准

| 标准 / 协议 | 作用 | 官方地址 |
|---|---|---|
| **RFC 9309: Robots Exclusion Protocol** | `robots.txt` 正式互联网标准（含最重要的分组匹配规则：命中具名 `User-agent` 组后会完全忽略 `*` 通用组） | https://www.rfc-editor.org/info/rfc9309/ |
| **Sitemaps.org Protocol** | XML 网站地图通用协议（URL 上限、`<lastmod>`、Sitemap Index 格式） | https://www.sitemaps.org/protocol.html |
| **Schema.org** | JSON-LD / Microdata 结构化数据通用词表（具体哪些类型支持 Google 富媒体结果以 Search Gallery 为准） | https://schema.org/docs/documents.html |
| **Lighthouse** | Google 开源页面性能、可访问性、SEO 与 Agentic Browsing 自动化审计框架 | https://developer.chrome.com/docs/lighthouse/overview |

## 2. AI 偏好、授权与内容发现规范

| 规范 | 定位与现状（截至 2026-12） | 官方地址 |
|---|---|---|
| **Content Signals (`contentsignals.org`)** | 由 Cloudflare 发起并在 IETF AIPREF 背景下推进的 `robots.txt` 信号（`search`、`ai-input`、`ai-train`），用于表达内容使用偏好；Google 当前暂未宣布原生支持该特定字段，属于偏好声明而非强制访问控制 | https://contentsignals.org/ |
| **RSL 1.0 (Really Simple Licensing)** | 机器可读的 AI 内容授权与版税条款开放标准 | https://rslstandard.org/ |
| **`/llms.txt`** | 面向大语言模型与开发/编程 Agent 的站点 Markdown 导航目录提案；**Google Search 已在官方文档明确表示忽略 `llms.txt`**，但它对文档站、开发工具及编程 Agent（如 Mintlify 生态）仍有实用价值 | https://llmstxt.org/ |

## 3. Agentic Web 与对话式商业协议

| 协议 | 发起 / 主导方 | 作用 | 官方地址 |
|---|---|---|---|
| **Universal Commerce Protocol (UCP)** | Google + Shopify 等零售生态共同推进 | 开放式 Agent 商业协议，通过标准清单（如 `/.well-known/ucp`）支持商品发现、购物车与结账流 | https://ucp.dev/ |
| **Agentic Commerce Protocol (ACP)** | OpenAI + Stripe 等生态 | 面向 ChatGPT 等对话式 Agent 的商品 Feed 与结账对接规范 | https://www.agenticcommerce.dev/ |
| **WebMCP** | W3C Web Machine Learning Community Group / Chrome / OpenAI 等 | 让网页原生暴露结构化客户端工具（Tool schema）供浏览器内 AI Agent 调用，减少脆弱的 DOM 抓取 | https://webmachinelearning.github.io/webmcp/ |
