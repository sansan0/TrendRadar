"""
系统管理工具

实现系统状态查询和爬虫触发功能。
"""

import os
from pathlib import Path
from typing import Dict, List, Optional

from ..services.data_service import DataService
from ..utils.validators import validate_platforms
from ..utils.errors import MCPError, CrawlTaskError


class SystemManagementTools:
    """系统管理工具类"""

    def __init__(self, project_root: str = None):
        """
        初始化系统管理工具

        Args:
            project_root: 项目根目录
        """
        self.data_service = DataService(project_root)
        if project_root:
            self.project_root = Path(project_root)
        else:
            # 获取项目根目录
            current_file = Path(__file__)
            self.project_root = current_file.parent.parent.parent

    def get_system_status(self) -> Dict:
        """
        获取系统运行状态和健康检查信息

        Returns:
            系统状态字典

        Example:
            >>> tools = SystemManagementTools()
            >>> result = tools.get_system_status()
            >>> print(result['system']['version'])
        """
        try:
            # 获取系统状态
            status = self.data_service.get_system_status()

            return {
                "success": True,
                "summary": {
                    "description": "系统运行状态和健康检查信息"
                },
                "data": status
            }

        except MCPError as e:
            return {
                "success": False,
                "error": e.to_dict()
            }
        except Exception as e:
            return {
                "success": False,
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": str(e)
                }
            }

    def _load_crawl_config(self):
        """加载爬取配置，返回 (config_data, target_platforms_config)"""
        import yaml

        config_path = self.project_root / "config" / "config.yaml"
        if not config_path.exists():
            raise CrawlTaskError(
                "配置文件不存在",
                suggestion=f"请确保配置文件存在: {config_path}"
            )

        with open(config_path, "r", encoding="utf-8") as f:
            config_data = yaml.safe_load(f)

        platforms_config = config_data.get("platforms", {})
        if not platforms_config.get("enabled", True):
            raise CrawlTaskError(
                "热榜平台已禁用",
                suggestion="请检查 config/config.yaml 中的 platforms.enabled 配置"
            )
        all_platforms = [p for p in platforms_config.get("sources", []) if p.get("enabled", True)]
        if not all_platforms:
            raise CrawlTaskError(
                "配置文件中没有平台配置",
                suggestion="请检查 config/config.yaml 中的 platforms.sources 配置"
            )

        return config_data, all_platforms

    def _resolve_target_platforms(self, all_platforms: list, platforms: Optional[List[str]]):
        """根据用户指定的平台列表过滤，返回 (target_platforms, ids_list)"""
        if platforms:
            target_platforms = [p for p in all_platforms if p["id"] in platforms]
            if not target_platforms:
                raise CrawlTaskError(
                    f"指定的平台不存在: {platforms}",
                    suggestion=f"可用平台: {[p['id'] for p in all_platforms]}"
                )
        else:
            target_platforms = all_platforms

        ids = []
        for platform in target_platforms:
            if "name" in platform:
                ids.append((platform["id"], platform["name"]))
            else:
                ids.append(platform["id"])

        return target_platforms, ids

    def _persist_crawl_data(self, storage, news_data, save_to_local, results, id_to_name, failed_ids, current_time, crawl_time_str, save_html=True):
        """持久化爬取数据，返回 (save_success, save_error_msg, saved_files)"""
        save_success = False
        save_error_msg = ""
        saved_files = {}

        try:
            if storage.save_news_data(news_data):
                save_success = True

            if save_to_local:
                txt_path = storage.save_txt_snapshot(news_data)
                if txt_path:
                    saved_files["txt"] = txt_path

            if save_html:
                html_content = self._generate_simple_html(results, id_to_name, failed_ids, current_time)
                html_filename = f"{crawl_time_str}.html"
                html_path = storage.save_html_report(html_content, html_filename)
                if html_path:
                    saved_files["html"] = html_path

        except Exception as e:
            print(f"[System] 数据保存失败: {e}")
            save_success = False
            save_error_msg = str(e)

        return save_success, save_error_msg, saved_files

    def _build_crawl_response(self, results, id_to_name, failed_ids, current_time, include_url,
                               save_success, save_to_local, save_error_msg, saved_files):
        """构建爬取结果响应字典"""
        import time

        news_response_data = []
        for platform_id, titles_data in results.items():
            platform_name = id_to_name.get(platform_id, platform_id)
            for title, info in titles_data.items():
                news_item = {
                    "platform_id": platform_id,
                    "platform_name": platform_name,
                    "title": title,
                    "ranks": info.get("ranks", [])
                }
                if include_url:
                    news_item["url"] = info.get("url", "")
                    news_item["mobile_url"] = info.get("mobileUrl", "")
                news_response_data.append(news_item)

        result = {
            "success": True,
            "summary": {
                "description": "爬取任务执行结果",
                "task_id": f"crawl_{int(time.time())}",
                "status": "completed",
                "crawl_time": current_time.strftime("%Y-%m-%d %H:%M:%S"),
                "total_news": len(news_response_data),
                "platforms": list(results.keys()),
                "failed_platforms": failed_ids,
                "saved_to_local": save_success and save_to_local
            },
            "data": news_response_data
        }

        if save_success:
            if saved_files:
                result["saved_files"] = saved_files
                result["note"] = "数据已保存到 SQLite 数据库及 output 文件夹"
            else:
                result["note"] = "数据已保存到 SQLite 数据库 (仅内存中返回结果，未生成TXT/HTML快照)"
        else:
            result["saved_to_local"] = False
            result["save_error"] = save_error_msg
            if "Read-only file system" in save_error_msg or "Permission denied" in save_error_msg:
                result["note"] = "爬取成功，但无法写入数据库（Docker只读模式）。数据仅在本次返回中有效。"
            else:
                result["note"] = f"爬取成功但保存失败: {save_error_msg}"

        return result

    def trigger_crawl(self, platforms: Optional[List[str]] = None, save_to_local: bool = False, include_url: bool = False) -> Dict:
        """
        手动触发一次临时爬取任务（可选持久化）

        Args:
            platforms: 指定平台列表，为空则爬取所有平台
            save_to_local: 是否保存到本地 output 目录，默认 False
            include_url: 是否包含URL链接，默认False（节省token）

        Returns:
            爬取结果字典，包含新闻数据和保存路径（如果保存）
        """
        try:
            from trendradar.crawler.fetcher import DataFetcher
            from trendradar.storage.local import LocalStorageBackend
            from trendradar.storage.base import convert_crawl_results_to_news_data
            from trendradar.utils.time import get_configured_time, format_date_folder, format_time_filename
            from ..services.cache_service import get_cache

            platforms = validate_platforms(platforms)

            # 1. 加载配置
            config_data, all_platforms = self._load_crawl_config()
            target_platforms, ids = self._resolve_target_platforms(all_platforms, platforms)

            # 是否写 TXT/HTML 快照，取决于 config.yaml 的 storage.formats（与主程序 __main__ 一致）
            formats = (config_data.get("storage", {}) or {}).get("formats", {}) or {}
            save_html = bool(formats.get("html", True))
            save_to_local = bool(save_to_local) or bool(formats.get("txt", False))

            print(f"开始临时爬取，平台: {[p.get('name', p['id']) for p in target_platforms]}")

            # 2. 执行爬取
            advanced = config_data.get("advanced", {})
            crawler_config = advanced.get("crawler", {})
            platforms_config = config_data.get("platforms", {})
            proxy_url = crawler_config.get("default_proxy") if crawler_config.get("use_proxy") else None
            api_url = (
                os.environ.get("PLATFORMS_API_URL", "").strip()
                or platforms_config.get("api_url", "")
            ) or None

            domain_rules = {}
            for p in target_platforms:
                ed = p.get("expected_domain", "")
                if ed:
                    domain_rules[p["id"]] = ed

            fetcher = DataFetcher(proxy_url=proxy_url, api_url=api_url)
            results, id_to_name, failed_ids = fetcher.crawl_websites(
                ids_list=ids,
                request_interval=crawler_config.get("request_interval", 100),
                domain_rules=domain_rules,
            )

            # 3. 转换与持久化
            timezone = config_data.get("app", {}).get("timezone", "Asia/Shanghai")
            current_time = get_configured_time(timezone)
            crawl_date = format_date_folder(None, timezone)
            crawl_time_str = format_time_filename(timezone)

            news_data = convert_crawl_results_to_news_data(
                results=results, id_to_name=id_to_name,
                failed_ids=failed_ids, crawl_time=crawl_time_str, crawl_date=crawl_date
            )

            storage = LocalStorageBackend(
                data_dir=str(self.project_root / "output"),
                enable_txt=True, enable_html=True, timezone=timezone
            )

            try:
                save_success, save_error_msg, saved_files = self._persist_crawl_data(
                    storage, news_data, save_to_local, results, id_to_name, failed_ids, current_time, crawl_time_str,
                    save_html=save_html
                )
            finally:
                get_cache().clear()
                print("[System] 缓存已清除")
                storage.cleanup()

            # 4. 构建响应
            return self._build_crawl_response(
                results, id_to_name, failed_ids, current_time, include_url,
                save_success, save_to_local, save_error_msg, saved_files
            )

        except MCPError as e:
            return {"success": False, "error": e.to_dict()}
        except Exception as e:
            import traceback
            return {
                "success": False,
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": str(e),
                    "traceback": traceback.format_exc()
                }
            }

    def trigger_rss(self, feeds: Optional[List[str]] = None, include_items: bool = False) -> Dict:
        """
        手动触发一次 RSS 抓取任务（结果写入 output/rss 下的 SQLite）

        Args:
            feeds: RSS 源 id 列表，为空则抓取 config.yaml 中所有启用的源
            include_items: 是否返回逐条内容，默认 False（只回摘要，省 token）

        Returns:
            抓取结果字典
        """
        import time as _time

        try:
            import yaml

            from trendradar.crawler.rss import RSSFetcher, RSSFeedConfig
            from trendradar.core.loader import _load_rss_config
            from trendradar.storage.local import LocalStorageBackend
            from trendradar.utils.time import DEFAULT_TIMEZONE
            from ..services.cache_service import get_cache

            # 直接读 config.yaml：不复用 _load_crawl_config，避免热榜被禁用时连带抓不了 RSS
            config_path = self.project_root / "config" / "config.yaml"
            if not config_path.exists():
                return {
                    "success": False,
                    "error": {
                        "code": "CONFIG_NOT_FOUND",
                        "message": f"配置文件不存在: {config_path}",
                    },
                }

            with open(config_path, "r", encoding="utf-8") as f:
                config_data = yaml.safe_load(f) or {}

            rss_cfg = _load_rss_config(config_data) or {}

            if not rss_cfg.get("ENABLED", False):
                return {
                    "success": False,
                    "error": {
                        "code": "RSS_DISABLED",
                        "message": "config.yaml 中 rss.enabled 为 false",
                        "suggestion": "在 config/config.yaml 的 rss 段设置 enabled: true 后重启 MCP",
                    },
                }

            feeds_raw = rss_cfg.get("FEEDS", []) or []
            all_ids = [f.get("id", "") for f in feeds_raw if f.get("id")]
            if not all_ids:
                return {
                    "success": False,
                    "error": {
                        "code": "NO_RSS_FEEDS",
                        "message": "config.yaml 的 rss.feeds 为空",
                        "suggestion": "在 config/config.yaml 的 rss.feeds 下添加 id / name / url",
                    },
                }

            if feeds:
                wanted = [str(x) for x in feeds]
                unknown = [x for x in wanted if x not in all_ids]
                if unknown:
                    return {
                        "success": False,
                        "error": {
                            "code": "INVALID_PARAMETER",
                            "message": f"不支持的 RSS 源: {', '.join(unknown)}",
                            "suggestion": f"支持的 RSS 源（来自 config.yaml）: {', '.join(all_ids)}",
                        },
                    }
                targets = [f for f in feeds_raw if f.get("id") in wanted]
            else:
                targets = feeds_raw

            feed_configs: List[RSSFeedConfig] = []
            for fc in targets:
                raw_max_items = fc.get("max_items", 50)
                try:
                    max_items = 50 if raw_max_items is None else int(raw_max_items)
                except (TypeError, ValueError):
                    max_items = 50

                raw_max_age = fc.get("max_age_days")
                max_age_days = None
                if raw_max_age is not None:
                    try:
                        parsed_age = int(raw_max_age)
                        max_age_days = parsed_age if parsed_age >= 0 else None
                    except (TypeError, ValueError):
                        max_age_days = None

                cfg_obj = RSSFeedConfig(
                    id=str(fc.get("id", "") or ""),
                    name=str(fc.get("name", "") or "") or str(fc.get("id", "") or ""),
                    url=str(fc.get("url", "") or ""),
                    max_items=max_items,
                    enabled=bool(fc.get("enabled", True)),
                    max_age_days=max_age_days,
                )
                if cfg_obj.id and cfg_obj.url and cfg_obj.enabled:
                    feed_configs.append(cfg_obj)

            if not feed_configs:
                return {
                    "success": False,
                    "error": {
                        "code": "NO_ENABLED_RSS_FEEDS",
                        "message": "没有启用的 RSS 源（需同时满足 id / url 非空且 enabled 不为 false）",
                        "suggestion": "检查 config.yaml 中 rss.feeds 的 enabled / id / url 字段",
                    },
                }

            freshness = rss_cfg.get("FRESHNESS_FILTER", {}) or {}
            try:
                default_max_age = int(freshness.get("MAX_AGE_DAYS", 3))
            except (TypeError, ValueError):
                default_max_age = 3
            timezone = (config_data.get("app", {}) or {}).get("timezone", DEFAULT_TIMEZONE)

            fetcher = RSSFetcher(
                feeds=feed_configs,
                request_interval=rss_cfg.get("REQUEST_INTERVAL", 2000),
                timeout=rss_cfg.get("TIMEOUT", 15),
                use_proxy=rss_cfg.get("USE_PROXY", False),
                proxy_url=rss_cfg.get("PROXY_URL", ""),
                timezone=timezone,
                freshness_enabled=freshness.get("ENABLED", True),
                default_max_age_days=default_max_age,
            )

            print(f"[MCP] 开始抓取 RSS，源数量: {len(feed_configs)}")
            rss_data = fetcher.fetch_all()

            save_success = False
            save_error = ""
            storage = LocalStorageBackend(
                data_dir=str(self.project_root / "output"),
                enable_txt=True, enable_html=True, timezone=timezone,
            )
            try:
                save_success = bool(storage.save_rss_data(rss_data))
            except Exception as e:  # noqa: BLE001
                save_error = str(e)
                print(f"[MCP] RSS 数据写入失败: {e}")
            finally:
                try:
                    get_cache().clear()
                    print("[System] 缓存已清除")
                except Exception:  # noqa: BLE001
                    pass
                try:
                    storage.cleanup()
                except Exception:  # noqa: BLE001
                    pass

            items_by_feed = getattr(rss_data, "items", {}) or {}
            id_to_name = getattr(rss_data, "id_to_name", {}) or {}
            failed_ids = getattr(rss_data, "failed_ids", []) or []
            total_items = sum(len(v) for v in items_by_feed.values())

            result = {
                "success": True,
                "summary": {
                    "description": "RSS 抓取任务执行结果",
                    "task_id": f"rss_{int(_time.time())}",
                    "status": "completed",
                    "crawl_time": f"{getattr(rss_data, 'date', '')} {getattr(rss_data, 'crawl_time', '')}".strip(),
                    "total_items": total_items,
                    "feeds": [
                        {
                            "id": fid,
                            "name": id_to_name.get(fid, fid),
                            "items": len(items_by_feed.get(fid, [])),
                        }
                        for fid in items_by_feed
                    ],
                    "failed_feeds": failed_ids,
                    "saved": save_success,
                },
            }

            if save_success:
                result["note"] = "RSS 数据已写入 output/rss 下的 SQLite，可用 get_latest_rss 查询"
            else:
                result["save_error"] = save_error
                result["note"] = "抓取完成但写入 output/rss 失败，请检查目录权限 / 只读挂载"

            if include_items:
                def _to_dict(item) -> Dict:
                    if isinstance(item, dict):
                        return dict(item)
                    out = {}
                    for field in ("title", "url", "published_at", "pub_date", "author", "summary"):
                        value = getattr(item, field, None)
                        if value not in (None, ""):
                            out[field] = value
                    return out

                result["data"] = [
                    dict(_to_dict(item), feed_id=fid, feed_name=id_to_name.get(fid, fid))
                    for fid, items in items_by_feed.items()
                    for item in items
                ]

            return result

        except MCPError as e:
            return {"success": False, "error": e.to_dict()}
        except Exception as e:  # noqa: BLE001
            import traceback
            return {
                "success": False,
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": str(e),
                    "traceback": traceback.format_exc(),
                },
            }

    def _generate_simple_html(self, results: Dict, id_to_name: Dict, failed_ids: List, now) -> str:
        """生成简化的 HTML 报告"""
        html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MCP 爬取结果</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
        .container { max-width: 900px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; }
        h1 { color: #333; border-bottom: 2px solid #4CAF50; padding-bottom: 10px; }
        .platform { margin-bottom: 30px; }
        .platform-name { background: #4CAF50; color: white; padding: 10px; border-radius: 5px; margin-bottom: 10px; }
        .news-item { padding: 8px; border-bottom: 1px solid #eee; }
        .rank { color: #666; font-weight: bold; margin-right: 10px; }
        .title { color: #333; }
        .link { color: #1976D2; text-decoration: none; margin-left: 10px; font-size: 0.9em; }
        .link:hover { text-decoration: underline; }
        .failed { background: #ffebee; padding: 10px; border-radius: 5px; margin-top: 20px; }
        .failed h3 { color: #c62828; margin-top: 0; }
        .timestamp { color: #666; font-size: 0.9em; text-align: right; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>MCP 爬取结果</h1>
"""

        # 添加时间戳
        html += f'        <p class="timestamp">爬取时间: {now.strftime("%Y-%m-%d %H:%M:%S")}</p>\n\n'

        # 遍历每个平台
        for platform_id, titles_data in results.items():
            platform_name = id_to_name.get(platform_id, platform_id)
            html += f'        <div class="platform">\n'
            html += f'            <div class="platform-name">{platform_name}</div>\n'

            # 排序标题
            sorted_items = []
            for title, info in titles_data.items():
                ranks = info.get("ranks", [])
                url = info.get("url", "")
                mobile_url = info.get("mobileUrl", "")
                rank = ranks[0] if ranks else 999
                sorted_items.append((rank, title, url, mobile_url))

            sorted_items.sort(key=lambda x: x[0])

            # 显示新闻
            for rank, title, url, mobile_url in sorted_items:
                html += f'            <div class="news-item">\n'
                html += f'                <span class="rank">{rank}.</span>\n'
                html += f'                <span class="title">{self._html_escape(title)}</span>\n'
                if url:
                    html += f'                <a class="link" href="{self._html_escape(url)}" target="_blank">链接</a>\n'
                if mobile_url and mobile_url != url:
                    html += f'                <a class="link" href="{self._html_escape(mobile_url)}" target="_blank">移动版</a>\n'
                html += '            </div>\n'

            html += '        </div>\n\n'

        # 失败的平台
        if failed_ids:
            html += '        <div class="failed">\n'
            html += '            <h3>请求失败的平台</h3>\n'
            html += '            <ul>\n'
            for platform_id in failed_ids:
                html += f'                <li>{self._html_escape(platform_id)}</li>\n'
            html += '            </ul>\n'
            html += '        </div>\n'

        html += """    </div>
</body>
</html>"""

        return html

    def _html_escape(self, text: str) -> str:
        """HTML 转义"""
        if not isinstance(text, str):
            text = str(text)
        return (
            text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#x27;")
        )

    def check_version(self, proxy_url: Optional[str] = None) -> Dict:
        """
        检查版本更新

        同时检查 TrendRadar 和 MCP Server 两个组件的版本更新。
        远程版本 URL 从 config.yaml 获取：
        - version_check_url: TrendRadar 版本
        - mcp_version_check_url: MCP Server 版本

        Args:
            proxy_url: 可选的代理URL，用于访问远程版本

        Returns:
            版本检查结果字典，包含：
            - success: 是否成功
            - trendradar: TrendRadar 版本检查结果
            - mcp: MCP Server 版本检查结果
            - any_update: 是否有任何组件需要更新

        Example:
            >>> tools = SystemManagementTools()
            >>> result = tools.check_version()
            >>> print(result['data']['any_update'])
        """
        import yaml
        import requests

        def parse_version(version_str: str):
            """将版本号字符串解析为元组"""
            try:
                parts = version_str.strip().split(".")
                if len(parts) != 3:
                    raise ValueError("版本号格式不正确")
                return int(parts[0]), int(parts[1]), int(parts[2])
            except (ValueError, AttributeError, TypeError):
                return 0, 0, 0

        def check_single_version(
            name: str,
            local_version: str,
            remote_url: str,
            proxies: Optional[Dict],
            headers: Dict
        ) -> Dict:
            """检查单个组件的版本（支持 CDN 多源回退）"""
            try:
                from trendradar.core.cdn import fetch_with_fallback
                proxy_url = None
                if proxies:
                    proxy_url = proxies.get("https") or proxies.get("http")
                remote_version = fetch_with_fallback(remote_url, proxy_url)

                if not remote_version:
                    return {
                        "success": False,
                        "name": name,
                        "current_version": local_version,
                        "error": "所有版本检查源均不可用"
                    }

                local_tuple = parse_version(local_version)
                remote_tuple = parse_version(remote_version)
                need_update = local_tuple < remote_tuple

                if need_update:
                    message = f"发现新版本 {remote_version}，当前版本 {local_version}，建议更新"
                elif local_tuple > remote_tuple:
                    message = f"当前版本 {local_version} 高于远程版本 {remote_version}（可能是开发版本）"
                else:
                    message = f"当前版本 {local_version} 已是最新版本"

                return {
                    "success": True,
                    "name": name,
                    "current_version": local_version,
                    "remote_version": remote_version,
                    "need_update": need_update,
                    "current_parsed": list(local_tuple),
                    "remote_parsed": list(remote_tuple),
                    "message": message
                }
            except Exception as e:
                return {
                    "success": False,
                    "name": name,
                    "current_version": local_version,
                    "error": str(e)
                }

        try:
            # 导入本地版本
            from trendradar import __version__ as trendradar_version
            from mcp_server import __version__ as mcp_version

            # 从配置文件获取远程版本 URL
            config_path = self.project_root / "config" / "config.yaml"
            if not config_path.exists():
                return {
                    "success": False,
                    "error": {
                        "code": "CONFIG_NOT_FOUND",
                        "message": f"配置文件不存在: {config_path}"
                    }
                }

            with open(config_path, "r", encoding="utf-8") as f:
                config_data = yaml.safe_load(f)

            advanced_config = config_data.get("advanced", {})
            trendradar_url = advanced_config.get(
                "version_check_url",
                "https://raw.githubusercontent.com/sansan0/TrendRadar/refs/heads/master/version"
            )
            mcp_url = advanced_config.get(
                "mcp_version_check_url",
                "https://raw.githubusercontent.com/sansan0/TrendRadar/refs/heads/master/version_mcp"
            )

            # 配置代理
            proxies = None
            if proxy_url:
                proxies = {"http": proxy_url, "https": proxy_url}

            # 请求头
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "text/plain, */*",
                "Cache-Control": "no-cache",
            }

            # 检查两个版本
            trendradar_result = check_single_version(
                "TrendRadar", trendradar_version, trendradar_url, proxies, headers
            )
            mcp_result = check_single_version(
                "MCP Server", mcp_version, mcp_url, proxies, headers
            )

            # 判断是否有任何更新
            any_update = (
                (trendradar_result.get("success") and trendradar_result.get("need_update", False)) or
                (mcp_result.get("success") and mcp_result.get("need_update", False))
            )

            return {
                "success": True,
                "summary": {
                    "description": "版本检查结果（TrendRadar + MCP Server）",
                    "any_update": any_update
                },
                "data": {
                    "trendradar": trendradar_result,
                    "mcp": mcp_result,
                    "any_update": any_update
                }
            }

        except ImportError as e:
            return {
                "success": False,
                "error": {
                    "code": "IMPORT_ERROR",
                    "message": f"无法导入版本信息: {str(e)}"
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": str(e)
                }
            }
