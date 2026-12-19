# coding=utf-8
"""定时职位搜索：真实主题解析、分发与过滤，只模拟 HTTP 响应。"""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from trendradar.commands.doctor import _check_web_search
from trendradar.crawler.search import (
    SearchProviderError,
    WebSearchFetcher,
    create_provider,
    parse_search_queries_content,
)

TOPIC = "[Jobs]\n@provider:tensorust_jobs\nC++ & data | New York\n"


def sample(rows):
    return {
        "items": rows,
        "sample_status": {
            "product": "linkedin-jobs", "id": "snapshot",
            "item_count": len(rows), "cap_reached": len(rows) == 10,
        },
    }


class TensorustJobsTests(unittest.TestCase):
    def test_topic_dispatch_and_duplicate_filter(self):
        topics, _, _ = parse_search_queries_content(TOPIC)
        job = {
            "title": "Engineer", "sample_id": "snapshot",
            "url": "https://www.linkedin.com/jobs/view/123",
            "description": "Example · New York", "published_at": None,
        }
        cfg = {
            "PROVIDER": "deepseek", "FRESHNESS_DAYS": 0,
            "PROVIDERS": {"tensorust_jobs": {"api_key": "unused"}},
        }
        with patch("requests.Session.get") as get:
            get.return_value.status_code = 200
            get.return_value.json.return_value = sample([job, job])
            result = WebSearchFetcher(web_search_config=cfg, topics=topics).fetch_all()

        get.assert_called_once_with(
            "https://tools.tensorust.com/research-feeds/linkedin-jobs",
            params={"keywords": "C++ & data", "location": "New York",
                    "format": "json", "channel": "trendradar"},
            timeout=20, allow_redirects=False,
        )
        items = result.items[topics[0].id]
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].snippet, job["description"])
        self.assertEqual(items[0].provider, "tensorust_jobs")
        self.assertFalse(items[0].published_at)
        self.assertEqual(items[0].score, 0)

    def test_cap_and_count(self):
        rows = [
            {"title": f"Role {i}", "sample_id": "snapshot",
             "url": f"https://www.linkedin.com/jobs/view/{i}"}
            for i in range(10)
        ]
        with patch("requests.Session.get") as get, patch("builtins.print") as log:
            get.return_value.status_code = 200
            get.return_value.json.return_value = sample(rows)
            items = create_provider("tensorust_jobs").search("C++ | London", count=2)
        self.assertEqual(len(items), 2)
        self.assertIn("keywords=C%2B%2B&location=London", log.call_args.args[0])

    def test_empty_and_invalid_samples(self):
        provider = create_provider("tensorust_jobs")
        with patch("requests.Session.get") as get:
            get.return_value.status_code = 200
            get.return_value.json.return_value = sample([])
            self.assertEqual(provider.search("developer | London"), [])
            for row in (
                {"sample_id": "different"},
                {"sample_id": "snapshot", "title": "Engineer", "url": "https://linkedin.com.example.org/jobs/1"},
            ):
                get.return_value.json.return_value = sample([row])
                with self.assertRaises(SearchProviderError):
                    provider.search("developer | London")

    def test_no_retry_or_invalid_query_disclosure(self):
        provider = create_provider("tensorust_jobs")
        with patch("requests.Session.get") as get:
            with self.assertRaises(SearchProviderError):
                provider.search("missing location")
            get.assert_not_called()
            get.return_value.status_code = 429
            with self.assertRaises(SearchProviderError) as caught:
                provider.search("developer | Berlin")
            self.assertFalse(caught.exception.retryable)
            self.assertEqual(get.call_count, 1)

    def test_doctor_key_required_only_for_other_topics(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "search_queries.txt"
            cfg = {"WEB_SEARCH": {"ENABLED": True, "QUERIES_FILE": str(path)}}
            for extra, expected in [("", False), ("\n[News]\nnews\n", True)]:
                path.write_text(TOPIC + extra, encoding="utf-8")
                checks = []
                _check_web_search(checks, cfg)
                self.assertEqual(any(s == "fail" for s, _, _ in checks), expected)
