"""Regression tests for get_news_by_date date-range handling (#1277).

A range object used to return only its start day, a range whose start day
had no data file failed outright, and the documented range expressions
("本周" / "最近7天") were rejected as invalid parameters.
"""

import unittest
from datetime import datetime, timedelta

from mcp_server.tools.data_query import DataQueryTools
from mcp_server.utils.errors import DataNotFoundError


class FakeDataService:
    """Per-day news store; days absent from the dict have no data file."""

    def __init__(self, by_day):
        self.by_day = by_day
        self.queried = []

    def get_news_by_date(self, target_date, platforms=None, limit=50,
                         include_url=False):
        date_str = target_date.strftime("%Y-%m-%d")
        self.queried.append(date_str)
        if date_str not in self.by_day:
            raise DataNotFoundError(f"未找到 {date_str} 的 news 数据")
        return [{"title": t, "date": date_str}
                for t in self.by_day[date_str]][:limit]


def make_tools(by_day):
    tools = object.__new__(DataQueryTools)
    tools.data_service = FakeDataService(by_day)
    return tools


def recent(day_offset):
    return (datetime.now() - timedelta(days=day_offset)).strftime("%Y-%m-%d")


class GetNewsByDateRangeTest(unittest.TestCase):
    def setUp(self):
        self.d2, self.d1, self.d0 = recent(2), recent(1), recent(0)
        self.by_day = {
            self.d2: ["a1", "a2"],
            self.d1: ["b1", "b2"],
            self.d0: ["c1", "c2"],
        }

    def test_range_object_returns_every_day(self):
        tools = make_tools(self.by_day)
        result = tools.get_news_by_date(
            date_range={"start": self.d2, "end": self.d0})
        self.assertTrue(result["success"], result)
        self.assertEqual(result["summary"]["total"], 6)
        self.assertEqual({item["date"] for item in result["data"]},
                         {self.d2, self.d1, self.d0})
        self.assertEqual(result["summary"]["start_date"], self.d2)
        self.assertEqual(result["summary"]["end_date"], self.d0)

    def test_range_skips_days_without_data(self):
        tools = make_tools(self.by_day)
        result = tools.get_news_by_date(
            date_range={"start": recent(3), "end": self.d0})
        self.assertTrue(result["success"], result)
        self.assertEqual(result["summary"]["total"], 6)
        self.assertEqual(result["summary"]["missing_dates"], [recent(3)])

    def test_range_with_no_data_at_all_still_errors(self):
        tools = make_tools({})
        result = tools.get_news_by_date(
            date_range={"start": self.d2, "end": self.d0})
        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "DATA_NOT_FOUND")

    def test_recent_7_days_expression_is_accepted(self):
        tools = make_tools(self.by_day)
        result = tools.get_news_by_date(date_range="最近7天")
        self.assertTrue(result["success"], result)
        self.assertEqual(result["summary"]["total"], 6)
        self.assertEqual(result["summary"]["end_date"], self.d0)

    def test_this_week_expression_is_accepted(self):
        tools = make_tools(self.by_day)
        result = tools.get_news_by_date(date_range="本周")
        self.assertTrue(result["success"], result)
        self.assertEqual(result["summary"]["end_date"], self.d0)

    def test_single_day_inputs_unchanged(self):
        for value, expected in [(self.d1, self.d1), ("昨天", self.d1)]:
            tools = make_tools(self.by_day)
            result = tools.get_news_by_date(date_range=value)
            self.assertTrue(result["success"], result)
            self.assertEqual(result["summary"]["total"], 2)
            self.assertEqual(result["summary"]["date"], expected)

    def test_limit_caps_the_merged_result(self):
        tools = make_tools(self.by_day)
        result = tools.get_news_by_date(
            date_range={"start": self.d2, "end": self.d0}, limit=3)
        self.assertTrue(result["success"], result)
        self.assertEqual(len(result["data"]), 3)


if __name__ == "__main__":
    unittest.main()
