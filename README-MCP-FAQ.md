<!-- sync:lang-bar:start -->
<div align="center">

简体中文 | [繁體中文](README-MCP-FAQ-ZH-TW.md) | [English](README-MCP-FAQ-EN.md) | [한국어](README-MCP-FAQ-KO.md) | [日本語](README-MCP-FAQ-JA.md) | [Türkçe](README-MCP-FAQ-TR.md) | [Русский](README-MCP-FAQ-RU.md) | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP 工具使用问答

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · 31 个工具 · 5 个资源 · [客户端配置与远程访问](README.md#mcp-clients)
<!-- sync:mcp-faq-version:end -->

## 第一次连接

1. 在项目根目录执行 `uv sync --locked`。本地客户端可通过 stdio 启动 `uv run trendradar-mcp --transport stdio`。要让客户端从其他目录启动，请用主 README 中的绝对路径配置。
2. 使用 Streamable HTTP 时，先运行 `uv run trendradar-mcp --transport http`，再连接 `http://127.0.0.1:3333/mcp`。`MCP_HTTP_TOKEN` 为空时不启用认证。设置后重启服务，每次请求传 `Authorization: Bearer <token>`。远程访问请按主文档设置 HTTPS 反向代理并验证无令牌时返回 `401`，或使用 SSH 隧道。stdio 不受此令牌影响。
3. 先试问「本地有哪些日期的数据？用 `search_news` 查找 2026 年 1 月 1 日提到 AI 的 5 条热榜新闻，附上链接」。仓库附带 2025-12-30 至 2026-01-04 的热榜和 RSS 样例。下文用函数形式展示 MCP 工具名和参数，直接在聊天框输入问法即可。

---

## 📋 工具一览

| 分类 | 工具名称 | 功能简介 |
|:----:|---------|---------|
| **日期** | [`resolve_date_range`](#resolve_date_range) | 解析"本周"、"最近7天"等自然语言为标准日期 |
| **查询** | [`get_latest_news`](#get_latest_news) | 读取本地当天的热榜新闻 |
| | [`get_news_by_date`](#get_news_by_date) | 按单个日期查询历史新闻 |
| | [`get_trending_topics`](#get_trending_topics) | 获取热点话题统计（支持自动提取） |
| **RSS** | [`get_latest_rss`](#get_latest_rss) | 获取最新 RSS 订阅内容 |
| | [`search_rss`](#search_rss) | 在 RSS 数据中搜索关键词 |
| | [`get_rss_feeds_status`](#get_rss_feeds_status) | 查看 RSS 存档日期和今日各源统计 |
| [联网搜索](#web) | [`get_web_search_status`](#get_web_search_status) | 检查搜索主题、日期和今日条数 |
| | [`get_latest_web_search`](#get_latest_web_search) | 读取已保存的联网搜索结果 |
| | [`search_web_history`](#search_web_history) | 在本地搜索历史中按关键词检索 |
| | [`live_web_search`](#live_web_search) | 即时调用外部搜索服务，可能计费 |
| **搜索** | [`search_news`](#search_news) | 统一搜索（关键词/模糊/实体，可含RSS） |
| | [`find_related_news`](#find_related_news) | 查找与指定标题相似的新闻 |
| **分析** | [`analyze_topic_trend`](#analyze_topic_trend) | 话题趋势分析（热度/生命周期/爆火/预测） |
| | [`analyze_data_insights`](#analyze_data_insights) | 数据洞察（平台对比/活跃度/关键词共现） |
| | [`analyze_sentiment`](#analyze_sentiment) | 返回去重新闻和供模型分析的提示词 |
| | [`aggregate_news`](#aggregate_news) | 跨平台新闻聚合去重 |
| | [`compare_periods`](#compare_periods) | 时期对比分析（周环比/月环比） |
| | [`generate_summary_report`](#generate_summary_report) | 生成每日/每周摘要报告 |
| **系统** | [`get_current_config`](#get_current_config) | 获取当前系统配置 |
| | [`get_system_status`](#get_system_status) | 获取系统运行状态 |
| | [`check_version`](#check_version) | 检查版本更新（TrendRadar + MCP Server） |
| | [`trigger_crawl`](#trigger_crawl) | 立即抓取热榜并尝试保存到 SQLite |
| **存储** | [`sync_from_remote`](#sync_from_remote) | 从远程存储拉取数据到本地 |
| | [`get_storage_status`](#get_storage_status) | 获取存储配置和状态 |
| | [`list_available_dates`](#list_available_dates) | 列出本地/远程可用的日期 |
| **文章** | [`read_article`](#read_article) | 读取单篇文章内容（Markdown 格式） |
| | [`read_articles_batch`](#read_articles_batch) | 批量读取多篇文章（最多 5 篇） |
| **通知** | [`get_notification_channels`](#get_notification_channels) | 获取所有已配置的通知渠道及其状态 |
| | [`get_channel_format_guide`](#get_channel_format_guide) | 查看各渠道支持的格式和限制 |
| | [`send_notification`](#send_notification) | 向已配置的通知渠道发送消息（自动格式转换） |

<a id="resources"></a>

## 可读取的资源

若客户端不显示资源，或 v5.0.0 的平台、关注词资源返回空列表，可使用右栏工具核对。

| URI | 内容 | 对应工具 |
| --- | --- | --- |
| `config://platforms` | 已启用的平台 ID | `get_current_config(section="crawler")` |
| `config://rss-feeds` | 今日 RSS 源统计 | `get_rss_feeds_status()` |
| `data://available-dates` | 本地数据日期 | `list_available_dates(source="local")` |
| `config://keywords` | 关注词组 | `get_current_config(section="keywords")` |
| `config://search-queries` | 已配置的搜索主题 | `get_web_search_status()` |

## ⚙️ 查询默认值

热榜查询通常最多返回 50 条。需要链接时指定 `include_url=True`。RSS 和搜索存档默认附带链接，长摘要需指定 `include_summary=True`。每个工具的时间范围各不相同，跨天查询建议先用 Q18 确定日期，再用 Q17 核对存档。

查本地存档无需给 MCP 服务器配置模型密钥。客户端仍需选择支持工具调用的模型。模型服务、MCP HTTP 认证和联网搜索的凭据分别配置。

## 💰 AI 模型

以 [Cherry Studio](README-Cherry-Studio.md) 和硅基流动为例，可[直接注册](https://cloud.siliconflow.cn)或通过[邀请链接](https://cloud.siliconflow.cn/i/fqnyVaIU)注册。邀请人也可能获得奖励，具体额度以平台显示为准。

### 🚀 快速开始

#### 1️⃣ 注册并获取 API 密钥

1. 使用上方链接完成注册
2. 访问 [API 密钥管理页面](https://cloud.siliconflow.cn/me/account/ak)
3. 点击「新建 API 密钥」
4. 复制生成的密钥（请妥善保管）

#### 2️⃣ 在 Cherry Studio 中配置

1. 打开 **Cherry Studio**
2. 进入「模型服务」设置
3. 找到「硅基流动」
4. 将复制的密钥粘贴到 **[API密钥]** 输入框
5. 确保右上角勾选框打开后显示为 **绿色** ✅

先做一次小范围查询，再到[用量明细](https://cloud.siliconflow.cn/me/bills)查看消耗。

---

## 基础查询

<a id="get_latest_news"></a>

### Q1: 如何查看最新的新闻？

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

**你可以这样问：**

- "给我看看最新的新闻"
- "查询今天的热点新闻"
- "获取知乎和微博的最新 10 条新闻"
- "查看最新新闻，需要包含链接"

**工具返回行为：**

- 默认从本地当天已采集的全部平台中返回最多 50 条。没有今天的数据时，可按 Q2 指定存档日期。
- 默认不包含 URL 链接（节省 token）

**AI 展示行为（重要）：**

- ⚠️ **AI 通常会自动总结**，只展示部分新闻（如 TOP 10-20 条）
- ✅ 如果你想看全部 50 条，需要明确要求："展示所有新闻"或"完整列出所有 50 条"
- 💡 这是 AI 模型的自然行为，不是工具的限制

**可以调整：**

- 指定平台：如"只看知乎的"
- 调整数量：如"返回前 20 条"
- 包含链接：如"需要链接"
- **要求完整展示**：如"展示全部，不要总结"

---

<a id="get_news_by_date"></a>

### Q2: 如何查询特定日期的新闻？

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

仅支持今天和过去 365 天内的日期。请用 Q17 查看可用日期。更早的存档可通过 Q4 的关键词查询示例检索。

**你可以这样问：**

- "查询昨天的新闻"
- "看看 3 天前知乎的新闻"
- "2026-12-01 的新闻有哪些"
- "上周一的新闻"
- "列出昨天的 5 条热榜新闻，附上链接"

**支持的日期格式：**

- 相对日期：今天、昨天、前天、3 天前
- 星期：上周一、本周三、last monday
- 绝对日期：2026-12-01、12月1日

**工具返回行为：**

- 不指定日期时自动查询今天（节省 token）
- 默认返回最多 50 条。传入日期范围时只读取 `start` 这一天。跨多日检索请使用 `search_news`，或逐日查询。
- 默认不包含 URL 链接

**AI 展示行为（重要）：**

- ⚠️ **AI 通常会自动总结**，只展示部分新闻（如 TOP 10-20 条）
- ✅ 如果你想看全部，需要明确要求："展示所有新闻，不要总结"

---

<a id="get_trending_topics"></a>

### Q3: 如何查看热点话题统计？

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

**你可以这样问：**

- "我关注的词今天出现了多少次"（使用预设关注词）
- "自动分析今天新闻里有哪些热门话题"（自动提取）
- "看看新闻里最热门的词是什么"（自动提取）

**两种提取模式：**

| 模式 | 说明 | 示例问法 |
|------|------|---------|
| **预设关注词** | 统计你预先设定的关注词（基于配置文件，默认） | "我的关注词出现了多少次" |
| **自动提取** | 自动从新闻标题提取高频词（无需预设） | "自动分析热门话题" |

默认 `top_n=10`、`extract_mode="keywords"`，使用 `config/frequency_words.txt`。v5.0.0 的 `current` 和 `daily` 都统计当天已保存的数据。

---

## 搜索检索

<a id="search_news"></a>

### Q4: 如何搜索包含特定关键词的新闻？

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

**你可以这样问：**

- "搜索包含'人工智能'的新闻"
- "查找关于'特斯拉降价'的报道"
- "搜索马斯克相关的新闻，返回前 20 条"
- "查找最近7天关于'iPhone 16'的新闻"
- "查找2025年1月1日到7日'特斯拉'的相关新闻"
- "查找'iPhone 16 发布'这条新闻的链接"

**工具返回行为：**

- `search_mode` 支持 `keyword`（默认）、`fuzzy`（默认 `threshold=0.6`）和 `entity`。
- 省略日期时，使用本地热榜中最近一个有数据的日期。
- `sort_by` 支持 `relevance`（默认）、`weight` 和 `date`。
- 默认最多返回 50 条热榜新闻。
- 默认不包含 URL 链接

**AI 展示行为（重要）：**

- ⚠️ **AI 通常会自动总结**，只展示部分搜索结果
- ✅ 如果你想看全部，需要明确要求："展示所有搜索结果"

**可以调整：**

- 指定时间范围：
  - 相对方式："搜索最近一周的"（AI 自动计算日期）
  - 绝对日期："搜索2025年1月1日到7日的"
- 指定平台：如"只搜索知乎"
- 调整排序：如"按权重排序"
- 包含链接：如"需要链接"

---

## RSS 订阅查询

<a id="get_latest_rss"></a>

### Q4.1: 如何查看最新的 RSS 订阅内容？

`get_latest_rss(days=3, limit=20, include_summary=True)`

**你可以这样问：**

- "查看最新的 RSS 订阅内容"
- "获取 Hacker News 的最新文章"
- "查看所有 RSS 源的最新 20 条"
- "获取 RSS 订阅，需要包含摘要"
- "看看最近一周的 RSS 内容"（支持多日查询）
- "获取 Hacker News 最近 7 天的文章"

**工具返回行为：**

- 默认返回今天的 RSS 条目（最多 50 条）
- 支持 `days` 参数获取多日数据（1-30天）
- 默认不包含摘要（节省 token）
- 按发布时间倒序排列
- 跨日期自动去重（按 URL）

**AI 展示行为（重要）：**

- ⚠️ **AI 通常会自动总结**，只展示部分条目
- ✅ 如果你想看全部，需要明确要求："展示所有 RSS 内容"

**可以调整：**

- 指定 RSS 源：如"只看 Hacker News"
- 指定天数：如"最近 7 天"、"最近一周"
- 调整数量：如"返回前 20 条"
- 包含摘要：如"需要摘要"

---

<a id="search_rss"></a>

### Q4.2: 如何搜索 RSS 订阅中的内容？

`search_rss(keyword="Python", days=14, include_summary=True)`

**你可以这样问：**

- "在 RSS 中搜索'AI'相关的文章"
- "搜索最近 7 天 RSS 中关于'机器学习'的内容"
- "在 Hacker News 中搜索'Python'"

**工具返回行为：**

- 关键词匹配 RSS 标题或摘要
- 默认搜索最近 7 天的数据
- 工具会返回最多 50 条结果

**可以调整：**

- 指定 RSS 源：如"只搜索 Hacker News"
- 调整天数：如"搜索最近 14 天"
- 包含摘要：如"需要摘要"

---

<a id="get_rss_feeds_status"></a>

### Q4.3: 如何查看 RSS 源的状态？

`get_rss_feeds_status()`

**你可以这样问：**

- "查看 RSS 源状态"
- "RSS 抓取了多少数据"
- "哪些 RSS 源有数据"

**返回信息：**

| 字段 | 说明 |
|------|------|
| **可用日期** | 有 RSS 数据的日期列表 |
| **总日期数** | 总共有多少天的数据 |
| **今日各源统计** | 今日各 RSS 源的数据统计 |
| **生成时间** | 状态生成时间 |

---

### Q4.4: 如何同时搜索热榜和 RSS 内容？

`search_news(query="AI", include_rss=True, rss_limit=10)`

**你可以这样问：**

- "搜索'AI'相关内容，包括 RSS"
- "查找'人工智能'的新闻，同时搜索 RSS 订阅"
- "搜索'特斯拉'，热榜和 RSS 都要"

**工具返回行为：**

- 热榜结果和 RSS 结果**分开展示**
- 热榜按排名/相关度排序，RSS 按发布时间排序
- RSS 结果不影响热榜的排名展示
- 默认返回热榜 50 条 + RSS 20 条
- 如果热榜没有命中，查询可能提前结束。可单独调用 `search_rss` 复查 RSS。

**可以调整：**

- RSS 数量：如"RSS 返回 10 条"
- 只搜索热榜：不说"包括 RSS"（默认行为）
- 只搜索 RSS：说"只在 RSS 中搜索"

---

<a id="web"></a>

## 联网搜索

<a id="get_web_search_status"></a>

### Q4.5 · 配置了哪些搜索主题？今天各抓了几条？

`get_web_search_status()`

查看 `config/search_queries.txt` 中的主题、今日统计和本地归档日期。`get_current_config(section="web_search")` 可检查引擎和密钥配置状态，结果不含明文密钥。

<a id="get_latest_web_search"></a>

### Q4.6 · 列出近 3 天保存的 10 条搜索结果，附长摘要。

`get_latest_web_search(days=3, limit=10, include_summary=True)`

读取 `output/search/{date}.db`，按 URL 跨天去重。默认查今天，最多返回 50 条，附短摘要。可用 `topics` 按主题 ID 或名称筛选。

<a id="search_web_history"></a>

### Q4.7 · 只在最近 14 天的搜索存档中查 Python，列出 10 条。

`search_web_history(keyword="Python", days=14, limit=10)`

在标题、短摘要和长摘要中匹配，默认查最近 7 天、返回最多 50 条。两种本地搜索查询均支持 `days` 1～30、`limit` 1～500、`topics` 和 `include_summary`，无需调用搜索 API。

<a id="live_web_search"></a>

### Q4.8 · 现在联网查 python.org 近 30 天的版本发布，最多 5 条，质量分至少 0.5。

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

查询词会发送给搜索服务，可能计费。结果不会自动写入本地搜索库。`count` 默认为 10（1～50），`freshness_days` 默认为 7（0～365，0 表示不限），`min_score` 为 0～1，`min_authority` 为 −1～4（−1 表示不限）。`need_content=True` 会请求正文。

> 默认服务为 DeepSeek。遇到 `API_KEY_MISSING` 时检查 MCP 进程能否读取 `WEB_SEARCH_API_KEY` 或 `DEEPSEEK_API_KEY`。使用 DeepSeek 模型时还可以复用 `AI_API_KEY`。仓库的 Compose 默认只向 MCP 容器传入 `TZ` 和 `MCP_HTTP_TOKEN`，需要的搜索、存储、通知变量请单独映射给 `trendradar-mcp`。密钥请保存在服务端，勿发到聊天框或提交到 Git。

---

## 相关报道

<a id="find_related_news"></a>

### Q5: 如何查找相关新闻？

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

**你可以这样问：**

- "找出和'特斯拉降价'相似的新闻"（今天）
- "查找昨天与'人工智能突破'相关的新闻"（历史）
- "搜索上周关于'ChatGPT'的相关报道"（历史）
- "看看最近7天有没有和这条新闻相似的报道"（历史）

**支持的时间范围：**

| 方式 | 说明 | 示例 |
|------|------|------|
| 不指定 | 只查询今天的数据（默认） | "找相似新闻" |
| 预设值 | 昨天、上周、上个月 | "查找昨天的相关新闻" |
| 日期范围 | 指定开始和结束日期 | "查找1月1日到7日的相关报道" |

**工具返回行为：**

- 相似度阈值 0.5（可调整）
- 工具会返回最多 50 条结果
- 按相似度排序
- 默认不包含 URL 链接

**AI 展示行为（重要）：**

- ⚠️ **AI 通常会自动总结**，只展示部分相关新闻
- ✅ 如果你想看全部，需要明确要求："展示所有相关新闻"

**可以调整：**

- 指定时间：如"查找上周的"
- 调整阈值：如"相似度 0.3 以上的都要"
- 包含链接：说"需要链接"

---

## 趋势分析

<a id="analyze_topic_trend"></a>

### Q6: 如何分析话题的热度趋势？

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

**你可以这样问：**

- "分析'人工智能'最近一周的热度趋势"
- "看看'特斯拉'话题是昙花一现还是持续热点"
- "检测今天有哪些突然爆火的话题"
- "预测接下来可能的热点话题"
- "分析'比特币'在2024年12月的生命周期"

**四种分析模式：**

| 模式 | 说明 | 示例问法 |
|------|------|---------|
| **热度趋势** | 追踪话题热度变化 | "分析'AI'的热度趋势" |
| **生命周期** | 从出现到消失的完整周期 | "看看'XX'是昙花一现还是持续热点" |
| **异常检测** | 识别突然爆火的话题 | "今天有哪些突然爆火的话题" |
| **预测** | 预测未来可能的热点 | "预测接下来可能的热点" |

**工具返回行为：**

- `trend` 和 `lifecycle` 默认看最近 7 天。`trend` 仅支持按天统计。
- `viral` 和 `predict` 也要求传入 `topic`，但会针对整体热点检测或预测，不按该词过滤。预测仅供参考。

---

## 数据洞察

<a id="analyze_data_insights"></a>

### Q7: 如何对比不同平台对话题的关注度？

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

**你可以这样问：**

- "对比各个平台对'人工智能'话题的关注度"
- "看看哪个平台更新最频繁"
- "分析一下哪些关键词经常一起出现"

**三种洞察模式：**

| 模式           | 功能             | 示例问法                   |
| -------------- | ---------------- | -------------------------- |
| **平台对比**   | 对比各平台关注度 | "对比各平台对'AI'的关注度" |
| **活跃度统计** | 统计平台发布频率 | "看看哪个平台更新最频繁"   |
| **关键词共现** | 分析关键词关联   | "哪些关键词经常一起出现"   |

**工具返回行为：**

- 默认使用平台对比模式
- 分析今天的数据
- 关键词共现最小频次 3 次
- `insight_type` 还可选 `platform_activity` 或 `keyword_cooccur`，共现模式默认返回前 20 项。

---

## 情感分析

<a id="analyze_sentiment"></a>

### Q8: 如何分析新闻的情感倾向？

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

**你可以这样问：**

- "分析一下今天新闻的情感倾向"
- "看看'特斯拉'相关新闻是正面还是负面的"
- "分析各平台对'人工智能'的情感态度"
- "看看'比特币'一周内的情感倾向，选择前 20 条最重要的"

**工具返回行为：**

- 默认分析今天的数据
- 工具会返回最多 50 条新闻
- 按权重排序（优先展示重要新闻）
- 默认不包含 URL 链接

**AI 展示行为（重要）：**

- ⚠️ 本工具返回 **AI 提示词**，不是直接的情感分析结果
- AI 会根据提示词生成情感分析报告
- 通常会展示情感分布、关键发现和代表性新闻

**可以调整：**

- 指定话题：如"关于'特斯拉'"
- 指定时间：如"最近一周"
- 调整数量：如"返回前 20 条"

---

<a id="aggregate_news"></a>

### Q9: 如何获取去重后的跨平台新闻？

`aggregate_news(similarity_threshold=0.8, limit=20)`

**你可以这样问：**

- "帮我聚合今天的新闻，去掉重复的"
- "看看哪些新闻在多个平台都有报道"
- "给我看去重后的热点新闻"
- "哪些新闻是跨平台热点"

**工具功能：**

- 自动识别不同平台报道的同一事件
- 将相似新闻合并为一条聚合新闻
- 显示每条新闻的平台覆盖情况
- 计算综合热度权重

**返回信息：**

| 字段 | 说明 |
|------|------|
| **代表性标题** | 这组新闻的代表标题 |
| **覆盖平台** | 哪些平台报道了这条新闻 |
| **平台数量** | 覆盖了多少个平台 |
| **是否跨平台** | 是否为跨平台热点 |
| **最佳排名** | 在各平台的最佳排名 |
| **综合权重** | 综合热度评分 |
| **各平台来源** | 各平台的详细信息 |

**可以调整：**

- 指定时间：如"最近一周的"
- 调整相似度阈值：如"更严格匹配"或"宽松匹配"
- 指定平台：如"只看知乎和微博"

---

<a id="generate_summary_report"></a>

### Q10: 如何生成每日或每周的热点摘要？

`generate_summary_report(report_type="weekly")`

**你可以这样问：**

- "生成今天的新闻摘要报告"
- "给我一份本周的热点总结"
- "生成过去 7 天的新闻分析报告"

**报告类型：**

- 每日摘要：总结当天的热点新闻
- 每周摘要默认覆盖今天及前 6 天。也可通过 `date_range` 自定义统计周期。

---

<a id="compare_periods"></a>

### Q11: 如何对比不同时期的热点变化？

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

**你可以这样问：**

- "对比本周和上周的热点变化"
- "看看这个月和上个月有什么不同"
- "分析'人工智能'在两个时期的热度差异"
- "对比各平台活跃度的变化"

**三种对比模式：**

| 模式 | 说明 | 适用场景 |
|------|------|---------|
| **总体概览** | 新闻数量变化、关键词变化、TOP新闻对比 | 快速了解整体变化 |
| **话题变化** | 上升话题、下降话题、新出现话题 | 分析热点转移 |
| **平台活跃度** | 各平台新闻数量变化 | 了解平台动态 |

以 `period1` 为基准，`compare_type` 可选 `overview`、`topic_shift` 或 `platform_activity`。该工具中的 `last_week`、`last_month` 分别表示截至昨天的 7 天和 30 天。若要比较自然周或自然月，请先用 Q18 解析两个时间段，再将各自的 `date_range` 传入 `period1` 和 `period2`。

---

## 系统管理

<a id="get_current_config"></a>

### Q12: 如何查看系统配置？

`get_current_config(section="web_search")`

**你可以这样问：**

- "查看当前系统配置"
- "显示配置文件内容"
- "有哪些可用的平台？"
- "当前的权重配置是什么？"

`section` 默认为 `all`，还可指定 `crawler`（平台 ID 和采集设置）、`push`（通知）、`keywords`（关注词）、`weights`（权重）或 `web_search`（搜索配置及密钥配置状态）。

---

<a id="get_system_status"></a>

### Q13: 如何检查系统运行状态？

`get_system_status()`

**你可以这样问：**

- "检查系统状态"
- "系统运行正常吗？"
- "最早和最新的热榜数据分别是哪天？"
- "输出目录占用了多少空间？"

**返回信息：**

- 系统版本和状态
- 最早和最新的热榜数据日期
- 输出目录大小和缓存统计
- 健康检查结果

---

<a id="check_version"></a>

### Q13.1: 如何检查版本更新？

`check_version()`

**你可以这样问：**

- "检查版本更新"
- "有没有新版本？"
- "当前版本是最新的吗？"

**返回信息：**

会同时检查两个组件的版本：

| 组件 | 说明 |
|------|------|
| **TrendRadar** | 核心爬虫和分析引擎 |
| **MCP Server** | AI 对话工具服务 |

每个组件会告诉你：
- 当前安装的版本
- 最新可用的版本
- 是否需要更新
- 更新建议

**可以调整：**

- 如果访问 GitHub 较慢，可以说"检查版本更新，使用代理 http://127.0.0.1:10801"

---

<a id="trigger_crawl"></a>

### Q14: 如何手动触发爬取任务？

> 现在抓取知乎热榜，附上链接并生成快照。

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

此操作会联网。默认抓取全部已启用的平台，`include_url=False`。无论 `save_to_local` 取何值，都会尝试写入本地 SQLite。默认值 `False` 只跳过额外的 TXT 快照和 HTML 报告。只想读已有数据请用 `get_latest_news` 或 `get_news_by_date`。

---

## 存储同步

<a id="sync_from_remote"></a>

### Q15: 如何从远程存储同步数据到本地？

`sync_from_remote(days=7)`

**你可以这样问：**

- "从远程同步最近 7 天的数据"
- "拉取远程存储的数据到本地"
- "同步最近 30 天的新闻数据"

**使用场景：**

- 爬虫部署在云端（如 GitHub Actions），数据存储到远程（如 Cloudflare R2）
- MCP Server 部署在本地，需要从远程拉取数据进行分析

默认拉取最近 7 天，已有的数据库会跳过。对远程热榜对应的日期，服务在可用时还会下载 `rss/{date}.db` 和 `search/{date}.db`。请分别查看 `synced_dates`、`synced_rss_dates`、`synced_search_dates`，以及跳过和失败的 `skipped_dates`、`failed_dates`。

在 `storage.remote` 配置存储，或为 MCP 进程设置以下环境变量。

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

---

<a id="get_storage_status"></a>

### Q16: 如何查看存储状态？

`get_storage_status()`

**你可以这样问：**

- "查看当前存储状态"
- "存储配置是什么"
- "本地有多少数据"
- "远程存储配置了吗"

**返回信息：**

| 类别 | 信息 |
|------|------|
| **本地存储** | 数据目录、总大小、日期数量、日期范围 |
| **远程存储** | 是否配置、端点地址、存储桶名称、日期数量 |
| **拉取配置** | 是否启用自动拉取、拉取天数 |

---

<a id="list_available_dates"></a>

### Q17: 如何查看可用的数据日期？

`list_available_dates(source="local")`

**你可以这样问：**

- "本地有哪些日期的数据"
- "远程存储有哪些日期"
- "对比本地和远程的数据日期"
- "哪些日期只在远程有"

**三种查询模式：**

| 模式 | 说明 | 示例问法 |
|------|------|---------|
| **本地** | 仅查看本地 | "本地有哪些日期" |
| **远程** | 仅查看远程 | "远程有哪些日期" |
| **对比** | 对比两者（默认） | "对比本地和远程的数据" |

`source` 支持 `local`、`remote` 和 `both`（默认）。本地 `data.local` 还按 `news`、`rss` 和 `search` 列出日期。

**返回信息（对比模式）：**

- 仅本地存在的日期
- 仅远程存在的日期（可用于决定同步哪些日期）
- 两边都存在的日期

---

<a id="resolve_date_range"></a>

### Q18: 如何解析自然语言日期表达式？（推荐优先使用）

`resolve_date_range(expression="last 7 days")`

**你可以这样问：**

- "解析'本周'是哪几天"
- "最近7天对应的日期范围是什么"
- "上月的日期范围"
- "帮我把'最近30天'转换为具体日期"

**为什么需要这个工具？**

用户经常使用"本周"、"最近7天"等自然语言表达日期，但不同的 AI 模型自行计算日期时会产生不一致的结果。此工具使用服务器端的精确时间计算，确保所有 AI 模型获得一致的日期范围。

**支持的日期表达式：**

| 类型 | 中文表达 | 英文表达 |
|------|---------|---------|
| 单日 | 今天、昨天 | today, yesterday |
| 周 | 本周、上周 | this week, last week |
| 月 | 本月、上月 | this month, last month |
| 最近N天 | 最近7天、最近30天 | last 7 days, last 30 days |
| 动态 | 最近N天（任意数字） | last N days |

本周按服务器时间从周一算到今天，最近 N 天包含今天。将返回的 `date_range` 对象传给分析工具，例如 `{"start":"2025-12-30","end":"2026-01-04"}`。

---

## 文章内容读取

<a id="read_article"></a>

### Q19: 如何读取新闻文章的正文内容？

> 读取这个公开链接的正文，并标明使用了哪个服务。

`read_article(url="https://example.com/", provider="auto", timeout=30)`

将示例网址换成 `search_news(include_url=True, query="AI")` 或 `live_web_search` 返回的公开链接。默认 `auto` 在有 DeepSeek 密钥时优先用 DeepSeek Fetch，失败或无密钥时用 Jina Reader。指定 `deepseek` 或 `jina` 可固定服务。结果中 `data.provider` 表示实际服务，`data.content` 是 Markdown 正文，`data.content_length` 是字符数。

---

<a id="read_articles_batch"></a>

### Q20: 如何批量读取多篇文章？

> 用 Jina 读取这些文章，对比各家报道，并列出读取失败的链接。

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

每次只处理前 5 个 URL。`summary.skipped` 显示跳过数，`articles` 分别记录成功或失败。单篇和批量都支持 `provider` 及 `timeout`（每次请求默认 30 秒，范围 10～60 秒）。Jina 请求间隔至少 5 秒。网址会发给读取服务，请勿传入私有或带密钥的链接。登录或付费页面可能无法完整读取。

---

## 通知推送

<a id="get_notification_channels"></a>

### Q21: 如何通过 MCP 发送通知消息？

> 哪些通知渠道已配置？先不要发送。

`get_notification_channels()`

检查下列 9 个渠道的配置状态和来源。使用 `config/config.yaml` 的 `notification.channels` 或进程环境变量。本地也可从项目根目录 `.env` 加载。检测到配置后仍需核实目标账号。

| 渠道 | 消息格式 | 环境变量 |
| --- | --- | --- |
| `feishu` | text | `FEISHU_WEBHOOK_URL` |
| `dingtalk` | Markdown | `DINGTALK_WEBHOOK_URL` |
| `wework` | Markdown / text | `WEWORK_WEBHOOK_URL` |
| `telegram` | HTML | `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` |
| `email` | HTML | `EMAIL_FROM` + `EMAIL_PASSWORD` + `EMAIL_TO` |
| `ntfy` | Markdown | `NTFY_TOPIC` |
| `bark` | Markdown | `BARK_URL` |
| `slack` | mrkdwn | `SLACK_WEBHOOK_URL` |
| `generic_webhook` | Markdown / JSON | `GENERIC_WEBHOOK_URL` |

<a id="get_channel_format_guide"></a>

### Q21.1 · Telegram 支持哪些排版？先按要求写一份草稿。

`get_channel_format_guide(channel="telegram")`

省略 `channel` 可查看全部渠道的格式、限制和排版建议。此步骤不会发消息。

<a id="send_notification"></a>

### Q21.2 · 确认内容后，只把这条消息发到 Telegram。

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**实际发送**。`message` 接受 Markdown，`title` 可选。`channels` 省略或传空列表会发到**全部已配置渠道**。服务会转换格式并按渠道限制拆分长消息。多个 Webhook 地址用 `;` 分隔，Telegram 的令牌和聊天 ID 按位置一一对应。检查各渠道的返回状态后再决定是否重试。

---

## 💡 使用技巧

### 1. 如何让 AI 展示全部数据而不是自动总结？

**背景**: 有时 AI 会自动总结数据，只展示部分内容，即使工具返回了完整的 50 条数据。

**如果 AI 仍然总结，你可以**:

- **方法 1 - 明确要求**: "请展示全部新闻，不要总结"
- **方法 2 - 指定数量**: "展示所有 50 条新闻"
- **方法 3 - 质疑行为**: "为什么只展示了 15 条？我要看全部"
- **方法 4 - 提前说明**: "查询今天的新闻，完整展示所有结果"

**注意**: AI 仍可能根据上下文调整展示方式。

### 2. 如何组合使用多个工具？

**示例：深度分析某个话题**

1. 先搜索："搜索'人工智能'相关新闻"
2. 再分析趋势："分析'人工智能'的热度趋势"
3. 最后情感分析："分析'人工智能'新闻的情感倾向"

**示例：追踪某个事件**

1. 查看最新："查询今天关于'iPhone'的新闻"
2. 查找历史："查找上周与'iPhone'相关的历史新闻"
3. 找相似报道："找出和'iPhone 发布会'相似的新闻"

[↑ TrendRadar](README.md) · [MCP Server](mcp_server/server.py)
