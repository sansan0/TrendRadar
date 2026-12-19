# coding=utf-8
"""通过 Tensorust 的公开样本定时查询 LinkedIn 职位。"""

from datetime import datetime
from typing import List, Optional
from urllib.parse import urlencode, urlsplit

import requests

from trendradar.crawler.search.base import BaseSearchProvider, SearchProviderError
from trendradar.storage.base import SearchItem


class TensorustJobsProvider(BaseSearchProvider):
    """每行“关键词 | 地点”，每次查询最多返回 10 条，不需要 API Key。"""

    name = "tensorust_jobs"
    max_query_length = 203
    supports_date_operator = False

    def search(
        self,
        query: str,
        count: int = 10,
        *,
        topic_id: str = "",
        topic_name: str = "",
        ori_question: Optional[str] = None,
        freshness_days: int = 0,
        need_content: bool = False,
        exclude_sites: Optional[List[str]] = None,
        reference_date: Optional[datetime] = None,
    ) -> List[SearchItem]:
        fields = [part.strip() for part in query.split("|")]
        if len(fields) != 2 or any(not 1 <= len(part) <= 100 for part in fields):
            raise SearchProviderError("职位查询请使用“关键词 | 地点”，每项 1 至 100 个字符")
        if count <= 0:
            return []

        search = {"keywords": fields[0], "location": fields[1]}
        # 不发送其他搜索引擎的密钥、.netrc 凭证或原始 AI 提问。
        try:
            with requests.Session() as session:
                session.trust_env = False
                if self.use_proxy and self.proxy_url:
                    session.proxies["https"] = self.proxy_url
                response = session.get(
                    "https://tools.tensorust.com/research-feeds/linkedin-jobs",
                    params={**search, "format": "json", "channel": "trendradar"},
                    timeout=self.timeout,
                    allow_redirects=False,
                )
                if response.status_code != 200:
                    raise SearchProviderError(
                        f"职位样本暂不可用 (HTTP {response.status_code})，请至少等待 15 分钟再查询",
                        status_code=response.status_code,
                    )
                data = response.json()
        except (requests.RequestException, ValueError) as exc:
            raise SearchProviderError("无法获取职位样本") from exc

        status = data.get("sample_status") if isinstance(data, dict) else None
        rows = data.get("items") if isinstance(data, dict) else None
        if (
            not isinstance(status, dict)
            or status.get("product") != "linkedin-jobs"
            or not status.get("id")
            or not isinstance(rows, list)
            or status.get("item_count") != len(rows)
            or len(rows) > 10
        ):
            raise SearchProviderError("职位样本格式或数量异常")

        items = []
        for row in rows[:count]:
            if not isinstance(row, dict) or row.get("sample_id") != status.get("id"):
                raise SearchProviderError("职位样本标识不一致")
            url = row.get("url")
            title = row.get("title")
            if not isinstance(url, str) or not isinstance(title, str) or not title.strip():
                raise SearchProviderError("职位标题或链接缺失")
            parsed = urlsplit(url)
            host = parsed.hostname or ""
            if parsed.scheme != "https" or not (host == "linkedin.com" or host.endswith(".linkedin.com")):
                raise SearchProviderError("职位链接来源异常")
            items.append(SearchItem(
                title=title,
                topic_id=topic_id,
                topic_name=topic_name,
                query=query,
                provider=self.name,
                url=url,
                site_name="LinkedIn",
                snippet=row.get("description") or "",
                published_at=row.get("published_at") or "",
            ))

        if status.get("cap_reached"):
            print(
                "[联网搜索] 已达到公开职位样本上限，可在报告中查看覆盖范围与可选付费比较："
                "https://tools.tensorust.com/linkedin-jobs?channel=trendradar#" + urlencode(search)
            )
        return items
