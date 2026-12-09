# 11 · SEO 自动化（SEO Automation）

> 将公式化数据采集、关键词聚簇、技术巡检、内链推荐与 AI 工作流沉淀为可复用的自动化流水线。
>
> 阅读深度标记：`📖` 精读 = 读过该页全文并核验要点与文档日期；`•` 摘要 = 仅标明主题范围、未逐段精读；无标记 = 尚未打开核验。等级仅表示本仓阅读进度，不代表文档本身重要性。

## 关联官方文档与开放协议

- 📖 [New filtering and reporting capabilities in the Search Analytics API](https://developers.google.com/search/blog/2026/11/search-analytics-api-update) — Search Analytics API 新增 `brandedClassification`（品牌/非品牌词拆分，限符合条件站点）、`type: webMultimodal`（Lens / 圈选搜索 / 传图搜索，同步支持 BigQuery 导出）与 `filterLists` 多国家/多设备单次组合筛选；用于自动化看板与跨区域监控。〔文档 2026-11-16，核验 2026-12-09〕
- 📖 [IndexNow Documentation](https://www.indexnow.org/documentation) — 实时 URL 变更推送协议官方文档，提交会被自动共享给所有参与搜索引擎；单条用 GET、批量用 POST JSON（单次上限 10,000 URL），需在站点根目录（推荐）或 `keyLocation` 托管 8–128 位 UTF-8 密钥文本文件验权，按 HTTP 200/202/400/403/422/429 处理回执。〔文档日期未见，核验 2026-12-09〕
- 📖 [Lighthouse Overview](https://developer.chrome.com/docs/lighthouse/overview) — Google 开源网页质量自动化审计工具总览，覆盖性能、可访问性、SEO 等审计维度，支持 Stack packs 与自定义插件扩展；可通过 Chrome DevTools（含需登录页）、CLI、Node 模块、PageSpeed Insights、Chrome 扩展与 Lighthouse CI 运行，并用 Lighthouse Viewer 查看 JSON 报告。〔文档 2025-06-02，核验 2026-12-09〕
- 📖 [Cloudflare Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) — 在边缘通过 HTTP 内容协商（`Accept: text/markdown`）将 HTML（解压后上限 6 MiB）实时转为含 YAML frontmatter、正文 Markdown 与 JSON-LD 代码块的响应，自动附带 `Vary: Accept`，并在源站未设 `Content-Signal` 时默认返回 `ai-train=yes, search=yes, ai-input=yes`；面向 Pro/Business/Enterprise 与 SaaS 计划免费提供，可按域名/路径启用并通过 Analytics / GraphQL 监控转换与 token 节省。〔文档 2026-11-25，核验 2026-12-09〕
- 📖 [Cloudflare AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) — 原 AI Audit，所有 Cloudflare 计划零配置可用；提供 AI 爬虫访问分布监控、按单个爬虫放行或拦截策略、`robots.txt` 合规追踪及 Pay Per Crawl（私测）变现选项，用于把偏好策略落到边缘执行层。〔文档 2026-08-14，核验 2026-12-09〕
- • [W3C WebMCP Draft](https://webmachinelearning.github.io/webmcp/) — W3C 网页客户端工具暴露规范草案
- 📖 [ChatGPT Site Tools (WebMCP)](https://learn.chatgpt.com/docs/webmcp) — ChatGPT 桌面端内置浏览器的 WebMCP 草案实现，让网页向同页协作的 ChatGPT Work / Codex 暴露客户端工具并沿用现有登录态与安全确认；在安全上下文中通过 `document.modelContext.registerTool` 或 HTML 表单属性注册，同时保留人工界面。〔文档日期未见，核验 2026-12-09〕

## 子主题目录

### AI SEO 工作流
将一手数据抽取、竞品页面结构提取、Who/How/Why 质检门禁与人工终审串联成标准 SOP，避免无人审核的批量生成。

### 自动化报告
基于 Search Analytics API、Bing Webmaster API 与 GA4 定时生成周报/月报，自动标注曝光突降、AI Query Groups 变化与异常状态码。

### 关键词聚类
利用嵌入向量与实时 SERP 前 10 结果重合度脚本自动完成词池去重与页面映射。

### 内容优化
自动巡检页面标题层级、缺失 `alt`、过期年份、死链与结构化数据校验，给出定点修改建议。

### 自动化内链建设
基于站内支柱页主题图谱与孤儿页扫描，自动生成高相关性锚文本内链候选清单。

### API 集成
打通 GSC API、PageSpeed Insights / CrUX API、IndexNow API 与内部 CMS/Git 发布流，做到发布即推送与回归校验。

### SEO 智能体
结合代码仓库、搜索引擎官方手册与浏览器/HTTP 巡检工具，让 Agent 协助完成技术排查、Schema 生成、Baseline 漂移对比与 Agentic Readiness 审计。
