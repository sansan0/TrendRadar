<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | [繁體中文](README-MCP-FAQ-ZH-TW.md) | [English](README-MCP-FAQ-EN.md) | [한국어](README-MCP-FAQ-KO.md) | 日本語 | [Türkçe](README-MCP-FAQ-TR.md) | [Русский](README-MCP-FAQ-RU.md) | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP の使い方とよくある質問

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · ツール 31 件 · リソース 5 件 · [クライアント設定とリモート接続](README-JA.md#mcp-clients) · [公式 MCP ドキュメント](https://trendradar.sandev.cc/ja/docs/mcp-guide/)
<!-- sync:mcp-faq-version:end -->

## はじめての接続

1. プロジェクトのルートで `uv sync --locked` を実行します。ローカルのクライアントから同じディレクトリで `uv run trendradar-mcp --transport stdio` を起動します。作業ディレクトリが異なる場合は README の例に従って絶対パスを指定してください。
2. Streamable HTTP の場合は `uv run trendradar-mcp --transport http` で起動し、`http://127.0.0.1:3333/mcp` に接続します。`MCP_HTTP_TOKEN` が空なら認証は無効です。設定後は再起動し、毎回 `Authorization: Bearer <token>` を送信します。リモート接続には HTTPS リバースプロキシを設定してトークンなしで `401` が返ることを確認するか、SSH トンネルを利用します。stdio には影響しません。
3. まず「ローカルに何日分のデータがありますか。`search_news` で 2026 年 1 月 1 日の AI 関連ニュースを 5 件探し、リンクも付けてください」と聞いてみてください。リポジトリには 2025-12-30 から 2026-01-04 までのランキングと RSS のサンプルが含まれます。質問文はチャットに入力します。関数形式の例はクライアントが使う MCP ツール名と引数です。

クライアントではツール呼び出しに対応した任意の AI モデル（Claude、OpenAI、Gemini、DeepSeek、Ollama、SiliconFlow など）を選択できます。ローカルデータの照会に MCP サーバー側のモデル API キーは不要です。詳しいクライアント例は [公式 MCP ドキュメント](https://trendradar.sandev.cc/ja/docs/mcp-guide/) または [詳細版 FAQ (EN)](README-MCP-FAQ-EN.md) をご覧ください。

## ツール一覧

| 分類 | ツール | 質問例 |
| --- | --- | --- |
| [ニュースランキング](#news) | [`get_latest_news`](#get_latest_news) | Zhihu と Weibo で今日収集したニュースを 10 件、リンク付きで見せてください。 |
| [ニュースランキング](#news) | [`get_news_by_date`](#get_news_by_date) | 昨日のニュースを 5 件、リンク付きで見せてください。 |
| [ニュースランキング](#news) | [`get_trending_topics`](#get_trending_topics) | 今日の見出しから頻出語を 20 件抽出してください。 |
| [ニュースランキング](#news) | [`search_news`](#search_news) | サンプル期間中の AI 関連ニュースを重み順にリンク付きで見せてください。 |
| [RSS フィード](#rss) | [`get_latest_rss`](#get_latest_rss) | 過去 3 日の RSS 記事を 20 件、要約付きで見せてください。 |
| [RSS フィード](#rss) | [`search_rss`](#search_rss) | 過去 14 日の RSS から Python に言及した記事を探してください。 |
| [RSS フィード](#rss) | [`get_rss_feeds_status`](#get_rss_feeds_status) | 今日はフィードごとに何件取得しましたか？ |
| [ウェブ検索](#web) | [`get_web_search_status`](#get_web_search_status) | どんな検索トピックが設定され、今日はそれぞれ何件集まりましたか？ |
| [ウェブ検索](#web) | [`get_latest_web_search`](#get_latest_web_search) | 過去 3 日間に保存した検索結果を 10 件、長い要約付きで見せてください。 |
| [ウェブ検索](#web) | [`search_web_history`](#search_web_history) | 過去 14 日分の保存済みの検索結果だけを対象に、Python に関するものを 10 件探してください。 |
| [ウェブ検索](#web) | [`live_web_search`](#live_web_search) | 今すぐ python.org で過去 30 日間のリリースを検索し、スコア 0.5 以上のものを 5 件まで見せてください。 |
| [ニュース検索](#search) | [`find_related_news`](#find_related_news) | 今日の見出しで OpenAI に似たものをリンク付きで探してください。 |
| [分析とレポート](#analysis) | [`analyze_topic_trend`](#analyze_topic_trend) | 過去 7 日間で AI への関心はどう変わりましたか？ |
| [分析とレポート](#analysis) | [`analyze_data_insights`](#analyze_data_insights) | プラットフォームごとに AI への関心を比較してください。 |
| [分析とレポート](#analysis) | [`analyze_sentiment`](#analyze_sentiment) | 今日の AI 関連ニュース上位 20 件の論調を分析し、根拠のリンクを付けてください。 |
| [分析とレポート](#analysis) | [`aggregate_news`](#aggregate_news) | 複数のプラットフォームで似た記事をまとめて 20 件見せてください。 |
| [分析とレポート](#analysis) | [`generate_summary_report`](#generate_summary_report) | 過去 7 日間の主なニュースを Markdown でまとめてください。 |
| [分析とレポート](#analysis) | [`compare_periods`](#compare_periods) | 昨日と今日で、新たに注目された話題と関心が薄れた話題を比較してください。 |
| [システム管理](#system) | [`get_current_config`](#get_current_config) | ウェブ検索の設定とキーの登録状況を教えてください。 |
| [システム管理](#system) | [`get_system_status`](#get_system_status) | サーバーの状態と保存済みデータの統計を確認してください。 |
| [システム管理](#system) | [`check_version`](#check_version) | TrendRadar と MCP サーバーに更新はありますか？ |
| [システム管理](#system) | [`trigger_crawl`](#trigger_crawl) | 今すぐ Zhihu のランキングを取得し、リンク付きで表示してスナップショットも保存してください。 |
| [ストレージと日付](#storage) | [`sync_from_remote`](#sync_from_remote) | リモートから過去 7 日間の不足データを同期してください。 |
| [ストレージと日付](#storage) | [`get_storage_status`](#get_storage_status) | ローカルの容量とリモートストレージの設定を確認してください。 |
| [ストレージと日付](#storage) | [`list_available_dates`](#list_available_dates) | ローカルにはいつのデータがありますか？ |
| [ストレージと日付](#storage) | [`resolve_date_range`](#resolve_date_range) | サーバー時刻で直近 7 日間の日付を計算してください。 |
| [記事の本文を読む](#articles) | [`read_article`](#read_article) | この公開リンクの本文を読み、使ったサービスも教えてください。 |
| [記事の本文を読む](#articles) | [`read_articles_batch`](#read_articles_batch) | Jina で複数の記事を読み比べ、取得できなかったリンクも教えてください。 |
| [通知の送信](#notify) | [`get_notification_channels`](#get_notification_channels) | どの通知先が設定されていますか。まだ送信しないでください。 |
| [通知の送信](#notify) | [`get_channel_format_guide`](#get_channel_format_guide) | Telegram で使える書式を調べ、下書きを作ってください。 |
| [通知の送信](#notify) | [`send_notification`](#send_notification) | 内容を確認してから、このメッセージを Telegram だけに送ってください。 |

<a id="resources"></a>

## 読み取れるリソース

クライアントにリソースが表示されない場合や、v5.0.0 でプラットフォームやキーワードの一覧が空になる場合は、右欄のツールで確認してください。

| URI | 内容 | 対応するツール |
| --- | --- | --- |
| `config://platforms` | 有効なプラットフォーム ID | `get_current_config(section="crawler")` |
| `config://rss-feeds` | 本日の RSS フィード別件数 | `get_rss_feeds_status()` |
| `data://available-dates` | ローカルデータの日付 | `list_available_dates(source="local")` |
| `config://keywords` | キーワードグループ | `get_current_config(section="keywords")` |
| `config://search-queries` | 設定済みのウェブ検索トピック | `get_web_search_status()` |

<a id="news"></a>

## ニュースランキング

<a id="get_latest_news"></a>

### Q1 · Zhihu と Weibo で今日収集したニュースを 10 件、リンク付きで見せてください。

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

ローカルの本日のデータを読みます。既定では全プラットフォームから最大 50 件を返します。リンクが必要な場合は `include_url=True` を指定します。

<a id="get_news_by_date"></a>

### Q2 · 昨日のニュースを 5 件、リンク付きで見せてください。

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

本日から 365 日前までの日付を指定できます。Q17 で保存日を確認してください。それより古い記事には Q4 のキーワード検索を使えます。

既定は今日です。`date_range` に範囲を渡しても `start` の 1 日だけが対象です。複数日は `search_news` を使うか日ごとに取得します。

<a id="get_trending_topics"></a>

### Q3 · 今日の見出しから頻出語を 20 件抽出してください。

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

既定は `top_n=10`、`extract_mode="keywords"` で `config/frequency_words.txt` を参照します。`auto_extract` は見出しから抽出します。現行の `current` と `daily` は同じ当日データを集計します。

<a id="search_news"></a>

### Q4 · サンプル期間中の AI 関連ニュースを重み順にリンク付きで見せてください。

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

日付を省略すると保存済みの最新日を使います。`search_mode` は `keyword`、`fuzzy`（既定 `threshold=0.6`）、`entity` から選べます。`sort_by` は `relevance`（既定）、`weight`、`date` に対応します。

<a id="rss"></a>

## RSS フィード

<a id="get_latest_rss"></a>

### Q4.1 · 過去 3 日の RSS 記事を 20 件、要約付きで見せてください。

`get_latest_rss(days=3, limit=20, include_summary=True)`

既定は今日の最大 50 件で、要約は省略されます。URL の重複を除き公開日時の新しい順に並べます。`feeds` で購読先の ID を指定できます。

<a id="search_rss"></a>

### Q4.2 · 過去 14 日の RSS から Python に言及した記事を探してください。

`search_rss(keyword="Python", days=14, include_summary=True)`

タイトルと要約が対象です。既定は過去 7 日間で最大 50 件です。両方の RSS 検索で `days` に 1～30 日を指定できます。

<a id="get_rss_feeds_status"></a>

### Q4.3 · 今日はフィードごとに何件取得しましたか？

`get_rss_feeds_status()`

`today_feeds` は今日のフィード別件数、`available_dates` は RSS データのある日付、`total_dates` はその日数です。

### Q4.4 · ランキングと RSS の両方で AI を検索し、RSS は 10 件まで見せてください。

`search_news(query="AI", include_rss=True, rss_limit=10)`

既定はランキングのみ最大 50 件です。`include_rss=True` で RSS を既定で最大 20 件追加します。ランキングに一致する記事がないと RSS が省略されることがあるため、`search_rss` でも確認してください。

<a id="web"></a>

## ウェブ検索

<a id="get_web_search_status"></a>

### Q4.5 · どんな検索トピックが設定され、今日はそれぞれ何件集まりましたか？

`get_web_search_status()`

`config/search_queries.txt` のトピック、本日の件数、保存済みの日付を確認します。`get_current_config(section="web_search")` で検索サービスとキーの設定状況を確認できます。キー自体は表示されません。

<a id="get_latest_web_search"></a>

### Q4.6 · 過去 3 日間に保存した検索結果を 10 件、長い要約付きで見せてください。

`get_latest_web_search(days=3, limit=10, include_summary=True)`

`output/search/{date}.db` を読み込み、日をまたぐ URL の重複を除きます。既定では今日の分を短い抜粋付きで最大 50 件返します。`topics` でトピックの ID または名前を指定できます。

<a id="search_web_history"></a>

### Q4.7 · 過去 14 日分の保存済みの検索結果だけを対象に、Python に関するものを 10 件探してください。

`search_web_history(keyword="Python", days=14, limit=10)`

タイトル、抜粋、要約から検索します。既定は過去 7 日間で最大 50 件です。どちらのローカル検索も `days`（1～30）、`limit`（1～500）、`topics`、`include_summary` に対応し、検索 API を呼び出しません。

<a id="live_web_search"></a>

### Q4.8 · 今すぐ python.org で過去 30 日間のリリースを検索し、スコア 0.5 以上のものを 5 件まで見せてください。

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

検索語は外部サービスに送られ、料金が発生する場合があります。結果は自動保存されません。`count` は既定 10（1～50）、`freshness_days` は既定 7（0～365、0 は無制限）です。`min_score` は 0～1、`min_authority` は −1～4（−1 は制限なし）です。`need_content=True` で本文も要求できます。

> 既定の検索サービスは DeepSeek です。`API_KEY_MISSING` が出たら MCP プロセスの `WEB_SEARCH_API_KEY` または `DEEPSEEK_API_KEY` を確認してください。DeepSeek モデルなら `AI_API_KEY` も再利用できます。付属の Compose ファイルで MCP コンテナに渡るのは `TZ` と `MCP_HTTP_TOKEN` です。検索、ストレージ、通知の変数は `trendradar-mcp` に別途渡してください。キーはサーバーで管理し、チャットや Git に載せないでください。

<a id="search"></a>

## ニュース検索

<a id="find_related_news"></a>

### Q5 · 今日の見出しで OpenAI に似たものをリンク付きで探してください。

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

`reference_title` に実際の見出しを入れると絞り込めます。既定は今日の最大 50 件で、`threshold`（0～1）が高いほど一致条件が厳しくなります。

<a id="analysis"></a>

## 分析とレポート

<a id="analyze_topic_trend"></a>

### Q6 · 過去 7 日間で AI への関心はどう変わりましたか？

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

`trend` は既定で 7 日間の日別推移、`lifecycle` は話題の寿命を分析します。`viral` と `predict` でも `topic` の入力が必要ですが、急上昇の検出と予測は全体が対象です。予測は目安です。

<a id="analyze_data_insights"></a>

### Q7 · プラットフォームごとに AI への関心を比較してください。

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

`platform_activity` は各プラットフォームの動き、`keyword_cooccur` は一緒に登場する語を集計します。共起の既定値は `min_frequency=3`、`top_n=20` です。

<a id="analyze_sentiment"></a>

### Q8 · 今日の AI 関連ニュース上位 20 件の論調を分析し、根拠のリンクを付けてください。

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

ツールは重複を除いた見出しと `ai_prompt` を返し、クライアントのモデルが解釈します。既定は重み順で最大 50 件です。見出しから判断した結果であることを明記してもらいましょう。

<a id="aggregate_news"></a>

### Q9 · 複数のプラットフォームで似た記事をまとめて 20 件見せてください。

`aggregate_news(similarity_threshold=0.8, limit=20)`

代表見出し、掲載先、最高順位、総合的な重みを確認できます。`similarity_threshold` は既定 0.7 で、高くするほど類似度の高い記事だけをまとめます。

<a id="generate_summary_report"></a>

### Q10 · 過去 7 日間の主なニュースを Markdown でまとめてください。

`generate_summary_report(report_type="weekly")`

`daily` は当日、`weekly` は当日を含む直近 7 日です。別の期間には `date_range` を使います。レポートの作成と通知の送信は別の操作です。

<a id="compare_periods"></a>

### Q11 · 昨日と今日で、新たに注目された話題と関心が薄れた話題を比較してください。

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

`period1` が基準です。`overview`、`topic_shift`、`platform_activity` を選べます。`last_week` と `last_month` は昨日までの 7 日間と 30 日間です。暦週や暦月には Q18 で求めた 2 つの期間を渡します。

<a id="system"></a>

## システム管理

<a id="get_current_config"></a>

### Q12 · ウェブ検索の設定とキーの登録状況を教えてください。

`get_current_config(section="web_search")`

`section` には `all`（既定）、`crawler`、`push`、`keywords`、`weights`、`web_search` を指定できます。`crawler` で利用可能なプラットフォーム ID を確認できます。

<a id="get_system_status"></a>

### Q13 · サーバーの状態と保存済みデータの統計を確認してください。

`get_system_status()`

バージョンとデータの状態を確認します。特定の日付にデータがないときは Q17 で種類別の保存日を調べます。

<a id="check_version"></a>

### Q13.1 · TrendRadar と MCP サーバーに更新はありますか？

`check_version()`

リモートのバージョンとインストール済みのバージョンを比較します。必要なら `proxy_url` を指定します。更新のインストールは行いません。

<a id="trigger_crawl"></a>

### Q14 · 今すぐ Zhihu のランキングを取得し、リンク付きで表示してスナップショットも保存してください。

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

外部に接続し、既定では有効な全プラットフォームを `include_url=False` で取得します。`save_to_local` の値にかかわらず SQLite への書き込みを試みます。既定の `False` では追加の TXT と HTML を生成しません。読み取りだけなら `get_latest_news` または `get_news_by_date` を使います。

<a id="storage"></a>

## ストレージと日付

<a id="sync_from_remote"></a>

### Q15 · リモートから過去 7 日間の不足データを同期してください。

`sync_from_remote(days=7)`

`storage.remote` または下記の S3 変数を設定します。既定は 7 日間で、既存ファイルをスキップし、可能なら同日の RSS と検索 DB も取得します。`synced_dates`、`synced_rss_dates`、`synced_search_dates`、`skipped_dates`、`failed_dates` を確認します。

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

<a id="get_storage_status"></a>

### Q16 · ローカルの容量とリモートストレージの設定を確認してください。

`get_storage_status()`

ローカルパス、保存日、リモートバケットの設定、自動取得の期間を確認します。

<a id="list_available_dates"></a>

### Q17 · ローカルにはいつのデータがありますか？

`list_available_dates(source="local")`

`source` は `local`、`remote`、`both`（既定）から選びます。`data.local` の `news`、`rss`、`search` を個別に確認してください。`both` では共通の日と片側だけの日も確認できます。

<a id="resolve_date_range"></a>

### Q18 · サーバー時刻で直近 7 日間の日付を計算してください。

`resolve_date_range(expression="last 7 days")`

日本語で質問できます。ツールの `expression` には中国語か英語を使います。`this week` は月曜から今日まで、`last week` は先週の月曜から日曜、`last N days` は今日を含む N 日間です。返された `date_range` の `start` と `end` を次の分析に渡してください。

<a id="articles"></a>

## 記事の本文を読む

<a id="read_article"></a>

### Q19 · この公開リンクの本文を読み、使ったサービスも教えてください。

`read_article(url="https://example.com/", provider="auto", timeout=30)`

例の URL を `search_news(query="AI", include_url=True)` や `live_web_search` で取得した公開リンクに置き換えます。`auto` はキーがあれば DeepSeek Fetch を優先し、失敗時やキーがない場合は Jina Reader を使います。`deepseek` または `jina` に固定することもできます。`data.provider` は実際のサービス、`data.content` は Markdown 本文、`data.content_length` は文字数です。

<a id="read_articles_batch"></a>

### Q20 · Jina で複数の記事を読み比べ、取得できなかったリンクも教えてください。

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

先頭の 5 件まで処理します。`summary.skipped` でスキップ数を、`articles` で各記事の成否を確認します。単体・一括ともに `provider` と `timeout`（リクエストごとに既定 30 秒、10～60 秒）を指定できます。Jina へのリクエストは最低 5 秒間隔です。URL は外部へ送信されるので非公開のリンクやキー付き URL は避けてください。ログインや購読が必要な記事は全文を取得できない場合があります。

<a id="notify"></a>

## 通知の送信

<a id="get_notification_channels"></a>

### Q21 · どの通知先が設定されていますか。まだ送信しないでください。

`get_notification_channels()`

下記 9 チャンネルの設定状況と設定元を確認します。`config/config.yaml` の `notification.channels` または環境変数で設定します。ローカルではルートの `.env` も利用できます。送信前に宛先のアカウントを確認してください。

| チャンネル | 書式 | 環境変数 |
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

### Q21.1 · Telegram で使える書式を調べ、下書きを作ってください。

`get_channel_format_guide(channel="telegram")`

`channel` を省略すると全チャンネルの書式、制限、作成のヒントを取得できます。この操作では送信されません。

<a id="send_notification"></a>

### Q21.2 · 内容を確認してから、このメッセージを Telegram だけに送ってください。

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**実際に送信されます。** `message` は Markdown に対応し、`title` は任意です。`channels` を省略するか空の配列を渡すと **設定済みの全チャンネル** に送信されます。書式の変換と長文の分割はチャンネルごとに行われます。複数の Webhook URL は `;` で区切り、Telegram のトークンとチャット ID の順序を合わせます。再送前に各送信結果を確認してください。

<a id="tips"></a>

## 活用のヒント・トラブルシューティング

- **AI が結果を自動で省略・要約してしまう:** 「返された全件を順番どおりに要約せず一覧表示し、合計件数も教えてください」と明示してください。
- **昨日や過去データが空になる:** 先に `list_available_dates(source="local")` で `news` / `rss` / `search` ごとの保存日を確認するか、`sync_from_remote` でリモートから取得してください。
- **`401` エラーや接続失敗:** HTTP モードでは `127.0.0.1:3333/mcp` での起動状態と `Authorization: Bearer <token>` が `MCP_HTTP_TOKEN` と一致するか確認してください。stdio モードでは作業ディレクトリをプロジェクトルートに合わせます。詳しくは [リモート接続ガイド](https://trendradar.sandev.cc/ja/docs/mcp-remote/) をご覧ください。
- **複数ツール連携プロンプト例:** 「まず `list_available_dates` で直近 7 日間の利用可能日を確認し、`analyze_topic_trend` で AI の話題推移を分析したうえで、`aggregate_news` で重複を整理して要点をまとめてください」

[↑ TrendRadar](README-JA.md) · [公式 MCP ドキュメント](https://trendradar.sandev.cc/ja/docs/mcp-guide/) · [詳細版 FAQ (EN)](README-MCP-FAQ-EN.md) · [MCP Server](mcp_server/server.py)
