<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | [繁體中文](README-MCP-FAQ-ZH-TW.md) | [English](README-MCP-FAQ-EN.md) | 한국어 | [日本語](README-MCP-FAQ-JA.md) | [Türkçe](README-MCP-FAQ-TR.md) | [Русский](README-MCP-FAQ-RU.md) | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP 사용 가이드와 자주 묻는 질문

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · 도구 31개 · 리소스 5개 · [클라이언트 설정 및 원격 접속](README-KO.md#mcp-clients) · [공식 MCP 문서](https://trendradar.sandev.cc/ko/docs/mcp-guide/)
<!-- sync:mcp-faq-version:end -->

## 처음 연결하기

1. 프로젝트 루트에서 `uv sync --locked`를 실행합니다. 로컬 클라이언트가 같은 폴더에서 `uv run trendradar-mcp --transport stdio`를 실행하도록 설정하세요. 다른 폴더에서 시작한다면 README 예제처럼 절대 경로를 지정하세요.
2. Streamable HTTP는 `uv run trendradar-mcp --transport http`로 서버를 시작한 뒤 `http://127.0.0.1:3333/mcp`에 연결합니다. `MCP_HTTP_TOKEN`이 비어 있으면 인증이 꺼집니다. 값을 설정한 뒤 서버를 다시 시작하고 요청마다 `Authorization: Bearer <token>`을 보내세요. 원격에서는 HTTPS 리버스 프록시를 설정하고 토큰 없는 요청에 `401`이 오는지 확인하거나 SSH 터널을 사용하세요. stdio에는 적용되지 않습니다.
3. 먼저 “로컬에 어떤 날짜의 데이터가 있어? `search_news`로 2026년 1월 1일에 AI를 언급한 뉴스 5건을 찾아 링크와 함께 보여 줘”라고 물어보세요. 저장소에 2025-12-30부터 2026-01-04까지의 인기 뉴스와 RSS 예제가 있습니다. 아래 질문은 채팅창에 입력하세요. 함수 표기는 클라이언트가 호출할 MCP 도구와 인수를 보여 줍니다.

클라이언트에서 도구 호출을 지원하는 원하는 AI 모델(Claude, OpenAI, Gemini, DeepSeek, Ollama, SiliconFlow 등)을 선택하세요. 로컬 데이터를 조회할 때 MCP 서버 자체에는 모델 API 키가 필요하지 않습니다. 자세한 클라이언트 설정과 확장 프롬프트는 [공식 MCP 문서](https://trendradar.sandev.cc/ko/docs/mcp-guide/) 또는 [상세 FAQ (EN)](README-MCP-FAQ-EN.md)를 참고하세요.

## 도구 한눈에 보기

| 분류 | 도구 | 사용 예시 |
| --- | --- | --- |
| [인기 뉴스](#news) | [`get_latest_news`](#get_latest_news) | Zhihu와 Weibo에서 오늘 수집한 뉴스 10건을 링크와 함께 보여 줘. |
| [인기 뉴스](#news) | [`get_news_by_date`](#get_news_by_date) | 어제의 인기 뉴스 5건을 링크와 함께 보여 줘. |
| [인기 뉴스](#news) | [`get_trending_topics`](#get_trending_topics) | 오늘 제목에서 자주 나온 단어 20개를 뽑아 줘. |
| [인기 뉴스](#news) | [`search_news`](#search_news) | 예제 기간의 AI 관련 뉴스를 가중치순으로 링크와 함께 보여 줘. |
| [RSS 구독](#rss) | [`get_latest_rss`](#get_latest_rss) | 최근 3일간의 RSS 글 20건과 요약을 보여 줘. |
| [RSS 구독](#rss) | [`search_rss`](#search_rss) | 최근 14일간 RSS에서 Python을 언급한 글을 찾아 줘. |
| [RSS 구독](#rss) | [`get_rss_feeds_status`](#get_rss_feeds_status) | 어떤 RSS 피드에서 오늘 몇 건을 가져왔어? |
| [웹 검색](#web) | [`get_web_search_status`](#get_web_search_status) | 어떤 검색 주제를 설정했고 오늘 주제별로 몇 건을 수집했어? |
| [웹 검색](#web) | [`get_latest_web_search`](#get_latest_web_search) | 최근 3일간 저장한 검색 결과 10건을 긴 요약과 함께 보여 줘. |
| [웹 검색](#web) | [`search_web_history`](#search_web_history) | 최근 14일간 저장된 웹 검색 결과에서만 Python을 찾아 10건 보여 줘. |
| [웹 검색](#web) | [`live_web_search`](#live_web_search) | 지금 python.org에서 최근 30일간의 릴리스 소식을 찾아 줘. 점수 0.5 이상으로 최대 5건만 보여 줘. |
| [뉴스 검색](#search) | [`find_related_news`](#find_related_news) | 오늘 OpenAI와 비슷한 제목을 링크와 함께 찾아 줘. |
| [분석과 보고서](#analysis) | [`analyze_topic_trend`](#analyze_topic_trend) | 최근 7일간 AI에 대한 관심이 어떻게 변했어? |
| [분석과 보고서](#analysis) | [`analyze_data_insights`](#analyze_data_insights) | 플랫폼별로 AI에 대한 관심도를 비교해 줘. |
| [분석과 보고서](#analysis) | [`analyze_sentiment`](#analyze_sentiment) | 오늘 AI 관련 주요 뉴스 20건의 논조를 분석하고 근거 링크를 달아 줘. |
| [분석과 보고서](#analysis) | [`aggregate_news`](#aggregate_news) | 여러 플랫폼의 비슷한 기사를 묶어 20건만 보여 줘. |
| [분석과 보고서](#analysis) | [`generate_summary_report`](#generate_summary_report) | 최근 7일간의 주요 뉴스를 Markdown 보고서로 만들어 줘. |
| [분석과 보고서](#analysis) | [`compare_periods`](#compare_periods) | 어제와 오늘을 비교해 새로 뜨거나 관심이 줄어든 주제를 찾아 줘. |
| [시스템 관리](#system) | [`get_current_config`](#get_current_config) | 웹 검색 설정과 키 등록 여부를 알려 줘. |
| [시스템 관리](#system) | [`get_system_status`](#get_system_status) | 서버 상태와 저장된 데이터 통계를 확인해 줘. |
| [시스템 관리](#system) | [`check_version`](#check_version) | TrendRadar와 MCP 서버에 새 버전이 있어? |
| [시스템 관리](#system) | [`trigger_crawl`](#trigger_crawl) | 지금 Zhihu 인기 뉴스를 수집해서 링크를 보여 주고 스냅샷도 저장해 줘. |
| [저장소와 날짜](#storage) | [`sync_from_remote`](#sync_from_remote) | 원격 저장소에서 최근 7일간의 누락된 데이터를 가져와 줘. |
| [저장소와 날짜](#storage) | [`get_storage_status`](#get_storage_status) | 로컬 저장 용량과 원격 저장소 설정을 확인해 줘. |
| [저장소와 날짜](#storage) | [`list_available_dates`](#list_available_dates) | 로컬에 어떤 날짜의 데이터가 있어? |
| [저장소와 날짜](#storage) | [`resolve_date_range`](#resolve_date_range) | 서버 기준으로 최근 7일이 언제인지 계산해 줘. |
| [기사 본문 읽기](#articles) | [`read_article`](#read_article) | 이 공개 링크의 본문을 읽고 어떤 서비스로 가져왔는지 알려 줘. |
| [기사 본문 읽기](#articles) | [`read_articles_batch`](#read_articles_batch) | Jina로 기사들을 읽고 내용을 비교한 다음 실패한 링크도 알려 줘. |
| [알림 보내기](#notify) | [`get_notification_channels`](#get_notification_channels) | 설정된 알림 채널을 확인해 줘. 아직 보내지 마. |
| [알림 보내기](#notify) | [`get_channel_format_guide`](#get_channel_format_guide) | Telegram의 서식에 맞게 초안만 작성해 줘. |
| [알림 보내기](#notify) | [`send_notification`](#send_notification) | 내용을 확인한 뒤 이 메시지를 Telegram에만 보내 줘. |

<a id="resources"></a>

## 리소스 조회

클라이언트가 리소스를 표시하지 않거나 v5.0.0에서 플랫폼 또는 키워드가 비어 있으면 오른쪽 도구로 확인하세요.

| URI | 내용 | 확인 도구 |
| --- | --- | --- |
| `config://platforms` | 활성 플랫폼 ID | `get_current_config(section="crawler")` |
| `config://rss-feeds` | 오늘의 RSS 피드별 통계 | `get_rss_feeds_status()` |
| `data://available-dates` | 로컬 데이터 날짜 | `list_available_dates(source="local")` |
| `config://keywords` | 키워드 그룹 | `get_current_config(section="keywords")` |
| `config://search-queries` | 설정한 웹 검색 주제 | `get_web_search_status()` |

<a id="news"></a>

## 인기 뉴스

<a id="get_latest_news"></a>

### Q1 · Zhihu와 Weibo에서 오늘 수집한 뉴스 10건을 링크와 함께 보여 줘.

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

로컬에 저장된 오늘의 데이터를 읽습니다. 플랫폼을 생략하면 전체에서 최대 50건을 반환합니다. 링크가 필요하면 `include_url=True`를 사용하세요.

<a id="get_news_by_date"></a>

### Q2 · 어제의 인기 뉴스 5건을 링크와 함께 보여 줘.

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

오늘부터 365일 전까지 조회할 수 있습니다. Q17에서 날짜를 확인하세요. 그보다 오래된 데이터는 Q4의 키워드 검색으로 찾을 수 있습니다.

날짜를 생략하면 오늘을 조회합니다. `date_range`에 범위를 전달해도 시작일 `start` 하루만 조회합니다. 여러 날은 `search_news`를 쓰거나 날짜별로 조회하세요.

<a id="get_trending_topics"></a>

### Q3 · 오늘 제목에서 자주 나온 단어 20개를 뽑아 줘.

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

기본값은 `top_n=10`, `extract_mode="keywords"`이며 `config/frequency_words.txt`를 사용합니다. `auto_extract`는 제목에서 단어를 추출합니다. 현재 `current`와 `daily`는 같은 날의 데이터를 처리합니다.

<a id="search_news"></a>

### Q4 · 예제 기간의 AI 관련 뉴스를 가중치순으로 링크와 함께 보여 줘.

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

날짜를 생략하면 가장 최근에 저장된 인기 뉴스 날짜를 사용합니다. `search_mode`는 `keyword`, `fuzzy`(기본 `threshold=0.6`), `entity`를 지원합니다. `sort_by`는 `relevance`(기본값), `weight`, `date` 중 선택합니다.

<a id="rss"></a>

## RSS 구독

<a id="get_latest_rss"></a>

### Q4.1 · 최근 3일간의 RSS 글 20건과 요약을 보여 줘.

`get_latest_rss(days=3, limit=20, include_summary=True)`

기본값은 오늘 최대 50건이며 요약은 생략됩니다. URL 중복을 제거한 뒤 최신 발행순으로 정렬합니다. `feeds`에 피드 ID를 지정하세요.

<a id="search_rss"></a>

### Q4.2 · 최근 14일간 RSS에서 Python을 언급한 글을 찾아 줘.

`search_rss(keyword="Python", days=14, include_summary=True)`

제목과 요약을 검색합니다. 기본값은 최근 7일간 최대 50건입니다. 두 RSS 조회 도구 모두 `days`로 1–30일을 지정할 수 있습니다.

<a id="get_rss_feeds_status"></a>

### Q4.3 · 어떤 RSS 피드에서 오늘 몇 건을 가져왔어?

`get_rss_feeds_status()`

`today_feeds`는 오늘의 피드별 통계이고 `available_dates`는 RSS 데이터가 있는 날짜입니다. `total_dates`에서 전체 일수를 확인합니다.

### Q4.4 · 인기 뉴스와 RSS에서 AI를 찾고 RSS는 최대 10건 보여 줘.

`search_news(query="AI", include_rss=True, rss_limit=10)`

기본적으로 인기 뉴스만 최대 50건 조회합니다. `include_rss=True`로 RSS를 최대 20건 추가할 수 있습니다. 인기 뉴스가 한 건도 일치하지 않으면 RSS가 생략될 수 있으니 `search_rss`도 호출하세요.

<a id="web"></a>

## 웹 검색

<a id="get_web_search_status"></a>

### Q4.5 · 어떤 검색 주제를 설정했고 오늘 주제별로 몇 건을 수집했어?

`get_web_search_status()`

`config/search_queries.txt`의 주제, 오늘의 건수와 저장된 날짜를 확인합니다. `get_current_config(section="web_search")`로 검색 업체와 키 설정 여부를 확인할 수 있습니다. 키 값은 표시되지 않습니다.

<a id="get_latest_web_search"></a>

### Q4.6 · 최근 3일간 저장한 검색 결과 10건을 긴 요약과 함께 보여 줘.

`get_latest_web_search(days=3, limit=10, include_summary=True)`

`output/search/{date}.db`에서 읽어 여러 날에 걸쳐 중복된 URL을 제거합니다. 기본값은 오늘 결과 최대 50건과 짧은 발췌문입니다. `topics`에 주제 ID나 이름을 지정할 수 있습니다.

<a id="search_web_history"></a>

### Q4.7 · 최근 14일간 저장된 웹 검색 결과에서만 Python을 찾아 10건 보여 줘.

`search_web_history(keyword="Python", days=14, limit=10)`

제목, 발췌문과 요약에서 찾습니다. 기본값은 최근 7일간 최대 50건입니다. 두 로컬 조회 도구 모두 `days`(1–30), `limit`(1–500), `topics`, `include_summary`를 지원하며 검색 API를 호출하지 않습니다.

<a id="live_web_search"></a>

### Q4.8 · 지금 python.org에서 최근 30일간의 릴리스 소식을 찾아 줘. 점수 0.5 이상으로 최대 5건만 보여 줘.

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

검색어가 외부 서비스로 전송되며 요금이 발생할 수 있습니다. 결과는 자동으로 저장되지 않습니다. `count`는 기본 10(1–50), `freshness_days`는 기본 7(0–365, 0은 기간 제한 없음)입니다. `min_score`는 0–1, `min_authority`는 −1에서 4까지이며 −1은 제한을 해제합니다. `need_content=True`로 본문을 요청합니다.

> 기본 검색 서비스는 DeepSeek입니다. `API_KEY_MISSING`이 나오면 MCP 프로세스의 `WEB_SEARCH_API_KEY` 또는 `DEEPSEEK_API_KEY`를 확인하세요. DeepSeek 모델을 사용하면 `AI_API_KEY`를 재사용할 수 있습니다. 기본 Compose 파일은 MCP 컨테이너에 `TZ`와 `MCP_HTTP_TOKEN`만 전달합니다. 검색, 저장소, 알림 변수는 `trendradar-mcp`에 별도로 전달하세요. 키는 서버에만 보관하고 채팅이나 Git에 올리지 마세요.

<a id="search"></a>

## 뉴스 검색

<a id="find_related_news"></a>

### Q5 · 오늘 OpenAI와 비슷한 제목을 링크와 함께 찾아 줘.

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

`reference_title`에 실제 제목을 넣으면 더 구체적인 결과를 얻습니다. 기본값은 오늘 최대 50건이며 `threshold`(0–1)가 높을수록 엄격합니다.

<a id="analysis"></a>

## 분석과 보고서

<a id="analyze_topic_trend"></a>

### Q6 · 최근 7일간 AI에 대한 관심이 어떻게 변했어?

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

`trend`는 기본 7일간 일별 추이를, `lifecycle`은 주제의 생애 주기를 분석합니다. `viral`과 `predict`에서는 `topic` 입력이 필수지만 전체 주제를 대상으로 급상승을 감지하거나 예측합니다. 예측은 참고용입니다.

<a id="analyze_data_insights"></a>

### Q7 · 플랫폼별로 AI에 대한 관심도를 비교해 줘.

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

`platform_activity`는 플랫폼별 활동량, `keyword_cooccur`는 함께 나타나는 단어를 집계합니다. 동시 출현 기본 조건은 `min_frequency=3`, `top_n=20`입니다.

<a id="analyze_sentiment"></a>

### Q8 · 오늘 AI 관련 주요 뉴스 20건의 논조를 분석하고 근거 링크를 달아 줘.

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

도구가 중복을 제거한 제목과 `ai_prompt`를 반환하면 클라이언트의 모델이 해석합니다. 기본값은 가중치순 최대 50건입니다. 제목만으로 판단한 결과임을 밝혀 달라고 요청하세요.

<a id="aggregate_news"></a>

### Q9 · 여러 플랫폼의 비슷한 기사를 묶어 20건만 보여 줘.

`aggregate_news(similarity_threshold=0.8, limit=20)`

대표 제목, 보도한 플랫폼, 최고 순위와 종합 가중치를 확인합니다. `similarity_threshold`는 기본 0.7이며 값을 높이면 더 비슷한 제목만 묶입니다.

<a id="generate_summary_report"></a>

### Q10 · 최근 7일간의 주요 뉴스를 Markdown 보고서로 만들어 줘.

`generate_summary_report(report_type="weekly")`

`daily`는 오늘, `weekly`는 오늘을 포함한 최근 7일입니다. 다른 기간은 `date_range`로 지정합니다. 보고서 작성과 알림 전송은 별도 작업입니다.

<a id="compare_periods"></a>

### Q11 · 어제와 오늘을 비교해 새로 뜨거나 관심이 줄어든 주제를 찾아 줘.

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

기준은 `period1`입니다. `overview`, `topic_shift`, `platform_activity`를 선택할 수 있습니다. `last_week`와 `last_month`는 어제까지 7일과 30일입니다. 달력 기준은 Q18에서 구한 두 기간을 전달하세요.

<a id="system"></a>

## 시스템 관리

<a id="get_current_config"></a>

### Q12 · 웹 검색 설정과 키 등록 여부를 알려 줘.

`get_current_config(section="web_search")`

`section`은 `all`(기본값), `crawler`, `push`, `keywords`, `weights`, `web_search`를 지원합니다. `crawler`에서 사용할 수 있는 플랫폼 ID를 확인할 수 있습니다.

<a id="get_system_status"></a>

### Q13 · 서버 상태와 저장된 데이터 통계를 확인해 줘.

`get_system_status()`

버전과 데이터 현황을 먼저 확인하세요. 특정 날짜가 비어 있으면 Q17에서 데이터 종류별 날짜를 확인합니다.

<a id="check_version"></a>

### Q13.1 · TrendRadar와 MCP 서버에 새 버전이 있어?

`check_version()`

원격 버전과 설치된 버전을 비교합니다. 필요하면 `proxy_url`을 지정하세요. 업데이트를 설치하지는 않습니다.

<a id="trigger_crawl"></a>

### Q14 · 지금 Zhihu 인기 뉴스를 수집해서 링크를 보여 주고 스냅샷도 저장해 줘.

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

외부에 접속하며 기본적으로 활성 플랫폼 전체를 수집합니다. `include_url=False`가 기본값입니다. `save_to_local` 값과 관계없이 로컬 SQLite에 쓰기를 시도합니다. 기본값 `False`에서는 별도의 TXT와 HTML을 만들지 않습니다. 읽기만 하려면 `get_latest_news`나 `get_news_by_date`를 쓰세요.

<a id="storage"></a>

## 저장소와 날짜

<a id="sync_from_remote"></a>

### Q15 · 원격 저장소에서 최근 7일간의 누락된 데이터를 가져와 줘.

`sync_from_remote(days=7)`

`storage.remote` 또는 아래 S3 변수를 설정합니다. 기본 7일간 이미 있는 파일을 건너뛰고 해당 날짜의 RSS와 웹 검색 DB도 가능한 경우 내려받습니다. `synced_dates`, `synced_rss_dates`, `synced_search_dates`, `skipped_dates`, `failed_dates`를 확인하세요.

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

<a id="get_storage_status"></a>

### Q16 · 로컬 저장 용량과 원격 저장소 설정을 확인해 줘.

`get_storage_status()`

로컬 경로와 날짜, 원격 버킷 설정, 자동 동기화 기간을 확인합니다.

<a id="list_available_dates"></a>

### Q17 · 로컬에 어떤 날짜의 데이터가 있어?

`list_available_dates(source="local")`

`source`는 `local`, `remote`, `both`(기본값) 중 선택합니다. `data.local`의 `news`, `rss`, `search`를 따로 확인하세요. `both`는 양쪽에 공통으로 있거나 한쪽에만 있는 날짜도 보여 줍니다.

<a id="resolve_date_range"></a>

### Q18 · 서버 기준으로 최근 7일이 언제인지 계산해 줘.

`resolve_date_range(expression="last 7 days")`

채팅에서는 한국어로 물어봐도 됩니다. 도구의 `expression`에는 중국어나 영어를 사용하세요. `this week`는 월요일부터 오늘까지, `last week`는 지난 월요일부터 일요일까지의 한 주입니다. `last N days`에는 오늘이 포함됩니다. 반환된 `date_range`의 `start`와 `end`를 다음 분석에 넘기세요.

<a id="articles"></a>

## 기사 본문 읽기

<a id="read_article"></a>

### Q19 · 이 공개 링크의 본문을 읽고 어떤 서비스로 가져왔는지 알려 줘.

`read_article(url="https://example.com/", provider="auto", timeout=30)`

예시 주소를 `search_news(query="AI", include_url=True)`나 `live_web_search`의 공개 링크로 바꾸세요. `auto`는 키가 있으면 DeepSeek Fetch를 우선 사용하고 실패하거나 키가 없으면 Jina Reader를 씁니다. `deepseek` 또는 `jina`로 고정할 수도 있습니다. `data.provider`는 실제 서비스, `data.content`는 Markdown 본문, `data.content_length`는 글자 수입니다.

<a id="read_articles_batch"></a>

### Q20 · Jina로 기사들을 읽고 내용을 비교한 다음 실패한 링크도 알려 줘.

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

처음 5개 URL만 처리합니다. `summary.skipped`에서 건너뛴 수를, `articles`에서 개별 성공 여부를 확인하세요. 단건과 일괄 조회 모두 `provider`와 `timeout`(요청당 기본 30초, 10–60초)을 지원합니다. Jina 요청 간격은 최소 5초입니다. URL이 외부로 전송되므로 비공개 링크나 키가 포함된 주소는 피하세요. 로그인이나 결제가 필요하면 일부만 읽힐 수 있습니다.

<a id="notify"></a>

## 알림 보내기

<a id="get_notification_channels"></a>

### Q21 · 설정된 알림 채널을 확인해 줘. 아직 보내지 마.

`get_notification_channels()`

아래 9개 채널의 설정 상태와 출처를 표시합니다. `config/config.yaml`의 `notification.channels`나 환경 변수를 사용하세요. 로컬에서는 프로젝트 루트의 `.env`도 읽을 수 있습니다. 보내기 전 대상 계정을 확인하세요.

| 채널 | 메시지 형식 | 환경 변수 |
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

### Q21.1 · Telegram의 서식에 맞게 초안만 작성해 줘.

`get_channel_format_guide(channel="telegram")`

`channel`을 생략하면 전체 채널의 서식, 제한 사항, 작성 요령을 볼 수 있습니다. 메시지는 전송되지 않습니다.

<a id="send_notification"></a>

### Q21.2 · 내용을 확인한 뒤 이 메시지를 Telegram에만 보내 줘.

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**실제로 전송됩니다.** `message`는 Markdown을 받으며 `title`은 선택 사항입니다. `channels`를 생략하거나 빈 목록을 넘기면 **설정된 모든 채널**로 전송됩니다. 채널 형식과 길이 제한에 따라 변환하고 나눕니다. 여러 웹훅 URL은 `;`로 구분하고 Telegram 토큰과 채팅 ID의 순서를 맞추세요. 재시도 전에 채널별 상태를 확인하세요.

<a id="tips"></a>

## 활용 팁 및 문제 해결

- **AI가 결과를 자동으로 요약하거나 일부만 표시할 때:** “반환된 모든 항목을 요약하지 말고 순서대로 전부 표시하고, 실제 전체 건수도 알려 줘”라고 요청하세요.
- **어제 또는 과거 데이터 조회 결과가 비어 있을 때:** 먼저 `list_available_dates(source="local")`로 `news` / `rss` / `search`별 저장 날짜를 확인하거나 `sync_from_remote`로 원격 저장소에서 동기화하세요.
- **`401` 오류 또는 연결 실패:** HTTP 모드에서는 `127.0.0.1:3333/mcp` 실행 여부와 `Authorization: Bearer <token>` 값이 `MCP_HTTP_TOKEN`과 일치하는지 확인하세요. stdio 모드에서는 작업 디렉터리가 프로젝트 루트인지 점검합니다. 자세한 내용은 [원격 접속 가이드](https://trendradar.sandev.cc/ko/docs/mcp-remote/)를 참고하세요.
- **다중 도구 조합 프롬프트 예시:** “먼저 `list_available_dates`로 최근 7일간의 데이터 날짜를 확인하고, `analyze_topic_trend`로 AI 관심도 변화를 분석한 뒤 `aggregate_news`로 중복 기사를 묶어 핵심 보고서를 작성해 줘.”

[↑ TrendRadar](README-KO.md) · [공식 MCP 문서](https://trendradar.sandev.cc/ko/docs/mcp-guide/) · [상세 FAQ (EN)](README-MCP-FAQ-EN.md) · [MCP Server](mcp_server/server.py)
