<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | [繁體中文](README-MCP-FAQ-ZH-TW.md) | [English](README-MCP-FAQ-EN.md) | [한국어](README-MCP-FAQ-KO.md) | [日本語](README-MCP-FAQ-JA.md) | [Türkçe](README-MCP-FAQ-TR.md) | [Русский](README-MCP-FAQ-RU.md) | Deutsch

</div>
<!-- sync:lang-bar:end -->

# Häufige Fragen zu TrendRadar MCP

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · 31 Werkzeuge · 5 Ressourcen · [Client-Einrichtung & Fernzugriff](README-DE.md#mcp-clients) · [Offizielle MCP-Doku](https://trendradar.sandev.cc/de/docs/mcp-guide/)
<!-- sync:mcp-faq-version:end -->

## Erste Verbindung

1. Führen Sie im Projektverzeichnis `uv sync --locked` aus. Für stdio startet der Client dort `uv run trendradar-mcp --transport stdio`. Bei einem anderen Arbeitsverzeichnis geben Sie den absoluten Pfad wie im README an.
2. Für Streamable HTTP starten Sie `uv run trendradar-mcp --transport http` und verbinden den Client mit `http://127.0.0.1:3333/mcp`. Bleibt `MCP_HTTP_TOKEN` leer, ist die Authentifizierung aus. Nach dem Setzen starten Sie den Server neu und senden bei jeder Anfrage `Authorization: Bearer <token>`. Für Fernzugriff richten Sie einen HTTPS-Reverse-Proxy ein und prüfen, ob Anfragen ohne Token `401` liefern, oder nutzen einen SSH-Tunnel. Der Token gilt nur für HTTP.
3. Probieren Sie „Für welche Tage liegen lokale Daten vor? Finde mit `search_news` fünf Schlagzeilen zu AI vom 1. Januar 2026 mit Links.“ Das Repository enthält Beispielranglisten und RSS-Einträge vom 30.12.2025 bis 04.01.2026. Geben Sie die Fragen im Chat ein. Die Funktionsschreibweise zeigt, welches MCP-Werkzeug der Client mit welchen Argumenten aufruft.

Wählen Sie im Client ein beliebiges KI-Modell mit Werkzeugunterstützung (z. B. Claude, OpenAI, Gemini, DeepSeek, Ollama oder SiliconFlow). Zum Lesen lokaler Daten benötigt der MCP-Server selbst keinen Modell-API-Schlüssel. Weitere Beispiele und Client-Vorlagen finden Sie in der [offiziellen MCP-Dokumentation](https://trendradar.sandev.cc/de/docs/mcp-guide/) sowie in der [vollständigen englischen MCP-FAQ](README-MCP-FAQ-EN.md).

## Werkzeugübersicht

| Bereich | Werkzeug | Beispielanfrage |
| --- | --- | --- |
| [Nachrichtenranglisten](#news) | [`get_latest_news`](#get_latest_news) | Zeige zehn heutige Meldungen von Zhihu und Weibo mit Links. |
| [Nachrichtenranglisten](#news) | [`get_news_by_date`](#get_news_by_date) | Zeige fünf Meldungen von gestern mit Links. |
| [Nachrichtenranglisten](#news) | [`get_trending_topics`](#get_trending_topics) | Ermittle die 20 häufigsten Begriffe aus heutigen Schlagzeilen. |
| [Nachrichtenranglisten](#news) | [`search_news`](#search_news) | Zeige Nachrichten über AI aus dem Beispielzeitraum nach Gewicht sortiert mit Links. |
| [RSS-Feeds](#rss) | [`get_latest_rss`](#get_latest_rss) | Zeige 20 RSS-Einträge der letzten drei Tage mit Zusammenfassungen. |
| [RSS-Feeds](#rss) | [`search_rss`](#search_rss) | Suche in den RSS-Einträgen der letzten 14 Tage nach Python. |
| [RSS-Feeds](#rss) | [`get_rss_feeds_status`](#get_rss_feeds_status) | Wie viele Einträge hat jeder Feed heute geliefert? |
| [Websuche](#web) | [`get_web_search_status`](#get_web_search_status) | Welche Suchen sind eingerichtet und wie viele Treffer gab es heute pro Thema? |
| [Websuche](#web) | [`get_latest_web_search`](#get_latest_web_search) | Zeige zehn gespeicherte Treffer der letzten drei Tage mit ausführlichen Zusammenfassungen. |
| [Websuche](#web) | [`search_web_history`](#search_web_history) | Suche nur im Sucharchiv der letzten 14 Tage nach Python und zeige zehn Treffer. |
| [Websuche](#web) | [`live_web_search`](#live_web_search) | Suche jetzt auf python.org nach Veröffentlichungen der letzten 30 Tage. Zeige bis zu fünf Treffer mit einer Bewertung ab 0,5. |
| [Nachrichtensuche](#search) | [`find_related_news`](#find_related_news) | Finde heute ähnliche Überschriften zu „OpenAI“ mit Links. |
| [Analysen und Berichte](#analysis) | [`analyze_topic_trend`](#analyze_topic_trend) | Wie hat sich das Interesse an AI in sieben Tagen entwickelt? |
| [Analysen und Berichte](#analysis) | [`analyze_data_insights`](#analyze_data_insights) | Vergleiche das Interesse an AI auf den einzelnen Plattformen. |
| [Analysen und Berichte](#analysis) | [`analyze_sentiment`](#analyze_sentiment) | Bewerte den Ton der 20 wichtigsten heutigen Meldungen zu AI und belege ihn mit Links. |
| [Analysen und Berichte](#analysis) | [`aggregate_news`](#aggregate_news) | Fasse ähnliche Meldungen verschiedener Plattformen zu 20 Gruppen zusammen. |
| [Analysen und Berichte](#analysis) | [`generate_summary_report`](#generate_summary_report) | Erstelle einen Markdown-Bericht für die letzten sieben Tage. |
| [Analysen und Berichte](#analysis) | [`compare_periods`](#compare_periods) | Welche Themen kamen seit gestern hinzu, welche verloren an Aufmerksamkeit? |
| [Systemverwaltung](#system) | [`get_current_config`](#get_current_config) | Prüfe die Websuche und zeige, ob ein Schlüssel eingerichtet ist. |
| [Systemverwaltung](#system) | [`get_system_status`](#get_system_status) | Prüfe den Serverzustand und die Datenstatistik. |
| [Systemverwaltung](#system) | [`check_version`](#check_version) | Gibt es Updates für TrendRadar und den MCP-Server? |
| [Systemverwaltung](#system) | [`trigger_crawl`](#trigger_crawl) | Rufe jetzt die Zhihu-Rangliste mit Links ab und speichere einen Schnappschuss. |
| [Speicher und Datumsangaben](#storage) | [`sync_from_remote`](#sync_from_remote) | Lade fehlende Daten der letzten sieben Tage aus dem entfernten Speicher. |
| [Speicher und Datumsangaben](#storage) | [`get_storage_status`](#get_storage_status) | Wie viel Speicher belegt das Archiv und ist der entfernte Speicher eingerichtet? |
| [Speicher und Datumsangaben](#storage) | [`list_available_dates`](#list_available_dates) | Für welche Tage gibt es lokale Daten? |
| [Speicher und Datumsangaben](#storage) | [`resolve_date_range`](#resolve_date_range) | Berechne die letzten sieben Tage nach Serverzeit. |
| [Artikel lesen](#articles) | [`read_article`](#read_article) | Lies den Artikel unter dieser öffentlichen URL und nenne den verwendeten Dienst. |
| [Artikel lesen](#articles) | [`read_articles_batch`](#read_articles_batch) | Vergleiche diese Artikel mit Jina und liste fehlgeschlagene Abrufe auf. |
| [Benachrichtigungen senden](#notify) | [`get_notification_channels`](#get_notification_channels) | Welche Benachrichtigungskanäle sind eingerichtet? Sende noch nichts. |
| [Benachrichtigungen senden](#notify) | [`get_channel_format_guide`](#get_channel_format_guide) | Prüfe die Formatregeln für Telegram und erstelle einen Entwurf. |
| [Benachrichtigungen senden](#notify) | [`send_notification`](#send_notification) | Sende diese Nachricht nach Freigabe ausschließlich an Telegram. |

<a id="resources"></a>

## Verfügbare Ressourcen

Zeigt der Client keine Ressourcen an oder sind die Plattformen oder Schlagwortgruppen in v5.0.0 leer, prüfen Sie die Daten mit den Werkzeugen in der rechten Spalte.

| URI | Inhalt | Werkzeug |
| --- | --- | --- |
| `config://platforms` | IDs aktiver Plattformen | `get_current_config(section="crawler")` |
| `config://rss-feeds` | Heutige Einträge je RSS-Feed | `get_rss_feeds_status()` |
| `data://available-dates` | Tage mit lokalen Daten | `list_available_dates(source="local")` |
| `config://keywords` | Schlagwortgruppen | `get_current_config(section="keywords")` |
| `config://search-queries` | Eingerichtete Suchthemen | `get_web_search_status()` |

<a id="news"></a>

## Nachrichtenranglisten

<a id="get_latest_news"></a>

### Q1 · Zeige zehn heutige Meldungen von Zhihu und Weibo mit Links.

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

Liest die lokal gespeicherten Meldungen des heutigen Tages. Standardmäßig werden bis zu 50 Treffer aller Plattformen ohne Links geliefert. Mit `include_url=True` erhalten Sie die URLs.

<a id="get_news_by_date"></a>

### Q2 · Zeige fünf Meldungen von gestern mit Links.

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

Zulässig sind heute und die letzten 365 Tage. Prüfen Sie verfügbare Tage mit Q17. Ältere Einträge finden Sie über die Stichwortsuche in Q4.

Ohne Datum gilt der heutige Tag. Bei einem Zeitraum in `date_range` zählt nur der Tag `start`. Für mehrere Tage verwenden Sie `search_news` oder fragen jeden Tag einzeln ab.

<a id="get_trending_topics"></a>

### Q3 · Ermittle die 20 häufigsten Begriffe aus heutigen Schlagzeilen.

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

Standardmäßig gelten `top_n=10` und `extract_mode="keywords"` aus `config/frequency_words.txt`. `auto_extract` ermittelt Begriffe aus den Titeln. `current` und `daily` werten derzeit dieselben Tagesdaten aus.

<a id="search_news"></a>

### Q4 · Zeige Nachrichten über AI aus dem Beispielzeitraum nach Gewicht sortiert mit Links.

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

Ohne Datum gilt der jüngste Tag im Ranglistenarchiv. `search_mode` akzeptiert `keyword`, `fuzzy` (voreingestellt `threshold=0.6`) oder `entity`. `sort_by` erlaubt `relevance` (Standard), `weight` und `date`.

<a id="rss"></a>

## RSS-Feeds

<a id="get_latest_rss"></a>

### Q4.1 · Zeige 20 RSS-Einträge der letzten drei Tage mit Zusammenfassungen.

`get_latest_rss(days=3, limit=20, include_summary=True)`

Standardmäßig kommen bis zu 50 heutige Einträge ohne Zusammenfassung. Doppelte URLs entfallen, neue Veröffentlichungen stehen oben. Mit `feeds` wählen Sie Feed-IDs aus.

<a id="search_rss"></a>

### Q4.2 · Suche in den RSS-Einträgen der letzten 14 Tage nach Python.

`search_rss(keyword="Python", days=14, include_summary=True)`

Durchsucht Titel und Zusammenfassungen. Standardmäßig bis zu 50 Treffer aus sieben Tagen. Beide RSS-Abfragen erlauben über `days` einen Zeitraum von 1 bis 30 Tagen.

<a id="get_rss_feeds_status"></a>

### Q4.3 · Wie viele Einträge hat jeder Feed heute geliefert?

`get_rss_feeds_status()`

`today_feeds` enthält die heutigen Zahlen pro Feed. `available_dates` und `total_dates` zeigen die Tage im RSS-Archiv und deren Anzahl.

### Q4.4 · Suche nach AI in Ranglisten und RSS mit höchstens zehn RSS-Treffern.

`search_news(query="AI", include_rss=True, rss_limit=10)`

Standardmäßig erscheinen bis zu 50 Ranglistentreffer. `include_rss=True` ergänzt normalerweise bis zu 20 RSS-Einträge. Bleibt die Rangliste ohne Treffer, kann die RSS-Suche entfallen. Fragen Sie dann `search_rss` separat ab.

<a id="web"></a>

## Websuche

<a id="get_web_search_status"></a>

### Q4.5 · Welche Suchen sind eingerichtet und wie viele Treffer gab es heute pro Thema?

`get_web_search_status()`

Zeigt Themen aus `config/search_queries.txt`, heutige Trefferzahlen und Archivtage. Mit `get_current_config(section="web_search")` prüfen Sie den Anbieter und sehen, ob ein Schlüssel hinterlegt ist. Sein Wert bleibt verborgen.

<a id="get_latest_web_search"></a>

### Q4.6 · Zeige zehn gespeicherte Treffer der letzten drei Tage mit ausführlichen Zusammenfassungen.

`get_latest_web_search(days=3, limit=10, include_summary=True)`

Liest `output/search/{date}.db` und entfernt doppelte URLs über Tagesgrenzen hinweg. Standardmäßig erscheinen bis zu 50 heutige Treffer mit kurzen Auszügen. Mit `topics` filtern Sie nach Namen oder IDs.

<a id="search_web_history"></a>

### Q4.7 · Suche nur im Sucharchiv der letzten 14 Tage nach Python und zeige zehn Treffer.

`search_web_history(keyword="Python", days=14, limit=10)`

Durchsucht Titel, Auszüge und Zusammenfassungen. Voreingestellt sind bis zu 50 Treffer aus sieben Tagen. Beide Archivabfragen unterstützen `days` (1–30), `limit` (1–500), `topics` und `include_summary` und kommen ohne Aufrufe der Such-API aus.

<a id="live_web_search"></a>

### Q4.8 · Suche jetzt auf python.org nach Veröffentlichungen der letzten 30 Tage. Zeige bis zu fünf Treffer mit einer Bewertung ab 0,5.

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

Der Anbieter erhält die Suchanfrage und kann sie abrechnen. Treffer werden nicht automatisch archiviert. `count` steht auf 10 (1–50), `freshness_days` auf 7 (0–365, 0 hebt die Zeitgrenze auf). `min_score` reicht von 0 bis 1, `min_authority` von −1 bis 4 (−1 deaktiviert den Filter). `need_content=True` fordert den Seitentext an.

> Standardanbieter ist DeepSeek. Prüfen Sie bei `API_KEY_MISSING`, ob der MCP-Prozess `WEB_SEARCH_API_KEY` oder `DEEPSEEK_API_KEY` erhält. Mit einem DeepSeek-Modell lässt sich `AI_API_KEY` wiederverwenden. Die mitgelieferte Compose-Datei übergibt nur `TZ` und `MCP_HTTP_TOKEN` an den MCP-Container. Übergeben Sie Variablen für Suche, Speicher und Benachrichtigungen separat an `trendradar-mcp`. Schlüssel gehören auf den Server und weder in den Chat noch in Git.

<a id="search"></a>

## Nachrichtensuche

<a id="find_related_news"></a>

### Q5 · Finde heute ähnliche Überschriften zu „OpenAI“ mit Links.

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

Verwenden Sie in `reference_title` für gezieltere Treffer eine ganze Überschrift. Standardmäßig bis zu 50 Meldungen von heute. Ein höherer Wert für `threshold` (0–1) verlangt größere Ähnlichkeit.

<a id="analysis"></a>

## Analysen und Berichte

<a id="analyze_topic_trend"></a>

### Q6 · Wie hat sich das Interesse an AI in sieben Tagen entwickelt?

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

`trend` wertet standardmäßig sieben Tage in Tagesschritten aus, `lifecycle` den Lebenszyklus eines Themas. `viral` und `predict` verlangen ebenfalls `topic`, betrachten für Ausschläge und Prognosen aber alle Themen. Prognosen sind Schätzungen.

<a id="analyze_data_insights"></a>

### Q7 · Vergleiche das Interesse an AI auf den einzelnen Plattformen.

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

`platform_activity` untersucht die Aktivität der Plattformen, `keyword_cooccur` das gemeinsame Auftreten von Begriffen. Dafür gelten standardmäßig `min_frequency=3` und `top_n=20`.

<a id="analyze_sentiment"></a>

### Q8 · Bewerte den Ton der 20 wichtigsten heutigen Meldungen zu AI und belege ihn mit Links.

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

Das Werkzeug gibt bereinigte Schlagzeilen und `ai_prompt` zurück. Die Auswertung übernimmt das Modell im Client. Standardmäßig kommen bis zu 50 Einträge nach Gewicht. Lassen Sie die Bewertung als Analyse der Überschriften kennzeichnen.

<a id="aggregate_news"></a>

### Q9 · Fasse ähnliche Meldungen verschiedener Plattformen zu 20 Gruppen zusammen.

`aggregate_news(similarity_threshold=0.8, limit=20)`

Das Ergebnis enthält Leittitel, vertretene Plattformen, beste Platzierung und Gewicht. Ein höherer `similarity_threshold` (Standard 0,7) gruppiert nur enger verwandte Titel.

<a id="generate_summary_report"></a>

### Q10 · Erstelle einen Markdown-Bericht für die letzten sieben Tage.

`generate_summary_report(report_type="weekly")`

`daily` erfasst heute, `weekly` die letzten sieben Tage einschließlich heute. Eigene Zeiträume legen Sie über `date_range` fest. Der Versand ist ein separater Schritt.

<a id="compare_periods"></a>

### Q11 · Welche Themen kamen seit gestern hinzu, welche verloren an Aufmerksamkeit?

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

`period1` ist der Ausgangszeitraum. Möglich sind `overview`, `topic_shift` und `platform_activity`. `last_week` und `last_month` bezeichnen hier 7 bzw. 30 Tage bis einschließlich gestern. Für Kalenderwochen oder -monate übergeben Sie die beiden Zeiträume aus Q18.

<a id="system"></a>

## Systemverwaltung

<a id="get_current_config"></a>

### Q12 · Prüfe die Websuche und zeige, ob ein Schlüssel eingerichtet ist.

`get_current_config(section="web_search")`

`section` unterstützt `all` (Standard), `crawler`, `push`, `keywords`, `weights` und `web_search`. Unter `crawler` stehen die verfügbaren Plattform-IDs.

<a id="get_system_status"></a>

### Q13 · Prüfe den Serverzustand und die Datenstatistik.

`get_system_status()`

Prüfen Sie zunächst Version und Datenbestand. Fehlen einzelne Tage, hilft die Aufschlüsselung nach Datenart in Q17.

<a id="check_version"></a>

### Q13.1 · Gibt es Updates für TrendRadar und den MCP-Server?

`check_version()`

Vergleicht die installierten Versionen online mit den veröffentlichten Versionen. Bei Bedarf geben Sie `proxy_url` an. Der Aufruf installiert keine Updates.

<a id="trigger_crawl"></a>

### Q14 · Rufe jetzt die Zhihu-Rangliste mit Links ab und speichere einen Schnappschuss.

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

Der Abruf kontaktiert standardmäßig alle aktiven Plattformen, `include_url=False`. Unabhängig von `save_to_local` versucht der Server, in die lokale SQLite-Datenbank zu schreiben. Der Standardwert `False` lässt die zusätzlichen TXT- und HTML-Dateien weg. Zum reinen Lesen verwenden Sie `get_latest_news` oder `get_news_by_date`.

<a id="storage"></a>

## Speicher und Datumsangaben

<a id="sync_from_remote"></a>

### Q15 · Lade fehlende Daten der letzten sieben Tage aus dem entfernten Speicher.

`sync_from_remote(days=7)`

Konfigurieren Sie `storage.remote` oder die folgenden S3-Variablen. Standardmäßig werden sieben Tage geprüft. Bestehende Dateien bleiben erhalten, RSS- und Suchdatenbanken derselben Tage werden nach Möglichkeit mitgeladen. Prüfen Sie `synced_dates`, `synced_rss_dates`, `synced_search_dates`, `skipped_dates` und `failed_dates`.

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

<a id="get_storage_status"></a>

### Q16 · Wie viel Speicher belegt das Archiv und ist der entfernte Speicher eingerichtet?

`get_storage_status()`

Kontrollieren Sie lokalen Pfad, verfügbare Tage, Bucket und Zeitraum des automatischen Abrufs.

<a id="list_available_dates"></a>

### Q17 · Für welche Tage gibt es lokale Daten?

`list_available_dates(source="local")`

`source` kann `local`, `remote` oder `both` (Standard) sein. Prüfen Sie unter `data.local` getrennt `news`, `rss` und `search`. `both` zeigt gemeinsame und nur einseitig vorhandene Tage.

<a id="resolve_date_range"></a>

### Q18 · Berechne die letzten sieben Tage nach Serverzeit.

`resolve_date_range(expression="last 7 days")`

Fragen Sie auf Deutsch. Für `expression` verwendet der Client Englisch oder Chinesisch. `this week` reicht von Montag bis heute, `last week` von Montag bis Sonntag der Vorwoche. `last N days` schließt heute ein. Übergeben Sie das zurückgegebene `date_range` mit `start` und `end` an die nächste Analyse.

<a id="articles"></a>

## Artikel lesen

<a id="read_article"></a>

### Q19 · Lies den Artikel unter dieser öffentlichen URL und nenne den verwendeten Dienst.

`read_article(url="https://example.com/", provider="auto", timeout=30)`

Ersetzen Sie die Beispieladresse durch einen öffentlichen Link aus `search_news(query="AI", include_url=True)` oder `live_web_search`. Bei `auto` wird mit Schlüssel zuerst DeepSeek Fetch verwendet. Ohne Schlüssel oder bei einem Fehler übernimmt Jina Reader. `deepseek` oder `jina` legen den Dienst fest. `data.provider`, `data.content` und `data.content_length` liefern Dienst, Markdown-Text und Zeichenzahl.

<a id="read_articles_batch"></a>

### Q20 · Vergleiche diese Artikel mit Jina und liste fehlgeschlagene Abrufe auf.

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

Nur die ersten fünf URLs werden verarbeitet. `summary.skipped` enthält die Zahl der übersprungenen Links, `articles` den jeweiligen Status. Beide Werkzeuge erlauben `provider` und `timeout` (10–60 Sekunden je Anfrage, Standard 30). Zwischen Jina-Anfragen liegen mindestens fünf Sekunden. Der Dienst erhält die URLs. Verwenden Sie keine privaten oder signierten Links. Login und Bezahlschranken können den Abruf einschränken.

<a id="notify"></a>

## Benachrichtigungen senden

<a id="get_notification_channels"></a>

### Q21 · Welche Benachrichtigungskanäle sind eingerichtet? Sende noch nichts.

`get_notification_channels()`

Prüft Konfiguration und Herkunft der Einstellungen für neun Kanäle. Nutzen Sie `notification.channels` in `config/config.yaml` oder Umgebungsvariablen. Lokal kann der Server die `.env` im Projektverzeichnis laden. Prüfen Sie die Empfänger vor dem Versand.

| Kanal | Format | Umgebungsvariablen |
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

### Q21.1 · Prüfe die Formatregeln für Telegram und erstelle einen Entwurf.

`get_channel_format_guide(channel="telegram")`

Ohne `channel` erhalten Sie Formate, Einschränkungen und Hinweise für alle Kanäle. Dabei wird nichts versendet.

<a id="send_notification"></a>

### Q21.2 · Sende diese Nachricht nach Freigabe ausschließlich an Telegram.

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**Dieser Aufruf versendet die Nachricht.** `message` erlaubt Markdown, `title` ist optional. Fehlt `channels` oder ist die Liste leer, geht die Nachricht an **alle eingerichteten Kanäle**. Der Server passt das Format an und teilt lange Texte nach Kanalgrenzen auf. Trennen Sie Webhook-URLs mit `;` und ordnen Sie Telegram-Token und Chat-IDs in derselben Reihenfolge an. Prüfen Sie vor einer Wiederholung die Zustellung je Kanal.

<a id="tips"></a>

## Tipps & Fehlerbehebung

- **Die KI fasst Ergebnisse zusammen oder lässt Einträge weg:** Bitten Sie ausdrücklich um: *„Liste alle zurückgegebenen Einträge der Reihe nach ohne Zusammenfassung auf und nenne die Gesamtzahl.“*
- **Leere Antwort bei historischen Daten (z. B. gestern):** Prüfen Sie zuerst mit `list_available_dates(source="local")` die vorhandenen Tage für `news`, `rss` und `search`, oder synchronisieren Sie fehlende Tage per `sync_from_remote`.
- **`401` oder Verbindungsfehler:** Prüfen Sie bei HTTP, ob der Server lokal auf `127.0.0.1:3333/mcp` läuft und der Header `Authorization: Bearer <token>` exakt zu `MCP_HTTP_TOKEN` passt; bei stdio muss der Client im Projektverzeichnis starten. Siehe [Fernzugriff-Doku](https://trendradar.sandev.cc/de/docs/mcp-remote/).
- **Mehrstufiger Analyse-Prompt:** *„Prüfe zuerst mit `list_available_dates` die verfügbaren Tage der letzten Woche, analysiere dann mit `analyze_topic_trend` den Verlauf zu AI, fasse Duplikate per `aggregate_news` zusammen und erstelle einen kurzen Bericht.“*

[↑ TrendRadar](README-DE.md) · [Offizielle MCP-Doku](https://trendradar.sandev.cc/de/docs/mcp-guide/) · [Ausführliche FAQ (EN)](README-MCP-FAQ-EN.md) · [MCP Server](mcp_server/server.py)
