"""analyze_sentiment must not change the cached data that other MCP tools read."""

import copy
import unittest
from datetime import datetime
from unittest.mock import patch

from mcp_server.services.cache_service import CacheService
from mcp_server.tools.analytics import AnalyticsTools

TITLE = "同一条新闻"
DAYS = {
    "2026-12-07": [1, 2],
    "2026-12-08": [3],
    "2026-12-09": [4, 5],
}


class SentimentCacheTests(unittest.TestCase):
    def setUp(self):
        self.tools = AnalyticsTools()
        self.parser = self.tools.data_service.parser
        self.parser.cache = CacheService()
        self.enterContext(patch.object(
            self.parser, "_read_from_sqlite",
            side_effect=lambda date, platform_ids, db_type: (
                {"zhihu": {TITLE: {"ranks": list(DAYS[date.date().isoformat()]), "url": "", "mobileUrl": ""}}},
                {"zhihu": "知乎"},
                {},
            ),
        ))
        self.enterContext(patch(
            "mcp_server.utils.validators.get_supported_platforms",
            return_value=["zhihu"],
        ))

    def analyze(self):
        result = self.tools.analyze_sentiment(
            date_range={"start": "2026-12-07", "end": "2026-12-09"}
        )
        self.assertTrue(result["success"], result)
        return result

    def test_cached_ranks_stay_as_read_and_repeats_agree(self):
        first = copy.deepcopy(self.analyze()["data"])
        self.assertEqual(first[0]["count"], 5)
        self.assertEqual(self.analyze()["data"], first)

        for day, ranks in DAYS.items():
            with self.subTest(day=day):
                titles, _, _ = self.parser.read_all_titles_for_date(date=datetime.fromisoformat(day))
                self.assertEqual(titles["zhihu"][TITLE]["ranks"], ranks)


if __name__ == "__main__":
    unittest.main()
