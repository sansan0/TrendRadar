<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | [繁體中文](README-MCP-FAQ-ZH-TW.md) | [English](README-MCP-FAQ-EN.md) | [한국어](README-MCP-FAQ-KO.md) | [日本語](README-MCP-FAQ-JA.md) | [Türkçe](README-MCP-FAQ-TR.md) | Русский | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP — вопросы и ответы

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · Инструментов: 31 · Ресурсов: 5 · [Настройка клиента и удалённый доступ](README-RU.md#mcp-clients) · [Документация MCP](https://trendradar.sandev.cc/ru/docs/mcp-guide/)
<!-- sync:mcp-faq-version:end -->

## Первое подключение

1. В корне проекта выполните `uv sync --locked`. Настройте клиент так, чтобы он запускал там же `uv run trendradar-mcp --transport stdio`. Если рабочая папка клиента другая, укажите абсолютный путь, как в примере в README.
2. Для Streamable HTTP запустите `uv run trendradar-mcp --transport http` и подключитесь к `http://127.0.0.1:3333/mcp`. При пустом `MCP_HTTP_TOKEN` проверка отключена. Задав токен, перезапустите сервер и передавайте `Authorization: Bearer <token>` в каждом запросе. Для удалённого доступа настройте обратный прокси с HTTPS и проверьте, что без токена приходит `401`, либо используйте туннель SSH. На stdio токен не влияет.
3. Для начала спросите «За какие даты есть локальные данные? Найди через `search_news` пять новостей об AI за 1 января 2026 года со ссылками». В репозитории есть примеры рейтингов и RSS за 2025-12-30 — 2026-01-04. Вводите вопросы в чат. Здесь запись в виде вызова функции показывает инструмент MCP и его аргументы.

Выберите в клиенте любую ИИ-модель с поддержкой вызова инструментов (например, Claude, OpenAI, Gemini, DeepSeek, Ollama или SiliconFlow). Для чтения локальных данных самому серверу MCP ключ модели не требуется. Дополнительные примеры и настройки клиентов см. в [официальной документации MCP](https://trendradar.sandev.cc/ru/docs/mcp-guide/) и в [подробном FAQ (EN)](README-MCP-FAQ-EN.md).

## Список инструментов

| Раздел | Инструмент | Пример запроса |
| --- | --- | --- |
| [Новости в рейтингах](#news) | [`get_latest_news`](#get_latest_news) | Покажи десять сегодняшних новостей из Zhihu и Weibo со ссылками. |
| [Новости в рейтингах](#news) | [`get_news_by_date`](#get_news_by_date) | Покажи пять вчерашних новостей со ссылками. |
| [Новости в рейтингах](#news) | [`get_trending_topics`](#get_trending_topics) | Выдели 20 частых слов из сегодняшних заголовков. |
| [Новости в рейтингах](#news) | [`search_news`](#search_news) | Покажи новости про AI за период примера, отсортируй по весу и добавь ссылки. |
| [Ленты RSS](#rss) | [`get_latest_rss`](#get_latest_rss) | Покажи 20 последних записей RSS за три дня с аннотациями. |
| [Ленты RSS](#rss) | [`search_rss`](#search_rss) | Найди упоминания Python в RSS за 14 дней. |
| [Ленты RSS](#rss) | [`get_rss_feeds_status`](#get_rss_feeds_status) | Из каких лент сегодня пришли записи и сколько их? |
| [Веб-поиск](#web) | [`get_web_search_status`](#get_web_search_status) | Какие темы настроены и сколько результатов собрано сегодня по каждой из них? |
| [Веб-поиск](#web) | [`get_latest_web_search`](#get_latest_web_search) | Покажи десять сохранённых результатов за три дня с развёрнутыми аннотациями. |
| [Веб-поиск](#web) | [`search_web_history`](#search_web_history) | Найди десять упоминаний Python только в архиве веб-поиска за 14 дней. |
| [Веб-поиск](#web) | [`live_web_search`](#live_web_search) | Поищи сейчас на python.org релизы за последние 30 дней. Покажи до пяти результатов с оценкой от 0,5. |
| [Поиск новостей](#search) | [`find_related_news`](#find_related_news) | Найди похожие на «OpenAI» заголовки за сегодня со ссылками. |
| [Анализ и отчёты](#analysis) | [`analyze_topic_trend`](#analyze_topic_trend) | Как менялся интерес к AI за семь дней? |
| [Анализ и отчёты](#analysis) | [`analyze_data_insights`](#analyze_data_insights) | Сравни интерес к AI на разных платформах. |
| [Анализ и отчёты](#analysis) | [`analyze_sentiment`](#analyze_sentiment) | Оцени тональность 20 главных новостей об AI за сегодня и приведи ссылки. |
| [Анализ и отчёты](#analysis) | [`aggregate_news`](#aggregate_news) | Объедини похожие публикации разных платформ и покажи 20 групп. |
| [Анализ и отчёты](#analysis) | [`generate_summary_report`](#generate_summary_report) | Составь отчёт в Markdown за последние семь дней. |
| [Анализ и отчёты](#analysis) | [`compare_periods`](#compare_periods) | Сравни вчера и сегодня. Какие темы появились и какие потеряли популярность? |
| [Управление системой](#system) | [`get_current_config`](#get_current_config) | Проверь настройки веб-поиска и наличие ключа. |
| [Управление системой](#system) | [`get_system_status`](#get_system_status) | Проверь состояние сервера и статистику архива. |
| [Управление системой](#system) | [`check_version`](#check_version) | Вышли ли новые версии TrendRadar и сервера MCP? |
| [Управление системой](#system) | [`trigger_crawl`](#trigger_crawl) | Собери свежий рейтинг Zhihu, покажи ссылки и сохрани снимок. |
| [Хранилище и даты](#storage) | [`sync_from_remote`](#sync_from_remote) | Загрузи недостающие данные из удалённого хранилища за семь дней. |
| [Хранилище и даты](#storage) | [`get_storage_status`](#get_storage_status) | Покажи размер архива и настройки удалённого хранилища. |
| [Хранилище и даты](#storage) | [`list_available_dates`](#list_available_dates) | За какие даты есть локальные данные? |
| [Хранилище и даты](#storage) | [`resolve_date_range`](#resolve_date_range) | Определи последние семь дней по времени сервера. |
| [Чтение статей](#articles) | [`read_article`](#read_article) | Прочитай статью по этой публичной ссылке и укажи используемый сервис. |
| [Чтение статей](#articles) | [`read_articles_batch`](#read_articles_batch) | Сравни статьи через Jina и укажи ссылки, которые не удалось открыть. |
| [Отправка уведомлений](#notify) | [`get_notification_channels`](#get_notification_channels) | Какие каналы настроены? Пока ничего не отправляй. |
| [Отправка уведомлений](#notify) | [`get_channel_format_guide`](#get_channel_format_guide) | Уточни формат Telegram и подготовь черновик. |
| [Отправка уведомлений](#notify) | [`send_notification`](#send_notification) | После подтверждения отправь сообщение только в Telegram. |

<a id="resources"></a>

## Доступные ресурсы

Если клиент не показывает ресурсы или в v5.0.0 пусты списки платформ и ключевых слов, проверьте их инструментами из правого столбца.

| URI | Содержание | Инструмент |
| --- | --- | --- |
| `config://platforms` | Идентификаторы активных платформ | `get_current_config(section="crawler")` |
| `config://rss-feeds` | Статистика RSS за сегодня | `get_rss_feeds_status()` |
| `data://available-dates` | Даты локального архива | `list_available_dates(source="local")` |
| `config://keywords` | Группы ключевых слов | `get_current_config(section="keywords")` |
| `config://search-queries` | Настроенные темы веб-поиска | `get_web_search_status()` |

<a id="news"></a>

## Новости в рейтингах

<a id="get_latest_news"></a>

### Q1 · Покажи десять сегодняшних новостей из Zhihu и Weibo со ссылками.

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

Читает данные за сегодня из локальной базы. По умолчанию выдаёт до 50 записей со всех платформ без ссылок. Включите их с помощью `include_url=True`.

<a id="get_news_by_date"></a>

### Q2 · Покажи пять вчерашних новостей со ссылками.

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

Доступны сегодня и предыдущие 365 дней. Проверьте даты в Q17. Для более ранних записей используйте поиск по ключевым словам из Q4.

По умолчанию берётся сегодняшний день. Из интервала `date_range` используется только день `start`. Для нескольких дат используйте `search_news` или запросите каждый день отдельно.

<a id="get_trending_topics"></a>

### Q3 · Выдели 20 частых слов из сегодняшних заголовков.

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

По умолчанию `top_n=10` и `extract_mode="keywords"` используют словарь `config/frequency_words.txt`. Режим `auto_extract` извлекает слова из заголовков. Сейчас `current` и `daily` обрабатывают одни и те же данные за сегодня.

<a id="search_news"></a>

### Q4 · Покажи новости про AI за период примера, отсортируй по весу и добавь ссылки.

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

Без даты берётся последний доступный день рейтингов. Для `search_mode` подходят `keyword`, `fuzzy` (порог `threshold=0.6`) и `entity`. Варианты `sort_by` — `relevance` по умолчанию, `weight` и `date`.

<a id="rss"></a>

## Ленты RSS

<a id="get_latest_rss"></a>

### Q4.1 · Покажи 20 последних записей RSS за три дня с аннотациями.

`get_latest_rss(days=3, limit=20, include_summary=True)`

По умолчанию возвращается до 50 записей за сегодня без аннотаций. Повторы URL удаляются, новые публикации идут первыми. В `feeds` можно передать идентификаторы лент.

<a id="search_rss"></a>

### Q4.2 · Найди упоминания Python в RSS за 14 дней.

`search_rss(keyword="Python", days=14, include_summary=True)`

Проверяет заголовки и аннотации. По умолчанию до 50 результатов за семь дней. В обоих запросах RSS для `days` можно выбрать от 1 до 30 дней.

<a id="get_rss_feeds_status"></a>

### Q4.3 · Из каких лент сегодня пришли записи и сколько их?

`get_rss_feeds_status()`

В `today_feeds` приведены данные по лентам за сегодня. `available_dates` и `total_dates` показывают даты архива RSS и их число.

### Q4.4 · Найди AI в рейтингах и RSS, покажи до десяти записей RSS.

`search_news(query="AI", include_rss=True, rss_limit=10)`

По умолчанию поиск идёт только по рейтингам, до 50 результатов. `include_rss=True` добавляет до 20 записей RSS по умолчанию. Если в рейтингах нет совпадений, запрос может завершиться раньше. Проверьте RSS отдельно через `search_rss`.

<a id="web"></a>

## Веб-поиск

<a id="get_web_search_status"></a>

### Q4.5 · Какие темы настроены и сколько результатов собрано сегодня по каждой из них?

`get_web_search_status()`

Показывает темы из `config/search_queries.txt`, число результатов за сегодня и даты архива. Вызов `get_current_config(section="web_search")` показывает провайдера и наличие ключа, скрывая его значение.

<a id="get_latest_web_search"></a>

### Q4.6 · Покажи десять сохранённых результатов за три дня с развёрнутыми аннотациями.

`get_latest_web_search(days=3, limit=10, include_summary=True)`

Читает `output/search/{date}.db` и убирает повторяющиеся URL за разные дни. По умолчанию возвращает до 50 результатов за сегодня с короткими выдержками. В `topics` можно передать названия или идентификаторы тем.

<a id="search_web_history"></a>

### Q4.7 · Найди десять упоминаний Python только в архиве веб-поиска за 14 дней.

`search_web_history(keyword="Python", days=14, limit=10)`

Поиск идёт по заголовкам, фрагментам и аннотациям. По умолчанию возвращается до 50 результатов за семь дней. Оба инструмента архива принимают `days` (1–30), `limit` (1–500), `topics` и `include_summary`. Обращений к API поиска нет.

<a id="live_web_search"></a>

### Q4.8 · Поищи сейчас на python.org релизы за последние 30 дней. Покажи до пяти результатов с оценкой от 0,5.

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

Запрос передаётся провайдеру и может тарифицироваться. Результаты автоматически в архив не попадают. По умолчанию `count` равен 10 (1–50), `freshness_days` равен 7 (0–365, 0 снимает ограничение). Диапазон `min_score` от 0 до 1, `min_authority` от −1 до 4 (−1 отключает фильтр). `need_content=True` запрашивает текст страниц.

> По умолчанию используется DeepSeek. При ошибке `API_KEY_MISSING` проверьте, что процесс MCP получает `WEB_SEARCH_API_KEY` или `DEEPSEEK_API_KEY`. С моделью DeepSeek можно использовать `AI_API_KEY`. В штатном файле Compose контейнеру MCP передаются только `TZ` и `MCP_HTTP_TOKEN`. Переменные поиска, хранилища и уведомлений передайте сервису `trendradar-mcp` отдельно. Храните ключи на сервере, не отправляйте их в чат и не добавляйте в Git.

<a id="search"></a>

## Поиск новостей

<a id="find_related_news"></a>

### Q5 · Найди похожие на «OpenAI» заголовки за сегодня со ссылками.

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

Для более точного результата передайте в `reference_title` полный заголовок. По умолчанию берётся до 50 записей за сегодня. Чем выше `threshold` (0–1), тем строже отбор.

<a id="analysis"></a>

## Анализ и отчёты

<a id="analyze_topic_trend"></a>

### Q6 · Как менялся интерес к AI за семь дней?

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

`trend` по умолчанию показывает динамику по дням за неделю, `lifecycle` — жизненный цикл темы. Для `viral` и `predict` параметр `topic` обязателен, но всплески и возможные будущие тренды определяются по всем темам. Прогноз ориентировочный.

<a id="analyze_data_insights"></a>

### Q7 · Сравни интерес к AI на разных платформах.

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

`platform_activity` оценивает активность платформ, `keyword_cooccur` ищет слова, встречающиеся вместе. Для совместных упоминаний по умолчанию `min_frequency=3` и `top_n=20`.

<a id="analyze_sentiment"></a>

### Q8 · Оцени тональность 20 главных новостей об AI за сегодня и приведи ссылки.

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

Инструмент возвращает заголовки без повторов и `ai_prompt`. Анализ выполняет модель клиента. По умолчанию выбирается до 50 записей по весу. Уточните, что выводы основаны на заголовках.

<a id="aggregate_news"></a>

### Q9 · Объедини похожие публикации разных платформ и покажи 20 групп.

`aggregate_news(similarity_threshold=0.8, limit=20)`

В результате видны основной заголовок, охват платформ, лучшая позиция и вес. Чем выше `similarity_threshold` (по умолчанию 0,7), тем ближе должны быть заголовки.

<a id="generate_summary_report"></a>

### Q10 · Составь отчёт в Markdown за последние семь дней.

`generate_summary_report(report_type="weekly")`

`daily` охватывает сегодня, `weekly` — семь дней, включая сегодняшний. Задайте иной период через `date_range`. Уведомления отправляются отдельно.

<a id="compare_periods"></a>

### Q11 · Сравни вчера и сегодня. Какие темы появились и какие потеряли популярность?

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

`period1` задаёт базовый период. Доступны `overview`, `topic_shift` и `platform_activity`. Здесь `last_week` и `last_month` означают 7 и 30 дней до вчерашнего дня включительно. Календарные периоды передавайте в виде двух интервалов из Q18.

<a id="system"></a>

## Управление системой

<a id="get_current_config"></a>

### Q12 · Проверь настройки веб-поиска и наличие ключа.

`get_current_config(section="web_search")`

Параметр `section` принимает `all` (по умолчанию), `crawler`, `push`, `keywords`, `weights` и `web_search`. Список доступных ID платформ находится в `crawler`.

<a id="get_system_status"></a>

### Q13 · Проверь состояние сервера и статистику архива.

`get_system_status()`

Начните с версии и сведений о данных. Если за нужный день нет записей, проверьте даты по типам данных в Q17.

<a id="check_version"></a>

### Q13.1 · Вышли ли новые версии TrendRadar и сервера MCP?

`check_version()`

Сравнивает установленные версии с опубликованными по сети. При необходимости задайте `proxy_url`. Установка обновлений не выполняется.

<a id="trigger_crawl"></a>

### Q14 · Собери свежий рейтинг Zhihu, покажи ссылки и сохрани снимок.

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

Инструмент обращается к источникам. По умолчанию опрашиваются все включённые платформы, `include_url=False`. При любом значении `save_to_local` сервер пытается записать данные в локальную SQLite. При стандартном `False` пропускаются только дополнительные TXT и HTML. Для чтения архива используйте `get_latest_news` или `get_news_by_date`.

<a id="storage"></a>

## Хранилище и даты

<a id="sync_from_remote"></a>

### Q15 · Загрузи недостающие данные из удалённого хранилища за семь дней.

`sync_from_remote(days=7)`

Настройте `storage.remote` или переменные S3 ниже. По умолчанию берутся семь дней. Существующие файлы пропускаются, по возможности загружаются базы RSS и поиска за те же даты. Проверьте `synced_dates`, `synced_rss_dates`, `synced_search_dates`, `skipped_dates` и `failed_dates`.

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

<a id="get_storage_status"></a>

### Q16 · Покажи размер архива и настройки удалённого хранилища.

`get_storage_status()`

Проверьте локальный путь, даты, параметры удалённого бакета и период автоматической загрузки.

<a id="list_available_dates"></a>

### Q17 · За какие даты есть локальные данные?

`list_available_dates(source="local")`

Для `source` выберите `local`, `remote` или `both` (по умолчанию). Разделы `news`, `rss` и `search` в `data.local` имеют свои даты. `both` позволяет найти общие и отсутствующие с одной стороны дни.

<a id="resolve_date_range"></a>

### Q18 · Определи последние семь дней по времени сервера.

`resolve_date_range(expression="last 7 days")`

Задавайте вопрос по-русски, а для `expression` используйте английский или китайский. `this week` охватывает дни с понедельника по сегодня, `last week` — прошлую неделю с понедельника по воскресенье, `last N days` включает сегодня. Передайте полученный `date_range` с полями `start` и `end` в следующий запрос.

<a id="articles"></a>

## Чтение статей

<a id="read_article"></a>

### Q19 · Прочитай статью по этой публичной ссылке и укажи используемый сервис.

`read_article(url="https://example.com/", provider="auto", timeout=30)`

Подставьте общедоступную ссылку из `search_news(query="AI", include_url=True)` или `live_web_search`. В режиме `auto` при наличии ключа сначала используется DeepSeek Fetch, а при ошибке или без ключа — Jina Reader. Выберите `deepseek` или `jina` для одного сервиса. Поля `data.provider`, `data.content` и `data.content_length` содержат сервис, текст Markdown и число символов.

<a id="read_articles_batch"></a>

### Q20 · Сравни статьи через Jina и укажи ссылки, которые не удалось открыть.

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

Обрабатываются первые пять URL. В `summary.skipped` указано число пропущенных ссылок, в `articles` — результат для каждой статьи. Оба инструмента принимают `provider` и `timeout` (по умолчанию 30 секунд на запрос, диапазон 10–60). Между запросами к Jina проходит не менее пяти секунд. Ссылки получает внешний сервис, поэтому исключите закрытые адреса и URL с ключами. Статьи с платным доступом могут быть неполными.

<a id="notify"></a>

## Отправка уведомлений

<a id="get_notification_channels"></a>

### Q21 · Какие каналы настроены? Пока ничего не отправляй.

`get_notification_channels()`

Показывает состояние и источник настроек девяти каналов. Задайте их через `notification.channels` в `config/config.yaml` или переменные окружения. При локальном запуске можно использовать `.env` в корне проекта. Перед отправкой проверьте адресатов.

| Канал | Формат | Переменные окружения |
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

### Q21.1 · Уточни формат Telegram и подготовь черновик.

`get_channel_format_guide(channel="telegram")`

Без `channel` выводятся правила форматирования и ограничения для всех каналов. Сообщения не отправляются.

<a id="send_notification"></a>

### Q21.2 · После подтверждения отправь сообщение только в Telegram.

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**Сообщение будет отправлено.** Поле `message` принимает Markdown, `title` необязательно. Если опустить `channels` или передать пустой список, сообщение уйдёт **во все настроенные каналы**. Сервер преобразует формат и разбивает длинный текст с учётом лимитов. Разделяйте URL вебхуков символом `;`. Порядок токенов и ID чатов Telegram должен совпадать. Перед повтором проверьте статус каждого канала.

<a id="tips"></a>

## Практические советы и устранение неполадок

- **ИИ сокращает список или пропускает записи:** попросите прямо: *«Выведи все возвращённые записи по порядку без сокращений и укажи их общее количество».*
- **Пустой ответ за вчера или прошлые даты:** сначала проверьте доступные даты по типам `news`, `rss` и `search` через `list_available_dates(source="local")` или подтяните архив через `sync_from_remote`.
- **Ошибка `401` или сбой подключения:** в режиме HTTP проверьте, что сервер слушает `127.0.0.1:3333/mcp`, а заголовок `Authorization: Bearer <token>` совпадает с `MCP_HTTP_TOKEN`; в режиме stdio клиент должен запускаться из корня проекта. Подробнее см. в [руководстве по удалённому доступу](https://trendradar.sandev.cc/ru/docs/mcp-remote/).
- **Пример цепочки из нескольких инструментов:** *«Сначала проверь через `list_available_dates` доступные даты за последнюю неделю, затем проанализируй динамику темы AI через `analyze_topic_trend`, сгруппируй повторы через `aggregate_news` и подготовь краткую сводку».*

[↑ TrendRadar](README-RU.md) · [Документация MCP](https://trendradar.sandev.cc/ru/docs/mcp-guide/) · [Подробный FAQ (EN)](README-MCP-FAQ-EN.md) · [MCP Server](mcp_server/server.py)
