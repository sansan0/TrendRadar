"""find_related_news keeps the results of the other days when one day has no data."""

import unittest
from unittest.mock import patch

from mcp_server.tools.search_tools import SearchTools
from mcp_server.utils.errors import DataNotFoundError

TITLE = "灯塔港大桥正式通车"


class FindRelatedNewsTests(unittest.TestCase):
    def setUp(self):
        self.days = {}
        self.tools = SearchTools()
        self.enterContext(patch.object(
            self.tools.data_service.parser, "read_all_titles_for_date",
            side_effect=self._read_day,
        ))

    def _read_day(self, date, platform_ids=None):
        day = date.strftime("%Y-%m-%d")
        if day not in self.days:
            raise DataNotFoundError(f"未找到 {day} 的 news 数据")
        return {"zhihu": {self.days[day]: {"ranks": [1], "url": ""}}}, {"zhihu": "知乎"}, {}

    def find(self, start, end):
        return self.tools.find_related_news_unified("灯塔港大桥正式通", date_range={"start": start, "end": end})

    def test_a_day_without_data_is_skipped_and_named(self):
        self.days = {"2026-12-07": TITLE, "2026-12-09": TITLE}
        result = self.find("2026-12-07", "2026-12-09")
        self.assertTrue(result["success"], result)
        self.assertEqual([n["date"] for n in result["data"]], ["2026-12-07", "2026-12-09"])
        self.assertEqual(result["summary"]["missing_dates"], ["2026-12-08"])

    def test_complete_range_names_no_missing_day(self):
        self.days = {"2026-12-07": TITLE, "2026-12-08": TITLE}
        result = self.find("2026-12-07", "2026-12-08")
        self.assertEqual(result["summary"]["total_found"], 2)
        self.assertEqual(result["summary"]["missing_dates"], [])

    def test_no_data_at_all_is_still_an_error(self):
        result = self.find("2026-12-07", "2026-12-09")
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "DATA_NOT_FOUND")


if __name__ == "__main__":
    unittest.main()
