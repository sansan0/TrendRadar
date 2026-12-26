<!-- readme-meta: lang=ja tier=concise synced-app=v6.13.0 synced-mcp=v5.0.0 -->
<div align="center" id="trendradar">

<!-- sync:banner:start -->
<p align="center">
  <a href="https://github.com/sansan0/TrendRadar" title="TrendRadar">
    <img src="_image/banner.webp" alt="TrendRadar – 興味に合わせたニュースブリーフィング" width="100%">
  </a>
</p>
<!-- sync:banner:end -->

最速 <strong>30 秒</strong>で導入できるトレンド収集アシスタント —— 無駄なスクロールをやめて、本当に気になるニュースだけをキャッチ

<!-- sync:site-links:start -->
<a href="https://trendradar.sandev.cc/ja/" title="TrendRadar 公式サイト"><strong>🌐 公式サイト</strong></a> · <a href="https://trendradar.sandev.cc/ja/docs/quick-start/" title="TrendRadar 公式ドキュメント"><strong>📖 公式ドキュメント</strong></a> · <a href="https://trendradar.sandev.cc/ja/docs/self-hosted-sources/" title="AI による独自ランキングソース構築ガイド"><strong>AI で独自ニュースソース構築</strong></a>
<!-- sync:site-links:end -->

