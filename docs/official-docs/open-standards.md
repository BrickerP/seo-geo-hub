# 开放 Web、AI 偏好与 Agentic 协议标准

> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

除各厂商自有文档外，以下开放标准与工作组规范构成了技术 SEO 与 Agentic Web 的共同语言。

## 1. 传统技术 SEO 底层标准

| 标准 / 协议 | 作用 | 官方地址 |
|---|---|---|
| 📖 **RFC 9309: Robots Exclusion Protocol** | `robots.txt` 正式 IETF 互联网标准，定义 `/robots.txt` ABNF 语法、UTF-8/`text/plain` 要求、至少 500 KiB 解析下限、最长 24 小时缓存、3xx 至少跟 5 跳、4xx 视为无限制、5xx 视为完全禁止；明确其不是访问授权手段，命中具名 `User-agent` 组后忽略 `*`（同名多组合并），路径匹配按最长字节优先、同长 `Allow` 优先，支持 `*` 与 `$`。〔文档 2022-09-09，核验 2026-12-09〕 | https://www.rfc-editor.org/info/rfc9309/ |
| 📖 **Sitemaps.org Protocol** | XML 网站地图 0.9 通用协议，定义必填 `<urlset>`/`<url>`/`<loc>`（< 2,048 字符）及可选 `<lastmod>`/`<changefreq>`/`<priority>`、实体转义、`<sitemapindex>` 与 RSS/Atom/纯文本格式；单文件上限 50,000 URL 或 50MB 未压缩，URL 须同协议同主机并受所在目录层级约束，跨主机托管可通过源站 `robots.txt` 的 `Sitemap:` 声明归属。〔文档 2016-11-21，核验 2026-12-09〕 | https://www.sitemaps.org/protocol.html |
| • **Schema.org** | JSON-LD / Microdata 结构化数据通用词表与文档目录（具体哪些类型支持 Google 富媒体结果以 Search Gallery 为准） | https://schema.org/docs/documents.html |
| 📖 **Lighthouse** | Google 开源网页质量自动化审计工具总览，覆盖性能、可访问性、SEO 等审计维度，支持 Stack packs 与自定义插件扩展；可通过 Chrome DevTools（含需登录页）、CLI、Node 模块、PageSpeed Insights、Chrome 扩展与 Lighthouse CI 运行，并用 Lighthouse Viewer 查看 JSON 报告。〔文档 2025-06-02，核验 2026-12-09〕 | https://developer.chrome.com/docs/lighthouse/overview |

## 2. AI 偏好、授权与内容发现规范

| 规范 | 定位与现状（截至 2026-12） | 官方地址 |
|---|---|---|
| 📖 **Content Signals (`contentsignals.org`)** | Cloudflare 推出的 `robots.txt` 信号实现，用 `Content-Signal` 分别声明 `search`（传统搜索索引，不含 AI 摘要）、`ai-input`（RAG / 接地等实时输入）与 `ai-train`（模型训练/微调）的 `yes`/`no` 偏好，并声明保留欧盟版权指令（EU 2019/790）第 4 条权利，支持按特定 `User-Agent` 或路径细分；页面明确提示其仅为偏好声明而非技术强制封禁，部分爬虫可能忽略。〔文档日期未见，核验 2026-12-09〕 | https://contentsignals.org/ |
| 📖 **RSL 1.0 (Really Simple Licensing)** | 机器可读的 AI 内容授权开放标准官网，在 `robots.txt` 用 `License:` 指向 XML 授权声明，支持针对 `ai-train`/`ai-input` 等用途配置免费署名、订阅、按量付费或集体授权条款，配套 Open License Protocol（OLP）自动签发/校验令牌、Encrypted Media Standard（EMS）保护非公开资产及 RSS/Schema.org 目录扩展。〔文档日期未见，核验 2026-12-09〕 | https://rslstandard.org/ |
| 📖 **`/llms.txt`** | Jeremy Howard 提出的 `/llms.txt`（当前 v2.1）规范提案，建议在站点根或子路径提供结构化 Markdown 导航（必需 H1，可选引用摘要、`Base URL:` 与 H2 文件列表），并为页面提供 `.md` 副本及 `rel="alternate" type="text/markdown"` / `rel="describedby"` 链接关系；已被 Mintlify、OpenAI / Anthropic / Gemini 文档站及 Lighthouse 代理浏览检查采用（注：Google Search 已在官方文档明确表示本身不使用该文件）。〔文档 2024-09-03，核验 2026-12-09〕 | https://llmstxt.org/ |

## 3. Agentic Web 与对话式商业协议

| 协议 | 发起 / 主导方 | 作用 | 官方地址 |
|---|---|---|---|
| 📖 **Universal Commerce Protocol (UCP)** | Google 与旅游、餐饮、零售及支付生态伙伴（Amadeus、Booking.com、Expedia、DoorDash、Square、Uber Eats 等）共同推进 | 开放式 Agent 商业协议，覆盖目录搜索与查询、购物车、OAuth 2.0 身份关联、预订、结账与订单管理全流程；兼容 MCP 与 A2A，结合 AP2 支付授权让商家保持 Merchant of Record 身份与客户关系。〔文档日期未见，核验 2026-12-09〕 | https://ucp.dev/ |
| 📖 **Agentic Commerce Protocol (ACP)** | OpenAI + Stripe（Apache 2.0 开源） | 定义买家、AI Agent 与商家之间的程序化结账与 PCI 合规支付令牌（如 Stripe Shared Payment Token）流转规范，兼容 REST 与 MCP，商家继续担任 Merchant of Record；接入特定 AI 平台（如 ChatGPT）仍需按各平台流程申请。〔文档日期未见，核验 2026-12-09〕 | https://www.agenticcommerce.dev/ |
| • **WebMCP** | W3C Web Machine Learning Community Group | 让网页原生暴露结构化客户端工具供浏览器内 AI Agent 调用（W3C 规范草案全文较长，本仓未通读） | https://webmachinelearning.github.io/webmcp/ |
