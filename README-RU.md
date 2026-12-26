<!-- readme-meta: lang=ru tier=concise synced-app=v6.13.0 synced-mcp=v5.0.0 -->
<div align="center" id="trendradar">

<!-- sync:banner:start -->
<p align="center">
  <a href="https://github.com/sansan0/TrendRadar" title="TrendRadar">
    <img src="_image/banner.webp" alt="TrendRadar – Новостные сводки по вашим интересам" width="100%">
  </a>
</p>
<!-- sync:banner:end -->

Развёртывание за <strong>30 секунд</strong> — больше никакого бесконечного скроллинга, только новости, которые вам действительно важны

<!-- sync:site-links:start -->
<a href="https://trendradar.sandev.cc/ru/" title="Официальный сайт TrendRadar"><strong>🌐 Официальный сайт</strong></a> · <a href="https://trendradar.sandev.cc/ru/docs/quick-start/" title="Документация TrendRadar"><strong>📖 Документация</strong></a> · <a href="https://trendradar.sandev.cc/ru/docs/self-hosted-sources/" title="Настройка собственных источников новостей с помощью ИИ"><strong>Свои источники новостей с ИИ</strong></a>
<!-- sync:site-links:end -->

<!-- sync:feature-badges:start -->
[![RSS Сбор лент](https://img.shields.io/badge/RSS-%D0%A1%D0%B1%D0%BE%D1%80_%D0%BB%D0%B5%D0%BD%D1%82-CB4103?style=flat&labelColor=34495E&logo=rss&logoColor=white)](https://trendradar.sandev.cc/ru/docs/rss/)
[![Веб-поиск Темы](https://img.shields.io/badge/%D0%92%D0%B5%D0%B1--%D0%BF%D0%BE%D0%B8%D1%81%D0%BA-%D0%A2%D0%B5%D0%BC%D1%8B-0065E4?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/web-search/)
[![AI Отбор новостей](https://img.shields.io/badge/AI-%D0%9E%D1%82%D0%B1%D0%BE%D1%80_%D0%BD%D0%BE%D0%B2%D0%BE%D1%81%D1%82%D0%B5%D0%B9-4F46E5?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/ai-filter/)
[![AI Сводки](https://img.shields.io/badge/AI-%D0%A1%D0%B2%D0%BE%D0%B4%D0%BA%D0%B8-7C3AED?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/ai-analysis/)
[![MCP Анализ в чате](https://img.shields.io/badge/MCP-%D0%90%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7_%D0%B2_%D1%87%D0%B0%D1%82%D0%B5-C52477?style=flat&labelColor=34495E)](#mcp-clients)

[![WeCom Уведомления](https://img.shields.io/badge/WeCom-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![WeChat Уведомления](https://img.shields.io/badge/WeChat-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![Feishu Уведомления](https://img.shields.io/badge/Feishu-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![DingTalk Уведомления](https://img.shields.io/badge/DingTalk-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![Telegram Уведомления](https://img.shields.io/badge/Telegram-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
<br>
[![Почта Уведомления](https://img.shields.io/badge/%D0%9F%D0%BE%D1%87%D1%82%D0%B0-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![ntfy Уведомления](https://img.shields.io/badge/ntfy-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![Bark Уведомления](https://img.shields.io/badge/Bark-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![Slack Уведомления](https://img.shields.io/badge/Slack-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)
[![Webhook Уведомления](https://img.shields.io/badge/Webhook-%D0%A3%D0%B2%D0%B5%D0%B4%D0%BE%D0%BC%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ru/docs/push-channels/)

[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-4F46E5?style=flat&logo=githubactions&logoColor=white)](https://trendradar.sandev.cc/ru/docs/github-actions/)
[![Docker](https://img.shields.io/badge/Docker-0065E4?style=flat&logo=docker&logoColor=white)](https://trendradar.sandev.cc/ru/docs/docker/)
[![Локально](https://img.shields.io/badge/%D0%9B%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE-027968?style=flat&logo=python&logoColor=white)](https://trendradar.sandev.cc/ru/docs/local/)
[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-4F46E5?style=flat&logo=github&logoColor=white)](README-EN.md#web-deployment)
[![Cloudflare Pages](https://img.shields.io/badge/Cloudflare_Pages-CB4103?style=flat&logo=cloudflare&logoColor=white)](https://trendradar.sandev.cc/ru/docs/cloudflare/)
<!-- sync:feature-badges:end -->

<!-- sync:rank-badges:start -->
<a href="https://trendshift.io/repositories/14726?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-14726" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/14726/monthly" alt="sansan0%2FTrendRadar | Trendshift" width="250" height="55"/></a>
<a href="https://www.star-history.com/?type=date&repos=sansan0%2Ftrendradar" target="_blank" rel="noopener noreferrer"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/badge?repo=sansan0/trendradar&theme=dark" /><img alt="Star History Rank" src="https://api.star-history.com/badge?repo=sansan0/trendradar" width="196" height="55" /></picture></a>
<!-- sync:rank-badges:end -->

<!-- sync:core-badges:start -->
[![GitHub Stars](https://img.shields.io/github/stars/sansan0/TrendRadar?style=flat&labelColor=34495E&logo=github&logoColor=white&color=FFC21A)](https://github.com/sansan0/TrendRadar/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/sansan0/TrendRadar?style=flat&labelColor=34495E&logo=github&logoColor=white&color=4DE4BD)](https://github.com/sansan0/TrendRadar/network/members)
[![Follow @heysandev on X](https://img.shields.io/badge/follow-heysandev-D7373F?style=flat-square&logo=x&logoColor=white)](https://x.com/heysandev)
<br>
[![License](https://img.shields.io/badge/license-GPL--3.0-DDE7EF.svg?style=flat&labelColor=34495E)](LICENSE)
[![Version](https://img.shields.io/badge/version-v6.13.0-7C3AED.svg?style=flat&labelColor=34495E)](https://github.com/sansan0/TrendRadar)
[![MCP](https://img.shields.io/badge/MCP-v5.0.0-C52477.svg?style=flat&labelColor=34495E)](#mcp-clients)
[![TrendRadar Docker Pulls](https://img.shields.io/docker/pulls/wantcat/trendradar?style=flat&labelColor=34495E&color=58D5FF&logo=docker&logoColor=white&label=TrendRadar%20Pulls)](https://hub.docker.com/r/wantcat/trendradar)
[![MCP Docker Pulls](https://img.shields.io/docker/pulls/wantcat/trendradar-mcp?style=flat&labelColor=34495E&color=58D5FF&logo=docker&logoColor=white&label=MCP%20Pulls)](https://hub.docker.com/r/wantcat/trendradar-mcp)
<!-- sync:core-badges:end -->

</div>

<!-- sync:lang-bar:start -->
<div align="center">

[简体中文](README.md) | [繁體中文](README-ZH-TW.md) | [English](README-EN.md) | [한국어](README-KO.md) | [日本語](README-JA.md) | [Türkçe](README-TR.md) | Русский | [Deutsch](README-DE.md)

</div>
<!-- sync:lang-bar:end -->

<div align="center">

[Возможности](#features) · [Спонсоры](#sponsors) · [Релиз](#changelog) · [Быстрый старт](#quick-start) · [Настройка](#configuration) · [MCP и ИИ](#mcp-clients) · [Сообщество](#community) · [FAQ](https://trendradar.sandev.cc/ru/faq/)

</div>

> [!TIP]
> **Краткое руководство** — здесь собраны ключевые возможности, быстрый запуск и главные изменения на русском языке.  
> Полные пошаговые инструкции на русском доступны в **[Официальной документации](https://trendradar.sandev.cc/ru/docs/quick-start/)**, а полный справочник репозитория — в **[English README](README-EN.md)** и **[简体中文 README](README.md)**.

---

<a id="features"></a>

## ✨ Почему TrendRadar?

Лёгкий и простой в развёртывании агрегатор, который собирает новости по вашим темам в единую наглядную сводку:

| Направление | Что умеет | Документация (RU) |
| --- | --- | --- |
| **3 источника данных** | Рейтинги платформ (Zhihu, Weibo, Bilibili, iFeng и др.), собственные **RSS/Atom-ленты** и **веб-поиск по расписанию** для целевых тем | [Платформы](https://trendradar.sandev.cc/ru/docs/platforms/) · [RSS](https://trendradar.sandev.cc/ru/docs/rss/) · [Веб-поиск](https://trendradar.sandev.cc/ru/docs/web-search/) |
| **Двойная фильтрация** | Точный **DSL ключевых слов** (`+` обязательно, `!` исключить, `/regex/i`, `@лимит`) + опциональный **умный ИИ-фильтр** по интересам | [Ключевые слова](https://trendradar.sandev.cc/ru/docs/keywords/) · [ИИ-фильтр](https://trendradar.sandev.cc/ru/docs/ai-filter/) |
| **Доставка и ИИ** | 10 каналов уведомлений, 3 режима отправки (`daily` / `current` / `incremental`), расписание, **ИИ-аналитика** и **многоязычный перевод** | [Каналы](https://trendradar.sandev.cc/ru/docs/push-channels/) · [Расписание](https://trendradar.sandev.cc/ru/docs/scheduling/) · [ИИ-анализ](https://trendradar.sandev.cc/ru/docs/ai-analysis/) |
| **MCP-анализ с ИИ** | Встроенный **MCP-сервер (v5.0.0)** на 31 инструмент и 5 ресурсов для анализа новостей в Claude, Cursor, Cherry Studio и др. | [Настройка MCP](https://trendradar.sandev.cc/ru/docs/mcp/) · [MCP FAQ](README-MCP-FAQ-RU.md) |

<div align="center">

| HTML-отчёт | Уведомление | ИИ-аналитика |
| :---: | :---: | :---: |
| <img src="_image/github-pages.png" alt="HTML-отчёт" width="260"> | <img src="_image/feishu.jpg" alt="Пример уведомления" width="260"> | <img src="_image/ai.jpg" alt="Пример ИИ-анализа" width="260"> |

</div>

### 🎨 Визуальный редактор конфигурации (8 языков, включая русский)

**[Веб-редактор конфигурации](https://sansan0.github.io/TrendRadar/)** позволяет настроить источники, фильтры, расписание и ИИ прямо в браузере без ручной правки YAML. Пошаговый режим помогает быстро стартовать, а режим Pro открывает одновременное редактирование 7 файлов с предпросмотром и проверкой отличий ([руководство по редактору](https://trendradar.sandev.cc/ru/docs/editor/)).

<div align="center">
  <img src="_image/editor.png" alt="Визуальный редактор конфигурации TrendRadar" width="80%">
</div>

---

<a id="sponsors"></a>

## 🪄 Спонсоры

<!-- sync:sponsors:start -->
<p align="center">
<a href="https://trendradar.sandev.cc/ru/sponsors/">Хотите поддержать проект? Подробнее о спонсорстве и партнёрстве</a>
</p>
<!-- sync:sponsors:end -->

---

<a id="changelog"></a>

## 📝 Последний релиз

### 2026/12/18 · v6.13.0
- **Визуальный редактор** поддерживает 8 языков интерфейса (включая русский): пошаговый режим для быстрого старта и режим Pro для 7 файлов с предпросмотром и diff.
- **DeepSeek Flash** по умолчанию использует `deepseek/deepseek-flash` (существующие конфиги с `deepseek/deepseek-v4-flash` продолжают работать).
- **ИИ-анализ** обновлён до LiteLLM 1.114.1 с раздельной обработкой temperature для основной и резервной моделей и исправлением проверки токенизатора на Windows.
- **Локальная конфигурация** автоматически загружает `.env` в корне проекта при запуске и `--doctor` (переменные среды имеют приоритет).

### 2026/12/18 · mcp-v5.0.0

> [!IMPORTANT]
> **Критическое изменение для удалённых HTTP-клиентов:** адрес привязки по умолчанию изменён с `0.0.0.0` на `127.0.0.1`. Для доступа с других машин настройте [HTTPS-прокси с `MCP_HTTP_TOKEN`](https://trendradar.sandev.cc/ru/docs/mcp-remote/) или SSH-туннель. Локальные и stdio-клиенты изменений не требуют.

- **Опциональная HTTP-аутентификация:** при заданном `MCP_HTTP_TOKEN` каждый запрос требует `Authorization: Bearer <token>` (перед публикацией проверьте ответ `401` без токена).
- **Docker Compose и CLI:** `MCP_PORT` применяется только к порту хоста (внутри контейнера остаётся `3333`); параметры CLI корректно передаются при запуске.

<!-- sync:baseline-note:start -->
> 📌 Это краткое руководство соответствует **TrendRadar v6.13.0** · **MCP v5.0.0**. Полная история изменений и справочник: [Официальная документация](https://trendradar.sandev.cc/ru/docs/quick-start/) · [Полный список изменений (EN)](README-EN.md#-changelog) · [GitHub Releases](https://github.com/sansan0/TrendRadar/releases)
<!-- sync:baseline-note:end -->

---

<a id="quick-start"></a>

## 🚀 Быстрый старт

Выберите способ запуска, подходящий под ваши задачи:

| Способ | Кому подходит | Время | Документация (RU) |
| --- | --- | --- | --- |
| **Docker Compose** (рекомендуется) | Постоянная работа на сервере, VPS или NAS (включая MCP) | ~3 мин | [Развёртывание в Docker](https://trendradar.sandev.cc/ru/docs/docker/) |
| **Локально с `uv`** | Быстрая проверка на своём ПК (Windows / macOS / Linux) | ~2 мин | [Локальный запуск](https://trendradar.sandev.cc/ru/docs/local/) |
| **GitHub Actions** | Бесплатный запуск без собственного сервера | ~1 мин | [Настройка GitHub Actions](https://trendradar.sandev.cc/ru/docs/github-actions/) |
| **Cloudflare Pages** | Быстрый хостинг HTML-отчётов | ~2 мин | [Публикация в Cloudflare](https://trendradar.sandev.cc/ru/docs/cloudflare/) |

### Вариант 1 · Docker Compose (рекомендуется для постоянной работы)

```bash
git clone https://github.com/sansan0/TrendRadar.git
cd TrendRadar/docker
# Укажите ключи каналов и ИИ в локальном файле .env (не коммитьте его в Git)
docker compose up -d
```

### Вариант 2 · Локальный запуск через `uv` (быстрый тест)

Также доступны интерактивные скрипты `setup-windows-en.bat` и `setup-mac.sh`. Файл `.env` в корне проекта загружается автоматически:

```bash
git clone https://github.com/sansan0/TrendRadar.git
cd TrendRadar
uv sync --locked
uv run python -m trendradar --doctor
uv run python -m trendradar
```

### Вариант 3 · GitHub Actions (без своего сервера)

1. Нажмите вверху справа **Use this template → Create a new repository** (рекомендуется вместо обычного форка, чтобы избежать известных сбоев запуска [#606](https://github.com/sansan0/TrendRadar/issues/606)).
2. Добавьте ключи уведомлений и ИИ в **Settings → Secrets and variables → Actions** (при желании подключите S3/R2 для долговременного архива).
3. Выполните пробный запуск в **Actions → Get Hot News → Run workflow**.
4. **Цикл 7 дней и очистка журналов:** расписание останавливается через 7 дней. Для продления запустите **Actions → Check In → Run workflow** — **внимание:** `Check In` удаляет предыдущие логи запусков всех workflow в репозитории. Для постоянной работы без обслуживания лучше использовать Docker.

---

<a id="configuration"></a>

## ⚙️ Настройка и каналы уведомлений

### Основные файлы конфигурации

| Файл | Назначение | Примечания |
| --- | --- | --- |
| `config/config.yaml` | Платформы, RSS, веб-поиск, каналы, ИИ, хранилище | Шаблон с английскими комментариями: `config/config.en.yaml` |
| `config/frequency_words.txt` | Группы слов, `+` обязательно, `!` исключение, `/regex/i`, `@лимит` | Важно: слова с `!` применяются парсером ко всем группам; постоянные исключения лучше хранить в `[GLOBAL_FILTER]` |
| `config/timeline.yaml` | Расписание и включение каналов/ИИ по временным окнам | Удобно редактировать в [веб-редакторе](https://sansan0.github.io/TrendRadar/) |
| `config/search_queries.txt` | Темы для регулярного веб-поиска | См. [документацию веб-поиска](https://trendradar.sandev.cc/ru/docs/web-search/) |

**Поддерживаемые каналы (10):** `Telegram`, `Email`, `Slack`, `ntfy`, `Bark`, `Feishu (Lark)`, `DingTalk`, `WeCom (WeWork)`, `Personal WeChat` и `Generic Webhook` (Discord, Matrix, IFTTT и др.).

### Полный справочник на русском языке (Официальная документация)

| Тема | Визуально | Подробная документация (RU) |
| --- | --- | --- |
| Источники новостей, RSS и свои источники с ИИ | [Веб-редактор](https://sansan0.github.io/TrendRadar/) | [Платформы](https://trendradar.sandev.cc/ru/docs/platforms/) · [RSS](https://trendradar.sandev.cc/ru/docs/rss/) · [Свои источники](https://trendradar.sandev.cc/ru/docs/self-hosted-sources/) |
| Веб-поиск по расписанию | [Веб-редактор](https://sansan0.github.io/TrendRadar/) | [Настройка веб-поиска](https://trendradar.sandev.cc/ru/docs/web-search/) |
| DSL ключевых слов и умный ИИ-фильтр | [Веб-редактор](https://sansan0.github.io/TrendRadar/) | [Ключевые слова](https://trendradar.sandev.cc/ru/docs/keywords/) · [ИИ-фильтр](https://trendradar.sandev.cc/ru/docs/ai-filter/) |
| 10 каналов, мультиаккаунт и режимы отправки | — | [Каналы уведомлений](https://trendradar.sandev.cc/ru/docs/push-channels/) · [Режимы отправки](https://trendradar.sandev.cc/ru/docs/push-modes/) |
| ИИ-анализ, перевод и расписание | [Веб-редактор](https://sansan0.github.io/TrendRadar/) | [ИИ-анализ](https://trendradar.sandev.cc/ru/docs/ai-analysis/) · [ИИ-перевод](https://trendradar.sandev.cc/ru/docs/ai-translation/) · [Расписание](https://trendradar.sandev.cc/ru/docs/scheduling/) |
| Docker, Cloudflare Pages, S3/R2 и архитектура | — | [Docker](https://trendradar.sandev.cc/ru/docs/docker/) · [Cloudflare](https://trendradar.sandev.cc/ru/docs/cloudflare/) · [Хранилище](https://trendradar.sandev.cc/ru/docs/storage/) · [Архитектура](https://trendradar.sandev.cc/ru/docs/architecture/) |

---

<a id="mcp-clients"></a>

## 🔌 MCP-сервер и диалоговый анализ с ИИ

Встроенный **MCP-сервер (v5.0.0)** предоставляет **31 инструмент** и **5 ресурсов** для **Claude Desktop, Cursor, VS Code (Cline / Continue), Cherry Studio** и **MCP Inspector**. Вы можете искать новости, анализировать тренды и тональность, сравнивать периоды и отправлять готовые сводки прямо из чата.

<div align="center">
  <img src="_image/ai4.png" alt="Пример диалогового ИИ-анализа через TrendRadar MCP" width="600">
</div>

```bash
# 1) Локально через stdio (клиент запускает сервер в корне проекта)
uv run trendradar-mcp --transport stdio

# 2) Локально через Streamable HTTP (по умолчанию: http://127.0.0.1:3333/mcp)
uv run trendradar-mcp --transport http
```

Для удалённого доступа по HTTP задайте `MCP_HTTP_TOKEN` (`Authorization: Bearer <token>`), проверьте до публикации, что запрос без токена возвращает `401`, и используйте обратный HTTPS-прокси или SSH-туннель.

- **[Вопросы и ответы по MCP на русском (31 инструмент)](README-MCP-FAQ-RU.md)**
- **[Подключение MCP](https://trendradar.sandev.cc/ru/docs/mcp/)** · **[Руководство по MCP](https://trendradar.sandev.cc/ru/docs/mcp-guide/)** · **[Удалённый доступ](https://trendradar.sandev.cc/ru/docs/mcp-remote/)**

---

<a id="sanframe"></a>

## 🧩 Ещё один инструмент автора · SanFrame

<!-- sync:sanframe:start -->
<a href="https://ocr.sandev.cc/en/"><img src="_image/banner-sanframe.webp" alt="SanFrame — рабочее пространство для буфера обмена и файлов" width="100%"></a>

**Группируйте материалы простым перетаскиванием.** Собирайте скриншоты, скопированный текст и файлы локально на компьютере и перетаскивайте их в заметки, доски или планы. Исходные изображения всегда под рукой; ИИ-помощь и передача между устройствами подключаются по желанию.

**[Узнать больше и скачать SanFrame →](https://ocr.sandev.cc/en/)** · Windows / macOS · Все функции бесплатны · Без учётной записи · [Без телеметрии](https://ocr.sandev.cc/en/privacy/)
<!-- sync:sanframe:end -->

---

<a id="community"></a>

## 💬 Сообщество, благодарности и ссылки

- **Ошибки и предложения:** [GitHub Issues](https://github.com/sansan0/TrendRadar/issues) (приложите шаги воспроизведения и журналы)
- **Официальные разделы (RU):** [Сообщество](https://trendradar.sandev.cc/ru/community/) · [Частые вопросы (FAQ)](https://trendradar.sandev.cc/ru/faq/) · [Благодарности и участники](https://trendradar.sandev.cc/ru/credits/)
- **Указание авторства:** если вы используете идеи или код TrendRadar в своём проекте, будем признательны за ссылку на репозиторий. Спасибо GitHub и проекту [newsnow](https://github.com/ourongxing/newsnow) (соблюдайте разумную частоту запросов).

<details>
<summary>🌏 Китайское сообщество (WeChat / QQ) и другие проекты автора</summary>

<br>

<!-- sync:community-qr:start -->
<div align="center">

| WeChat-канал (на китайском) | QQ-группа (на китайском) |
| :---: | :---: |
| <img src="_image/weixin.png" width="500" title="TrendRadar WeChat Official Account (Chinese)"/> | <img src="_image/qq-group.png" alt="QR-код QQ-группы TrendRadar, номер группы 1007671021" width="150"/> |

</div>
<!-- sync:community-qr:end -->

- [ai-code-context-helper](https://github.com/sansan0/ai-code-context-helper) · [bilibili-comment-analyzer](https://github.com/sansan0/bilibili-comment-analyzer) · [mao-map](https://github.com/sansan0/mao-map)

</details>

---

<a id="star-history"></a>

## Star History

<!-- sync:star-history:start -->
<a href="https://www.star-history.com/?type=date&repos=sansan0%2Ftrendradar">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=sansan0/trendradar&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=sansan0/trendradar&type=date&legend=top-left" />
   <img alt="График Star History репозитория TrendRadar" src="https://api.star-history.com/chart?repos=sansan0/trendradar&type=date&legend=top-left" />
 </picture>
</a>
<!-- sync:star-history:end -->

---

<a id="license"></a>

## 📄 Лицензия

[GPL-3.0 License](LICENSE)

<div align="center">

[🔝 Наверх](#trendradar)

</div>