<!-- sync:feature-badges:start -->
[![RSS フィード集約](https://img.shields.io/badge/RSS-%E3%83%95%E3%82%A3%E3%83%BC%E3%83%89%E9%9B%86%E7%B4%84-CB4103?style=flat&labelColor=34495E&logo=rss&logoColor=white)](https://trendradar.sandev.cc/ja/docs/rss/)
[![ウェブ検索 トピック追跡](https://img.shields.io/badge/%E3%82%A6%E3%82%A7%E3%83%96%E6%A4%9C%E7%B4%A2-%E3%83%88%E3%83%94%E3%83%83%E3%82%AF%E8%BF%BD%E8%B7%A1-0065E4?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/web-search/)
[![AI 記事の選別](https://img.shields.io/badge/AI-%E8%A8%98%E4%BA%8B%E3%81%AE%E9%81%B8%E5%88%A5-4F46E5?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/ai-filter/)
[![AI 分析レポート配信](https://img.shields.io/badge/AI-%E5%88%86%E6%9E%90%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E9%85%8D%E4%BF%A1-7C3AED?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/ai-analysis/)
[![MCP 対話型分析](https://img.shields.io/badge/MCP-%E5%AF%BE%E8%A9%B1%E5%9E%8B%E5%88%86%E6%9E%90-C52477?style=flat&labelColor=34495E)](#mcp-clients)

[![WeCom 通知](https://img.shields.io/badge/WeCom-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![WeChat 通知](https://img.shields.io/badge/WeChat-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![Feishu 通知](https://img.shields.io/badge/Feishu-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![DingTalk 通知](https://img.shields.io/badge/DingTalk-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![Telegram 通知](https://img.shields.io/badge/Telegram-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
<br>
[![メール 通知](https://img.shields.io/badge/%E3%83%A1%E3%83%BC%E3%83%AB-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![ntfy 通知](https://img.shields.io/badge/ntfy-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![Bark 通知](https://img.shields.io/badge/Bark-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![Slack 通知](https://img.shields.io/badge/Slack-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)
[![Webhook 通知](https://img.shields.io/badge/Webhook-%E9%80%9A%E7%9F%A5-DDE7EF?style=flat&labelColor=34495E)](https://trendradar.sandev.cc/ja/docs/push-channels/)

[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-4F46E5?style=flat&logo=githubactions&logoColor=white)](https://trendradar.sandev.cc/ja/docs/github-actions/)
[![Docker](https://img.shields.io/badge/Docker-0065E4?style=flat&logo=docker&logoColor=white)](https://trendradar.sandev.cc/ja/docs/docker/)
[![ローカル実行](https://img.shields.io/badge/%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E5%AE%9F%E8%A1%8C-027968?style=flat&logo=python&logoColor=white)](https://trendradar.sandev.cc/ja/docs/local/)
[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-4F46E5?style=flat&logo=github&logoColor=white)](README-EN.md#web-deployment)
[![Cloudflare Pages](https://img.shields.io/badge/Cloudflare_Pages-CB4103?style=flat&logo=cloudflare&logoColor=white)](https://trendradar.sandev.cc/ja/docs/cloudflare/)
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

[简体中文](README.md) | [繁體中文](README-ZH-TW.md) | [English](README-EN.md) | [한국어](README-KO.md) | 日本語 | [Türkçe](README-TR.md) | [Русский](README-RU.md) | [Deutsch](README-DE.md)

</div>
<!-- sync:lang-bar:end -->

<div align="center">

[主な機能](#features) · [スポンサー](#sponsors) · [最新リリース](#changelog) · [クイックスタート](#quick-start) · [設定と通知](#configuration) · [MCP と AI](#mcp-clients) · [コミュニティ](#community) · [FAQ](https://trendradar.sandev.cc/ja/faq/)

</div>

> [!TIP]
> **クイックガイド版** — このページでは主要機能・最短セットアップ・最新ハイライトを日本語で簡潔にまとめています。  
> ステップごとの詳細手順は **[日本語公式ドキュメント](https://trendradar.sandev.cc/ja/docs/quick-start/)** をご覧ください。リポジトリ内の完全版リファレンスは **[English README](README-EN.md)** · **[简体中文 README](README.md)** から参照できます。

---

<a id="features"></a>

## ✨ TrendRadar が選ばれる理由

軽量で導入しやすい設計を重視し、複数ソースの重要トピックだけを自動で整理・配信します。

| カテゴリ | できること | 日本語ドキュメント |
| --- | --- | --- |
| **3 つのデータソース** | 各プラットフォームの人気ランキング（Zhihu、Weibo、Bilibili、iFeng など）、**RSS / Atom フィード**、特定テーマを追う **定期ウェブ検索** | [対応ソース](https://trendradar.sandev.cc/ja/docs/platforms/) · [RSS](https://trendradar.sandev.cc/ja/docs/rss/) · [ウェブ検索](https://trendradar.sandev.cc/ja/docs/web-search/) |
| **二重フィルタリング** | 精密な **キーワード DSL**（`+` 必須、`!` 除外、`/regex/i`、`@上限`）に加え、興味プロファイルによる **AI スマート選別** に対応 | [キーワード](https://trendradar.sandev.cc/ja/docs/keywords/) · [AI 選別](https://trendradar.sandev.cc/ja/docs/ai-filter/) |
| **自動配信 & AI** | 10 種類の通知チャネル、3 つの配信モード（`daily` / `current` / `incremental`）、柔軟なスケジュール、**AI 要約分析** と **多言語翻訳** | [通知チャネル](https://trendradar.sandev.cc/ja/docs/push-channels/) · [スケジュール](https://trendradar.sandev.cc/ja/docs/scheduling/) · [AI 分析](https://trendradar.sandev.cc/ja/docs/ai-analysis/) |
| **MCP 対話分析** | **MCP サーバー（v5.0.0）** を内蔵（31 ツール・5 リソース）。Claude、Cursor、Cherry Studio などから自然言語でトレンド分析が可能 | [MCP 導入](https://trendradar.sandev.cc/ja/docs/mcp/) · [MCP FAQ](README-MCP-FAQ-JA.md) |

<div align="center">

| HTML レポート | 通知メッセージ | AI 分析レポート |
| :---: | :---: | :---: |
| <img src="_image/github-pages.png" alt="HTML レポート" width="260"> | <img src="_image/feishu.jpg" alt="通知メッセージ例" width="260"> | <img src="_image/ai.jpg" alt="AI 分析例" width="260"> |

</div>

### 🎨 ビジュアル設定エディタ（日本語を含む 8 言語対応）

**[Web 設定エディタ](https://sansan0.github.io/TrendRadar/)** を使えば、YAML を手書きせずにブラウザ上でニュースソース・フィルタ・スケジュール・AI 設定をまとめて構築できます。初心者向けのガイドモードと 7 ファイルを同時編集できるプロモードを備え、書き出し前のプレビューや差分確認にも対応します（[エディタガイド](https://trendradar.sandev.cc/ja/docs/editor/)）。

<div align="center">
  <img src="_image/editor.png" alt="TrendRadar ビジュアル設定エディタ" width="80%">
</div>

---

<a id="sponsors"></a>

## 🪄 スポンサー

<!-- sync:sponsors:start -->
<p align="center">
<a href="https://trendradar.sandev.cc/ja/sponsors/">スポンサーシップをご検討中ですか？スポンサー・提携の詳細を見る</a>
</p>
<!-- sync:sponsors:end -->

---

<a id="changelog"></a>

## 📝 最新リリース

### 2026/12/18 · v6.13.0
- **ビジュアル設定エディタ**が日本語を含む 8 言語に対応。ガイドモードで段階的に設定でき、プロモードでは 7 ファイルをフォームとソースの両方で編集できます。
- **DeepSeek Flash** の既定モデル名を `deepseek/deepseek-flash` に統一（既存の `deepseek/deepseek-v4-flash` もそのまま動作します）。
- **AI 分析**を LiteLLM 1.114.1 へ更新。メインモデルとフォールバックモデルごとに temperature を処理し、Windows 環境でのトークナイザ検証エラーを修正しました。
- **ローカル設定**で起動時と `--doctor` 実行時にプロジェクト直下の `.env` を自動読み込み（既存の環境変数が優先されます）。

### 2026/12/18 · mcp-v5.0.0

> [!IMPORTANT]
> **リモート HTTP クライアント向けの破壊的変更:** 既定の待受アドレスが `0.0.0.0` から `127.0.0.1` に変更されました。別マシンから接続する場合は [`MCP_HTTP_TOKEN` 付き HTTPS リバースプロキシ](https://trendradar.sandev.cc/ja/docs/mcp-remote/) または SSH トンネルをご利用ください。ローカル接続と stdio は変更不要です。

- **任意の HTTP 認証:** `MCP_HTTP_TOKEN` を設定すると全 HTTP リクエストで `Authorization: Bearer <token>` が必須になります（公開前にトークンなしで `401` が返ることを確認してください）。
- **Docker Compose と CLI:** `MCP_PORT` はホスト側ポートのみに適用されます（コンテナ内は `3333` のまま）。起動時 CLI オプションの反映も改善しました。

<!-- sync:baseline-note:start -->
> 📌 このクイックガイドは **TrendRadar v6.13.0** · **MCP v5.0.0** 基準です。全更新履歴と詳細リファレンス: [公式ドキュメント](https://trendradar.sandev.cc/ja/docs/quick-start/) · [完全版更新履歴 (EN)](README-EN.md#-changelog) · [GitHub Releases](https://github.com/sansan0/TrendRadar/releases)
<!-- sync:baseline-note:end -->

---

<a id="quick-start"></a>

## 🚀 クイックスタート

用途に合わせてデプロイ方法を選択してください。

| 導入方法 | おすすめ用途 | 目安時間 | 日本語ガイド |
| --- | --- | --- | --- |
| **Docker Compose**（推奨） | サーバー・VPS・NAS での常時稼働（MCP 同梱） | 約 3 分 | [Docker ガイド](https://trendradar.sandev.cc/ja/docs/docker/) |
| **ローカル `uv`** | 手元の PC で素早く試す（Windows / macOS / Linux） | 約 2 分 | [ローカル導入](https://trendradar.sandev.cc/ja/docs/local/) |
| **GitHub Actions** | サーバー不要・無料で自動実行 | 約 1 分 | [GitHub Actions ガイド](https://trendradar.sandev.cc/ja/docs/github-actions/) |
| **Cloudflare Pages** | HTML レポートの高速グローバル公開 | 約 2 分 | [Cloudflare ガイド](https://trendradar.sandev.cc/ja/docs/cloudflare/) |

### 方法 1 · Docker Compose（常時稼働におすすめ）

```bash
git clone https://github.com/sansan0/TrendRadar.git
cd TrendRadar/docker
# 通知チャネルや AI のキーをローカルの .env に設定（Git にコミットしないでください）
docker compose up -d
```

### 方法 2 · ローカル `uv`（最速でお試し）

対話式の導入スクリプト `setup-windows-en.bat` / `setup-mac.sh` も利用できます。プロジェクトルートの `.env` は起動時に自動で読み込まれます。

```bash
git clone https://github.com/sansan0/TrendRadar.git
cd TrendRadar
uv sync --locked
uv run python -m trendradar --doctor
uv run python -m trendradar
```

### 方法 3 · GitHub Actions（サーバー不要）

1. リポジトリ右上の **Use this template → Create a new repository** から作成します（通常の Fork で起きる実行不具合 [#606](https://github.com/sansan0/TrendRadar/issues/606) を避けるためテンプレート利用を推奨します）。
2. **Settings → Secrets and variables → Actions** に通知チャネルや AI のキーを登録します（履歴を永続化する場合は S3 / R2 ストレージも設定可能です）。
3. **Actions → Get Hot News → Run workflow** を手動実行して動作を確認します。
4. **7 日サイクルとログ削除の注意:** 定期実行は 7 日ごとに自動停止します。継続するには **Actions → Check In → Run workflow** を実行してください。**注意:** `Check In` はリポジトリ内の過去のワークフロー実行履歴（他ワークフローを含む）をすべて削除します。常時稼働には Docker をおすすめします。

---

<a id="configuration"></a>

## ⚙️ 設定と通知チャネル

### 主要な設定ファイル

| ファイル | 役割 | ポイント |
| --- | --- | --- |
| `config/config.yaml` | ソース・RSS・ウェブ検索・通知・AI・ストレージ設定 | 英語コメント付きテンプレート: `config/config.en.yaml` |
| `config/frequency_words.txt` | キーワード群、`+` 必須、`!` 除外、`/regex/i`、`@件数上限` | `!` 除外語は現在のパーサーではグループをまたいで適用されます。恒久的な除外は `[GLOBAL_FILTER]` をご利用ください |
| `config/timeline.yaml` | 時間帯ごとの配信・AI・検索オン/オフ制御 | [Web 設定エディタ](https://sansan0.github.io/TrendRadar/) で直感的に編集可能 |
| `config/search_queries.txt` | 定期ウェブ検索の追跡テーマ | 詳細は [ウェブ検索ドキュメント](https://trendradar.sandev.cc/ja/docs/web-search/) を参照 |

**対応通知チャネル（10 種類）:** `Telegram`、`Email`、`Slack`、`ntfy`、`Bark`、`Feishu (Lark)`、`DingTalk`、`WeCom (WeWork)`、`Personal WeChat`、`Generic Webhook`（Discord / Matrix / IFTTT など）。

### 日本語詳細リファレンス（公式ドキュメント）

| トピック | ビジュアル設定 | 日本語ドキュメント |
| --- | --- | --- |
| ニュースソース・RSS・独自ソース構築 | [Web エディタ](https://sansan0.github.io/TrendRadar/) | [対応プラットフォーム](https://trendradar.sandev.cc/ja/docs/platforms/) · [RSS](https://trendradar.sandev.cc/ja/docs/rss/) · [AI 独自ソース](https://trendradar.sandev.cc/ja/docs/self-hosted-sources/) |
| 定期ウェブ検索 | [Web エディタ](https://sansan0.github.io/TrendRadar/) | [ウェブ検索ガイド](https://trendradar.sandev.cc/ja/docs/web-search/) |
| キーワード DSL & AI スマート選別 | [Web エディタ](https://sansan0.github.io/TrendRadar/) | [キーワード設定](https://trendradar.sandev.cc/ja/docs/keywords/) · [AI 選別](https://trendradar.sandev.cc/ja/docs/ai-filter/) |
| 10 通知チャネル・マルチアカウント・配信モード | — | [通知チャネル](https://trendradar.sandev.cc/ja/docs/push-channels/) · [配信モード](https://trendradar.sandev.cc/ja/docs/push-modes/) |
| AI 分析・多言語翻訳・スケジュール | [Web エディタ](https://sansan0.github.io/TrendRadar/) | [AI 分析](https://trendradar.sandev.cc/ja/docs/ai-analysis/) · [AI 翻訳](https://trendradar.sandev.cc/ja/docs/ai-translation/) · [スケジュール](https://trendradar.sandev.cc/ja/docs/scheduling/) |
| Docker・Cloudflare Pages・S3/R2・アーキテクチャ | — | [Docker](https://trendradar.sandev.cc/ja/docs/docker/) · [Cloudflare](https://trendradar.sandev.cc/ja/docs/cloudflare/) · [ストレージ](https://trendradar.sandev.cc/ja/docs/storage/) · [アーキテクチャ](https://trendradar.sandev.cc/ja/docs/architecture/) |

---

<a id="mcp-clients"></a>

## 🔌 MCP サーバー & AI 対話分析

内蔵の **MCP サーバー（v5.0.0）** は **31 ツール** と **5 リソース** を提供し、**Claude Desktop、Cursor、VS Code（Cline / Continue）、Cherry Studio、MCP Inspector** と連携できます。保存済みニュースの横断検索、トレンド推移、センチメント分析、通知送信まで自然言語で完結します。

<div align="center">
  <img src="_image/ai4.png" alt="TrendRadar MCP による AI 対話分析の例" width="600">
</div>

```bash
# 1) ローカル stdio モード（クライアントがプロジェクトルートで起動）
uv run trendradar-mcp --transport stdio

# 2) ローカル Streamable HTTP モード（既定: http://127.0.0.1:3333/mcp）
uv run trendradar-mcp --transport http
```

リモートから HTTP 接続する場合は `MCP_HTTP_TOKEN`（`Authorization: Bearer <token>`）を設定し、公開前にトークンなしで `401` が返ることを確認したうえで HTTPS リバースプロキシまたは SSH トンネルをご利用ください。

- **[日本語 MCP FAQ & プロンプト例（全 31 ツール）](README-MCP-FAQ-JA.md)**
- **[公式 MCP セットアップ](https://trendradar.sandev.cc/ja/docs/mcp/)** · **[MCP 活用ガイド](https://trendradar.sandev.cc/ja/docs/mcp-guide/)** · **[リモート接続ガイド](https://trendradar.sandev.cc/ja/docs/mcp-remote/)**

---

<a id="sanframe"></a>

## 🧩 作者のもうひとつのツール · SanFrame

<!-- sync:sanframe:start -->
<a href="https://ocr.sandev.cc/en/"><img src="_image/banner-sanframe.webp" alt="SanFrame – クリップボードと資料管理ワークスペース" width="100%"></a>

**ドラッグするだけで、散らばった資料をひとまとめに。** スクリーンショットやコピーしたテキスト、ファイルをローカルに集め、そのままノート・ボード・計画へ整理できます。元の画像もいつでも振り返れ、AI 連携やデバイス間転送も必要に応じて使えます。

**[SanFrame を見る・ダウンロード →](https://ocr.sandev.cc/en/)** · Windows / macOS · 全機能無料 · アカウント不要 · [テレメトリなし](https://ocr.sandev.cc/en/privacy/)
<!-- sync:sanframe:end -->

---

<a id="community"></a>

## 💬 コミュニティ・謝辞・関連リンク

- **不具合報告・要望:** [GitHub Issues](https://github.com/sansan0/TrendRadar/issues)（再現手順やログを添えてお知らせください）
- **日本語公式ページ:** [コミュニティ](https://trendradar.sandev.cc/ja/community/) · [よくある質問 (FAQ)](https://trendradar.sandev.cc/ja/faq/) · [謝辞・サポーター一覧](https://trendradar.sandev.cc/ja/credits/)
- **クレジットと二次開発:** 本プロジェクトのコードや設計を参考にされる際は、リポジトリへのリンクを明記していただけると励みになります。GitHub および [newsnow](https://github.com/ourongxing/newsnow) に感謝いたします（適切な取得間隔でのご利用をお願いします）。

<details>
<summary>🌏 中国語コミュニティ（WeChat / QQ）と作者の他プロジェクト</summary>

<br>

<!-- sync:community-qr:start -->
<div align="center">

| WeChat 公式アカウント（中国語） | QQ グループ（中国語） |
| :---: | :---: |
| <img src="_image/weixin.png" width="500" title="TrendRadar WeChat Official Account (Chinese)"/> | <img src="_image/qq-group.png" alt="TrendRadar QQ グループ QR コード（グループ番号 1007671021）" width="150"/> |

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
   <img alt="TrendRadar GitHub Star History グラフ" src="https://api.star-history.com/chart?repos=sansan0/trendradar&type=date&legend=top-left" />
 </picture>
</a>
<!-- sync:star-history:end -->

---

<a id="license"></a>

## 📄 ライセンス

[GPL-3.0 License](LICENSE)

<div align="center">

[🔝 ページ先頭へ](#trendradar)

</div>
