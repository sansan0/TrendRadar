<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | 繁體中文 | [English](README-MCP-FAQ-EN.md) | [한국어](README-MCP-FAQ-KO.md) | [日本語](README-MCP-FAQ-JA.md) | [Türkçe](README-MCP-FAQ-TR.md) | [Русский](README-MCP-FAQ-RU.md) | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP 工具使用問答

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · 31 個工具 · 5 個資源 · [用戶端設定與遠端連線](README-ZH-TW.md#mcp-clients) · [官方 MCP 文件](https://trendradar.sandev.cc/zh-tw/docs/mcp-guide/)
<!-- sync:mcp-faq-version:end -->

## 首次連線

1. 在專案根目錄執行 `uv sync --locked`。本機 `stdio` 模式請讓用戶端於該目錄啟動 `uv run trendradar-mcp --transport stdio`；若由其他工作目錄啟動，請依主 README 範例指定絕對路徑。
2. Streamable HTTP 模式請先執行 `uv run trendradar-mcp --transport http`，再讓用戶端連線至 `http://127.0.0.1:3333/mcp`。`MCP_HTTP_TOKEN` 為空時停用驗證；設定後請重啟伺服器並在每次請求附上 `Authorization: Bearer <token>`。遠端連線請架設 HTTPS 反向代理並確認未帶權杖時回傳 `401`，或改用 SSH 通道。此權杖不影響 stdio。
3. 先試著提問：「本機有哪些日期的資料？用 `search_news` 找出 2026 年 1 月 1 日提到 AI 的 5 則熱榜新聞並附上連結。」儲存庫內建 2025-12-30 至 2026-01-04 的熱榜與 RSS 範例資料。直接於對話框輸入提問即可；下方函式寫法用以說明用戶端呼叫的 MCP 工具與參數。

請於用戶端選擇支援工具呼叫（Tool Calling）的任意 AI 模型（如 Claude、OpenAI、Gemini、DeepSeek、Ollama 或 SiliconFlow）。查詢本機資料時，MCP 伺服器本身不需要模型 API 金鑰。更多範例與用戶端設定模板請參閱 [官方 MCP 文件](https://trendradar.sandev.cc/zh-tw/docs/mcp-guide/) 或 [詳細版英文 FAQ](README-MCP-FAQ-EN.md)。

## 工具總覽

| 分類 | 工具名稱 | 提問範例 |
| --- | --- | --- |
| [熱榜新聞](#news) | [`get_latest_news`](#get_latest_news) | 顯示今日 Zhihu 與 Weibo 收集到的 10 則新聞，並附上連結。 |
| [熱榜新聞](#news) | [`get_news_by_date`](#get_news_by_date) | 顯示昨日的 5 則新聞並附上連結。 |
| [熱榜新聞](#news) | [`get_trending_topics`](#get_trending_topics) | 從今日新聞標題中自動擷取最常出現的 20 個詞彙。 |
| [熱榜新聞](#news) | [`search_news`](#search_news) | 搜尋範例日期區間內關於 AI 的新聞，依權重排序並附上連結。 |
| [RSS 訂閱](#rss) | [`get_latest_rss`](#get_latest_rss) | 顯示最近 3 天的 20 筆 RSS 項目並附帶摘要。 |
| [RSS 訂閱](#rss) | [`search_rss`](#search_rss) | 在最近 14 天的 RSS 資料中搜尋 Python。 |
| [RSS 訂閱](#rss) | [`get_rss_feeds_status`](#get_rss_feeds_status) | 今天每個 RSS 訂閱源分別抓取了幾筆內容？ |
| [聯網搜尋](#web) | [`get_web_search_status`](#get_web_search_status) | 目前設定了哪些搜尋主題？今天各主題有多少筆結果？ |
| [聯網搜尋](#web) | [`get_latest_web_search`](#get_latest_web_search) | 顯示最近 3 天已儲存的 10 筆聯網搜尋結果並附詳細摘要。 |
| [聯網搜尋](#web) | [`search_web_history`](#search_web_history) | 僅在最近 14 天的聯網搜尋歷史中搜尋 Python，顯示 10 筆結果。 |
| [聯網搜尋](#web) | [`live_web_search`](#live_web_search) | 立即在 python.org 搜尋近 30 天的發布消息，回傳評分 0.5 以上的前 5 筆。 |
| [新聞檢索](#search) | [`find_related_news`](#find_related_news) | 找出今天與「OpenAI」相似的新聞標題並附上連結。 |
| [分析與報告](#analysis) | [`analyze_topic_trend`](#analyze_topic_trend) | 過去 7 天市場對 AI 的關注度變化趨勢如何？ |
| [分析與報告](#analysis) | [`analyze_data_insights`](#analyze_data_insights) | 比較不同平台對 AI 話題的關注差異。 |
| [分析與報告](#analysis) | [`analyze_sentiment`](#analyze_sentiment) | 評估今天權重前 20 則 AI 新聞的輿情傾向並附上佐證連結。 |
| [分析與報告](#analysis) | [`aggregate_news`](#aggregate_news) | 將跨平台相似新聞整併為 20 個事件分組。 |
| [分析與報告](#analysis) | [`generate_summary_report`](#generate_summary_report) | 產生最近 7 天的 Markdown 摘要週報。 |
| [分析與報告](#analysis) | [`compare_periods`](#compare_periods) | 與昨天相比，今天有哪些新興主題，哪些熱度消退？ |
| [系統管理](#system) | [`get_current_config`](#get_current_config) | 檢查聯網搜尋設定並確認是否已填入 API 金鑰。 |
| [系統管理](#system) | [`get_system_status`](#get_system_status) | 檢查伺服器狀態與資料統計摘要。 |
| [系統管理](#system) | [`check_version`](#check_version) | 檢查 TrendRadar 與 MCP 伺服器是否有新版本。 |
| [系統管理](#system) | [`trigger_crawl`](#trigger_crawl) | 立即抓取 Zhihu 熱榜、顯示連結並保存本機快照。 |
| [儲存與日期](#storage) | [`sync_from_remote`](#sync_from_remote) | 從遠端儲存補齊最近 7 天缺少的本機資料。 |
| [儲存與日期](#storage) | [`get_storage_status`](#get_storage_status) | 查看本機檔案庫佔用空間與遠端儲存設定狀態。 |
| [儲存與日期](#storage) | [`list_available_dates`](#list_available_dates) | 本機目前有哪些日期的資料？ |
| [儲存與日期](#storage) | [`resolve_date_range`](#resolve_date_range) | 依伺服器時間換算最近 7 天的標準日期區間。 |
| [文章閱讀](#articles) | [`read_article`](#read_article) | 讀取這個公開網址的文章全文，並說明使用的抓取服務。 |
| [文章閱讀](#articles) | [`read_articles_batch`](#read_articles_batch) | 使用 Jina 批次讀取並比較這些文章，列出失敗的網址。 |
| [發送通知](#notify) | [`get_notification_channels`](#get_notification_channels) | 目前設定了哪些通知管道？先不要發送任何訊息。 |
| [發送通知](#notify) | [`get_channel_format_guide`](#get_channel_format_guide) | 檢查 Telegram 的格式規範並先草擬一則訊息。 |
| [發送通知](#notify) | [`send_notification`](#send_notification) | 確認內容後，僅將這則訊息發送至 Telegram。 |

<a id="resources"></a>

## 可用資源

若用戶端不顯示 MCP 資源，或在 v5.0.0 下平台／關鍵字清單為空，請改用右欄對應工具查詢。

| URI | 內容 | 替代工具 |
| --- | --- | --- |
| `config://platforms` | 啟用中的平台 ID | `get_current_config(section="crawler")` |
| `config://rss-feeds` | 今日各 RSS 訂閱源筆數 | `get_rss_feeds_status()` |
| `data://available-dates` | 已有本機資料的日期 | `list_available_dates(source="local")` |
| `config://keywords` | 關鍵字分組清單 | `get_current_config(section="keywords")` |
| `config://search-queries` | 已設定的聯網搜尋主題 | `get_web_search_status()` |

<a id="news"></a>

## 熱榜新聞

<a id="get_latest_news"></a>

### Q1 · 顯示今日 Zhihu 與 Weibo 收集到的 10 則新聞，並附上連結。

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

讀取今日已儲存於本機的熱榜新聞。預設回傳所有平台最多 50 則且不含網址；加上 `include_url=True` 可帶出原連結。

<a id="get_news_by_date"></a>

### Q2 · 顯示昨日的 5 則新聞並附上連結。

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

支援今日與過去 365 天，可先用 Q17 確認已有日期；更早的紀錄請改用 Q4 的關鍵字檢索。

未提供日期時預設查今日。若 `date_range` 傳入區間，僅會讀取 `start` 當天；跨多日查詢請改用 `search_news` 或逐日呼叫。

<a id="get_trending_topics"></a>

### Q3 · 從今日新聞標題中自動擷取最常出現的 20 個詞彙。

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

預設為 `top_n=10` 並依 `config/frequency_words.txt` 執行 `extract_mode="keywords"`；`auto_extract` 則直接從標題抽詞。`current` 與 `daily` 目前皆統計當日資料。

<a id="search_news"></a>

### Q4 · 搜尋範例日期區間內關於 AI 的新聞，依權重排序並附上連結。

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

未指定日期時會查詢熱榜資料庫中最新一天。`search_mode` 支援 `keyword`、`fuzzy`（預設 `threshold=0.6`）與 `entity`；`sort_by` 支援 `relevance`（預設）、`weight` 與 `date`。

<a id="rss"></a>

## RSS 訂閱

<a id="get_latest_rss"></a>

### Q4.1 · 顯示最近 3 天的 20 筆 RSS 項目並附帶摘要。

`get_latest_rss(days=3, limit=20, include_summary=True)`

預設回傳今日最多 50 筆且不含摘要，會自動去除重複網址並依發布時間由新到舊排列。可用 `feeds` 指定訂閱源 ID。

<a id="search_rss"></a>

### Q4.2 · 在最近 14 天的 RSS 資料中搜尋 Python。

`search_rss(keyword="Python", days=14, include_summary=True)`

同時檢索標題與摘要，預設查近 7 天最多 50 筆。兩個 RSS 查詢工具的 `days` 皆允許 1 至 30 天。

<a id="get_rss_feeds_status"></a>

### Q4.3 · 今天每個 RSS 訂閱源分別抓取了幾筆內容？

`get_rss_feeds_status()`

`today_feeds` 顯示今日各訂閱源筆數，`available_dates` 與 `total_dates` 則列出 RSS 檔案庫的可用日期與天數。

### Q4.4 · 同時搜尋熱榜與 RSS 中的 AI 相關新聞，最多附加 10 筆 RSS 結果。

`search_news(query="AI", include_rss=True, rss_limit=10)`

預設回傳最多 50 筆熱榜結果，`include_rss=True` 通常會附加最多 20 筆 RSS 項目。若熱榜完全無結果時可能跳過 RSS 查詢，屆時請單獨呼叫 `search_rss`。

<a id="web"></a>

## 聯網搜尋

<a id="get_web_search_status"></a>

### Q4.5 · 目前設定了哪些搜尋主題？今天各主題有多少筆結果？

`get_web_search_status()`

列出 `config/search_queries.txt` 中的主題、今日命中筆數與歷史檔案日期。可用 `get_current_config(section="web_search")` 檢查搜尋供應商及金鑰是否已設定（金鑰值不會外洩）。

<a id="get_latest_web_search"></a>

### Q4.6 · 顯示最近 3 天已儲存的 10 筆聯網搜尋結果並附詳細摘要。

`get_latest_web_search(days=3, limit=10, include_summary=True)`

讀取 `output/search/{date}.db` 並跨日去除重複網址。預設回傳今日最多 50 筆簡短摘錄，可用 `topics` 依主題名稱或 ID 過濾。

<a id="search_web_history"></a>

### Q4.7 · 僅在最近 14 天的聯網搜尋歷史中搜尋 Python，顯示 10 筆結果。

`search_web_history(keyword="Python", days=14, limit=10)`

檢索標題、摘錄與摘要，預設為近 7 天最多 50 筆。兩項歷史查詢皆支援 `days`（1–30）、`limit`（1–500）、`topics` 與 `include_summary`，且不會消耗外部搜尋 API。

<a id="live_web_search"></a>

### Q4.8 · 立即在 python.org 搜尋近 30 天的發布消息，回傳評分 0.5 以上的前 5 筆。

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

此工具會即時向搜尋供應商發送請求，可能產生計費，且結果不會自動寫入本機檔案庫。`count` 預設 10（1–50），`freshness_days` 預設 7（0–365，0 表示不限時間），`min_score` 範圍 0–1，`min_authority` 範圍 -1–4（-1 關閉篩選），`need_content=True` 會額外要求頁面內文。

> 預設供應商為 DeepSeek。若出現 `API_KEY_MISSING`，請確認 MCP 程序已取得 `WEB_SEARCH_API_KEY` 或 `DEEPSEEK_API_KEY`（使用 DeepSeek 模型時可共用 `AI_API_KEY`）。預設 Compose 檔僅將 `TZ` 與 `MCP_HTTP_TOKEN` 傳給 MCP 容器；搜尋、儲存與通知環境變數需額外傳入 `trendradar-mcp`。切勿將金鑰貼入對話或提交至 Git。

<a id="search"></a>

## 新聞檢索

<a id="find_related_news"></a>

### Q5 · 找出今天與「OpenAI」相似的新聞標題並附上連結。

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

在 `reference_title` 填入完整標題可獲得更精準的相似度比對。預設查今日最多 50 筆；調高 `threshold`（0–1）會要求更嚴格的相似程度。

<a id="analysis"></a>

## 分析與報告

<a id="analyze_topic_trend"></a>

### Q6 · 過去 7 天市場對 AI 的關注度變化趨勢如何？

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

`trend` 預設以天為單位分析近 7 天，`lifecycle` 檢視主題生命週期。`viral` 與 `predict` 雖同樣需要 `topic` 參數，但會掃描所有話題以偵測突發與趨勢推估；預測結果僅供參考。

<a id="analyze_data_insights"></a>

### Q7 · 比較不同平台對 AI 話題的關注差異。

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

`platform_activity` 分析各平台活躍度，`keyword_cooccur` 統計關鍵字共現頻率（預設 `min_frequency=3`、`top_n=20`）。

<a id="analyze_sentiment"></a>

### Q8 · 評估今天權重前 20 則 AI 新聞的輿情傾向並附上佐證連結。

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

工具會回傳去重後的標題清單與 `ai_prompt`，由用戶端模型完成實際情感研判。預設依權重回傳最多 50 筆；建議請模型註明結論係基於標題分析。

<a id="aggregate_news"></a>

### Q9 · 將跨平台相似新聞整併為 20 個事件分組。

`aggregate_news(similarity_threshold=0.8, limit=20)`

回傳代表標題、涵蓋平台、最佳排名與權重。調高 `similarity_threshold`（預設 0.7）會只合併相似度更高的標題。

<a id="generate_summary_report"></a>

### Q10 · 產生最近 7 天的 Markdown 摘要週報。

`generate_summary_report(report_type="weekly")`

`daily` 涵蓋今日，`weekly` 涵蓋含今日在內的最近 7 天，亦可用 `date_range` 指定自訂區間。發送通知屬於獨立步驟。

<a id="compare_periods"></a>

### Q11 · 與昨天相比，今天有哪些新興主題，哪些熱度消退？

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

`period1` 為基準期間，支援 `overview`、`topic_shift` 與 `platform_activity`。此處 `last_week` 與 `last_month` 分別代表截至昨日的 7 天與 30 天；若要比較自然週／自然月，請先以 Q18 換算標準日期區間。

<a id="system"></a>

## 系統管理

<a id="get_current_config"></a>

### Q12 · 檢查聯網搜尋設定並確認是否已填入 API 金鑰。

`get_current_config(section="web_search")`

`section` 支援 `all`（預設）、`crawler`、`push`、`keywords`、`weights` 與 `web_search`。`crawler` 區段會列出啟用中的平台 ID。

<a id="get_system_status"></a>

### Q13 · 檢查伺服器狀態與資料統計摘要。

`get_system_status()`

可先檢查版本號與資料總覽；若缺少特定日期，請用 Q17 分別查看各類型資料日期。

<a id="check_version"></a>

### Q13.1 · 檢查 TrendRadar 與 MCP 伺服器是否有新版本。

`check_version()`

線上比對本機版本與最新發布版本，必要時可傳入 `proxy_url`。此工具僅檢查版本，不會自動安裝更新。

<a id="trigger_crawl"></a>

### Q14 · 立即抓取 Zhihu 熱榜、顯示連結並保存本機快照。

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

預設抓取所有啟用平台且 `include_url=False`。無論 `save_to_local` 為何，伺服器都會嘗試寫入本機 SQLite 資料庫；預設 `False` 僅省略額外的 TXT／HTML 檔案。純讀取既有資料請用 `get_latest_news` 或 `get_news_by_date`。

<a id="storage"></a>

## 儲存與日期

<a id="sync_from_remote"></a>

### Q15 · 從遠端儲存補齊最近 7 天缺少的本機資料。

`sync_from_remote(days=7)`

需先設定 `storage.remote` 或下列 S3 環境變數。預設檢查近 7 天，已存在的本機檔案不會被覆蓋，並會一併嘗試同步同日的 RSS 與搜尋資料庫。請檢查回傳的 `synced_dates`、`synced_rss_dates`、`synced_search_dates`、`skipped_dates` 與 `failed_dates`。

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

<a id="get_storage_status"></a>

### Q16 · 查看本機檔案庫佔用空間與遠端儲存設定狀態。

`get_storage_status()`

可確認本機路徑、可用日期數、儲存桶名稱與自動拉取天數設定。

<a id="list_available_dates"></a>

### Q17 · 本機目前有哪些日期的資料？

`list_available_dates(source="local")`

`source` 可設為 `local`、`remote` 或 `both`（預設）。請在 `data.local` 下分別確認 `news`、`rss` 與 `search` 日期；`both` 會標出兩端共有及單邊缺少的日期。

<a id="resolve_date_range"></a>

### Q18 · 依伺服器時間換算最近 7 天的標準日期區間。

`resolve_date_range(expression="last 7 days")`

直接以繁體中文提問即可，用戶端會傳入英文或中文表達式。`this week` 為本週一至今日，`last week` 為上週一至週日，`last N days` 包含今日。將回傳的 `start`／`end` 傳給後續分析工具即可。

<a id="articles"></a>

## 文章閱讀

<a id="read_article"></a>

### Q19 · 讀取這個公開網址的文章全文，並說明使用的抓取服務。

`read_article(url="https://example.com/", provider="auto", timeout=30)`

請將範例網址替換為 `search_news(query="AI", include_url=True)` 或 `live_web_search` 取得的公開連結。`auto` 模式在有金鑰時優先用 DeepSeek Fetch，無金鑰或失敗則退回 Jina Reader，亦可明確指定 `deepseek` 或 `jina`。回傳的 `data.provider`、`data.content` 與 `data.content_length` 分別為實際服務、Markdown 全文與字數。

<a id="read_articles_batch"></a>

### Q20 · 使用 Jina 批次讀取並比較這些文章，列出失敗的網址。

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

單次最多處理前 5 個網址；`summary.skipped` 顯示略過數量，`articles` 記錄各網址狀態。兩個閱讀工具皆支援 `provider` 與 `timeout`（每筆 10–60 秒，預設 30 秒）。Jina 請求間隔至少 5 秒；外部服務會收到網址，請勿傳入私密或含簽章的連結，登入牆與付費牆亦可能導致抓取受限。

<a id="notify"></a>

## 發送通知

<a id="get_notification_channels"></a>

### Q21 · 目前設定了哪些通知管道？先不要發送任何訊息。

`get_notification_channels()`

檢查九個主要管道的設定與來源。請使用 `config/config.yaml` 的 `notification.channels` 或對應環境變數；本機伺服器可自動載入專案根目錄的 `.env`。發送前請務必確認接收對象。

| 管道 | 格式 | 環境變數 |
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

### Q21.1 · 檢查 Telegram 的格式規範並先草擬一則訊息。

`get_channel_format_guide(channel="telegram")`

省略 `channel` 可取得全部管道的格式支援、字數限制與撰寫提示，此操作不會發送通知。

<a id="send_notification"></a>

### Q21.2 · 確認內容後，僅將這則訊息發送至 Telegram。

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**此呼叫會實際發送通知。** `message` 支援 Markdown，`title` 為選填。若省略 `channels` 或傳入空陣列，訊息將發送至 **所有已設定的管道**。伺服器會自動轉換格式並依各管道上限分批。多組 Webhook 請以 `;` 分隔，Telegram 權杖與聊天 ID 順序需一一對應。重試前請先確認各管道送達結果。

<a id="tips"></a>

## 實用技巧與疑難排解

- **AI 自動摘要或省略部分新聞時：** 請明確下達指令：「請依序完整列出工具回傳的所有項目，不要摘要或省略，並標明實際總筆數。」
- **查詢昨日或歷史資料回傳空白時：** 先執行 `list_available_dates(source="local")` 確認 `news` / `rss` / `search` 各自有哪些日期，或以 `sync_from_remote` 從遠端儲存補齊。
- **遇到 `401` 或連線失敗時：** HTTP 模式請確認伺服器正監聽 `127.0.0.1:3333/mcp`，且 `Authorization: Bearer <token>` 與 `MCP_HTTP_TOKEN` 一致；stdio 模式請確認用戶端工作目錄位於專案根目錄。詳見 [遠端安全連線指南](https://trendradar.sandev.cc/zh-tw/docs/mcp-remote/)。
- **多工具串接提問範例：** 「先用 `list_available_dates` 確認最近 7 天的可用日期，再用 `analyze_topic_trend` 分析 AI 話題熱度變化，接著用 `aggregate_news` 整併重複報導，最後整理一份重點簡報。」

[↑ TrendRadar](README-ZH-TW.md) · [官方 MCP 文件](https://trendradar.sandev.cc/zh-tw/docs/mcp-guide/) · [詳細版英文 FAQ](README-MCP-FAQ-EN.md) · [MCP Server](mcp_server/server.py)
