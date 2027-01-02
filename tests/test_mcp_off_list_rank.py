"""The off-list marker (rank=0) in rank_history is not a rank for MCP tools."""

import tempfile
import unittest
from datetime import datetime

from mcp_server.services.cache_service import CacheService
from mcp_server.services.parser_service import ParserService
from trendradar.storage.base import NewsData, NewsItem
from trendradar.storage.local import LocalStorageBackend

DAY = "2026-12-07"


class OffListRankTests(unittest.TestCase):
    def setUp(self):
        root = self.enterContext(tempfile.TemporaryDirectory())
        storage = LocalStorageBackend(data_dir=f"{root}/output", enable_txt=False, enable_html=False)
        self.addCleanup(storage.cleanup)
        # A leaves the list after the first crawl, B moves up, C leaves and comes back.
        for crawl_time, ranks in (
            ("09:00", {"A": 1, "B": 3, "C": 2}),
            ("10:00", {"B": 2}),
            ("11:00", {"B": 1, "C": 5}),
        ):
            saved = storage.save_news_data(NewsData(
                date=DAY,
                crawl_time=crawl_time,
                items={"zhihu": [
                    NewsItem(title=title, source_id="zhihu", rank=rank, url=f"https://example.com/{title}")
                    for title, rank in ranks.items()
                ]},
                id_to_name={"zhihu": "知乎"},
            ))
            self.assertTrue(saved)
        self.parser = ParserService(project_root=root)
        self.parser.cache = CacheService()

    def test_ranks_hold_only_the_places_on_the_list(self):
        titles, _, _ = self.parser.read_all_titles_for_date(date=datetime.fromisoformat(DAY))
        self.assertEqual(
            {title: info["ranks"] for title, info in titles["zhihu"].items()},
            {"A": [1], "B": [3, 2, 1], "C": [2, 5]},
        )


if __name__ == "__main__":
    unittest.main()
