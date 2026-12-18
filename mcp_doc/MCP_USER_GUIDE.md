# TrendRadar MCP 工具使用指南

TrendRadar 新闻热点聚合系统的 MCP (Model Context Protocol) 工具服务器使用手册。

服务器使用 **FastMCP 4** 和 **MCP Python SDK 2**，支持 stdio 和 Streamable HTTP。从 TrendRadar MCP 5.0.0 起，客户端握手中的 `serverInfo.version` 返回 TrendRadar MCP 的版本号。启动日志会分别显示服务版本和 FastMCP 版本。

---

## 📚 目录

- [快速开始](#快速开始)
- [远程访问](#远程访问)
- [客户端配置](#客户端配置)
- [常用工具](#常用工具)
  - [日期解析工具（1个）- 推荐优先调用](#日期解析工具1个---推荐优先调用)
  - [基础数据查询工具（3个）](#基础数据查询工具3个)
  - [智能检索工具（2个）](#智能检索工具2个)
  - [高级数据分析工具（5个）](#高级数据分析工具5个)
  - [系统管理工具（3个）](#系统管理工具3个)
- [详细工具说明](#详细工具说明)
- [使用示例](#使用示例)
- [常见问题](#常见问题)

---

## 快速开始

### 1. 安装依赖

使用 Python 3.12 或更高版本。在项目根目录安装或更新锁定的依赖，升级后重启已运行的 MCP 服务。

```bash
uv sync --locked
```

### 2. 启动服务器

#### Stdio 模式(本地客户端)

```bash
python -m mcp_server.server
```

或使用 UV(推荐):

```bash
uv run python -m mcp_server.server
```

这是默认模式，通过标准输入输出与 MCP 客户端通信，适用于：
- Claude Desktop
- Cursor
- Cline
- Cherry Studio
- 其他本地 MCP 客户端

#### HTTP 模式

```bash
python -m mcp_server.server --transport http --port 3333
```

或使用 UV：

```bash
uv run trendradar-mcp --transport http
```

默认地址为 `http://127.0.0.1:3333/mcp`，仅监听本机。`start-http.bat` 和 `start-http.sh` 使用相同的默认值。需要直接监听所有 IPv4 接口时，显式指定 `--host 0.0.0.0`。请先限制网络访问范围，避免直接向公网开放 HTTP 端口。

### 3. 命令行参数

```bash
python -m mcp_server.server [选项]

选项:
  --transport {stdio,http}  传输模式（默认: stdio）
  --host HOST               HTTP模式监听地址（默认: 127.0.0.1）
  --port PORT               HTTP模式监听端口（默认: 3333）
  --project-root PATH       项目根目录路径（可选）
  -h, --help                显示帮助信息
```

---

## 远程访问

> **从 4.x 升级后，HTTP 默认仅限本机访问。** 命令行和启动脚本的默认监听地址从 `0.0.0.0` 改为 `127.0.0.1`。如果之前从其他设备直接访问服务器的 3333 端口，请按下方步骤迁移。本机连接和 stdio 无需调整。

在 VPS 上使用 MCP，推荐让同机 Nginx 通过 HTTPS 提供 `/mcp`，后端继续使用 `127.0.0.1:3333`。只需个人使用且客户端只能填写 URL 时，也可以使用下方的 SSH 隧道。

### 1. 为 HTTP 启用令牌

启动前设置环境变量 `MCP_HTTP_TOKEN`。未设置或留空时关闭认证，stdio 不受影响。可用 `python -c "import secrets; print(secrets.token_urlsafe(32))"` 生成随机令牌，保存在密码管理器中。持有令牌的人可以调用全部 MCP 工具，包括推送通知和触发抓取，请仅与可信客户端共享。

- **直接运行**时，将 `MCP_HTTP_TOKEN` 设置到启动进程的环境中，重启 MCP 服务。无需修改 `config.yaml`。
- **Docker Compose** 用户可在运行 Compose 的环境中设置变量，或在部署机器的 `docker/.env` 中填写 `MCP_HTTP_TOKEN`，不要提交真实令牌。使用 TrendRadar MCP 5.0.0 或更高版本的镜像和配套 Compose 文件，在 `docker` 目录执行 `docker compose up -d --force-recreate trendradar-mcp`。保留 `MCP_HOST=127.0.0.1`，`MCP_PORT` 只改变宿主机端口，容器内仍监听 `0.0.0.0:3333`。
- **单独使用 docker run** 时，先在宿主机环境中设置令牌，再添加 `-e MCP_HTTP_TOKEN -p 127.0.0.1:3333:3333`。

开放代理前，先在服务器上执行以下命令。未携带令牌时应返回 **401**，并包含 `WWW-Authenticate: Bearer`。如果返回其他状态，请先检查镜像版本、环境变量和端口映射。

```bash
curl -i --max-time 5 http://127.0.0.1:3333/mcp
```

### 2. 配置同机 Nginx

把下面的配置放入已经启用 HTTPS、证书有效的 `server` 块。若修改了宿主机端口，请同步调整 `proxy_pass`。只转发客户端提供的认证头，避免在代理中为所有请求自动补上令牌。关闭响应缓冲可以及时转发 MCP 流式事件。

```nginx
location = /mcp {
    proxy_pass http://127.0.0.1:3333;
    proxy_http_version 1.1;
    proxy_set_header Connection "";
    proxy_set_header Authorization $http_authorization;
    proxy_buffering off;
    proxy_read_timeout 3600s;
}
```

此处假设 Nginx 运行在宿主机上。如果 Nginx 也在容器内，请将两个服务加入同一个受信任的 Docker 网络，使用 `http://trendradar-mcp:3333` 作为上游。无需对外发布 3333 端口。

### 3. 配置客户端

选择 Streamable HTTP，填写 `https://mcp.example.com/mcp`（换成自己的域名）。在支持自定义请求头的客户端中添加以下请求头，将占位符替换为自己的令牌。

```http
Authorization: Bearer <你的令牌>
```

每个请求都需要携带该请求头。若客户端提供专用的 Bearer Token 输入框，只填令牌值。当前支持预先共享的令牌，没有 OAuth 登录流程。请勿使用 `?tk=` 或 `?access_token=` 传递令牌，URL 可能出现在访问日志中。曾在 URL 中使用过的令牌请更换。

连接后用客户端列出工具，再试一次只读查询。若提示 401，请检查代理和客户端是否在后续请求中也传递了认证头。

### 仅个人使用时可选 SSH 隧道

若客户端不能配置请求头，可让 VPS 上的 MCP 只监听本机，保持令牌为空，且不对外代理该端点。在客户端机器执行以下命令并保持 SSH 连接，随后使用 `http://127.0.0.1:13333/mcp` 连接。此方式需要信任两端机器上的本地用户。

```bash
ssh -N -L 127.0.0.1:13333:127.0.0.1:3333 user@your-vps
```

## 客户端配置

### Claude Desktop

编辑配置文件 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "trendradar": {
      "command": "python",
      "args": [
        "-m",
        "mcp_server.server",
        "--project-root",
        "/path/to/project"
      ]
    }
  }
}
```

配置文件位置：
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

### Cursor

编辑配置文件 `.cursor/mcp_config.json`：

```json
{
  "mcpServers": {
    "trendradar": {
      "command": "python",
      "args": [
        "-m",
        "mcp_server.server",
        "--project-root",
        "/path/to/project"
      ]
    }
  }
}
```

### Cline (VSCode 插件)

在 Cline 设置中添加 MCP 服务器：

```json
{
  "mcpServers": {
    "trendradar": {
      "command": "python",
      "args": [
        "-m",
        "mcp_server.server",
        "--project-root",
        "/path/to/project"
      ]
    }
  }
}
```

---

## 常用工具

当前版本提供 31 个工具和 5 个资源。下文介绍部分工具，完整清单可通过 MCP 客户端的 `tools/list` 和 `resources/list` 获取。

### 日期解析工具（1个）- 推荐优先调用

| # | 工具名称 | 功能描述 |
|---|---------|---------|
| 0 | `resolve_date_range` | **【推荐优先调用】** 将"本周"、"最近7天"等自然语言解析为标准日期范围 ⭐ |

> **为什么需要这个工具？**
>
> 用户经常使用"本周"、"最近7天"等自然语言表达日期，但AI模型自行计算可能产生不一致的结果。
> 此工具使用服务器端的精确时间计算，确保所有AI模型获得一致的日期范围。
>
> **推荐使用流程：**
> 1. 用户说"分析AI本周的情感倾向"
> 2. AI 先调用 `resolve_date_range("本周")` → 获取精确日期范围
> 3. AI 调用 `analyze_sentiment(topic="AI", date_range=上一步返回的date_range)`

### 基础数据查询工具（3个）

| # | 工具名称 | 功能描述 |
|---|---------|---------|
| 1 | `get_latest_news` | 获取最新一批爬取的新闻数据 |
| 2 | `get_trending_topics` | 获取个人关注词的出现频率统计 |
| 3 | `get_news_by_date` | 按日期查询新闻（支持自然语言） |

### 智能检索工具（2个）

| # | 工具名称 | 功能描述 |
|---|---------|---------|
| 4 | `search_news` | **统一新闻搜索**（关键词/模糊/实体三种模式）⭐ |
| 5 | `search_related_news_history` | 历史相关新闻检索，智能分析相关度 |

### 高级数据分析工具（5个）

| # | 工具名称 | 功能描述 |
|---|---------|---------|
| 6 | `analyze_topic_trend` | **统一话题趋势分析**（热度/生命周期/爆火/预测四种模式）⭐ |
| 7 | `analyze_data_insights` | **统一数据洞察分析**（平台对比/活跃度/关键词共现三种模式）⭐ |
| 8 | `analyze_sentiment` | 情感倾向分析，生成AI提示词 |
| 9 | `find_similar_news` | 相似新闻查找，自动去重聚合 |
| 10 | `generate_summary_report` | 每日/每周摘要，自动生成报告 |

### 系统管理工具（3个）

| # | 工具名称 | 功能描述 |
|---|---------|---------|
| 11 | `get_current_config` | 获取当前系统配置信息 |
| 12 | `get_system_status` | 获取系统运行状态和健康检查 |
| 13 | `trigger_crawl` | 触发临时爬取任务（不持久化）⭐ |

---

## 详细工具说明

### 🗓️ 日期解析工具

#### 0. resolve_date_range
**【推荐优先调用】** 将自然语言日期表达式解析为标准日期范围

**为什么需要这个工具？**
用户经常使用"本周"、"最近7天"等自然语言表达日期，但AI模型自己计算日期可能导致不一致的结果。此工具在服务器端使用精确的当前时间计算，确保所有AI模型获得一致的日期范围。

**参数:**
- `expression` (必需): 自然语言日期表达式

**支持的日期表达式:**

| 类型 | 中文表达 | 英文表达 |
|------|---------|---------|
| 单日 | 今天、昨天 | today, yesterday |
| 周 | 本周、上周 | this week, last week |
| 月 | 本月、上月 | this month, last month |
| 最近N天 | 最近7天、最近30天 | last 7 days, last 30 days |
| 动态 | 最近N天（任意数字） | last N days |

**返回格式:**
```json
{
  "success": true,
  "expression": "本周",
  "date_range": {
    "start": "2025-11-18",
    "end": "2025-11-26"
  },
  "current_date": "2025-11-26",
  "description": "本周（周一到周日，11-18 至 11-26）"
}
```

**使用示例:**
```json
{
  "expression": "本周"
}
```

**AI 询问示例:**
- "分析AI本周的情感倾向" → AI先调用 `resolve_date_range("本周")`
- "看看最近7天的特斯拉新闻" → AI先调用 `resolve_date_range("最近7天")`
- "上周有什么热点？" → AI先调用 `resolve_date_range("上周")`

**推荐使用流程:**
1. 用户说"分析AI本周的情感倾向"
2. AI 调用 `resolve_date_range("本周")` → 获取精确日期范围
3. AI 调用 `analyze_sentiment(topic="AI", date_range=上一步返回的date_range)`

---

### 📋 基础数据查询工具

#### 1. get_latest_news
获取最新一批爬取的新闻数据

**参数:**
- `platforms` (可选): 平台ID列表，如 `['zhihu', 'weibo']`
- `limit` (可选): 返回条数，默认 50
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**使用示例:**
```json
{
  "platforms": ["zhihu", "weibo"],
  "limit": 10,
  "include_url": false
}
```

**AI 询问示例:**
- "给我看看最新的新闻"
- "获取知乎和微博的最新10条新闻"
- "查看最新新闻，需要包含链接"（自动设置 include_url=true）

**💡 Token 优化提示:**
默认情况下不返回 URL 链接，每条新闻可节省约 160 tokens。只有在明确需要访问链接时才设置 `include_url=true`。

---

#### 2. get_trending_topics
获取个人关注词的新闻出现频率统计（基于个人关注列表）

**⚠️ 重要说明：**
- 本工具**不是**自动提取新闻热点
- 而是统计你在 `config/frequency_words.txt` 中设置的**个人关注词**在新闻中出现的频率
- 这是一个**可自定义**的个人关注词列表，你可以根据兴趣添加或删除关注词
- 例如：华为、特斯拉、AI、人工智能、马斯克等

**参数:**
- `top_n` (可选): 返回TOP N关注词，默认 10
- `mode` (可选): 模式选择
  - `daily`: 当日累计
  - `current`: 最新一批（默认）

**使用示例:**
```json
{
  "top_n": 5,
  "mode": "current"
}
```

**AI 询问示例:**
- "我关注的词今天出现了多少次"
- "看看我的关注词列表中哪些词最热门"
- "统计一下 frequency_words.txt 中的关注词频率"

**如何自定义关注词：**

编辑 `config/frequency_words.txt` 文件，每行一个关键词。详细配置说明：

**文件位置**: `config/frequency_words.txt`

**文件格式示例**:
```
华为
鸿蒙
任正非

特斯拉
马斯克

AI
人工智能
```

**配置规则**:
1. 每行一个关键词
2. 空行用于分组（仅用于组织，不影响功能）
3. 使用 UTF-8 编码保存
4. 关键词不区分大小写
5. 建议关键词长度：2-10 个字符
6. 建议总数不超过 200 个关键词

**推荐配置示例**:

*科技爱好者*:
```
华为
小米
OPPO
vivo

苹果
iPhone
iPad
Mac

特斯拉
比亚迪
蔚来
理想

AI
人工智能
ChatGPT
Claude
Gemini
```

*投资者*:
```
A股
港股
美股
纳指

茅台
比亚迪
宁德时代

特斯拉
英伟达
AMD

比特币
以太坊
```

*科研工作者*:
```
AI
人工智能
深度学习
机器学习

量子计算
光刻机
芯片

Nature
Science
Cell
```

**高级用法**:
- 使用 `!` 开头过滤特定词（例如：`!GAI` 过滤掉 "GAI"，只匹配 "AI"）
- 支持中英文混合
- 使用 `#` 添加注释说明（可选）

**注意事项**:
1. 修改文件后，需要重新启动 MCP 服务器或等待缓存过期（30分钟）
2. 关键词区分大小写（当前实现为不区分）
3. 避免添加意义完全相同的重复词
4. 定期更新列表，删除不再关注的关键词

**与其他工具的区别**:
- `get_trending_topics`: 统计你配置的关注词频率（需要预先配置）
- `analyze_keyword_cooccurrence`: 自动从新闻中提取关键词并分析关联

---

#### 3. get_news_by_date
按日期查询新闻，支持自然语言日期

**参数:**
- `date_query` (可选): 日期查询字符串，**默认"今天"**，支持多种格式：
  - **相对日期（中文）**: 今天、昨天、前天、大前天、3天前
  - **相对日期（英文）**: today、yesterday、3 days ago
  - **星期（中文）**: 上周一、本周三
  - **星期（英文）**: last monday、this friday
  - **绝对日期**: 2025-10-10、10月10日、2025年10月10日
- `platforms` (可选): 平台过滤列表
- `limit` (可选): 返回条数，默认 50
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**使用示例:**
```json
{
  "platforms": ["zhihu"],
  "limit": 50
}
```

或指定日期：
```json
{
  "date_query": "昨天",
  "platforms": ["zhihu"],
  "limit": 50,
  "include_url": false
}
```

**AI 询问示例:**
- "查询今天的新闻"（自动默认今天）
- "给我看看最新新闻"（自动默认今天）
- "查询昨天的新闻"
- "3天前知乎的新闻"
- "2025-10-10的新闻"
- "上周一的新闻"
- "查询昨天的新闻，需要链接"（自动设置 include_url=true）

**💡 Token 优化提示:**
- 不指定 `date_query` 时自动查询今天，节省约 8-10 tokens/次
- 默认不返回 URL 链接，每条新闻可节省约 160 tokens

---

### 🔍 智能检索工具

#### 4. search_news ⭐统一工具
统一新闻搜索 - 整合了5种搜索模式（关键词/模糊/实体），一个工具解决所有搜索需求

**特点:**
- **关键词模式**: 精确关键词匹配，替代旧的 search_news_by_keyword
- **模糊模式**: 模糊内容匹配，替代旧的 search_news_by_content
- **实体模式**: 实体名称搜索，替代旧的 search_by_entity 和 get_news_link_by_title
- 统一的参数接口和返回格式
- 支持多种排序方式和过滤条件

**参数:**
- `query` (必需): 查询内容（关键词、内容片段或实体名称）
- `search_mode` (可选): 搜索模式，默认 "keyword"
  - `"keyword"`: 精确关键词匹配
  - `"fuzzy"`: 模糊内容匹配
  - `"entity"`: 实体名称搜索
- `date_range` (可选): 日期范围 `{"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}`，不指定则查询今天
- `platforms` (可选): 平台过滤列表
- `limit` (可选): 返回条数限制，默认50
- `sort_by` (可选): 排序方式，默认 "relevance"
  - `"relevance"`: 按相关度排序
  - `"weight"`: 按新闻权重排序
  - `"date"`: 按日期排序
- `threshold` (可选): 相似度阈值（仅fuzzy模式有效），0-1之间，默认0.6
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**使用示例:**

1. **关键词搜索模式**（替代 search_news_by_keyword）:
```json
{
  "query": "人工智能",
  "search_mode": "keyword",
  "date_range": {
    "start": "2025-10-01",
    "end": "2025-10-14"
  },
  "limit": 50
}
```

2. **模糊搜索模式**（替代 search_news_by_content）:
```json
{
  "query": "特斯拉降价促销活动",
  "search_mode": "fuzzy",
  "threshold": 0.4,
  "limit": 50
}
```

3. **实体搜索模式**（替代 search_by_entity 和 get_news_link_by_title）:
```json
{
  "query": "马斯克",
  "search_mode": "entity",
  "sort_by": "weight",
  "limit": 30
}
```

**AI 询问示例:**
- "搜索包含'人工智能'的新闻"（自动使用keyword模式）
- "查找关于'特斯拉降价'的报道"（自动使用fuzzy模式）
- "搜索马斯克相关的新闻，返回前20条"（自动使用entity模式）
- "查找'iPhone 16发布'这条新闻的链接"（自动使用entity模式）

**工作原理:**
- **关键词模式**: 精确包含判断，相似度为1.0
- **模糊模式**: 多层次匹配（直接包含 → 整体相似度 → 关键词重合）
- **实体模式**: 实体包含判断，自动按权重排序

**返回数据示例:**
```json
{
  "success": true,
  "results": [
    {
      "title": "特斯拉Q3财报超预期",
      "platform": "36kr",
      "platform_name": "36氪",
      "date": "2025-10-14",
      "similarity_score": 0.9,
      "url": "https://...",
      "mobileUrl": "https://...",
      "rank": 3
    }
  ],
  "total": 20,
  "total_matches": 45,
  "query": "特斯拉",
  "search_mode": "entity",
  "sort_by": "weight",
  "time_range": "2025-10-14"
}
```

---

#### 5. search_related_news_history
历史相关新闻检索 - 在指定时间范围内搜索与给定新闻相关的历史新闻

**特点:**
- AI智能关键词提取
- 综合相似度计算（关键词重合度 + 文本相似度）
- 详细的关联分析（共同关键词、相似度分数）
- 支持多种时间范围预设

**参数:**
- `reference_text` (必需): 参考新闻标题或内容
- `time_range` (可选): 时间范围，默认 "yesterday"
  - `yesterday`: 昨天
  - `last_week`: 上周 (最近7天)
  - `last_month`: 上个月 (最近30天)
  - `custom`: 自定义日期范围（需要提供 start_date 和 end_date）
- `threshold` (可选): 相似度阈值 (0-1之间)，默认0.4
- `limit` (可选): 返回条数限制，默认50
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**使用示例:**
```json
{
  "reference_text": "人工智能技术突破性进展",
  "time_range": "last_week",
  "threshold": 0.4,
  "limit": 15
}
```

**AI 询问示例:**
- "查找昨天与'人工智能突破'相关的新闻"
- "搜索上周关于'特斯拉'的历史报道"
- "找出上个月与'ChatGPT'相关的新闻"
- "看看'iPhone发布会'相关的历史新闻"

**返回数据示例:**
```json
{
  "success": true,
  "results": [
    {
      "title": "AI大模型再突破：多模态理解能力显著提升",
      "platform": "zhihu",
      "platform_name": "知乎",
      "date": "2025-10-10",
      "similarity_score": 0.7234,
      "keyword_overlap": 0.6667,
      "text_similarity": 0.4512,
      "common_keywords": ["AI", "人工智能", "突破", "技术"],
      "url": "https://...",
      "rank": 2
    }
  ],
  "total": 15,
  "total_matches": 38,
  "query": "人工智能技术突破性进展",
  "reference_keywords": ["人工智能", "技术", "突破性", "进展"],
  "time_range": "last_week",
  "date_range": {
    "start": "2025-10-05",
    "end": "2025-10-11"
  },
  "threshold": 0.4,
  "statistics": {
    "platform_distribution": {
      "zhihu": 12,
      "36kr": 8,
      "weibo": 18
    },
    "date_distribution": {
      "2025-10-10": 10,
      "2025-10-09": 8,
      "2025-10-08": 6
    },
    "avg_similarity": 0.5234
  }
}
```

**工作原理:**

1. **关键词提取**: 自动从参考文本中提取关键词
   - 移除停用词（的、了、在、是等）
   - 过滤URL和特殊字符
   - 保留有意义的实体词

2. **相似度计算**: 综合评分机制
   ```
   综合相似度 = 关键词重合度 × 0.7 + 文本相似度 × 0.3
   ```

3. **智能匹配**: 多维度匹配
   - 关键词重合度（Jaccard相似度）
   - 文本整体相似度（difflib.SequenceMatcher）
   - 共同关键词列表

4. **统计分析**: 提供多维度统计
   - 平台分布：各平台的新闻数量
   - 日期分布：各日期的新闻数量
   - 平均相似度：所有匹配新闻的平均分

**使用场景:**

- **新闻追踪**: 追踪某个事件的历史发展
- **话题研究**: 研究某个话题的演变过程
- **内容聚合**: 收集相关新闻进行专题整理
- **趋势分析**: 分析话题在不同时间段的热度

---

### 📊 高级数据分析工具

#### 6. analyze_topic_trend ⭐统一工具
统一话题趋势分析 - 整合了4种趋势分析模式（热度/生命周期/爆火/预测），一个工具解决所有趋势分析需求

**特点:**
- **趋势模式**: 热度趋势分析，追踪话题热度变化
- **生命周期模式**: 从出现到消失的完整周期分析
- **爆火模式**: 异常热度检测，预警突然爆火的话题
- **预测模式**: 基于历史数据预测未来热点
- 统一的参数接口和返回格式
- 灵活的时间范围和粒度控制

**参数:**
- `topic` (必需): 话题关键词
- `analysis_type` (可选): 分析类型，默认 "trend"
  - `"trend"`: 热度趋势分析
  - `"lifecycle"`: 生命周期分析
  - `"viral"`: 异常热度检测
  - `"predict"`: 话题预测
- `date_range` (可选): 日期范围（trend和lifecycle模式）
  - **格式**: `{"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}`
  - **默认**: 不指定时默认分析最近7天
- `granularity` (可选): 时间粒度（trend模式），默认"day"（仅支持day）
- `threshold` (可选): 热度突增倍数阈值（viral模式），默认3.0
- `time_window` (可选): 检测时间窗口小时数（viral模式），默认24
- `lookahead_hours` (可选): 预测未来小时数（predict模式），默认6
- `confidence_threshold` (可选): 置信度阈值（predict模式），默认0.7

**使用示例:**

1. **热度趋势分析模式**（替代 get_topic_trend_analysis）:
```json
{
  "topic": "人工智能",
  "analysis_type": "trend",
  "date_range": {"start": "2025-10-18", "end": "2025-10-25"},
  "granularity": "day"
}
```

2. **生命周期分析模式**（替代 analyze_topic_lifecycle）:
```json
{
  "topic": "特斯拉",
  "analysis_type": "lifecycle",
  "date_range": {"start": "2025-10-18", "end": "2025-10-25"}
}
```

3. **异常热度检测模式**（替代 detect_viral_topics）:
```json
{
  "topic": "比特币",
  "analysis_type": "viral",
  "threshold": 3.0,
  "time_window": 24
}
```

4. **话题预测模式**（替代 predict_trending_topics）:
```json
{
  "topic": "ChatGPT",
  "analysis_type": "predict",
  "lookahead_hours": 6,
  "confidence_threshold": 0.7
}
```

**AI 询问示例:**
- "分析'人工智能'最近一周的热度趋势"（自动使用trend模式）
- "看看'iPhone'话题是昙花一现还是持续热点"（自动使用lifecycle模式）
- "检测今天有哪些突然爆火的话题"（自动使用viral模式）
- "预测接下来可能的热点话题"（自动使用predict模式）

---

#### 7. analyze_data_insights ⭐统一工具
统一数据洞察分析 - 整合了3种数据分析模式（平台对比/活跃度/关键词共现），一个工具解决所有数据洞察需求

**特点:**
- **平台对比模式**: 对比不同平台对话题的关注度
- **活跃度模式**: 统计各平台发布频率和活跃时间
- **关键词共现模式**: 分析关键词同时出现的模式
- 统一的参数接口和返回格式
- 灵活的过滤和聚合选项

**参数:**
- `insight_type` (可选): 洞察类型，默认 "platform_compare"
  - `"platform_compare"`: 平台对比分析
  - `"platform_activity"`: 平台活跃度统计
  - `"keyword_cooccur"`: 关键词共现分析
- `topic` (可选): 话题关键词（platform_compare模式适用）
- `date_range` (可选): 日期范围 `{"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}`
- `min_frequency` (可选): 最小共现频次（keyword_cooccur模式），默认3
- `top_n` (可选): 返回TOP N结果（keyword_cooccur模式），默认20

**使用示例:**

1. **平台对比分析模式**（替代 compare_platforms）:
```json
{
  "insight_type": "platform_compare",
  "topic": "人工智能",
  "date_range": {
    "start": "2025-10-01",
    "end": "2025-10-14"
  }
}
```

2. **平台活跃度统计模式**（替代 get_platform_activity_stats）:
```json
{
  "insight_type": "platform_activity",
  "date_range": {
    "start": "2025-10-01",
    "end": "2025-10-14"
  }
}
```

3. **关键词共现分析模式**（替代 analyze_keyword_cooccurrence）:
```json
{
  "insight_type": "keyword_cooccur",
  "min_frequency": 5,
  "top_n": 15
}
```

**AI 询问示例:**
- "对比各个平台对'人工智能'话题的关注度"（自动使用platform_compare模式）
- "看看哪个平台更新最频繁"（自动使用platform_activity模式）
- "分析一下哪些关键词经常一起出现"（自动使用keyword_cooccur模式）

---

#### 8. analyze_sentiment
情感倾向分析 - 生成用于 AI 情感分析的结构化提示词

本工具收集新闻数据并生成优化的 AI 提示词，你可以将其发送给 AI 进行深度情感分析。**支持时间范围查询、数量限制和智能权重排序**，确保返回最重要的新闻。

**参数:**
- `topic` (可选): 话题关键词，只分析包含该关键词的新闻
- `platforms` (可选): 平台过滤列表，如 ['zhihu', 'weibo']
- `date_range` (可选): 日期范围 `{"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}`，不指定则默认查询今天
- `limit` (可选): 返回新闻数量，默认50
- `sort_by_weight` (可选): 是否按权重排序，默认True（推荐）
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**AI 询问示例:**
- "分析一下今天新闻的情感倾向"
- "看看'特斯拉'相关新闻是正面还是负面的"
- "分析各平台对'人工智能'的情感态度"
- "看看'特斯拉'相关新闻是正面还是负面的，请选择一周内的前10条新闻来分析"
- "分析今天关于'人工智能'的新闻情感，返回前20条最重要的"

**使用示例:**
```json
{
  "topic": "特斯拉",
  "date_range": {
    "start": "2025-10-06",
    "end": "2025-10-13"
  },
  "limit": 10,
  "sort_by_weight": true
}
```

**返回数据示例:**
```json
{
  "success": true,
  "method": "ai_prompt_generation",
  "topic": "特斯拉",
  "time_range": "2025-10-06 至 2025-10-13",
  "total_found": 45,
  "returned_count": 10,
  "duplicates_removed": 8,
  "platforms": ["weibo", "zhihu", "36kr"],
  "sorted_by_weight": true,
  "ai_prompt": "请分析以下关于「特斯拉」的新闻标题的情感倾向。\n\n分析要求：\n1. 识别每条新闻的情感倾向（正面/负面/中性）\n2. 统计各情感类别的数量和百分比\n3. 分析不同平台的情感差异\n4. 总结整体情感趋势\n5. 列举典型的正面和负面新闻样本\n\n...",
  "news_sample": [
    {
      "platform": "weibo",
      "title": "特斯拉Q3财报超预期",
      "date": "2025-10-09"
    }
  ],
  "usage_note": "请将 ai_prompt 字段的内容发送给 AI 进行情感分析"
}
```

**使用方法:**

1. 调用此工具获取结构化的 AI 提示词
2. 将返回结果中的 `ai_prompt` 字段内容发送给 AI（如 Claude、ChatGPT 等）
3. AI 将返回详细的情感分析结果

**特点:**
- ✅ 深度分析：利用大语言模型的理解能力
- ✅ 结构化输出：生成规范的分析提示词
- ✅ 自动去重：避免重复新闻影响分析
- ✅ 多维度分析：支持平台对比和趋势分析
- ✅ 智能排序：按权重返回最重要的新闻（排名、频次、热度综合评分）
- ✅ 灵活控制：支持时间范围和数量限制

---

#### 9. find_similar_news
相似新闻查找 - 基于标题相似度查找相关新闻

**参数:**
- `reference_title` (必需): 参考标题
- `threshold` (可选): 相似度阈值（0-1之间），默认 0.6
- `limit` (可选): 返回条数限制，默认 50
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**AI 询问示例:**
- "找出和'特斯拉降价'相似的新闻"
- "查找关于iPhone发布的类似报道"
- "看看有没有和这条新闻相似的报道"
- "找相似新闻，需要链接"（自动设置 include_url=true）

---

#### 10. generate_summary_report
每日/每周摘要生成器 - 自动生成热点摘要报告

**参数:**
- `report_type` (可选): 报告类型（daily/weekly），默认 "daily"
- `date_range` (可选): 自定义日期范围

**AI 询问示例:**
- "生成今天的新闻摘要报告"
- "给我一份本周的热点总结"
- "生成过去7天的新闻分析报告"

**返回数据示例:**
```json
{
  "success": true,
  "report_type": "daily",
  "markdown_report": "# 每日新闻热点摘要\n\n...",
  "statistics": {
    "total_news": 500,
    "platforms_count": 11
  }
}
```

---

### ⚙️ 系统管理工具

#### 11. get_current_config
获取当前系统配置信息

**功能描述:**
读取并返回系统配置文件（config.yaml）的完整内容，包括平台列表、权重设置、爬虫参数等。

**参数:**
无参数

**AI 询问示例:**
- "查看当前系统配置"
- "显示配置文件内容"
- "有哪些可用的平台？"
- "当前的权重配置是什么？"

**返回数据示例:**
```json
{
  "success": true,
  "config": {
    "version": "2.4.3",
    "platforms": [
      {"id": "zhihu", "name": "知乎"},
      {"id": "weibo", "name": "微博"},
      {"id": "36kr", "name": "36氪"}
    ],
    "crawler": {
      "request_interval": 100,
      "use_proxy": false,
      "timeout": 10
    },
    "report": {
      "mode": "current",
      "rank_threshold": 5
    },
    "weight": {
      "rank_weight": 0.6,
      "frequency_weight": 0.3,
      "hotness_weight": 0.1
    },
    "notify": {
      "dingtalk": {"enabled": false},
      "wechat": {"enabled": false}
    }
  }
}
```

**使用场景:**
- 检查可用的平台列表
- 查看权重配置参数
- 确认爬虫请求间隔
- 了解通知渠道设置

---

#### 12. get_system_status
获取系统运行状态和健康检查信息

**功能描述:**
检查系统各组件的运行状态，包括数据文件夹、配置文件、最近爬取时间等健康信息。

**参数:**
无参数

**AI 询问示例:**
- "检查系统状态"
- "系统运行正常吗？"
- "最后一次爬取是什么时候？"
- "有多少天的历史数据？"

**返回数据示例:**
```json
{
  "success": true,
  "system": {
    "version": "2.4.3",
    "status": "healthy",
    "last_crawl": "2025-10-15 18:30:00",
    "uptime": "5 days, 3 hours"
  },
  "data": {
    "total_days": 7,
    "latest_date": "2025-10-15",
    "earliest_date": "2025-10-09",
    "data_files": 42,
    "total_news": 6300
  },
  "health_checks": {
    "config_file": "ok",
    "data_folder": "ok",
    "frequency_words": "ok",
    "output_directory": "ok"
  },
  "storage": {
    "used_space": "15.3 MB",
    "file_count": 42
  }
}
```

**健康检查项:**
1. **config_file**: 配置文件是否存在且可读
2. **data_folder**: output文件夹是否存在
3. **frequency_words**: 关注词配置文件是否存在
4. **output_directory**: 输出目录权限是否正常

**状态值:**
- `healthy`: 系统运行正常
- `warning`: 存在警告但可运行
- `error`: 存在严重问题

---

#### 13. trigger_crawl ⭐
触发临时爬取任务（可选持久化）

**功能描述:**
手动触发一次爬虫任务，可选择将爬取的新闻数据保存到本地 output 文件夹。适合实时查询、临时分析和数据归档。

**参数:**
- `platforms` (可选): 指定平台ID列表，如 `['zhihu', 'weibo']`
  - 为空则爬取所有配置的平台
  - 可指定单个或多个平台
- `save_to_local` (可选): 是否保存到本地 output 目录，默认 False
  - False: 仅返回数据不保存（临时查询）
  - True: 保存 txt 和 html 文件到 output 文件夹
- `include_url` (可选): 是否包含URL链接，默认 False（节省token）

**使用示例:**

1. **临时爬取（不保存）:**
```json
{
  "platforms": ["zhihu", "weibo"]
}
```

2. **爬取并保存到本地:**
```json
{
  "platforms": ["zhihu"],
  "save_to_local": true
}
```

3. **爬取所有平台并保存:**
```json
{
  "save_to_local": true
}
```

**AI 询问示例:**
- "请你爬取当前的今日头条的新闻"（临时爬取）
- "帮我抓取一下知乎和微博的最新新闻并保存"（持久化）
- "触发一次爬取并保存数据"（持久化）
- "获取36氪的实时数据但不保存"（临时查询）

**返回数据示例（不保存）:**
```json
{
  "success": true,
  "task_id": "crawl_1728990000",
  "status": "completed",
  "crawl_time": "2025-10-15 18:30:00",
  "platforms": ["zhihu", "weibo"],
  "total_news": 150,
  "failed_platforms": [],
  "saved_to_local": false,
  "data": [
    {
      "platform_id": "zhihu",
      "platform_name": "知乎",
      "title": "人工智能的最新突破",
      "ranks": [1, 2, 1],
      "url": "https://...",
      "mobile_url": "https://..."
    }
  ],
  "note": "临时爬取结果，未持久化到output文件夹"
}
```

**返回数据示例（保存到本地）:**
```json
{
  "success": true,
  "task_id": "crawl_1728990000",
  "status": "completed",
  "crawl_time": "2025-10-15 18:30:00",
  "platforms": ["zhihu"],
  "total_news": 50,
  "failed_platforms": [],
  "saved_to_local": true,
  "saved_files": {
    "txt": "D:/code/project/output/2025-10-15/txt/18时30分.txt",
    "html": "D:/code/project/output/2025-10-15/html/18时30分.html"
  },
  "data": [...],
  "note": "数据已持久化到 output 文件夹"
}
```

**文件保存格式:**

保存的文件会按照 main.py 的格式组织：

```
output/
└── 2025-10-15/
    ├── txt/
    │   └── 18时30分.txt   # 纯文本格式，包含标题、排名、链接
    └── html/
        └── 18时30分.html  # HTML格式，可在浏览器中查看
```

**txt 文件格式示例:**
```
zhihu | 知乎
1. 人工智能的最新突破 [URL:https://...] [MOBILE:https://...]
2. 特斯拉Q3财报超预期 [URL:https://...]
3. iPhone 16发布会回顾

weibo | 微博
1. 今日热搜榜单 [URL:https://...]
```

**html 文件格式:**
- 美观的网页展示
- 按平台分组显示
- 包含可点击的链接
- 失败平台提示

**工作原理:**
1. 从config.yaml读取平台配置和请求间隔
2. 按平台依次发送HTTP请求到新闻聚合API
3. 解析返回的JSON数据，提取新闻标题、排名、链接
4. 使用重试机制处理网络错误（最多重试2次）
5. 如果 `save_to_local=True`，按照 main.py 的格式保存到 output 文件夹
   - 创建日期文件夹：`output/YYYY-MM-DD/`
   - 保存 txt 文件：`txt/HH时MM分.txt`
   - 保存 html 文件：`html/HH时MM分.html`
6. 返回数据（包含保存路径）

**与 main.py 的区别:**

| 特性 | main.py（定期爬取） | trigger_crawl（灵活爬取） |
|------|-------------------|--------------------------|
| **数据持久化** | ✅ 强制写入output文件夹 | 🔧 可选（save_to_local参数） |
| **通知推送** | ✅ 支持钉钉/微信通知 | ❌ 无通知功能 |
| **HTML报告** | ✅ 完整HTML报告 | ✅ 简化HTML报告（仅保存时） |
| **使用场景** | 定期爬取 + 数据归档 | 临时查询 + 按需保存 |
| **响应速度** | 较慢（文件IO + 报告生成） | 快（可选持久化） |
| **调用方式** | 命令行定时任务 | MCP工具调用 |
| **文件格式** | 完整格式（含权重分析） | 标准格式（与main.py兼容） |

**使用场景:**

1. **临时查询（不保存）**: 用户询问"请你爬取当前的今日头条新闻"
2. **数据归档（保存）**: "帮我抓取并保存知乎的最新新闻"
3. **单平台测试**: 测试某个平台的爬取功能是否正常
4. **快速验证**: 验证某个新闻是否出现在热榜上
5. **平台对比**: 快速对比多个平台的当前热点
6. **定时备份**: 定期调用并保存数据作为历史记录

**注意事项:**
1. 爬取过程可能需要1-3分钟（取决于平台数量）
2. 遵守请求间隔（默认100ms），避免频繁调用
3. 部分平台可能返回缓存数据（非最新）
4. 失败的平台会记录在 `failed_platforms` 字段
5. 保存的文件会覆盖同一时间的旧文件（按分钟粒度）
6. 保存的 txt 和 html 文件格式与 main.py 完全兼容

**错误处理:**
```json
{
  "success": false,
  "error": {
    "code": "CONFIG_FILE_NOT_FOUND",
    "message": "配置文件不存在",
    "suggestion": "请确保 config/config.yaml 文件存在"
  }
}
```

**保存失败处理:**
```json
{
  "success": true,
  "saved_to_local": true,
  "save_error": "Permission denied",
  "data": [...],
  "note": "爬取成功但保存失败，数据仅在内存中"
}
```

---

## 使用示例

### 在 AI 助手中使用

配置好 MCP 服务器后，你可以直接向 AI 助手询问：

**📋 关于数据展示的重要说明（必读！）:**

本系统的查询工具（如 `get_latest_news`、`get_news_by_date`、`search_news` 等）会向 AI 返回完整的新闻列表（通常 50 条）。

**⚠️ 重要区分：**
1. **MCP 工具返回**：工具会返回完整的 50 条数据给 AI ✅
2. **AI 展示行为**：AI 通常会**自动总结**，只展示部分新闻（如 TOP 10-20 条）⚠️

**实际情况:**
- ❌ AI **不会**默认展示全部 50 条数据
- ✅ AI **会**根据重要性自动筛选和总结
- 💡 这是 AI 模型的自然行为，不是工具的限制

**如何让 AI 展示全部数据？**

需要在提问时**明确要求**：
1. **方法 1**: "查询今天的新闻，**展示所有结果，不要总结**"
2. **方法 2**: "给我 50 条新闻，**完整列出所有条目**"
3. **方法 3**: 如果 AI 已经总结，追问："**为什么只展示了 15 条？请展示全部 50 条**"

**我们的优化措施:**
- 在工具描述中添加了引导，建议 AI 默认展示全部
- 但这只是**建议**，不是强制规则
- AI 仍会根据上下文和模型特性自行判断

**建议:**
- 如果你需要看全部数据，每次查询时都明确说明
- 如果你需要总结，AI 会自动帮你做好

---

**基础查询:**
```
"给我看看最新的新闻"
"搜索关于'人工智能'的新闻"
"查询昨天知乎的热点"
"查询今天的新闻，展示所有结果"
```

**智能检索:**
```
"搜索包含'特斯拉降价'的新闻"（使用search_news）
"查找马斯克相关的新闻，返回前20条"（使用search_news entity模式）
"找出上周与'ChatGPT'相关的历史新闻"（使用search_related_news_history）
```

**趋势分析:**
```
"分析'比特币'最近一周的热度趋势"（使用analyze_topic_trend trend模式）
"看看'iPhone'话题是昙花一现还是持续热点"（使用analyze_topic_trend lifecycle模式）
"检测今天有哪些突然爆火的话题"（使用analyze_topic_trend viral模式）
```

**数据洞察:**
```
"对比各平台对'AI'话题的关注度"（使用analyze_data_insights platform_compare模式）
"看看哪个平台更新最频繁"（使用analyze_data_insights platform_activity模式）
"分析一下哪些关键词经常一起出现"（使用analyze_data_insights keyword_cooccur模式）
```

**深度分析:**
```
"分析今天新闻的情感倾向"
"生成今天的新闻摘要报告"
```

**系统管理:**
```
"查看当前系统配置"（使用get_current_config）
"检查系统运行状态"（使用get_system_status）
"请你爬取当前的今日头条的新闻"（使用trigger_crawl）
"帮我抓取一下知乎和微博的最新新闻"（使用trigger_crawl）
```

### 在 Python 代码中使用

```python
from mcp_server.tools.data_query import DataQueryTools
from mcp_server.tools.analytics import AnalyticsTools
from mcp_server.tools.search_tools import SearchTools
from mcp_server.tools.system import SystemManagementTools

# 基础查询
query_tools = DataQueryTools()
latest_news = query_tools.get_latest_news(limit=10)

# 智能检索（使用统一工具）
search_tools = SearchTools()
# 关键词搜索模式
search_result = search_tools.search_news_unified(
    query="人工智能",
    search_mode="keyword",
    limit=50
)
# 实体搜索模式
entity_result = search_tools.search_news_unified(
    query="马斯克",
    search_mode="entity",
    sort_by="weight",
    limit=30
)

# 高级分析（使用统一工具）
analytics_tools = AnalyticsTools()
# 热度趋势分析模式
trend = analytics_tools.analyze_topic_trend_unified(
    topic="人工智能",
    analysis_type="trend",
    date_range={"start": "2025-10-18", "end": "2025-10-25"}
)
# 生命周期分析模式
lifecycle = analytics_tools.analyze_topic_trend_unified(
    topic="iPhone",
    analysis_type="lifecycle",
    date_range={"start": "2025-10-18", "end": "2025-10-25"}
)

# 数据洞察（使用统一工具）
# 平台对比模式
platform_compare = analytics_tools.analyze_data_insights_unified(
    insight_type="platform_compare",
    topic="人工智能"
)
# 关键词共现模式
keyword_cooccur = analytics_tools.analyze_data_insights_unified(
    insight_type="keyword_cooccur",
    min_frequency=5,
    top_n=20
)

# 系统管理
system_tools = SystemManagementTools()
# 获取配置
config = system_tools.get_current_config()
print(f"可用平台: {[p['name'] for p in config['config']['platforms']]}")

# 检查系统状态
status = system_tools.get_system_status()
print(f"系统状态: {status['system']['status']}")
print(f"最后爬取: {status['system']['last_crawl']}")

# 触发临时爬取
crawl_result = system_tools.trigger_crawl(platforms=['zhihu', 'weibo'])
print(f"爬取了 {crawl_result['total_news']} 条新闻")

if trend["success"]:
    print(f"趋势方向: {trend['trend_direction']}")
    print(f"总提及次数: {trend['statistics']['total_mentions']}")
```

---

---

### 💡 权重排序说明

部分工具（如 `analyze_sentiment`、`search_by_entity`）支持**智能权重排序**，基于以下三个维度综合评估新闻重要性：

**权重计算公式:**
```
综合权重 = 排名权重(60%) + 频次权重(30%) + 热度权重(10%)
```

**三个维度:**
1. **排名权重**: 新闻在榜单中的排名（1-10名分别对应10-1分）
2. **频次权重**: 新闻出现的次数（最高10次，对应100分）
3. **热度权重**: 高排名出现的比例（最高100分）

**为什么推荐使用权重排序？**
- ✅ 优先展示最热门、最重要的新闻
- ✅ 避免低质量新闻干扰
- ✅ 提高分析效率和准确度

**示例:**
```json
// 一条重要新闻的权重评分
{
  "title": "特斯拉Q3财报超预期",
  "ranks": [1, 2, 1, 3, 2],  // 多次出现在前3名
  "count": 5,                 // 出现5次
  "weight_score": 85.6        // 高权重分数
}
```

---

## 常见问题

### Q1: 如何切换传输模式？

A: 使用 `--transport` 参数：
- Stdio: `python -m mcp_server.server --transport stdio`
- HTTP: `python -m mcp_server.server --transport http`

或使用 UV：
- Stdio: `uv run python -m mcp_server.server --transport stdio`
- HTTP: `uv run python -m mcp_server.server --transport http`

### Q2: 如何指定自定义端口？

A: 使用 `--port` 参数：
```bash
python -m mcp_server.server --transport http --port 8080
```

或使用 UV：
```bash
uv run python -m mcp_server.server --transport http --port 8080
```

### Q3: 为什么有些工具返回空结果？

A: 可能原因：
- 数据文件不存在（需要先运行爬虫）
- 时间范围内没有数据
- 关键词没有匹配到任何新闻

### Q4: 情感分析准确吗？

A: 当前使用基于关键词的情感分析，适合快速判断整体倾向。准确度为中等水平，可以扩展关键词词典来提高准确度。

### Q5: 话题预测的准确度如何？

A: 话题预测基于历史趋势的简单线性预测，适合发现上升趋势话题，但无法预测突发事件。建议结合异常热度检测工具一起使用。

### Q6: 支持哪些 MCP 客户端？

A: 支持所有兼容 MCP 协议的客户端：
- Claude Desktop
- Cursor
- Cline
- Cherry Studio
- 自定义 MCP 客户端

### Q7: 如何限制返回的新闻数量？

A: 多个工具支持 `limit` 参数：
- `analyze_sentiment`: 默认50条
- `search_news`: 默认50条（3种搜索模式统一）
- `find_similar_news`: 默认50条
- `search_related_news_history`: 默认50条
- `get_latest_news`: 默认50条

示例：`"分析'人工智能'的新闻情感，返回前10条"`

### Q8: 如何使用统一工具？

A: 统一工具通过 `mode` 参数切换不同功能：

**search_news** (替代5个旧工具):
- `search_mode="keyword"`: 精确关键词搜索
- `search_mode="fuzzy"`: 模糊内容搜索
- `search_mode="entity"`: 实体名称搜索

**analyze_topic_trend** (替代4个旧工具):
- `analysis_type="trend"`: 热度趋势分析
- `analysis_type="lifecycle"`: 生命周期分析
- `analysis_type="viral"`: 异常热度检测
- `analysis_type="predict"`: 话题预测

**analyze_data_insights** (替代3个旧工具):
- `insight_type="platform_compare"`: 平台对比
- `insight_type="platform_activity"`: 活跃度统计
- `insight_type="keyword_cooccur"`: 关键词共现

### Q9: 如何查询一周内的数据？

A: 使用 `date_range` 参数：
```json
{
  "date_range": {
    "start": "2025-10-06",
    "end": "2025-10-13"
  }
}
```

示例：`"看看'特斯拉'一周内的新闻情感，选择前20条最重要的"`

### Q10: 什么是权重排序？为什么推荐使用？

A: 权重排序基于新闻的排名、出现频次和热度进行综合评分，确保返回最重要的新闻。
- 默认启用，可通过 `sort_by_weight=false` 关闭
- 适用于需要筛选"最重要新闻"的场景
- 提高分析效率和准确度

### Q11: 不同工具的数量限制是多少？

A: 各工具都有默认的 limit 参数，用户可以通过对话自由调整：
- `analyze_sentiment`: 默认50条
- `search_news`: 默认50条（统一工具，3种搜索模式）
- `find_similar_news`: 默认50条
- `search_related_news_history`: 默认50条
- `get_latest_news`: 默认50条

💡 **提示**: 所有工具的 limit 都可以通过与 AI 对话灵活调整，例如："返回前10条"、"给我100条新闻"等。

### Q12: 如何部署到生产环境？

推荐使用仓库自带的 Docker Compose 配置。请参考[远程访问](#远程访问)启用令牌并配置 HTTPS 反向代理。

### Q13: 为什么实际返回的新闻数量少于我设置的 limit 值？

A: 这是正常现象，可能由以下原因导致：

**1. 数据可用性限制**：
   - 指定日期的新闻总数本身就少于 limit
   - 某些平台在特定日期没有数据

**2. 去重逻辑（仅 analyze_sentiment）**：
   - 同一新闻标题在多个平台出现时只保留一次
   - 例如：请求 50 条，去重后可能只剩 20 条

**3. 相似度过滤（search_news 的 fuzzy 模式、find_similar_news、search_related_news_history）**：
   - 只返回相似度/相关性达到阈值的结果
   - 阈值越高，匹配越严格，返回结果越少

**4. 查看元数据**：
   - 所有工具的返回结果都包含 `summary` 字段
   - 可以查看 `total_found`（匹配总数）和 `returned_count`（实际返回数）
   - 如果有 `note` 字段，会解释数量差异的原因

**建议**：
- 如果结果太少，可以降低相似度阈值（如从 0.6 改为 0.4）
- 扩大时间范围（使用更大的 date_range 日期跨度）
- 减少平台限制（不指定 platforms 参数）

---

### Q14: 为什么 AI 只展示了部分新闻，而不是全部？

A: **这是 AI 模型的正常行为**。即使 MCP 工具返回了完整的 50 条数据给 AI，AI 通常也会选择总结或筛选后展示部分内容。

**关键理解**:
1. **MCP 工具层面**: 工具确实返回了完整的 50 条数据 ✅
2. **AI 展示层面**: AI 会自动总结，通常只展示 10-20 条 ⚠️
3. **这不是bug**: 这是 AI 模型帮助用户"提炼重点"的行为

**我们做的优化**:
- 在工具描述中添加了"数据展示策略"引导
- 建议 AI 默认展示全部数据，只有在用户要求时才总结
- **但这只是建议**，AI 仍会根据上下文自行判断

**如何让 AI 展示全部数据**:
1. **提前说明**: "查询今天的新闻，**展示所有结果，不要总结**"
2. **指定数量**: "给我 50 条新闻，**完整列出所有条目**"
3. **事后追问**: "为什么只展示了 15 条？**请展示全部 50 条**"
4. **强调意图**: "我需要**完整的数据列表**，不要筛选"

**工具描述中的引导（供参考）**:
```
**重要：数据展示策略**
- 本工具返回完整的新闻列表（通常50条）给 AI
- **建议展示方式**：展示全部返回的新闻，无需总结或筛选
- **仅在以下情况下才建议总结**：
  * 用户明确要求"给我总结一下"、"挑重点说"
  * 返回数量超过100条时，可以先展示部分并询问是否展示全部
```

**现实情况**:
- AI 模型会根据自己的"判断"决定如何展示
- 如果你需要完整数据，**必须明确要求**
- 这个行为在不同 AI 模型中可能有差异

---

## 参考资料

- [MCP 官方文档](https://modelcontextprotocol.io)
- [FastMCP 文档](https://gofastmcp.com)
- 项目主页：请参考你克隆的代码仓库

---

服务版本见 [version_mcp](../version_mcp)，依赖版本见 [uv.lock](../uv.lock)。
