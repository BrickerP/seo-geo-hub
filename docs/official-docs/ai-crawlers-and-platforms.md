# AI 爬虫与主流平台官方文档

> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

管理 AI 可见度的核心原则：**必须把“模型训练爬虫（Training）”与“实时搜索/引用爬虫（Search / Grounding）”以及“用户主动触发抓取（User-Triggered）”分开配置与评估**，不能混为一谈。

## 1. OpenAI / ChatGPT 生态

| 文档 | 核心内容 | 链接 |
|---|---|---|
| 📖 Overview of OpenAI Crawlers | 区分 `OAI-SearchBot`（ChatGPT 搜索索引与展示，拒抓则不出现在搜索答案但仍可作为导航链接）、`GPTBot`（基础模型训练）、`ChatGPT-User`（用户触发实时访问，`robots.txt` 可能不适用）及 `OAI-AdsBot`（广告落地页安全审核，不用于模型训练）；各项设置互相独立，`robots.txt` 变更约 24 小时生效。〔文档日期未见，核验 2026-12-09〕 | https://developers.openai.com/api/docs/bots |
| 📖 Searching the web with ChatGPT | ChatGPT 联网搜索官方帮助页，说明搜索触发、引用来源查看、查询改写与第三方搜索合作方（含 Microsoft / Shopify 隐私政策）、位置与餐饮/演出/电影场景；网站入选需在 `robots.txt` 放行 `OAI-SearchBot` 且主机/CDN 允许 `searchbot.json` IP 段（不保证排序）。〔文档日期未见，核验 2026-12-09〕 | https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt |
| 📖 Introducing Businesses in ChatGPT | Business Hub（Beta，原发布 2026-11-10，11-19 开放美国以外电商与在线服务商，12-07 新增 Business Agent 分享链接）：认领商家档案、提交含价格库存的商品 Feed（Shopify 可直连）、查看达隐私阈值后的聚合提及数/官网点击/发现主题洞察，并可上线独立标识的 Business Agent 承接追问。〔文档 2026-12-07，核验 2026-12-09〕 | https://openai.com/index/introducing-businesses-chatgpt/ |
| 📖 Agentic Commerce Overview | OpenAI Agentic Commerce 文档总地图，收口商品 Feed 规范、支付、插件、Sign in with ChatGPT、认领商家档案与 Cloud Browser 访问等指南（每页提供 `.md` 版本及单文件合集 `commerce/llms-full.txt`）。〔文档日期未见，核验 2026-12-09〕 | https://developers.openai.com/commerce |
| 📖 Agent Access | 确保 CDN / WAF 不误拦已验证的 ChatGPT 云浏览器访问（独立于 `OAI-SearchBot` 等爬虫）；Akamai、Cloudflare（`dots, OpenAI` / 检测 ID `129220581`）、HUMAN、Vercel 自动验签放行，其他防火墙需按 RFC 9421 校验 `Signature` / `Signature-Input` / `Signature-Agent`（ChatGPT 域名标识）与公钥目录。〔文档日期未见，核验 2026-12-09〕 | https://developers.openai.com/commerce/agent-access |
| 📖 ChatGPT Site Tools (WebMCP) | ChatGPT 桌面端内置浏览器的 WebMCP 草案实现，让网页向同页协作的 ChatGPT Work / Codex 暴露客户端工具并沿用现有登录态与安全确认；在安全上下文中通过 `document.modelContext.registerTool` 或 HTML 表单属性注册，同时保留人工界面。〔文档日期未见，核验 2026-12-09〕 | https://learn.chatgpt.com/docs/webmcp |
| • OpenAI OAI-SearchBot IP 清单 | `OAI-SearchBot` 官方出口 IP 段 JSON | https://openai.com/searchbot.json |
| • OpenAI GPTBot IP 清单 | `GPTBot` 官方出口 IP 段 JSON | https://openai.com/gptbot.json |
| • OpenAI ChatGPT-User IP 清单 | `ChatGPT-User` 官方出口 IP 段 JSON | https://openai.com/chatgpt-user.json |

## 2. Anthropic (Claude)

