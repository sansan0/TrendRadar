"""RSS search must not depend on a matching hot-list headline."""

import sqlite3
import tempfile
import unittest
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

from mcp_server.services.cache_service import CacheService
from mcp_server.tools.search_tools import SearchTools


SCHEMA_DIR = Path(__file__).resolve().parents[1] / "trendradar" / "storage"


class SearchNewsRSSTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.today = date.today().isoformat()
        self.yesterday = (date.today() - timedelta(days=1)).isoformat()
        self.tools = SearchTools(str(self.root))
        self.tools.data_service.parser.cache = CacheService()

    def _db(self, kind, day, schema):
        path = self.root / "output" / kind / f"{day}.db"
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(path)
        conn.executescript((SCHEMA_DIR / schema).read_text(encoding="utf-8"))
        return conn

    def news(self, title, day=None):
        with closing(self._db("news", day or self.today, "schema.sql")) as conn:
            with conn:
                conn.execute("INSERT OR IGNORE INTO platforms (id, name) VALUES ('news', 'News')")
                conn.execute("""INSERT INTO news_items (title, platform_id, rank, url,
                             first_crawl_time, last_crawl_time) VALUES (?, 'news', 1,
                             'https://example.com/news', '09:00', '09:00')""", (title,))

    def rss(self, day=None):
        day = day or self.today
        with closing(self._db("rss", day, "rss_schema.sql")) as conn:
            with conn:
                conn.execute("INSERT OR IGNORE INTO rss_feeds (id, name) VALUES ('feed', 'Feed')")
                conn.executemany("""INSERT INTO rss_items (title, feed_id, url, published_at,
                                 summary, first_crawl_time, last_crawl_time)
                                 VALUES (?, 'feed', ?, ?, ?, '09:00', '09:00')""", [
                    ("AI release", "https://example.com/rss1", f"{day}T08:00:00Z", ""),
                    ("Research report", "https://example.com/rss2", f"{day}T07:00:00Z", "AI research"),
                ])

    def check_rss(self, result, day):
        self.assertTrue(result["success"], result)
        self.assertEqual(result["summary"]["rss_found"], 2)
        self.assertEqual(result["summary"]["rss_returned"], 1)
        self.assertEqual(result["rss_total"], 2)
        self.assertEqual(result["rss"][0]["title"], "AI release")
        self.assertEqual(result["rss"][0]["date"], day)
        self.assertEqual(result["rss"][0]["url"], "https://example.com/rss1")

    def query(self, **kwargs):
        return self.tools.search_news_unified("AI", include_rss=True,
                                             include_url=True, rss_limit=1, **kwargs)

    def test_explicit_date_with_no_matching_headline(self):
        self.news("Unrelated weather")
        self.rss()
        result = self.query(date_range={"start": self.today, "end": self.today})
        self.check_rss(result, self.today)
        self.assertEqual(result["data"], [])

    def test_explicit_date_without_hot_list_database(self):
        self.rss()
        result = self.query(date_range={"start": self.today, "end": self.today})
        self.check_rss(result, self.today)
        self.assertEqual(result["data"], [])

    def test_default_date_with_rss_only(self):
        self.rss()
        self.check_rss(self.query(), self.today)

    def test_default_date_with_fresher_rss(self):
        self.news("AI yesterday", self.yesterday)
        self.rss()
        result = self.query()
        self.check_rss(result, self.today)
        self.assertEqual(result["data"], [])

    def test_combined_matches_still_return_both_sources(self):
        self.news("AI headline")
        self.rss()
        result = self.query()
        self.check_rss(result, self.today)
        self.assertEqual(result["data"][0]["title"], "AI headline")

    def test_legacy_hot_list_only_empty_result(self):
        self.news("Unrelated weather")
        self.rss()
        result = self.tools.search_news_unified("AI", include_rss=False)
        self.assertTrue(result["success"], result)
        self.assertEqual(result["results"], [])
        self.assertEqual(result["total"], 0)
        self.assertNotIn("rss", result)


if __name__ == "__main__":
    unittest.main()
