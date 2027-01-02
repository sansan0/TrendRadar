import unittest
from unittest.mock import patch

from mcp_server.services.cache_service import CacheService
from mcp_server.tools.data_query import DataQueryTools


class SearchRssTest(unittest.TestCase):
    def test_only_matching_items_claim_the_url(self):
        tools = DataQueryTools()
        tools.data_service.cache = CacheService()
        url = "https://example.com/events"
        today = {
            "briefs": {"Weekend events": {"url": url}},
            "arts": {"What's on": {"url": url, "summary": "Jazz festival"}},
        }
        yesterday = {"arts": {"Jazz preview": {"url": url}}}
        with patch.object(
            tools.data_service.parser, "read_all_titles_for_date",
            side_effect=[(today, {}, {}), (yesterday, {}, {})],
        ):
            result = tools.search_rss(keyword="jazz", days=2)

        self.assertTrue(result["success"], result)
        self.assertEqual([item["title"] for item in result["data"]], ["What's on"])
