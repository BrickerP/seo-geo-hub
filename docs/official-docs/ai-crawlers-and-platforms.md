# AI 爬虫与主流平台官方文档

管理 AI 可见度的核心原则：**必须把“模型训练爬虫（Training）”与“实时搜索/引用爬虫（Search / Grounding）”以及“用户主动触发抓取（User-Triggered）”分开配置与评估**，不能混为一谈。

## 1. OpenAI / ChatGPT 生态

| 文档 | 核心内容 | 链接 |
|---|---|---|
| Overview of OpenAI Crawlers | 区分 `GPTBot`（模型训练）、`OAI-SearchBot`（ChatGPT 搜索索引与引用）、`ChatGPT-User`（用户触发实时抓取，文档提示 robots.txt 可能不适用）及 `OAI-AdsBot` | https://developers.openai.com/api/docs/bots |
| Searching the web with ChatGPT | ChatGPT 搜索工作方式、`utm_source=chatgpt.com` 归因与网站管理 | https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt |
| Introducing Businesses in ChatGPT | Business Hub：认领品牌档案、同步商品 Feed、Business Agents 与 28 天曝光洞察 | https://openai.com/index/introducing-businesses-chatgpt/ |
| Agentic Commerce Overview | 商家入驻、商品 Feed 规范（`commerce/llms.txt`）、结账与支付集成 | https://developers.openai.com/commerce |
| Agent Access | 确保 CDN / WAF 不误拦已验证的 ChatGPT 云浏览器访问 | https://developers.openai.com/commerce/agent-access |
| ChatGPT Site Tools (WebMCP) | 通过 WebMCP 向支持的 ChatGPT 浏览器暴露结构化站点工具 | https://learn.chatgpt.com/docs/webmcp |
| 官方爬虫 IP 清单 | 用于边缘校验真实爬虫来源 | `https://openai.com/searchbot.json` · `https://openai.com/gptbot.json` · `https://openai.com/chatgpt-user.json` |

## 2. Anthropic (Claude)

- **爬虫官方文档**：[Does Anthropic crawl data from the web, and how can site owners block the crawler?](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
- **三类爬虫 token（文档声明三者均遵守 `robots.txt`）**：
  - `ClaudeBot`：模型训练抓取。
  - `Claude-SearchBot`：Claude 搜索功能索引与引用抓取。
  - `Claude-User`：用户主动要求 Claude 访问页面时的实时抓取。
- **官方 IP 列表**：https://claude.com/crawling/bots.json （注意：若直接 IP 封禁，爬虫将无法读取 `robots.txt`）。

## 3. Perplexity

- **爬虫官方文档**：[Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)
- **两类爬虫 token**：
  - `PerplexityBot`：用于 Perplexity 搜索索引与引用（文档声明不用于抓取基础模型训练数据），遵守 `robots.txt`。
  - `Perplexity-User`：响应用户实时请求的抓取（按官方说明通常不遵循 `robots.txt`）。
- **官方 IP 列表**：https://www.perplexity.ai/perplexitybot.json

## 4. Apple / Meta / Amazon（原清单缺失）

| 平台 | 关键 Token | 职责区分与管控建议 | 官方链接 |
|---|---|---|---|
| **Apple** | `Applebot` / `Applebot-Extended` | `Applebot` 服务于 Siri、Spotlight 与 Safari 搜索；`Applebot-Extended` 是专用于退出 Apple Intelligence 生成式训练的 `robots.txt` 控制 token，禁止它不影响 Apple 搜索可见度 | https://support.apple.com/en-us/119829 |
| **Meta** | `Meta-ExternalAgent` / `Meta-ExternalFetcher` / `FacebookBot` | 区分模型训练/产品索引抓取（`Meta-ExternalAgent`）、用户触发抓取（`Meta-ExternalFetcher`）与社交预览/检索 | https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers |
| **Amazon** | `Amazonbot` | 改善 Amazon 产品与服务问答的网页抓取器 | https://developer.amazon.com/docs/amazonbot/amazonbot |

## 5. Cloudflare AI 边缘能力（重要基础设施）

- **Markdown for Agents**：[文档](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) — 在边缘通过 HTTP 内容协商（`Accept: text/markdown`）将 HTML 实时转换为 Markdown，并附带 `Vary: Accept` 与 token/signal 响应头。
- **AI Crawl Control**：[文档](https://developers.cloudflare.com/ai-crawl-control/) — 监控 AI 爬虫流量分布、按爬虫配置放行/拦截或 Pay-Per-Crawl 策略。
- **Web Bot Auth**：[文档](https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/) — 基于 HTTP Message Signatures 验证声明身份的 AI Agent（比单纯校验 User-Agent 更可靠）。

## 6. 区域搜索引擎官方门户

- **百度**：[百度搜索学堂](https://ziyuan.baidu.com/college/index)
- **Yandex**：[Yandex Webmaster Guide](https://yandex.com/support/webmaster/en/)
- **Naver**：[Naver Search Advisor](https://searchadvisor.naver.com/guide)
