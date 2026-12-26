<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README-MCP-FAQ.md) | [繁體中文](README-MCP-FAQ-ZH-TW.md) | [English](README-MCP-FAQ-EN.md) | [한국어](README-MCP-FAQ-KO.md) | [日本語](README-MCP-FAQ-JA.md) | Türkçe | [Русский](README-MCP-FAQ-RU.md) | [Deutsch](README-MCP-FAQ-DE.md)

</div>
<!-- sync:lang-bar:end -->

# TrendRadar MCP Hakkında Sık Sorulan Sorular

<!-- sync:mcp-faq-version:start -->
> MCP Server **v5.0.0** · 31 araç · 5 kaynak · [İstemci kurulumu ve uzaktan erişim](README-TR.md#mcp-clients) · [Resmî MCP belgeleri](https://trendradar.sandev.cc/tr/docs/mcp-guide/)
<!-- sync:mcp-faq-version:end -->

## İlk Bağlantı

1. Proje kök dizininde `uv sync --locked` komutunu çalıştırın. Yerel `stdio` modu için istemcinin bu dizinde `uv run trendradar-mcp --transport stdio` başlatmasını sağlayın. İstemci farklı bir klasörden başlıyorsa ana README'deki mutlak yol örneğini kullanın.
2. Streamable HTTP için `uv run trendradar-mcp --transport http` başlatın ve istemciyi `http://127.0.0.1:3333/mcp` adresine bağlayın. `MCP_HTTP_TOKEN` boşsa kimlik doğrulama kapalıdır. Bir değer tanımladıktan sonra sunucuyu yeniden başlatın ve her istekte `Authorization: Bearer <token>` başlığını gönderin. Uzaktan erişim için HTTPS ters vekil kurup tokensız isteklerin `401` döndürdüğünü doğrulayın veya SSH tüneli kullanın. Belirteç yalnızca HTTP için geçerlidir.
3. İlk olarak “Yerel arşivde hangi günlere ait veri var? `search_news` ile 1 Ocak 2026 tarihli 5 AI başlığını bağlantılarıyla bul.” diye deneyin. Depoda 2025-12-30 ile 2026-01-04 arasındaki örnek gündem ve RSS verileri bulunur. Soruları sohbete yazın; fonksiyon gösterimi istemcinin çağıracağı MCP aracını ve parametrelerini belirtir.

İstemcide araç çağrısı (tool calling) destekleyen istediğiniz bir yapay zekâ modelini seçin (Claude, OpenAI, Gemini, DeepSeek, Ollama, SiliconFlow vb.). Yerel verileri okumak için MCP sunucusunda model API anahtarı gerekmez. Daha fazla örnek ve istemci şablonu için [resmî MCP belgelerine](https://trendradar.sandev.cc/tr/docs/mcp-guide/) ve [ayrıntılı İngilizce MCP SSS sayfasına](README-MCP-FAQ-EN.md) göz atabilirsiniz.

## Araç Özeti

| Kategori | Araç | Örnek İstem |
| --- | --- | --- |
| [Gündem Listeleri](#news) | [`get_latest_news`](#get_latest_news) | Bugün Zhihu ve Weibo'dan toplanan 10 haberi bağlantılarıyla göster. |
| [Gündem Listeleri](#news) | [`get_news_by_date`](#get_news_by_date) | Dünkü 5 haberi bağlantılarıyla göster. |
| [Gündem Listeleri](#news) | [`get_trending_topics`](#get_trending_topics) | Bugünkü başlıklardan en sık geçen 20 terimi çıkar. |
| [Gündem Listeleri](#news) | [`search_news`](#search_news) | Örnek tarih aralığındaki AI haberlerini ağırlığa göre sıralayıp bağlantılarıyla göster. |
| [RSS Akışları](#rss) | [`get_latest_rss`](#get_latest_rss) | Son 3 günün 20 RSS kaydını özetleriyle göster. |
| [RSS Akışları](#rss) | [`search_rss`](#search_rss) | Son 14 günün RSS kayıtlarında Python ara. |
| [RSS Akışları](#rss) | [`get_rss_feeds_status`](#get_rss_feeds_status) | Bugün her RSS akışından kaç kayıt geldi? |
| [Web Araması](#web) | [`get_web_search_status`](#get_web_search_status) | Hangi arama konuları tanımlı ve bugün her konuda kaç sonuç bulundu? |
| [Web Araması](#web) | [`get_latest_web_search`](#get_latest_web_search) | Son 3 günün kaydedilmiş 10 web arama sonucunu ayrıntılı özetleriyle göster. |
| [Web Araması](#web) | [`search_web_history`](#search_web_history) | Yalnızca son 14 günün web arama arşivinde Python ara ve 10 sonuç göster. |
| [Web Araması](#web) | [`live_web_search`](#live_web_search) | Şu an python.org üzerinde son 30 günün sürümlerini ara; puanı en az 0,5 olan en çok 5 sonuç göster. |
| [Haber Arama](#search) | [`find_related_news`](#find_related_news) | Bugün “OpenAI” ile benzer başlıkları bağlantılarıyla bul. |
| [Analiz ve Raporlar](#analysis) | [`analyze_topic_trend`](#analyze_topic_trend) | Son 7 günde AI konusuna ilgi nasıl değişti? |
| [Analiz ve Raporlar](#analysis) | [`analyze_data_insights`](#analyze_data_insights) | Platformlar arasında AI ilgisini karşılaştır. |
| [Analiz ve Raporlar](#analysis) | [`analyze_sentiment`](#analyze_sentiment) | Bugünkü en önemli 20 AI başlığının tonunu bağlantılarıyla değerlendir. |
| [Analiz ve Raporlar](#analysis) | [`aggregate_news`](#aggregate_news) | Farklı platformlardaki benzer haberleri 20 grupta topla. |
| [Analiz ve Raporlar](#analysis) | [`generate_summary_report`](#generate_summary_report) | Son 7 gün için Markdown özet raporu oluştur. |
| [Analiz ve Raporlar](#analysis) | [`compare_periods`](#compare_periods) | Düne göre hangi konular yeni çıktı, hangileri geri çekildi? |
| [Sistem Yönetimi](#system) | [`get_current_config`](#get_current_config) | Web araması ayarlarını denetle ve API anahtarının tanımlı olup olmadığını göster. |
| [Sistem Yönetimi](#system) | [`get_system_status`](#get_system_status) | Sunucu durumunu ve veri istatistiklerini kontrol et. |
| [Sistem Yönetimi](#system) | [`check_version`](#check_version) | TrendRadar ve MCP sunucusu için yeni sürüm var mı? |
| [Sistem Yönetimi](#system) | [`trigger_crawl`](#trigger_crawl) | Şimdi Zhihu gündemini bağlantılarıyla çek ve yerel kopyasını kaydet. |
| [Depolama ve Tarihler](#storage) | [`sync_from_remote`](#sync_from_remote) | Son 7 günün eksik verilerini uzak depolamadan indir. |
| [Depolama ve Tarihler](#storage) | [`get_storage_status`](#get_storage_status) | Arşiv ne kadar yer kaplıyor ve uzak depolama etkin mi? |
| [Depolama ve Tarihler](#storage) | [`list_available_dates`](#list_available_dates) | Hangi günler için yerel veri mevcut? |
| [Depolama ve Tarihler](#storage) | [`resolve_date_range`](#resolve_date_range) | Sunucu saatine göre son 7 günü hesapla. |
| [Makale Okuma](#articles) | [`read_article`](#read_article) | Bu herkese açık URL'deki makaleyi oku ve kullanılan servisi belirt. |
| [Makale Okuma](#articles) | [`read_articles_batch`](#read_articles_batch) | Bu makaleleri Jina ile karşılaştır ve başarısız olanları listele. |
| [Bildirim Gönderme](#notify) | [`get_notification_channels`](#get_notification_channels) | Hangi bildirim kanalları yapılandırılmış? Henüz bir şey gönderme. |
| [Bildirim Gönderme](#notify) | [`get_channel_format_guide`](#get_channel_format_guide) | Telegram biçim kurallarını kontrol et ve bir taslak hazırla. |
| [Bildirim Gönderme](#notify) | [`send_notification`](#send_notification) | Onaydan sonra bu mesajı yalnızca Telegram'a gönder. |

<a id="resources"></a>

## Kullanılabilir Kaynaklar

İstemciniz kaynakları göstermiyorsa veya v5.0.0 sürümünde platform ya da anahtar kelime listesi boş dönüyorsa sağ sütundaki araçları kullanın.

| URI | İçerik | Alternatif Araç |
| --- | --- | --- |
| `config://platforms` | Etkin platform kimlikleri | `get_current_config(section="crawler")` |
| `config://rss-feeds` | Akış bazında bugünkü RSS sayıları | `get_rss_feeds_status()` |
| `data://available-dates` | Yerel verisi bulunan günler | `list_available_dates(source="local")` |
| `config://keywords` | Anahtar kelime grupları | `get_current_config(section="keywords")` |
| `config://search-queries` | Tanımlı web arama konuları | `get_web_search_status()` |

<a id="news"></a>

## Gündem Listeleri

<a id="get_latest_news"></a>

### Q1 · Bugün Zhihu ve Weibo'dan toplanan 10 haberi bağlantılarıyla göster.

`get_latest_news(platforms=["zhihu", "weibo"], limit=10, include_url=True)`

Bugüne ait yerel olarak kaydedilmiş haberleri okur. Varsayılan olarak tüm platformlardan bağlantısız en çok 50 kayıt döner; `include_url=True` bağlantıları ekler.

<a id="get_news_by_date"></a>

### Q2 · Dünkü 5 haberi bağlantılarıyla göster.

`get_news_by_date(date_range="yesterday", limit=5, include_url=True)`

Bugün ve son 365 gün desteklenir. Mevcut günleri Q17 ile kontrol edebilirsiniz; daha eski kayıtlar için Q4'teki aramayı kullanın.

Tarih verilmezse bugün kullanılır. `date_range` bir aralık içeriyorsa yalnızca `start` günü okunur. Birden fazla gün için `search_news` kullanın veya günleri ayrı ayrı sorgulayın.

<a id="get_trending_topics"></a>

### Q3 · Bugünkü başlıklardan en sık geçen 20 terimi çıkar.

`get_trending_topics(extract_mode="auto_extract", top_n=20)`

Varsayılan değerler `top_n=10` ve `config/frequency_words.txt` tabanlı `extract_mode="keywords"` şeklindedir. `auto_extract` terimleri doğrudan başlıklardan çıkarır. `current` ve `daily` şu anda aynı gün içi veriyi değerlendirir.

<a id="search_news"></a>

### Q4 · Örnek tarih aralığındaki AI haberlerini ağırlığa göre sıralayıp bağlantılarıyla göster.

`search_news(query="AI", date_range={"start":"2025-12-30","end":"2026-01-04"}, sort_by="weight", include_url=True)`

Tarih verilmezse gündem arşivindeki en son gün kullanılır. `search_mode` için `keyword`, `fuzzy` (varsayılan `threshold=0.6`) veya `entity`; `sort_by` için `relevance` (varsayılan), `weight` ve `date` seçilebilir.

<a id="rss"></a>

## RSS Akışları

<a id="get_latest_rss"></a>

### Q4.1 · Son 3 günün 20 RSS kaydını özetleriyle göster.

`get_latest_rss(days=3, limit=20, include_summary=True)`

Varsayılan olarak bugünden özetsiz en çok 50 kayıt gelir. Yinelenen URL'ler elenir, yeni yayınlar üstte yer alır. `feeds` ile belirli akış kimliklerini seçebilirsiniz.

<a id="search_rss"></a>

### Q4.2 · Son 14 günün RSS kayıtlarında Python ara.

`search_rss(keyword="Python", days=14, include_summary=True)`

Başlıklarda ve özetlerde arama yapar. Varsayılan olarak son 7 günden en çok 50 kayıt döner. Her iki RSS sorgusunda `days` değeri 1 ile 30 arasında olabilir.

<a id="get_rss_feeds_status"></a>

### Q4.3 · Bugün her RSS akışından kaç kayıt geldi?

`get_rss_feeds_status()`

`today_feeds` her akışın bugünkü kayıt sayısını, `available_dates` ve `total_dates` ise RSS arşivindeki günleri ve toplam gün sayısını gösterir.

### Q4.4 · Gündem listelerinde ve RSS'te AI ara; en çok 10 RSS sonucu ekle.

`search_news(query="AI", include_rss=True, rss_limit=10)`

Varsayılan olarak en çok 50 gündem sonucu döner; `include_rss=True` genellikle en çok 20 RSS kaydı ekler. Gündem listelerinde hiç eşleşme yoksa RSS araması atlanabilir; bu durumda `search_rss` aracını ayrı çağırın.

<a id="web"></a>

## Web Araması

<a id="get_web_search_status"></a>

### Q4.5 · Hangi arama konuları tanımlı ve bugün her konuda kaç sonuç bulundu?

`get_web_search_status()`

`config/search_queries.txt` içindeki konuları, bugünkü eşleşme sayılarını ve arşiv günlerini gösterir. Sağlayıcıyı ve anahtar durumunu `get_current_config(section="web_search")` ile denetleyebilirsiniz; anahtar değeri gizli kalır.

<a id="get_latest_web_search"></a>

### Q4.6 · Son 3 günün kaydedilmiş 10 web arama sonucunu ayrıntılı özetleriyle göster.

`get_latest_web_search(days=3, limit=10, include_summary=True)`

`output/search/{date}.db` dosyalarını okur ve günler arasında yinelenen URL'leri temizler. Varsayılan olarak bugünden kısa özetli en çok 50 sonuç döner. `topics` ile ad veya kimliğe göre filtreleyebilirsiniz.

<a id="search_web_history"></a>

### Q4.7 · Yalnızca son 14 günün web arama arşivinde Python ara ve 10 sonuç göster.

`search_web_history(keyword="Python", days=14, limit=10)`

Başlık, snippet ve özetlerde arama yapar. Varsayılan değer 7 gün ve en çok 50 sonuçtur. Her iki arşiv aracı `days` (1–30), `limit` (1–500), `topics` ve `include_summary` destekler ve harici arama API'si çağırmaz.

<a id="live_web_search"></a>

### Q4.8 · Şu an python.org üzerinde son 30 günün sürümlerini ara; puanı en az 0,5 olan en çok 5 sonuç göster.

`live_web_search(query="Python release site:python.org", count=5, freshness_days=30, min_score=0.5)`

Sorguyu doğrudan arama sağlayıcısına gönderir ve kullanım ücreti oluşturabilir. Sonuçlar otomatik arşivlenmez. `count` varsayılanı 10 (1–50), `freshness_days` varsayılanı 7'dir (0–365; 0 süre sınırını kaldırır). `min_score` 0–1, `min_authority` -1–4 aralığındadır (-1 filtreyi kapatır). `need_content=True` sayfa metnini ister.

> Varsayılan sağlayıcı DeepSeek'tir. `API_KEY_MISSING` alırsanız MCP sürecine `WEB_SEARCH_API_KEY` veya `DEEPSEEK_API_KEY` geçtiğini doğrulayın (DeepSeek modeli kullanırken `AI_API_KEY` yeniden kullanılabilir). Varsayılan Compose dosyası MCP kapsayıcısına yalnızca `TZ` ve `MCP_HTTP_TOKEN` aktarır; arama, depolama ve bildirim değişkenlerini `trendradar-mcp` servisine ayrıca tanımlayın. Anahtarları sohbete veya Git'e yazmayın.

<a id="search"></a>

## Haber Arama

<a id="find_related_news"></a>

### Q5 · Bugün “OpenAI” ile benzer başlıkları bağlantılarıyla bul.

`find_related_news(reference_title="OpenAI", threshold=0.5, include_url=True)`

Daha isabetli eşleşmeler için `reference_title` alanına tam bir başlık verin. Varsayılan olarak bugünden en çok 50 haber döner. Daha yüksek `threshold` (0–1) daha sıkı benzerlik ister.

<a id="analysis"></a>

## Analiz ve Raporlar

<a id="analyze_topic_trend"></a>

### Q6 · Son 7 günde AI konusuna ilgi nasıl değişti?

`analyze_topic_trend(topic="AI", analysis_type="trend", granularity="day")`

`trend` varsayılan olarak son 7 günü günlük adımlarla inceler; `lifecycle` bir konunun yaşam döngüsünü çıkarır. `viral` ve `predict` de `topic` parametresi ister ancak sıçrama ve tahminler için tüm konuları tarar. Tahminler kestirim niteliğindedir.

<a id="analyze_data_insights"></a>

### Q7 · Platformlar arasında AI ilgisini karşılaştır.

`analyze_data_insights(insight_type="platform_compare", topic="AI")`

`platform_activity` platform etkinlik düzeyini, `keyword_cooccur` ise birlikte geçen kavramları analiz eder (varsayılan `min_frequency=3`, `top_n=20`).

<a id="analyze_sentiment"></a>

### Q8 · Bugünkü en önemli 20 AI başlığının tonunu bağlantılarıyla değerlendir.

`analyze_sentiment(topic="AI", limit=20, include_url=True)`

Araç, tekilleştirilmiş başlıkları ve bir `ai_prompt` döner; yorumlamayı istemcideki model yapar. Varsayılan olarak ağırlığa göre en çok 50 kayıt gelir. Değerlendirmenin başlıklara dayandığını belirtmesini isteyin.

<a id="aggregate_news"></a>

### Q9 · Farklı platformlardaki benzer haberleri 20 grupta topla.

`aggregate_news(similarity_threshold=0.8, limit=20)`

Sonuç; temsilci başlık, kapsanan platformlar, en iyi sıralama ve ağırlık bilgisini içerir. Daha yüksek `similarity_threshold` (varsayılan 0,7) yalnızca daha yakın başlıkları birleştirir.

<a id="generate_summary_report"></a>

### Q10 · Son 7 gün için Markdown özet raporu oluştur.

`generate_summary_report(report_type="weekly")`

`daily` bugünü, `weekly` bugün dahil son 7 günü kapsar. Özel tarih aralığı için `date_range` verin. Raporu bildirim olarak göndermek ayrı bir adımdır.

<a id="compare_periods"></a>

### Q11 · Düne göre hangi konular yeni çıktı, hangileri geri çekildi?

`compare_periods(period1="yesterday", period2="today", compare_type="topic_shift")`

`period1` temel dönemdir. `overview`, `topic_shift` ve `platform_activity` desteklenir. Burada `last_week` ve `last_month` dün dahil son 7 ve 30 günü ifade eder; takvim haftası veya ayı için Q18'den aldığınız tarih aralıklarını kullanın.

<a id="system"></a>

## Sistem Yönetimi

<a id="get_current_config"></a>

### Q12 · Web araması ayarlarını denetle ve API anahtarının tanımlı olup olmadığını göster.

`get_current_config(section="web_search")`

`section` için `all` (varsayılan), `crawler`, `push`, `keywords`, `weights` ve `web_search` desteklenir. Etkin platform kimlikleri `crawler` altında listelenir.

<a id="get_system_status"></a>

### Q13 · Sunucu durumunu ve veri istatistiklerini kontrol et.

`get_system_status()`

Önce sürüm ve veri özetini denetleyin. Eksik günler varsa veri türüne göre ayrıntılı döküm için Q17'yi kullanın.

<a id="check_version"></a>

### Q13.1 · TrendRadar ve MCP sunucusu için yeni sürüm var mı?

`check_version()`

Kurulu sürümleri yayımlanmış sürümlerle çevrimiçi karşılaştırır. Gerekirse `proxy_url` verebilirsiniz. Bu çağrı güncelleme yüklemez.

<a id="trigger_crawl"></a>

### Q14 · Şimdi Zhihu gündemini bağlantılarıyla çek ve yerel kopyasını kaydet.

`trigger_crawl(platforms=["zhihu"], save_to_local=True, include_url=True)`

Varsayılan olarak etkin tüm platformlardan çeker (`include_url=False`). `save_to_local` değerinden bağımsız olarak yerel SQLite veritabanına yazmayı dener; `False` yalnızca ek TXT ve HTML dosyalarını atlar. Sadece mevcut veriyi okumak için `get_latest_news` veya `get_news_by_date` kullanın.

<a id="storage"></a>

## Depolama ve Tarihler

<a id="sync_from_remote"></a>

### Q15 · Son 7 günün eksik verilerini uzak depolamadan indir.

`sync_from_remote(days=7)`

`storage.remote` veya aşağıdaki S3 ortam değişkenlerini yapılandırın. Varsayılan olarak 7 gün kontrol edilir; mevcut yerel dosyalar korunur ve aynı günlerin RSS/arama veritabanları da mümkünse eşzamanlanır. Sonuçta `synced_dates`, `synced_rss_dates`, `synced_search_dates`, `skipped_dates` ve `failed_dates` alanlarını kontrol edin.

`S3_ENDPOINT_URL` · `S3_BUCKET_NAME` · `S3_ACCESS_KEY_ID` · `S3_SECRET_ACCESS_KEY`

<a id="get_storage_status"></a>

### Q16 · Arşiv ne kadar yer kaplıyor ve uzak depolama etkin mi?

`get_storage_status()`

Yerel depolama yolunu, mevcut günleri, kova adını ve otomatik çekim aralığını gösterir.

<a id="list_available_dates"></a>

### Q17 · Hangi günler için yerel veri mevcut?

`list_available_dates(source="local")`

`source` değeri `local`, `remote` veya `both` (varsayılan) olabilir. `data.local` altında `news`, `rss` ve `search` günlerini ayrı ayrı kontrol edin; `both` ortak ve tek taraflı günleri gösterir.

<a id="resolve_date_range"></a>

### Q18 · Sunucu saatine göre son 7 günü hesapla.

`resolve_date_range(expression="last 7 days")`

Sorunuzu Türkçe yazabilirsiniz; istemci `expression` parametresine İngilizce veya Çince ifade aktarır. `this week` Pazartesi'den bugüne, `last week` geçen Pazartesi'den Pazar'a, `last N days` bugün dahil son N günü verir. Dönen `start`/`end` değerlerini sonraki analiz çağrısına geçirin.

<a id="articles"></a>

## Makale Okuma

<a id="read_article"></a>

### Q19 · Bu herkese açık URL'deki makaleyi oku ve kullanılan servisi belirt.

`read_article(url="https://example.com/", provider="auto", timeout=30)`

Örnek adresi `search_news(query="AI", include_url=True)` veya `live_web_search` sonucundan aldığınız herkese açık bir bağlantıyla değiştirin. `auto` modunda anahtar varsa önce DeepSeek Fetch, yoksa veya hata olursa Jina Reader kullanılır. `deepseek` veya `jina` ile servisi sabitleyebilirsiniz. `data.provider`, `data.content` ve `data.content_length` alanları servisi, Markdown metni ve uzunluğu döner.

<a id="read_articles_batch"></a>

### Q20 · Bu makaleleri Jina ile karşılaştır ve başarısız olanları listele.

`read_articles_batch(urls=["https://example.com/", "https://example.org/"], provider="jina")`

Yalnızca ilk 5 URL işlenir; `summary.skipped` atlanan sayıyı, `articles` ise her bağlantının durumunu içerir. Her iki araç `provider` ve `timeout` (istek başına 10–60 sn, varsayılan 30) kabul eder. Jina istekleri arasında en az 5 saniye beklenir. Servis URL'leri görür; gizli veya imzalı bağlantılar vermeyin. Giriş veya ödeme duvarı erişimi engelleyebilir.

<a id="notify"></a>

## Bildirim Gönderme

<a id="get_notification_channels"></a>

### Q21 · Hangi bildirim kanalları yapılandırılmış? Henüz bir şey gönderme.

`get_notification_channels()`

Dokuz kanalın yapılandırmasını ve ayar kaynağını denetler. `config/config.yaml` içindeki `notification.channels` veya ortam değişkenlerini kullanın; yerel sunucu proje kökündeki `.env` dosyasını okuyabilir. Göndermeden önce alıcıları doğrulayın.

| Kanal | Biçim | Ortam Değişkenleri |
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

### Q21.1 · Telegram biçim kurallarını kontrol et ve bir taslak hazırla.

`get_channel_format_guide(channel="telegram")`

`channel` verilmezse tüm kanalların biçim kurallarını, sınırlarını ve ipuçlarını döner; hiçbir mesaj gönderilmez.

<a id="send_notification"></a>

### Q21.2 · Onaydan sonra bu mesajı yalnızca Telegram'a gönder.

`send_notification(message="**TrendRadar**", title="TrendRadar", channels=["telegram"])`

**Bu çağrı mesajı gerçekten gönderir.** `message` Markdown destekler, `title` isteğe bağlıdır. `channels` boş bırakılırsa mesaj **yapılandırılmış tüm kanallara** gider. Sunucu biçimi kanala göre dönüştürür ve uzun metinleri böler. Birden çok Webhook URL'sini `;` ile ayırın; Telegram belirteç ve sohbet kimliklerini aynı sırada yazın. Yeniden denemeden önce kanal bazında teslim durumunu kontrol edin.

<a id="tips"></a>

## Pratik İpuçları ve Sorun Giderme

- **Yapay zekâ sonuçları özetleyip bazılarını atlıyorsa:** Açıkça şu istemi verin: *“Dönen tüm kayıtları özetlemeden sırayla listele ve toplam kayıt sayısını belirt.”*
- **Dün veya geçmiş tarih sorgusu boş dönüyorsa:** Önce `list_available_dates(source="local")` ile `news` / `rss` / `search` için mevcut günleri denetleyin veya `sync_from_remote` ile uzak arşivden eşitleyin.
- **`401` veya bağlantı hatası alıyorsanız:** HTTP modunda sunucunun `127.0.0.1:3333/mcp` üzerinde çalıştığını ve `Authorization: Bearer <token>` başlığının `MCP_HTTP_TOKEN` ile eşleştiğini kontrol edin; stdio modunda istemcinin proje kökünden başladığını doğrulayın. Ayrıntılar için [uzaktan erişim rehberine](https://trendradar.sandev.cc/tr/docs/mcp-remote/) bakın.
- **Çok araçlı analiz istemi örneği:** *“Önce `list_available_dates` ile son 7 günün verisi olan günlerini kontrol et, ardından `analyze_topic_trend` ile AI eğilimini çıkar, `aggregate_news` ile benzer haberleri grupla ve kısa bir özet hazırla.”*

[↑ TrendRadar](README-TR.md) · [Resmî MCP Belgeleri](https://trendradar.sandev.cc/tr/docs/mcp-guide/) · [Ayrıntılı SSS (EN)](README-MCP-FAQ-EN.md) · [MCP Server](mcp_server/server.py)
