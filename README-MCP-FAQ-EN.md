<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | [繁體中文](README-MCP-FAQ-ZH-TW.md) | English | [한국어](README-MCP-FAQ-KO.md) | [日本語](README-MCP-FAQ-JA.md) | [Türkçe](README-MCP-FAQ-TR.md) | [Русский](README-MCP-FAQ-RU.md) | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP FAQ

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · 31 tools · 5 resources · [Client setup and remote access](README-EN.md#mcp-clients)
<!-- sync:mcp-faq-version:end -->

## First connection

1. Run `uv sync --locked` in the project root. For stdio, have the client start `uv run trendradar-mcp --transport stdio` there. If it starts in another directory, use the absolute path in the README example.
2. For Streamable HTTP, start `uv run trendradar-mcp --transport http` and connect to `http://127.0.0.1:3333/mcp`. An empty `MCP_HTTP_TOKEN` disables authentication. After setting it, restart the server and send `Authorization: Bearer <token>` on every request. For remote access, follow the HTTPS proxy instructions and verify that requests without a token return `401`, or use an SSH tunnel. The token does not affect stdio.
3. Try “Which dates are available locally? Use `search_news` to find five AI headlines from January 1, 2026 with links.” The repository includes hotlist and RSS samples from 2025-12-30 through 2026-01-04. Enter the prompts in chat. The function-style examples show the corresponding MCP tools and arguments.

---

## 📋 Tools Overview

| Category | Tool Name | Description |
|:--------:|-----------|-------------|
| **Date** | [`resolve_date_range`](#resolve_date_range) | Parse "this week", "last 7 days" to standard dates |
| **Query** | [`get_latest_news`](#get_latest_news) | Read today's locally stored hotlists |
| | [`get_news_by_date`](#get_news_by_date) | Read archived news for one day |
| | [`get_trending_topics`](#get_trending_topics) | Get trending topics statistics (auto-extract supported) |
| **RSS** | [`get_latest_rss`](#get_latest_rss) | Get latest RSS subscription content |
| | [`search_rss`](#search_rss) | Search keywords in RSS data |
| | [`get_rss_feeds_status`](#get_rss_feeds_status) | Check RSS archive dates and today's feed counts |
| [Web search](#web) | [`get_web_search_status`](#get_web_search_status) | Check topics, archive dates and today's counts |
| | [`get_latest_web_search`](#get_latest_web_search) | Read stored web search results |
| | [`search_web_history`](#search_web_history) | Search the local web archive by keyword |
| | [`live_web_search`](#live_web_search) | Run a live provider search that may incur charges |
| **Search** | [`search_news`](#search_news) | Unified search (keyword/fuzzy/entity, RSS optional) |
| | [`find_related_news`](#find_related_news) | Find news similar to a given title |
| **Analysis** | [`analyze_topic_trend`](#analyze_topic_trend) | Topic trend analysis (hotness/lifecycle/viral/predict) |
| | [`analyze_data_insights`](#analyze_data_insights) | Data insights (platform compare/activity/co-occurrence) |
| | [`analyze_sentiment`](#analyze_sentiment) | Prepare deduplicated headlines and a prompt for the client model |
| | [`aggregate_news`](#aggregate_news) | Cross-platform news aggregation & dedup |
| | [`compare_periods`](#compare_periods) | Period comparison (week-over-week/month-over-month) |
| | [`generate_summary_report`](#generate_summary_report) | Generate daily/weekly summary reports |
| **System** | [`get_current_config`](#get_current_config) | Get current system configuration |
| | [`get_system_status`](#get_system_status) | Get system running status |
| | [`check_version`](#check_version) | Check version updates (TrendRadar + MCP Server) |
| | [`trigger_crawl`](#trigger_crawl) | Fetch hotlists and attempt to save them to SQLite |
| **Storage** | [`sync_from_remote`](#sync_from_remote) | Pull data from remote storage to local |
| | [`get_storage_status`](#get_storage_status) | Get storage config and status |
| | [`list_available_dates`](#list_available_dates) | List available dates (local/remote) |
| **Article** | [`read_article`](#read_article) | Read single article content (Markdown format) |
| | [`read_articles_batch`](#read_articles_batch) | Batch read multiple articles (max 5) |
| **Notification** | [`get_notification_channels`](#get_notification_channels) | Get all configured notification channels and their status |
| | [`get_channel_format_guide`](#get_channel_format_guide) | Check supported formatting and limits by channel |
| | [`send_notification`](#send_notification) | Send messages to configured notification channels (auto format conversion) |

<a id="resources"></a>

## Resources

If your client hides resources or v5.0.0 returns an empty platform or keyword list, use the tools in the last column to check.

| URI | Contents | Related tool |
| --- | --- | --- |
| `config://platforms` | Enabled platform IDs | `get_current_config(section="crawler")` |
| `config://rss-feeds` | Today's RSS feed counts | `get_rss_feeds_status()` |
| `data://available-dates` | Local archive dates | `list_available_dates(source="local")` |
| `config://keywords` | Keyword groups | `get_current_config(section="keywords")` |
| `config://search-queries` | Configured web search topics | `get_web_search_status()` |

## ⚙️ Query defaults

Most hotlist queries default to 50 items. Ask for links with `include_url=True`. RSS and web archives include links by default. Use `include_summary=True` for longer summaries. Time windows vary by tool. For a range, resolve the dates with Q18 and check archive coverage with Q17.

Local archive queries require no model key on the MCP server. Select a model that supports tool calls in your client. Configure client model credentials, MCP HTTP authentication and web search credentials separately.

## 💰 AI Models

For example, you can use SiliconFlow in [Cherry Studio (Chinese guide)](README-Cherry-Studio.md). Register [directly](https://cloud.siliconflow.cn) or [by invitation](https://cloud.siliconflow.cn/i/fqnyVaIU). The referrer may also receive a bonus. Check the provider for current terms.

### 🚀 Quick Start

#### 1️⃣ Register and Get API Key

1. Complete registration using the link above
2. Visit [API Key Management Page](https://cloud.siliconflow.cn/me/account/ak)
3. Click "Create New API Key"
4. Copy the generated key (please keep it safe)

#### 2️⃣ Configure in Cherry Studio

1. Open **Cherry Studio**
2. Go to "Model Service" settings
3. Find "SiliconFlow"
4. Paste the copied key into the **[API Key]** input box
5. Ensure the checkbox in the top right corner shows **green** when enabled ✅

Start with a small query and review [your usage](https://cloud.siliconflow.cn/me/bills).

---

## Basic Queries

<a id="get_latest_news"></a>

### Q1: How to view the latest news?

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

**You can ask like this:**

- "Show me the latest news"
- "Query today's trending news"
- "Get the latest 10 news from Zhihu and Weibo"
- "View latest news, need links included"

**Tool return behavior:**

- By default, this reads up to 50 items from today’s local archive across all platforms. If there is no data for today, choose an archive date as in Q2.
- Does not include URL links by default (saves tokens)

**AI display behavior (Important):**

- ⚠️ **AI usually auto-summarizes**, only showing partial news (like TOP 10-20 items)
- ✅ If you want to see all 50 items, need to explicitly request: "show all news" or "list all 50 items completely"
- 💡 This is the AI model's natural behavior, not a tool limitation

**Can be adjusted:**

- Specify platform: like "only Zhihu"
- Adjust quantity: like "return top 20"
- Include links: like "need links"
- **Request full display**: like "show all, don't summarize"

---

<a id="get_news_by_date"></a>

### Q2: How to query news from a specific date?

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

Choose today or a date no more than 365 days ago. Check availability with Q17. For older archives, use the keyword search in Q4.

**You can ask like this:**

- "Query yesterday's news"
- "Check Zhihu news from 3 days ago"
- "What news was there on 2026-12-01"
- "News from last Monday"
- "Show me five headlines from yesterday with links"

**Supported date formats:**

- Relative dates: today, yesterday, day before yesterday, 3 days ago
- Days of week: last Monday, this Wednesday
- Absolute dates: 2026-12-01

**Tool return behavior:**

- Automatically queries today when date not specified (saves tokens)
- Returns up to 50 items by default. When passed a range, this tool reads only the `start` day. Use `search_news` for multi-day searches or query each date separately.
- Does not include URL links by default

**AI display behavior (Important):**

- ⚠️ **AI usually auto-summarizes**, only showing partial news (like TOP 10-20 items)
- ✅ If you want to see all, need to explicitly request: "show all news, don't summarize"

---

<a id="get_trending_topics"></a>

### Q3: How to view trending topic statistics?

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

**You can ask like this:**

- "How many times did my followed words appear today" (using preset keywords)
- "Automatically analyze what hot topics are in today's news" (auto extract)
- "See what are the hottest words in the news" (auto extract)

**Two extraction modes:**

| Mode | Description | Example Question |
|------|------|---------|
| **Preset keywords** | Count preset followed words (based on config file, default) | "How many times did my followed words appear" |
| **Auto extract** | Auto-extract high-frequency words from news titles (no preset needed) | "Auto-analyze hot topics" |

The defaults are `top_n=10` and `extract_mode="keywords"`, using `config/frequency_words.txt`. In v5.0.0 both `current` and `daily` process the same stored data for today.

---

## Search and Retrieval

<a id="search_news"></a>

### Q4: How to search for news containing specific keywords?

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

**You can ask like this:**

- "Search for news containing 'artificial intelligence'"
- "Find reports about 'Tesla price cut'"
- "Search for news about Musk, return top 20"
- "Find news about 'iPhone 16' in the last 7 days"
- "Find news about 'Tesla' from January 1 to 7, 2025"
- "Find the link to the news 'iPhone 16 release'"

**Tool return behavior:**

- `search_mode` supports `keyword` (default), `fuzzy` (default `threshold=0.6`) and `entity`.
- Without a date, this searches the most recent day in the local hotlist archive.
- `sort_by` accepts `relevance` (default), `weight` and `date`.
- Returns up to 50 hotlist items by default.
- Does not include URL links by default

**AI display behavior (Important):**

- ⚠️ **AI usually auto-summarizes**, only showing partial search results
- ✅ If you want to see all, need to explicitly request: "show all search results"

**Can be adjusted:**

- Specify time range:
  - Relative way: "search last week" (AI automatically calculates dates)
  - Absolute dates: "search from January 1 to 7, 2025"
- Specify platform: like "only search Zhihu"
- Adjust sorting: like "sort by weight"
- Include links: like "need links"

---

## RSS Feed Queries

<a id="get_latest_rss"></a>

### Q4.1: How to view latest RSS feed content?

`get_latest_rss(days=3, limit=20, include_summary=True)`

**You can ask like this:**

- "Show me the latest RSS feed content"
- "Get the latest articles from Hacker News"
- "View latest 20 items from all RSS feeds"
- "Get RSS feeds, need to include summaries"
- "Show me RSS content from the last week" (multi-day query support)
- "Get Hacker News articles from last 7 days"

**Tool return behavior:**

- Returns today's RSS items by default (up to 50)
- Supports `days` parameter for multi-day queries (1-30 days)
- Does not include summaries by default (saves tokens)
- Sorted by publication time in descending order
- Auto-deduplication across dates (by URL)

**AI display behavior (Important):**

- ⚠️ **AI usually auto-summarizes**, only showing partial items
- ✅ If you want to see all, need to explicitly request: "show all RSS content"

**Can be adjusted:**

- Specify RSS feed: like "only Hacker News"
- Specify days: like "last 7 days", "past week"
- Adjust quantity: like "return top 20"
- Include summary: like "need summaries"

---

<a id="search_rss"></a>

### Q4.2: How to search content in RSS feeds?

`search_rss(keyword="Python", days=14, include_summary=True)`

**You can ask like this:**

- "Search for 'AI' related articles in RSS"
- "Search RSS content about 'machine learning' from last 7 days"
- "Search 'Python' in Hacker News"

**Tool return behavior:**

- Matches keywords in RSS titles or summaries
- Default searches last 7 days of data
- Tool returns up to 50 results

**Can be adjusted:**

- Specify RSS feed: like "only search Hacker News"
- Adjust days: like "search last 14 days"
- Include summary: like "need summaries"

---

<a id="get_rss_feeds_status"></a>

### Q4.3: How to view RSS feed status?

`get_rss_feeds_status()`

**You can ask like this:**

- "View RSS feed status"
- "How much data has RSS crawled"
- "Which RSS feeds have data"

**Return information:**

| Field | Description |
|-------|-------------|
| **Available dates** | List of dates with RSS data |
| **Total date count** | How many days of data total |
| **Today's feed stats** | Today's data statistics by RSS feed |
| **Generation time** | Status generation time |

---

### Q4.4: How to search both hot news and RSS content simultaneously?

`search_news(query="AI", include_rss=True, rss_limit=10)`

**You can ask like this:**

- "Search for 'AI' content, including RSS"
- "Find news about 'artificial intelligence', also search RSS subscriptions"
- "Search for 'Tesla', both hot news and RSS"

**Tool return behavior:**

- Hot news results and RSS results are **displayed separately**
- Hot news sorted by rank/relevance, RSS sorted by publish time
- RSS results do not affect hot news ranking display
- Default returns 50 hot news + 20 RSS items
- If there are no hotlist matches, the tool may return early. Try `search_rss` separately to check the feeds.

**Can be adjusted:**

- RSS count: like "return 10 RSS items"
- Only search hot news: don't say "including RSS" (default behavior)
- Only search RSS: say "only search in RSS"

---

<a id="web"></a>

## Web search

<a id="get_web_search_status"></a>

### Q4.5 · Which searches are configured and how many results did each collect today?

`get_web_search_status()`

Check the topics in `config/search_queries.txt`, today's counts and available archive dates. Use `get_current_config(section="web_search")` to check the provider and key status without revealing the key.

<a id="get_latest_web_search"></a>

### Q4.6 · Show ten saved results from the last three days with full summaries.

`get_latest_web_search(days=3, limit=10, include_summary=True)`

Reads `output/search/{date}.db` and deduplicates URLs across days. By default it returns up to 50 results for today with snippets. Filter by topic ID or name with `topics`.

<a id="search_web_history"></a>

### Q4.7 · Find ten results about Python in the last 14 days of archived web searches only.

`search_web_history(keyword="Python", days=14, limit=10)`

Matches titles, snippets and summaries. The default is up to 50 results over seven days. Both archive tools accept `days` (1–30), `limit` (1–500), `topics` and `include_summary` and require no search API calls.

<a id="live_web_search"></a>

### Q4.8 · Search python.org now for releases in the last 30 days. Show up to five with a score of at least 0.5.

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

The provider receives the query and may charge for it. Results are not automatically archived. `count` defaults to 10 (1–50), `freshness_days` to 7 (0–365, 0 removes the time filter). `min_score` accepts 0–1 and `min_authority` accepts −1 to 4 (−1 disables the filter). `need_content=True` requests page text.

> The default provider is DeepSeek. For `API_KEY_MISSING`, check that the MCP process receives `WEB_SEARCH_API_KEY` or `DEEPSEEK_API_KEY`. With a DeepSeek model, it can reuse `AI_API_KEY`. The supplied Compose file passes only `TZ` and `MCP_HTTP_TOKEN` to the MCP container. Map search, storage and notification variables separately to `trendradar-mcp`. Keep credentials on the server, out of chat and Git.

---

## Related stories

<a id="find_related_news"></a>

### Q5: How to find related news?

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

**You can ask like this:**

- "Find news similar to 'Tesla price cut'" (today)
- "Find news related to 'AI breakthrough' from yesterday" (history)
- "Search for historical reports about 'Tesla' from last week" (history)
- "See if there are reports similar to this news in the last 7 days" (history)

**Supported time ranges:**

| Method | Description | Example |
|--------|-------------|---------|
| Not specified | Only query today's data (default) | "Find similar news" |
| Preset values | yesterday, last week, last month | "Find related news from yesterday" |
| Date range | Specify start and end dates | "Find related reports from Jan 1 to 7" |

**Tool return behavior:**

- Similarity threshold 0.5 (adjustable)
- Tool returns up to 50 results
- Sorted by similarity
- Does not include URL links by default

**AI display behavior (Important):**

- ⚠️ **AI usually auto-summarizes**, only showing partial related news
- ✅ If you want to see all, need to explicitly request: "show all related news"

**Can be adjusted:**

- Specify time: like "find from last week"
- Adjust threshold: like "similarity above 0.3"
- Include links: say "need links"

---

## Trend Analysis

<a id="analyze_topic_trend"></a>

### Q6: How to analyze topic heat trends?

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

**You can ask like this:**

- "Analyze the heat trend of 'artificial intelligence' in the last week"
- "See if 'Tesla' topic is a flash in the pan or sustained hot topic"
- "Detect which topics suddenly went viral today"
- "Predict potential hot topics coming up"
- "Analyze the lifecycle of 'Bitcoin' in December 2024"

**Four analysis modes:**

| Mode | Description | Example Question |
|------|------|---------|
| **Heat trend** | Track topic heat changes | "Analyze 'AI' heat trend" |
| **Lifecycle** | Complete cycle from emergence to disappearance | "See if 'XX' is a flash in the pan or sustained hot topic" |
| **Anomaly detection** | Identify suddenly viral topics | "What topics suddenly went viral today" |
| **Prediction** | Predict future hot topics | "Predict upcoming hot topics" |

**Tool return behavior:**

- `trend` and `lifecycle` default to the last seven days. `trend` supports daily granularity only.
- `viral` and `predict` require a `topic` argument but scan topics globally. Treat predictions as estimates.

---

## Data Insights

<a id="analyze_data_insights"></a>

### Q7: How to compare different platforms' attention to topics?

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

**You can ask like this:**

- "Compare different platforms' attention to 'artificial intelligence' topic"
- "See which platform updates most frequently"
- "Analyze which keywords often appear together"

**Three insight modes:**

| Mode | Function | Example Question |
| -------------- | ---------------- | -------------------------- |
| **Platform Compare** | Compare platform attention | "Compare platforms' attention to 'AI'" |
| **Activity Stats** | Count platform posting frequency | "See which platform updates most frequently" |
| **Keyword Co-occurrence** | Analyze keyword associations | "Which keywords often appear together" |

**Tool return behavior:**

- Default uses platform compare mode
- Analyzes today's data
- Keyword co-occurrence minimum frequency 3 times
- Other values of `insight_type` are `platform_activity` and `keyword_cooccur`. The latter defaults to 20 results.

---

## Sentiment Analysis

<a id="analyze_sentiment"></a>

### Q8: How to analyze news sentiment?

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

**You can ask like this:**

- "Analyze today's news sentiment"
- "See if 'Tesla' related news is positive or negative"
- "Analyze different platforms' sentiment towards 'artificial intelligence'"
- "See the sentiment of 'Bitcoin' within a week, choose the top 20 most important"

**Tool return behavior:**

- Default analyzes today's data
- Tool returns up to 50 news items
- Sorted by weight (prioritizing important news)
- Does not include URL links by default

**AI display behavior (Important):**

- ⚠️ This tool returns **AI prompts**, not direct sentiment analysis results
- AI generates sentiment analysis reports based on prompts
- Usually displays sentiment distribution, key findings, and representative news

**Can be adjusted:**

- Specify topic: like "about 'Tesla'"
- Specify time: like "last week"
- Adjust quantity: like "return top 20"

---

<a id="aggregate_news"></a>

### Q9: How to get deduplicated cross-platform news?

`aggregate_news(similarity_threshold=0.8, limit=20)`

**You can ask like this:**

- "Help me aggregate today's news, remove duplicates"
- "See which news is reported on multiple platforms"
- "Show me deduplicated hotspot news"
- "Which news are cross-platform hot topics"

**Tool functionality:**

- Automatically identifies the same event reported by different platforms
- Merges similar news into one aggregated news item
- Shows platform coverage for each news item
- Calculates comprehensive heat weight

**Return information:**

| Field | Description |
|-------|-------------|
| **Representative title** | Representative title of this news group |
| **Covered platforms** | Which platforms reported this news |
| **Platform count** | How many platforms covered |
| **Is cross-platform** | Whether it's a cross-platform hot topic |
| **Best rank** | Best ranking across platforms |
| **Comprehensive weight** | Comprehensive heat score |
| **Platform sources** | Detailed info from each platform |

**Can be adjusted:**

- Specify time: like "from last week"
- Adjust similarity threshold: like "stricter matching" or "looser matching"
- Specify platform: like "only Zhihu and Weibo"

---

<a id="generate_summary_report"></a>

### Q10: How to generate daily or weekly hotspot summaries?

`generate_summary_report(report_type="weekly")`

**You can ask like this:**

- "Generate today's news summary report"
- "Give me a weekly hotspot summary"
- "Generate news analysis report for the past 7 days"

**Report types:**

- Daily summary: Summarizes the day's hotspot news
- Weekly summaries cover today and the six preceding days by default. Supply `date_range` for a custom period.

---

<a id="compare_periods"></a>

### Q11: How to compare hotspot changes across different periods?

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

**You can ask like this:**

- "Compare this week and last week's hotspot changes"
- "See what's different between this month and last month"
- "Analyze 'artificial intelligence' heat difference in two periods"
- "Compare platform activity changes"

**Three comparison modes:**

| Mode | Description | Use Case |
|------|-------------|----------|
| **Overview** | News count change, keyword change, TOP news comparison | Quick understanding of overall changes |
| **Topic shift** | Rising topics, falling topics, newly appeared topics | Analyze hotspot migration |
| **Platform activity** | News count change by platform | Understand platform dynamics |

Use `period1` as the baseline. Choose `overview`, `topic_shift` or `platform_activity` for `compare_type`. Here, `last_week` and `last_month` mean the 7 or 30 days ending yesterday. For calendar weeks or months, resolve each period with Q18 and pass the resulting `date_range` objects to `period1` and `period2`.

---

## System Management

<a id="get_current_config"></a>

### Q12: How to view system configuration?

`get_current_config(section="web_search")`

**You can ask like this:**

- "View current system configuration"
- "Display configuration file content"
- "What platforms are available?"
- "What's the current weight configuration?"

`section` defaults to `all`. Use `crawler` for platform IDs and crawler settings, `push` for notifications, `keywords` for keyword groups, `weights` for ranking weights or `web_search` for search settings and key status.

---

<a id="get_system_status"></a>

### Q13: How to check system running status?

`get_system_status()`

**You can ask like this:**

- "Check system status"
- "Is the system running normally?"
- "What are the earliest and latest hotlist dates?"
- "How much space does the output directory use?"

**Return information:**

- System version and status
- Earliest and latest hotlist dates
- Output directory size and cache statistics
- Health check results

---

<a id="check_version"></a>

### Q13.1: How to check for version updates?

`check_version()`

**You can ask like this:**

- "Check for version updates"
- "Is there a new version?"
- "Is the current version up to date?"

**Return information:**

Will check both components' versions simultaneously:

| Component | Description |
|-----------|-------------|
| **TrendRadar** | Core crawler and analysis engine |
| **MCP Server** | AI conversation tool service |

For each component, you'll get:
- Currently installed version
- Latest available version
- Whether an update is needed
- Update recommendation

**Can be adjusted:**

- If GitHub access is slow, say "check version updates, use proxy http://127.0.0.1:10801"

---

<a id="trigger_crawl"></a>

### Q14: How to manually trigger a crawl task?

> Fetch Zhihu's hotlist now with links and save a snapshot.

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

This contacts the source. By default it fetches all enabled platforms with `include_url=False`. Both values of `save_to_local` attempt a local SQLite write. The default `False` skips the extra TXT snapshot and HTML report. For read-only queries, use `get_latest_news` or `get_news_by_date`.

---

## Storage Sync

<a id="sync_from_remote"></a>

### Q15: How to sync data from remote storage to local?

`sync_from_remote(days=7)`

**You can ask like this:**

- "Sync last 7 days data from remote"
- "Pull data from remote storage to local"
- "Sync last 30 days of news data"

**Use cases:**

- Crawler deployed in the cloud (e.g., GitHub Actions), data stored remotely (e.g., Cloudflare R2)
- MCP Server deployed locally, needs to pull data from remote for analysis

The default window is seven days. Existing databases are skipped. For matching hotlist dates, the server also tries to download `rss/{date}.db` and `search/{date}.db` when available. Check `synced_dates`, `synced_rss_dates`, `synced_search_dates`, `skipped_dates` and `failed_dates` separately.

Configure `storage.remote` or set these variables for the MCP process.

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

---

<a id="get_storage_status"></a>

### Q16: How to view storage status?

`get_storage_status()`

**You can ask like this:**

- "View current storage status"
- "What's the storage configuration"
- "How much data is stored locally"
- "Is remote storage configured"

**Return information:**

| Category | Information |
|----------|-------------|
| **Local Storage** | Data directory, total size, date count, date range |
| **Remote Storage** | Whether configured, endpoint URL, bucket name, date count |
| **Pull Config** | Whether auto-pull enabled, pull days |

---

<a id="list_available_dates"></a>

### Q17: How to view available data dates?

`list_available_dates(source="local")`

**You can ask like this:**

- "What dates are available locally"
- "What dates are in remote storage"
- "Compare local and remote data dates"
- "Which dates only exist remotely"

**Three query modes:**

| Mode | Description | Example Question |
|------|-------------|------------------|
| **Local** | View local only | "What dates are available locally" |
| **Remote** | View remote only | "What dates are in remote" |
| **Compare** | Compare both (default) | "Compare local and remote data" |

`source` accepts `local`, `remote` and `both` (default). The `data.local` result also lists dates by `news`, `rss` and `search`.

**Return information (compare mode):**

- Dates only existing locally
- Dates only existing remotely (useful for deciding which dates to sync)
- Dates existing in both places

---

<a id="resolve_date_range"></a>

### Q18: How to parse natural language date expressions? (Recommended to use first)

`resolve_date_range(expression="last 7 days")`

**You can ask like this:**

- "Parse what days 'this week' is"
- "What date range does 'last 7 days' correspond to"
- "Last month's date range"
- "Help me convert 'last 30 days' to specific dates"

**Why is this tool needed?**

Users often use natural language like "this week", "last 7 days" to express dates, but different AI models calculating dates on their own will produce inconsistent results. This tool uses server-side precise time calculations to ensure all AI models get consistent date ranges.

**Supported date expressions:**

| Type | Chinese Expression | English Expression |
|------|---------|---------|
| Single Day | 今天、昨天 | today, yesterday |
| Week | 本周、上周 | this week, last week |
| Month | 本月、上月 | this month, last month |
| Last N Days | 最近7天、最近30天 | last 7 days, last 30 days |
| Dynamic | 最近N天 (any number) | last N days |

The current week runs from Monday to today on the server. The last N days include today. Pass the returned `date_range` object to the analysis tool, for example `{"start":"2025-12-30","end":"2026-01-04"}`.

---

## Article Content Reading

<a id="read_article"></a>

### Q19: How to read the full content of a news article?

> Read the full text at this public URL and identify the service used.

`read_article(url="https://example.com/", provider="auto", timeout=30)`

Replace the example URL with a public link from `search_news(include_url=True, query="AI")` or `live_web_search`. With `auto`, the server tries DeepSeek Fetch when a key is available and uses Jina Reader on failure or without a key. Select `deepseek` or `jina` to use only that service. Check `data.provider`, `data.content` (Markdown) and `data.content_length` (characters).

---

<a id="read_articles_batch"></a>

### Q20: How to batch read multiple articles?

> Use Jina to compare these articles and list any URLs that failed.

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

Only the first five URLs are processed. Check `summary.skipped` and each entry in `articles`. Both readers accept `provider` and `timeout` (30 seconds per request by default, range 10–60). Jina requests are spaced at least five seconds apart. URLs go to the reader service. Avoid private or signed links. Login requirements and paywalls may limit the text returned.

---

## Notification Push

<a id="get_notification_channels"></a>

### Q21: How to send notification messages via MCP?

> Which notification channels are configured? Do not send anything yet.

`get_notification_channels()`

Check the configuration status and sources of the nine channels below. Use `notification.channels` in `config/config.yaml` or environment variables. A local server can load the project’s `.env`. Verify the destination accounts before sending.

| Channel | Format | Environment variables |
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

### Q21.1 · What formatting does Telegram support? Prepare a draft first.

`get_channel_format_guide(channel="telegram")`

Omit `channel` for all formats, limits and drafting tips. This step sends no messages.

<a id="send_notification"></a>

### Q21.2 · After approval, send this message to Telegram only.

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**This sends a real message.** `message` accepts Markdown and `title` is optional. Omitting `channels` or passing an empty list targets **all configured channels**. The server converts formats and splits long messages by channel limits. Separate webhook URLs with `;` and pair Telegram tokens with chat IDs in order. Check each delivery status before retrying.

---

## 💡 Usage Tips

### 1. How to make AI display all data instead of auto-summarizing?

**Background**: Sometimes AI automatically summarizes data, only showing partial content, even if the tool returned complete 50 items of data.

**If AI still summarizes, you can**:

- **Method 1 - Explicit request**: "Please show all news, don't summarize"
- **Method 2 - Specify quantity**: "Show all 50 news items"
- **Method 3 - Question the behavior**: "Why only showed 15? I want to see all"
- **Method 4 - State upfront**: "Query today's news, fully display all results"

**Note**: AI may still adjust display method based on context.

### 2. How to combine multiple tools?

**Example: In-depth analysis of a topic**

1. Search first: "Search for news about 'artificial intelligence'"
2. Then analyze trends: "Analyze the heat trend of 'artificial intelligence'"
3. Finally sentiment analysis: "Analyze sentiment of 'artificial intelligence' news"

**Example: Track an event**

1. View latest: "Query today's news about 'iPhone'"
2. Find history: "Find historical news related to 'iPhone' from last week"
3. Find similar reports: "Find news similar to 'iPhone launch event'"

[↑ TrendRadar](README-EN.md) · [MCP Server](mcp_server/server.py)