- **爬虫官方文档**：📖 [Does Anthropic crawl data from the web, and how can site owners block the crawler?](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — Anthropic 官方爬虫控制说明，区分三类 token（均遵守 `robots.txt`、尊重防绕过机制且支持 `Crawl-delay`）；2026-10-30 起同步支持基于 IETF AIPREF 草案的通用拒训信号（显式 `ClaudeBot` 规则优先级高于通用信号）。必须按主域及每个子域分别配置 `robots.txt`，不要直接封 IP（封 IP 会导致爬虫无法读取 `robots.txt`）。〔文档 2026-11-04，核验 2026-12-09〕
  - `ClaudeBot`：模型训练抓取。
  - `Claude-SearchBot`：Claude 搜索功能索引与结果质量抓取。
  - `Claude-User`：用户主动要求 Claude 访问页面时的实时抓取。
- • [Anthropic 爬虫 IP 清单](https://claude.com/crawling/bots.json) — Anthropic 官方爬虫出口 IP 段 JSON

## 3. Perplexity

- **爬虫官方文档**：📖 [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) — Perplexity 官方爬虫与 WAF 放行指南，区分两类 token（均声明不用于基础模型训练）；给出 Cloudflare WAF 与 AWS WAF 的 UA + 官方 IP 段联合放行配置（Cloudflare 免费版 Bot Fight Mode 无法通过自定义规则跳过），需定期同步官方 IP JSON。〔文档日期未见，核验 2026-12-09〕
  - `PerplexityBot`：用于 Perplexity 搜索索引与引用，遵守 `robots.txt`。
  - `Perplexity-User`：响应用户实时请求的抓取（按官方说明通常忽略 `robots.txt`）。
- • [PerplexityBot IP 清单](https://www.perplexity.ai/perplexitybot.json) — PerplexityBot 官方出口 IP 段 JSON

## 4. Apple / Meta / Amazon（原清单缺失）

| 平台 | 关键 Token | 职责区分与管控建议 | 官方链接 |
|---|---|---|---|
| 📖 **Apple** | `Applebot` / `Applebot-Extended` | `Applebot` 服务于 Siri、Spotlight 与 Safari 搜索；`Applebot-Extended` 是专用于退出 Apple Intelligence 等基础模型训练的 `robots.txt` 控制 token（不另行抓取、不影响搜索收录与排名）；若未单列 `Applebot` 但写了 `Googlebot`，会沿用 `Googlebot` 规则且忽略 `crawl-delay`。退出 Siri/Search 世界知识 AI 回答可用 `nosnippet`（meta 或 `X-Robots-Tag: applebot: nosnippet`）或页面级 JSON-LD `isAccessibleForFree: false`，来源靠 `*.applebot.apple.com` rDNS 或 `applebot.json` 核验。〔文档 2026-09-04，核验 2026-12-09〕 | https://support.apple.com/en-us/119829 |
| 📖 **Meta** | `FacebookExternalHit` / `Meta-WebIndexer` / `Meta-ExternalAds` / `Meta-ExternalAgent` / `Meta-ExternalFetcher` | 明确优先采用 `robots.txt` 而非 `NoAI` 等非标准标签（缓存最长 24 小时）：`FacebookExternalHit` 抓分享卡片（OG 标签须位于前 1 MB 内，安全检查时可能绕过 `robots.txt`）、`Meta-WebIndexer` 负责 AI 搜索质量与引用、`Meta-ExternalAds` 用于广告/商业、`Meta-ExternalAgent` 用于基础模型训练或产品索引、`Meta-ExternalFetcher` 为用户触发与 Agent 导航抓取（可能绕过 `robots.txt`）。〔文档日期未见，核验 2026-12-09〕 | https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers |
| 📖 **Amazon** | `Amazonbot` / `Amzn-SearchBot` / `Amzn-User` | 三类独立 token（均不支持 `crawl-delay`，变更约 24 小时生效）：`Amazonbot` 用于改进产品服务且可能训练 Amazon AI 模型；`Amzn-SearchBot` 用于 Alexa 等搜索体验（不用于生成式训练，未单列时沿用其他搜索爬虫规则）；`Amzn-User` 为用户触发实时抓取（可能不遵守全部 `robots.txt`，不用于训练）。支持按主机 `robots.txt` 及页面级 meta（`noarchive` 拒训、`noindex`/`none` 禁索引）。〔文档日期未见，核验 2026-12-09〕 | https://developer.amazon.com/docs/amazonbot/amazonbot |

## 5. Cloudflare AI 边缘能力（重要基础设施）

- **Markdown for Agents**：📖 [Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) — 在边缘通过 HTTP 内容协商（`Accept: text/markdown`）将 HTML（解压后上限 6 MiB）实时转为含 YAML frontmatter、正文 Markdown 与 JSON-LD 代码块的响应，自动附带 `Vary: Accept`，并在源站未设 `Content-Signal` 时默认返回 `ai-train=yes, search=yes, ai-input=yes`；面向 Pro/Business/Enterprise 与 SaaS 计划免费提供，可按域名/路径启用并通过 Analytics / GraphQL 监控转换与 token 节省。〔文档 2026-11-25，核验 2026-12-09〕
- **AI Crawl Control**：📖 [AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) — 原 AI Audit，所有 Cloudflare 计划零配置可用；提供 AI 爬虫访问分布监控、按单个爬虫放行或拦截策略、`robots.txt` 合规追踪及 Pay Per Crawl（私测）变现选项，用于把偏好策略落到边缘执行层。〔文档 2026-08-14，核验 2026-12-09〕
- **Web Bot Auth**：📖 [Web Bot Auth](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/) — 基于 RFC 9421 HTTP Message Signatures 与 IETF 草案，用密码学签名替代易伪造的 User-Agent/IP 验证自动爬虫与 Agent，并试验用 RFC 7239 `Forwarded` 头传递中介信任链；实施步骤为生成 Ed25519 密钥、在 HTTPS `/.well-known/http-message-signatures-directory` 托管带签名的 JWKS、向 Cloudflare 登记，并在请求附带 `Signature`、`Signature-Input` 与双引号包裹的 `Signature-Agent`。〔文档 2026-10-08，核验 2026-12-09〕

## 6. 区域搜索引擎官方门户

- • [百度搜索学堂](https://ziyuan.baidu.com/college/index) — 百度搜索官方站长文章与规则目录
- • [Yandex Webmaster Guide](https://yandex.com/support/webmaster/en/) — Yandex 站长帮助中心与抓取索引文档目录
- • [Naver Search Advisor](https://searchadvisor.naver.com/guide) — Naver 搜索站长指南目录（韩文）
