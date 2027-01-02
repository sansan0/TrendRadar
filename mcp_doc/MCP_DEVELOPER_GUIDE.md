# TrendRadar MCP 开发者指南

TrendRadar MCP 服务器开发文档，面向开发者和贡献者。

---

## 📚 目录

- [项目结构](#项目结构)
- [技术栈](#技术栈)
- [工具实现](#工具实现)
- [开发调试](#开发调试)
- [测试](#测试)
- [最佳实践](#最佳实践)
- [性能优化](#性能优化)
- [实现总结](#实现总结)

---

## 项目结构

```
project_root/
├── mcp_server/
│   ├── __init__.py
│   ├── server.py               # FastMCP 服务器实现
│   ├── http_auth.py            # HTTP Bearer 认证
│   ├── tools/                  # 工具实现
│   │   ├── __init__.py
│   │   ├── data_query.py      # 基础数据查询工具（3个）
│   │   ├── analytics.py       # 高级数据分析工具（5个）
│   │   ├── search_tools.py    # 智能检索工具（2个）
│   │   └── system.py          # 系统管理工具（3个）
│   ├── services/              # 业务服务层
│   │   ├── __init__.py
│   │   ├── data_service.py    # 数据服务
│   │   ├── cache_service.py   # 缓存服务
│   │   └── parser_service.py  # 解析服务
│   └── utils/                 # 工具类
│       ├── __init__.py
│       ├── errors.py          # 错误定义
│       ├── validators.py      # 参数验证
│       └── date_parser.py     # 日期解析器
├── output/                    # 爬虫数据目录
│   └── 日期/
│       └── txt/
│           └── 时分.txt       # 新闻数据文件
├── tests/                      # 包含 test_mcp_stdio.py、test_mcp_http.py
├── pyproject.toml              # 直接依赖和命令行入口
├── uv.lock                     # 锁定的依赖版本
└── mcp_doc/                    # 用户和开发者指南
```

---

## 技术栈

### 核心框架

- **FastMCP 4** 与 **MCP Python SDK 2**
  - 高级封装，简化 MCP 协议实现
  - 支持多种传输模式（Stdio、HTTP）
  - 自动工具模式生成
  - 内置类型验证

- **Python 3.12+**
  - 类型注解支持
  - 异步编程（asyncio）
  - 现代语法特性

### 依赖库

在项目根目录按 [uv.lock](../uv.lock) 同步依赖。启动入口支持 `--transport stdio` 和 `--transport http`，HTTP 的监听地址和认证见[远程访问](MCP_USER_GUIDE.md#远程访问)。

```bash
uv sync --locked
uv run --locked trendradar-mcp --help
```

服务器启动时只打印 TrendRadar 自己的启动信息，stdio 模式将其写入 stderr。只有真正调用模型时才导入 LiteLLM。

### 数据格式

**新闻数据文件** (`output/日期/txt/时分.txt`):
```
平台ID | 平台名称
1. 新闻标题 [URL:https://...] [MOBILE:https://...]
2. 新闻标题 [URL:https://...] [MOBILE:https://...]
...
```

---

## 工具实现

### 工具分类

#### 1. 基础数据查询工具 (data_query.py)

```python
class DataQueryTools:
    def __init__(self, project_root: str = None):
        self.data_service = DataService(project_root)

    def get_latest_news(self, platforms, limit, include_url=False) -> Dict:
        """获取最新新闻"""
        pass

    def get_trending_topics(self, top_n, mode) -> Dict:
        """获取个人关注词的出现频率统计（基于 frequency_words.txt）"""
        pass

    def get_news_by_date(self, date_query=None, platforms, limit, include_url=False) -> Dict:
        """按日期查询（支持自然语言，默认今天）"""
        pass
```

**关键特性:**
- 参数验证（使用 validators）
- 错误处理（使用 MCPError）
- 缓存支持
- 完整的类型注解
- **URL 可选返回**：通过 `include_url` 参数控制是否返回 URL 链接，默认 False 以节省 token
- **默认查询今天**：`get_news_by_date` 的 `date_query` 参数为可选，默认查询今天，节省 token

**重要说明 - get_trending_topics 的实现逻辑:**

`get_trending_topics` 工具的实现逻辑是基于 `config/frequency_words.txt` 文件中的个人关注词列表，而不是自动从新闻中提取热点话题：

1. **数据源**: `config/frequency_words.txt` - 用户自定义的关注词列表
2. **处理逻辑**:
   - 读取 frequency_words.txt 中的关键词
   - 遍历新闻标题，统计这些关键词出现的频率
   - 返回出现频率最高的 TOP N 关键词
3. **个人化定制**: 用户可以编辑这个文件来添加/删除自己感兴趣的关键词
4. **关键词格式**: 每行一个关键词，支持词组（如：人工智能、特斯拉、马斯克等）

这个设计允许用户完全控制自己关注的话题，而不是被动接受系统提取的热点。

#### frequency_words.txt 配置文件技术说明

**文件位置**: `config/frequency_words.txt`

**文件格式**:
```
华为
鸿蒙
任正非

特斯拉
马斯克

AI
人工智能
```

**解析规则**:
- 每行一个关键词
- 空行用于分组（仅视觉组织，不影响功能）
- 支持 UTF-8 编码
- 以 `!` 开头的词为过滤词（例如：`!GAI` 过滤掉 "GAI"）
- 注释行以 `#` 开头（可选支持）

**数据结构**:
```python
# 返回格式
{
  "topics": [
    {
      "keyword": "人工智能",
      "frequency": 25,          # 出现总次数
      "matched_news": 23,       # 包含该词的新闻数
      "trend": "stable",        # 趋势（当前固定）
      "weight_score": 0.0       # 权重分数（预留）
    }
  ],
  "generated_at": "2025-10-11 18:30:00",
  "mode": "current",
  "total_keywords": 50
}
```

**缓存机制**:
- 关键词列表缓存时间：30 分钟
- 修改文件后需重启服务器或等待缓存过期

**性能优化建议**:
- 关键词总数建议不超过 200 个
- 关键词长度建议 2-10 个字符
- 使用 Counter 进行高效频率统计

#### 2. 高级数据分析工具 (analytics.py)

```python
class AnalyticsTools:
    def __init__(self, project_root: str = None):
        self.data_service = DataService(project_root)

    # 统一趋势分析（整合4个工具）
    def analyze_topic_trend_unified(
        self, topic, analysis_type, date_range, granularity,
        threshold, time_window, lookahead_hours, confidence_threshold
    ) -> Dict:
        """
        统一话题趋势分析工具 - 整合多种趋势分析模式

        分析类型：
        - "trend": 热度趋势分析
        - "lifecycle": 生命周期分析
        - "viral": 异常热度检测
        - "predict": 话题预测
        """
        pass

    # 统一数据洞察（整合3个工具）
    def analyze_data_insights_unified(
        self, insight_type, topic, date_range, min_frequency, top_n
    ) -> Dict:
        """
        统一数据洞察分析工具 - 整合多种数据分析模式

        洞察类型：
        - "platform_compare": 平台对比分析
        - "platform_activity": 平台活跃度统计
        - "keyword_cooccur": 关键词共现分析
        """
        pass

    # 情感分析
    def analyze_sentiment(self, topic, platforms, date_range, limit, sort_by_weight, include_url=False) -> Dict:
        """情感倾向分析（支持时间范围、数量限制和权重排序）"""
        pass

    # 相似度分析
    def find_similar_news(self, reference_title, threshold, limit, include_url=False) -> Dict:
        """相似新闻查找"""
        pass

    # 报告生成
    def generate_summary_report(self, report_type, date_range) -> Dict:
        """每日/每周摘要生成"""
        pass
```

**技术实现细节:**

1. **权重排序算法**: 综合评估新闻重要性
   ```python
   def calculate_news_weight(news_data: Dict, rank_threshold: int = 5) -> float:
       """
       计算新闻权重（用于排序）

       基于三个维度的综合权重：
       - 排名权重 (60%)：新闻在榜单中的排名
       - 频次权重 (30%)：新闻出现的次数
       - 热度权重 (10%)：高排名出现的比例

       Returns:
           权重分数（0-100之间的浮点数）
       """
       ranks = news_data.get("ranks", [])
       if not ranks:
           return 0.0

       RANK_WEIGHT = 0.6      # 排名权重占比
       FREQUENCY_WEIGHT = 0.3  # 频次权重占比
       HOTNESS_WEIGHT = 0.1    # 热度权重占比

       # 1. 排名权重：Σ(11 - min(rank, 10)) / 出现次数
       rank_scores = [11 - min(rank, 10) for rank in ranks]
       rank_weight = sum(rank_scores) / len(ranks)

       # 2. 频次权重：min(出现次数, 10) × 10
       frequency_weight = min(len(ranks), 10) * 10

       # 3. 热度加成：高排名次数 / 总出现次数 × 100
       high_rank_count = sum(1 for rank in ranks if rank <= rank_threshold)
       hotness_weight = (high_rank_count / len(ranks)) * 100

       # 综合权重
       return (rank_weight * RANK_WEIGHT +
               frequency_weight * FREQUENCY_WEIGHT +
               hotness_weight * HOTNESS_WEIGHT)
   ```

   **权重算法说明:**
   - **排名权重**: 排名越靠前,分数越高(1-10名分别对应10-1分)
   - **频次权重**: 出现次数越多,分数越高(最高10次,对应100分)
   - **热度权重**: 高排名出现比例越大,分数越高(最高100分)
   - **最终分数**: 三个维度加权求和,范围0-100分

   **应用场景:**
   - `analyze_sentiment`: 按权重返回最重要的新闻
   - `search_by_entity`: 优先展示最热门的实体相关新闻
   - 适用于所有需要筛选"最重要新闻"的场景

2. **文本分词**: 使用简单的正则表达式分词
   ```python
   def _extract_keywords(self, title: str, min_length: int = 2) -> List[str]:
       # 移除URL和特殊字符
       title = re.sub(r'http[s]?://\S+', '', title)
       title = re.sub(r'[^\w\s]', ' ', title)

       # 分词并过滤停用词
       words = re.split(r'[\s，。！？、]+', title)
       stopwords = {'的', '了', '在', ...}

       keywords = [word for word in words
                   if word and len(word) >= min_length
                   and word not in stopwords]
       return keywords
   ```

3. **情感分析**: 基于关键词匹配模式
   ```python
   def _classify_sentiment(self, title: str) -> str:
       # 基于正负面词典的快速分类
       positive_words = {'突破', '成功', '创新', '领先', ...}
       negative_words = {'失败', '下跌', '崩溃', '事故', ...}

       # 统计正负面词出现次数
       pos_count = sum(1 for word in positive_words if word in title)
       neg_count = sum(1 for word in negative_words if word in title)

       # 判断情感倾向
       if pos_count > neg_count:
           return 'positive'
       elif neg_count > pos_count:
           return 'negative'
       else:
           return 'neutral'
   ```

4. **相似度计算**: 使用 difflib.SequenceMatcher
   ```python
   def _calculate_similarity(self, text1: str, text2: str) -> float:
       return SequenceMatcher(None, text1, text2).ratio()
   ```

5. **趋势预测**: 简单线性预测
   ```python
   # 计算增长率
   growth_rate = (recent_value - previous_value) / previous_value

   # 判断上升趋势
   if growth_rate > 0.3:  # 增长超过30%
       # 计算置信度
       confidence = 0.9 if is_consistent_growth else 0.7
   ```

#### 3. 智能检索工具 (search_tools.py)

```python
class SearchTools:
    def __init__(self, project_root: str = None):
        self.data_service = DataService(project_root)
        # 中文停用词列表
        self.stopwords = {'的', '了', '在', '是', ...}

    # 统一新闻搜索（整合5个工具）
    def search_news_unified(
        self, query, search_mode, date_range, platforms, limit, sort_by, threshold, include_url=False
    ) -> Dict:
        """
        统一新闻搜索工具 - 整合多种搜索模式

        搜索模式：
        - "keyword": 精确关键词匹配
        - "fuzzy": 模糊内容匹配
        - "entity": 实体名称搜索
        """
        pass

    def search_related_news_history(self, reference_text, time_range, threshold, limit, include_url=False) -> Dict:
        """历史相关新闻检索"""
        pass
```

**技术实现细节:**

1. **模糊匹配算法**: 多层次匹配策略
   ```python
   def _fuzzy_match(self, query: str, text: str, threshold: float) -> Tuple[bool, float]:
       # 1. 直接包含判断
       if query.lower() in text.lower():
           return True, 1.0

       # 2. 转小写后若无共同字符，相似度为 0（两个空串为 1），其余情况使用 difflib.SequenceMatcher
       similarity = self._calculate_similarity(query, text)
       if similarity >= threshold:
           return True, similarity

       # 3. 关键词重合度
       query_words = set(self._extract_keywords(query))
       text_words = set(self._extract_keywords(text))
       common_words = query_words & text_words
       keyword_overlap = len(common_words) / len(query_words)

       if keyword_overlap >= 0.5:  # 50%的关键词重合
           return True, keyword_overlap

       return False, similarity
   ```

2. **关键词提取**: 使用正则表达式和停用词过滤
   ```python
   def _extract_keywords(self, text: str, min_length: int = 2) -> List[str]:
       # 移除URL和特殊字符
       text = re.sub(r'http[s]?://\S+', '', text)
       text = re.sub(r'\[.*?\]', '', text)

       # 使用正则表达式分词（中文和英文）
       words = re.findall(r'[\w]+', text)

       # 过滤停用词和短词
       keywords = [
           word for word in words
           if word and len(word) >= min_length and word not in self.stopwords
       ]
       return keywords
   ```

3. **关键词重合度计算**: 使用 Jaccard 相似度
   ```python
   def _calculate_keyword_overlap(self, keywords1: List[str], keywords2: List[str]) -> float:
       set1 = set(keywords1)
       set2 = set(keywords2)

       # Jaccard 相似度
       intersection = len(set1 & set2)
       union = len(set1 | set2)

       return intersection / union if union > 0 else 0.0
   ```

4. **历史新闻检索**: 综合相似度计算
   ```python
   # 综合相似度 (70% 关键词重合 + 30% 文本相似度)
   combined_score = keyword_overlap * 0.7 + title_similarity * 0.3

   # 返回详细的匹配信息
   {
       "similarity_score": combined_score,
       "keyword_overlap": keyword_overlap,
       "text_similarity": title_similarity,
       "common_keywords": list(common_keywords)
   }
   ```

**特色功能:**

- **多层次匹配**: 直接包含 → 整体相似度 → 关键词重合
- **时间范围支持**: yesterday / last_week / last_month / custom
- **统计分析**: 平台分布、日期分布、平均相似度
- **性能优化**: 早期退出、批量处理

#### 4. 系统管理工具 (system.py)

```python
class SystemManagementTools:
    def __init__(self, project_root: str = None):
        self.data_service = DataService(project_root)
        self.project_root = Path(project_root) if project_root else self._detect_project_root()

    def get_current_config(self) -> Dict:
        """获取当前系统配置"""
        pass

    def get_system_status(self) -> Dict:
        """获取系统运行状态和健康检查信息"""
        pass

    def trigger_crawl(self, platforms: Optional[List[str]] = None, save_to_local: bool = False, include_url: bool = False) -> Dict:
        """手动触发一次爬取任务（可选持久化，可选URL）"""
        pass
```

**关键特性:**
- 获取系统配置信息（版本、平台列表、权重配置等）
- 系统健康检查（数据文件状态、最近爬取时间等）
- 临时爬取功能（直接返回数据，不写入文件）
- 完整的错误处理和参数验证

**工具详细说明:**

1. **get_current_config**
   - 读取 `config/config.yaml` 配置文件
   - 返回系统配置信息（平台列表、权重配置、通知设置等）
   - 支持配置验证和默认值处理
   - 返回数据结构：
     ```python
     {
         "success": True,
         "config": {
             "version": "2.4.3",
             "platforms": [{"id": "zhihu", "name": "知乎"}, ...],
             "crawler": {"request_interval": 100, "use_proxy": False},
             "report": {"mode": "current", "rank_threshold": 5},
             "weight": {"rank_weight": 0.6, "frequency_weight": 0.3, "hotness_weight": 0.1}
         }
     }
     ```

2. **get_system_status**
   - 检查数据文件夹状态
   - 获取最近一次爬取时间
   - 统计可用的历史数据天数
   - 检查配置文件完整性
   - 返回数据结构：
     ```python
     {
         "success": True,
         "system": {
             "version": "2.4.3",
             "status": "healthy",
             "last_crawl": "2025-10-15 18:30:00"
         },
         "data": {
             "total_days": 7,
             "latest_date": "2025-10-15",
             "data_files": 42
         },
         "health_checks": {
             "config_file": "ok",
             "data_folder": "ok",
             "frequency_words": "ok"
         }
     }
     ```

3. **trigger_crawl**
   - **核心功能**: 执行临时爬取，不持久化到 output 文件夹
   - 参数 `platforms`: 指定平台列表，为空则爬取所有平台
   - 从 config.yaml 读取平台配置和请求间隔
   - 使用与 main.py 相同的爬取逻辑（requests + 重试机制）
   - 支持超时控制和错误处理
   - **关键差异**: 只返回数据，不调用 `save_titles_to_file`
   - 返回数据结构：
     ```python
     {
         "success": True,
         "task_id": "crawl_1728990000",
         "status": "completed",
         "crawl_time": "2025-10-15 18:30:00",
         "platforms": ["zhihu", "weibo", "36kr"],
         "total_news": 150,
         "failed_platforms": [],
         "data": [
             {
                 "platform_id": "zhihu",
                 "platform_name": "知乎",
                 "title": "人工智能的最新突破",
                 "ranks": [1, 2, 1],
                 "url": "https://...",
                 "mobile_url": "https://..."
             },
             ...
         ],
         "note": "临时爬取结果，未持久化到output文件夹"
     }
     ```

**技术实现细节:**

1. **配置文件读取**:
   ```python
   import yaml
   config_path = self.project_root / "config" / "config.yaml"
   with open(config_path, "r", encoding="utf-8") as f:
       config_data = yaml.safe_load(f)
   ```

2. **临时爬取实现**:
   ```python
   # 使用与 main.py 相同的爬取逻辑
   url = f"https://newsnow.busiyi.world/api/s?id={id_value}&latest"
   response = requests.get(url, headers=headers, timeout=10)
   data_json = json.loads(response.text)

   # 解析新闻数据
   for index, item in enumerate(data_json.get("items", []), 1):
       title = item["title"]
       url_link = item.get("url", "")
       mobile_url = item.get("mobileUrl", "")
       # 构建返回数据结构
   ```

3. **健康检查逻辑**:
   ```python
   def _check_data_folder_health(self) -> Dict:
       output_dir = self.project_root / "output"
       if not output_dir.exists():
           return {"status": "warning", "message": "数据文件夹不存在"}

       # 检查最近数据文件
       txt_files = list(output_dir.glob("*/txt/*.txt"))
       if not txt_files:
           return {"status": "warning", "message": "没有历史数据"}

       latest_file = max(txt_files, key=lambda f: f.stat().st_mtime)
       return {"status": "ok", "latest_file": str(latest_file)}
   ```

**使用场景:**

- **配置查看**: 快速查看当前系统配置，无需打开配置文件
- **健康检查**: 定期检查系统状态，确保爬虫正常运行
- **临时爬取**:
  - 用户询问"请你爬取当前的今日头条的新闻"
  - 测试单个平台的爬取功能
  - 获取最新数据但不想写入历史记录
  - AI助手需要实时新闻数据进行分析

**与 main.py 的区别:**

| 特性 | main.py | trigger_crawl |
|------|---------|---------------|
| 数据持久化 | ✅ 写入 output 文件夹 | ❌ 只返回数据 |
| 通知推送 | ✅ 支持多渠道通知 | ❌ 无通知 |
| HTML报告 | ✅ 生成HTML报告 | ❌ 无报告 |
| 使用场景 | 定期爬取 + 归档 | 临时查询 + 实时分析 |
| 响应速度 | 较慢（含文件IO） | 较快（纯内存操作） |

#### 5. 日期解析工具 (server.py - 独立工具)

**设计背景:**
用户经常使用"本周"、"最近7天"等自然语言表达日期，但不同的AI模型自行计算日期时会产生不一致的结果。为解决这个问题，新增服务器端日期解析工具，使用Python的 `datetime.now()` 确保所有AI模型获得一致、准确的日期范围。

```python
@mcp.tool
async def resolve_date_range(expression: str) -> str:
    """
    【推荐优先调用】将自然语言日期表达式解析为标准日期范围

    Args:
        expression: 自然语言日期表达式，支持：
            - 单日: "今天", "昨天", "today", "yesterday"
            - 周: "本周", "上周", "this week", "last week"
            - 月: "本月", "上月", "this month", "last month"
            - 最近N天: "最近7天", "最近30天", "last 7 days", "last 30 days"
            - 动态: "最近5天", "last 10 days"（任意天数）

    Returns:
        JSON格式的日期范围，可直接用于其他工具的 date_range 参数：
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
    """
    result = DateParser.resolve_date_range_expression(expression)
    return json.dumps(result, ensure_ascii=False, indent=2)
```

**推荐使用流程:**
1. 用户说"分析AI本周的情感倾向"
2. AI 调用 `resolve_date_range("本周")` → 获取精确日期范围
3. AI 调用 `analyze_sentiment(topic="AI", date_range=上一步返回的date_range)`

**支持的日期表达式:**

| 类型 | 中文表达 | 英文表达 |
|------|---------|---------|
| 单日 | 今天、昨天 | today, yesterday |
| 周 | 本周、上周 | this week, last week |
| 月 | 本月、上月 | this month, last month |
| 最近N天 | 最近7天、最近30天 | last 7 days, last 30 days |
| 动态 | 最近N天（任意数字） | last N days |

**技术实现:**
- 使用 `DateParser.resolve_date_range_expression()` 方法
- 基于 Python `datetime.now()` 计算，确保时区一致
- 周计算以周一为起始日（ISO 周标准）
- 返回标准 `YYYY-MM-DD` 格式

#### 6. FastMCP 服务器集成 (server.py)

```python
from fastmcp import FastMCP
from . import __version__ as mcp_version

# 握手时向客户端报告 TrendRadar MCP 的版本。
mcp = FastMCP('trendradar-news', version=mcp_version)

# 工具实例（单例模式）
_tools_instances = {}

def _get_tools(project_root: Optional[str] = None):
    """获取或创建工具实例"""
    if not _tools_instances:
        _tools_instances['data'] = DataQueryTools(project_root)
        _tools_instances['analytics'] = AnalyticsTools(project_root)
        _tools_instances['search'] = SearchTools(project_root)
    return _tools_instances

# 注册日期解析工具（1个）- 推荐优先调用
@mcp.tool
async def resolve_date_range(expression: str) -> str:
    """将自然语言日期表达式解析为标准日期范围"""
    ...

# 注册基础查询工具（3个）
@mcp.tool
async def get_latest_news(platforms: Optional[List[str]] = None, limit: int = 20) -> str:
    """获取最新新闻"""
    ...

@mcp.tool
async def get_trending_topics(top_n: int = 10, mode: str = 'current') -> str:
    """获取趋势话题"""
    ...

@mcp.tool
async def get_news_by_date(date_query: Optional[str] = None, platforms: Optional[List[str]] = None, limit: int = 50, include_url: bool = False) -> str:
    """按日期查询新闻（date_query可选，默认今天）"""
    ...

# 注册智能检索工具（2个）
@mcp.tool
async def search_news(
    query: str,
    search_mode: str = "keyword",
    date_range: Optional[Dict[str, str]] = None,
    platforms: Optional[List[str]] = None,
    limit: int = 50,
    sort_by: str = "relevance",
    threshold: float = 0.6
) -> str:
    """统一新闻搜索（关键词/模糊/实体三种模式）"""
    tools = _get_tools()
    result = tools['search'].search_news_unified(
        query=query,
        search_mode=search_mode,
        date_range=date_range,
        platforms=platforms,
        limit=limit,
        sort_by=sort_by,
        threshold=threshold
    )
    return json.dumps(result, ensure_ascii=False, indent=2)

@mcp.tool
async def search_related_news_history(
    reference_text: str,
    time_range: str = "yesterday",
    threshold: float = 0.4,
    limit: int = 20
) -> str:
    """历史相关新闻检索"""
    ...

# 注册高级分析工具（5个）
@mcp.tool
async def analyze_topic_trend(
    topic: str,
    analysis_type: str = "trend",
    date_range: Optional[Dict[str, str]] = None,
    granularity: str = "day",
    threshold: float = 3.0,
    time_window: int = 24,
    lookahead_hours: int = 6,
    confidence_threshold: float = 0.7
) -> str:
    """统一话题趋势分析（热度/生命周期/爆火/预测四种模式）"""
    tools = _get_tools()
    result = tools['analytics'].analyze_topic_trend_unified(
        topic=topic,
        analysis_type=analysis_type,
        date_range=date_range,
        granularity=granularity,
        threshold=threshold,
        time_window=time_window,
        lookahead_hours=lookahead_hours,
        confidence_threshold=confidence_threshold
    )
    return json.dumps(result, ensure_ascii=False, indent=2)

@mcp.tool
async def analyze_data_insights(
    insight_type: str = "platform_compare",
    topic: Optional[str] = None,
    date_range: Optional[Dict[str, str]] = None,
    min_frequency: int = 3,
    top_n: int = 20
) -> str:
    """统一数据洞察分析（平台对比/活跃度/关键词共现三种模式）"""
    tools = _get_tools()
    result = tools['analytics'].analyze_data_insights_unified(
        insight_type=insight_type,
        topic=topic,
        date_range=date_range,
        min_frequency=min_frequency,
        top_n=top_n
    )
    return json.dumps(result, ensure_ascii=False, indent=2)

@mcp.tool
async def analyze_sentiment(...) -> str:
    """情感倾向分析"""
    ...

@mcp.tool
async def find_similar_news(...) -> str:
    """相似新闻查找"""
    ...

@mcp.tool
async def generate_summary_report(...) -> str:
    """每日/每周摘要生成"""
    ...
```

**关键特性:**
- 使用 `@mcp.tool` 装饰器注册工具
- 所有工具函数都是异步的（`async`）
- 自动生成工具模式（基于类型注解和 docstring）
- 单例模式管理工具实例
- **3个统一工具**整合了原有的12个独立工具

---

## 开发调试

### 使用 MCP Inspector

MCP Inspector 是官方提供的可视化调试工具：

```bash
npx -y @modelcontextprotocol/inspector uv run --locked trendradar-mcp --transport stdio
```

打开 Inspector 输出的本地地址，可查看工具及日志。
- 可用工具列表
- 工具参数模式
- 实时调用测试
- 日志输出

### 日志输出

服务器运行时会输出详细的日志：

```
[10/11/25 17:23:12] INFO Starting MCP server 'trendradar-news' with transport 'stdio'
[10/11/25 17:23:13] INFO Tool registered: get_latest_news
[10/11/25 17:23:13] INFO Tool registered: search_news_by_keyword
...
```

### 本地测试

```python
# 测试单个工具
from mcp_server.tools.analytics import AnalyticsTools

tools = AnalyticsTools()
result = tools.get_topic_trend_analysis(
    topic="人工智能",
    time_range="7d",
    granularity="day"
)

print(result)
```

---

## 测试

在项目根目录运行以下命令，测试使用临时配置和模拟数据。

```bash
uv run --locked --with pytest python -m pytest -q tests/test_mcp_stdio.py tests/test_mcp_http.py
uv run --locked --with pytest python -m pytest -q tests
```

- `test_mcp_stdio.py` 通过独立进程验证握手、工具发现、配置查询和 stdout 中的 JSON-RPC 消息。
- `test_mcp_http.py` 使用真实的 ASGI 路由验证监听参数、项目目录下的 `.env`、Bearer 认证和会话请求。
- 全量测试还覆盖模型参数适配、存储同步、联网搜索和配置序列化。

---

## 最佳实践

### 1. 使用装饰器定义工具

```python
@mcp.tool
async def my_tool(param: str) -> str:
    """
    工具描述

    Args:
        param: 参数描述

    Returns:
        返回值描述

    Examples:
        用户询问示例：
        - "如何使用这个工具"

        代码调用示例：
        >>> result = my_tool("test")
    """
    # 实现逻辑
    return result
```

**要点:**
- 使用 `@mcp.tool` 装饰器
- 所有函数必须是异步的（`async`）
- 完整的类型注解
- 详细的 docstring

### 2. 参数验证

```python
from ..utils.validators import validate_keyword, validate_limit

def my_tool(keyword: str, limit: int = 10) -> Dict:
    try:
        # 参数验证
        keyword = validate_keyword(keyword)
        limit = validate_limit(limit, default=50, max_limit=100)

        # 业务逻辑
        result = process_data(keyword, limit)

        return {
            "success": True,
            "data": result
        }

    except MCPError as e:
        return {
            "success": False,
            "error": e.to_dict()
        }
```

**要点:**
- 使用 `utils/validators.py` 中的验证函数
- 统一的错误处理（MCPError）
- 统一的返回格式

### 3. 错误处理

```python
from ..utils.errors import MCPError, InvalidParameterError, DataNotFoundError

# 定义自定义错误
if not valid_input:
    raise InvalidParameterError(
        "参数无效",
        suggestion="请检查参数格式"
    )

# 数据不存在
if not data:
    raise DataNotFoundError(
        "未找到数据",
        suggestion="请尝试其他日期范围"
    )
```

**错误类型:**
- `InvalidParameterError`: 参数错误
- `DataNotFoundError`: 数据不存在
- `InternalError`: 内部错误

### 4. 文档字符串格式

```python
def tool_name(param1: str, param2: int = 10) -> Dict:
    """
    工具简短描述

    Args:
        param1: 参数1描述
        param2: 参数2描述，默认值说明

    Returns:
        返回值描述

    Examples:
        用户询问示例：
        - "示例询问1"
        - "示例询问2"

        代码调用示例：
        >>> tools = ToolClass()
        >>> result = tools.tool_name("test", 20)
        >>> print(result['data'])

        实际使用场景：
        - 场景1描述
        - 场景2描述
    """
    pass
```

### 5. URL 链接可选返回（Token 优化）

**设计理念:**
- 默认情况下，新闻数据不包含 URL 链接，节省约 160 tokens/条
- 只有在明确需要访问链接时，才通过 `include_url=True` 获取
- 适用于所有返回新闻列表的工具

**实现示例:**
```python
def get_latest_news(self, platforms, limit, include_url=False) -> Dict:
    """获取最新新闻"""
    # ... 数据查询逻辑 ...

    news_item = {
        "title": title,
        "platform": platform_id,
        "rank": rank,
        "timestamp": fetch_time
    }

    # 仅当 include_url=True 时添加 URL 字段
    if include_url:
        news_item["url"] = info.get("url", "")
        news_item["mobileUrl"] = info.get("mobileUrl", "")

    return news_item
```

**Token 节省效果:**
- 查询 20 条新闻：节省约 3,200 tokens
- 查询 50 条新闻：节省约 8,000 tokens
- 查询 100 条新闻：节省约 16,000 tokens

**适用工具:**
1. `get_latest_news` - 基础数据查询
2. `get_news_by_date` - 日期查询
3. `search_news_unified` - 统一搜索（3种模式）
4. `search_related_news_history` - 历史相关新闻
5. `analyze_sentiment` - 情感分析
6. `find_similar_news` - 相似新闻
7. `trigger_crawl` - 临时爬取

### 6. 性能优化

**缓存策略:**
```python
from ..services.cache_service import CacheService

cache = CacheService()

def get_data(date: datetime) -> Dict:
    # 检查缓存
    cache_key = f"data_{date.strftime('%Y%m%d')}"
    cached = cache.get(cache_key)

    if cached:
        return cached

    # 读取数据
    data = load_data(date)

    # 缓存结果（30分钟）
    cache.set(cache_key, data, ttl=1800)

    return data
```

**数据聚合:**
```python
from collections import Counter, defaultdict

# 高效的关键词统计
keywords = Counter()
for title in titles:
    words = extract_keywords(title)
    keywords.update(words)

# 高效的分组统计
platform_stats = defaultdict(lambda: {
    "count": 0,
    "keywords": Counter()
})
```

### 7. 数据展示策略引导（重要）

**背景问题**: AI 在展示工具返回的数据时，倾向于自动总结和筛选，只展示部分数据（如 TOP 15），即使工具返回了完整的 50 条数据。

**解决方案**: 在工具的 docstring 中明确添加数据展示策略说明，引导 AI 按预期方式展示数据。

**标准展示策略模板**:
```python
def get_latest_news(self, platforms, limit, include_url=False) -> Dict:
    """
    获取最新一批爬取的新闻数据，快速了解当前热点

    Args:
        platforms: 平台ID列表，如 ['zhihu', 'weibo']。不指定则返回所有平台
        limit: 返回条数限制，默认50
        include_url: 是否包含URL链接，默认False（节省token）

    Returns:
        JSON格式的新闻列表

    **重要：数据展示策略**
    - 本工具返回完整的新闻列表（通常50条）
    - **默认展示方式**：展示全部返回的新闻，无需总结或筛选
    - **仅在以下情况下才进行总结**：
      * 用户明确要求"给我总结一下"、"挑重点说"
      * 返回数量超过100条时，可以先展示部分并询问是否展示全部
    - 避免自作主张进行分类、排名或只展示TOP N
    """
    pass
```

**适用工具**:
- `get_latest_news`: 基础数据查询
- `get_news_by_date`: 日期查询
- `search_news_unified`: 统一搜索（3种模式）
- `search_related_news_history`: 历史相关新闻
- `analyze_sentiment`: 情感分析
- `find_similar_news`: 相似新闻

**关键点**:
1. **位置**: 放在 Returns 部分之后，使用醒目的标题
2. **语气**: 使用强调性语言（加粗、明确指令）
3. **反转逻辑**: 默认展示全部，仅在特定条件下才总结
4. **明确禁止**: 避免自作主张进行分类、排名或只展示 TOP N

**效果评估**:
- ✅ 能引导大部分情况下的 AI 行为
- ⚠️ 不是强制性规则，AI 仍可能根据上下文调整
- 💡 建议配合用户文档说明，让用户知道如何要求 AI 展示全部数据

---

### 8. 返回结果元数据设计

所有工具的返回结果都应包含元数据，帮助用户理解实际返回情况：

```python
{
    "summary": {
        "total_found": 100,         # 匹配的总数
        "returned_count": 50,        # 实际返回数
        "requested_limit": 50,       # 用户请求的数量
        # ... 其他上下文信息
    },
    "results": [...],               # 实际数据
    "note": "可选的说明文字"          # 如果有特殊情况需要说明
}
```

**元数据的好处**：
1. 透明度：用户清楚为何返回数量与预期不符
2. 可调试性：开发者可以快速定位问题
3. 用户体验：避免用户困惑

**实现示例**：

```python
def analyze_sentiment(self, topic, platforms, date_range, limit, sort_by_weight, include_url=False) -> Dict:
    """情感分析工具"""

    # ... 数据查询和处理逻辑 ...

    # 去重处理
    deduplicated_news = list(unique_news.values())

    # 限制返回数量
    selected_news = deduplicated_news[:limit]

    # 构建返回结果，包含元数据
    result = {
        "success": True,
        "method": "ai_prompt_generation",
        "summary": {
            "total_found": len(deduplicated_news),
            "returned_count": len(selected_news),
            "requested_limit": limit,
            "duplicates_removed": len(all_news_items) - len(deduplicated_news),
            "topic": topic,
            "time_range": time_range_desc,
            "platforms": list(set(item["platform"] for item in selected_news)),
            "sorted_by_weight": sort_by_weight
        },
        "ai_prompt": ai_prompt,
        "news_sample": selected_news,
        "usage_note": "请将 ai_prompt 字段的内容发送给 AI 进行情感分析"
    }

    # 如果返回数量少于请求数量，增加提示
    if len(selected_news) < limit and len(deduplicated_news) >= limit:
        result["note"] = "返回数量少于请求数量是因为去重逻辑（同一标题在不同平台只保留一次）"
    elif len(deduplicated_news) < limit:
        result["note"] = f"在指定时间范围内仅找到 {len(deduplicated_news)} 条匹配的新闻"

    return result
```

**适用场景**：
- 数据去重导致返回数量减少（如 `analyze_sentiment`）
- 相似度过滤导致返回数量减少（如 `find_similar_news`、`search_news` fuzzy模式）
- 数据可用性限制（如指定日期没有足够的新闻）

**标准元数据字段**：
- `total_found`: 匹配到的总数（去重/过滤前）
- `returned_count`: 实际返回数量
- `requested_limit`: 用户请求的数量
- `note`: 可选的说明文字（解释数量差异原因）

---

## 性能优化

### 1. 缓存机制

**实现位置**: `mcp_server/services/cache_service.py`

```python
class CacheService:
    def __init__(self):
        self._cache = {}
        self._timestamps = {}

    def get(self, key: str) -> Optional[Any]:
        """获取缓存"""
        if key in self._cache:
            # 检查是否过期
            if time.time() - self._timestamps[key] < self._ttl:
                return self._cache[key]
        return None

    def set(self, key: str, value: Any, ttl: int = 1800):
        """设置缓存"""
        self._cache[key] = value
        self._timestamps[key] = time.time()
```

**缓存策略:**
- 历史数据缓存 30 分钟
- 最新数据不缓存
- 自动过期清理

### 2. 数据访问优化

**批量读取:**
```python
# 一次性读取一天的所有数据
all_titles = read_all_titles_for_date(date)

# 然后在内存中处理
for platform_id, titles in all_titles.items():
    process_titles(titles)
```

**增量更新:**
```python
# 只读取增量数据
new_data = get_data_since(last_timestamp)
```

### 3. 内存优化

**限制返回数量:**
```python
# 按排名排序后截取
sorted_results = sorted(results, key=lambda x: x['rank'])
return sorted_results[:limit]
```

**使用生成器:**
```python
def iter_titles(date: datetime):
    """生成器迭代标题"""
    for file in get_files(date):
        for title in parse_file(file):
            yield title
```

### 4. 算法优化

**使用合适的数据结构:**
```python
# Counter 用于频率统计
from collections import Counter
keywords = Counter(word_list)

# defaultdict 用于分组
from collections import defaultdict
groups = defaultdict(list)

# set 用于去重和交集
unique_items = set(items)
common = set1 & set2
```

### 5. 并发处理

**异步编程:**
```python
async def fetch_multiple_dates(dates: List[datetime]):
    """异步获取多个日期的数据"""
    tasks = [fetch_date(date) for date in dates]
    results = await asyncio.gather(*tasks)
    return results
```

---

## 实现总结

### 完成的工作

✅ **核心实现**
- `mcp_server/tools/analytics.py` (1,900+ 行，增加2个统一方法)
- `mcp_server/tools/search_tools.py` (620+ 行，增加统一搜索方法)
- `mcp_server/tools/data_query.py` (保持稳定)
- `mcp_server/tools/system.py` (260+ 行，系统管理工具)
- `mcp_server/utils/date_parser.py` (新增日期范围解析功能)
- `mcp_server/server.py` 注册 MCP 工具和资源

✅ **传输测试**
- `tests/test_mcp_stdio.py` 和 `tests/test_mcp_http.py` 覆盖两种启动模式，运行方式见[测试](#测试)。

✅ **文档**
- `MCP_USER_GUIDE.md` - 用户使用指南
- `MCP_DEVELOPER_GUIDE.md` - 开发者文档

✅ **工具优化**
- **Phase 1**: 5个搜索工具 → 1个统一工具（search_news）
- **Phase 2**: 4个趋势工具 → 1个统一工具（analyze_topic_trend）
- **Phase 3**: 3个洞察工具 → 1个统一工具（analyze_data_insights）

### 工具和资源

当前提供 31 个工具和 5 个资源。升级依赖后，用客户端的 `tools/list` 和 `resources/list` 核对，并调用 `get_current_config` 验证工具可用。

### 技术亮点

1. **统一工具模式**
   - 3个统一工具替代了12个独立工具
   - mode参数路由到不同实现
   - 保持向后兼容的内部方法
   - 大幅降低学习曲线

2. **轻量级实现**
   - 不依赖大型深度学习模型
   - 使用高效的算法和数据结构
   - 适合实时分析场景

3. **完善的错误处理**
   - 统一的错误体系（MCPError）
   - 友好的错误提示和建议
   - 完整的参数验证

4. **详细的文档**
   - 每个工具都有使用示例
   - 清晰的用户询问示例
   - 完整的 API 文档

5. **高性能**
   - 智能缓存机制
   - 批量数据处理
   - 内存优化

### 未来优化方向

**短期优化:**
1. 添加数据可视化图表
2. 优化情感分析准确度
3. 添加更多预测算法
4. 扩展实体识别能力

**长期规划:**
1. 添加实时流式分析
2. 支持多语言分析
3. 添加知识图谱构建
4. 增强关键词提取算法

### 已知限制

1. **情感分析**: 基于关键词匹配，准确度中等
2. **话题预测**: 基于历史趋势分析，无法预测突发事件
3. **实体识别**: 使用字符串匹配
4. **数据来源**: 仅基于标题数据，无正文分析

---

## 贡献指南

### 提交代码

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 代码规范

- 遵循 PEP 8
- 添加类型注解
- 编写单元测试
- 更新文档

### 测试要求

所有 PR 必须：
- 通过所有现有测试
- 添加新功能的测试
- 保持测试覆盖率 > 90%

---

## 参考资料

### MCP 相关
- [MCP 官方文档](https://modelcontextprotocol.io)
- [FastMCP 文档](https://gofastmcp.com)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

### Python 开发
- [Python 类型注解](https://docs.python.org/3/library/typing.html)
- [Asyncio 文档](https://docs.python.org/3/library/asyncio.html)
- [PEP 8 风格指南](https://pep8.org/)

### AI与自然语言处理
- [Anthropic Claude API](https://docs.anthropic.com/)
- [OpenAI API](https://platform.openai.com/docs/)

---

## 许可证

与主项目保持一致。

---

## 联系方式

- **项目主页**: 请参考你的代码托管平台
- **问题反馈**: 请在你的项目仓库中创建 issue
- **讨论区**: 请在你的项目仓库中开启 discussions

---

服务版本见 [version_mcp](../version_mcp)，依赖版本见 [uv.lock](../uv.lock)。
