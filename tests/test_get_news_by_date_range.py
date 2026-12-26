"""Regression tests for MCP get_news_by_date date-range support (#1277)."""

from datetime import datetime, timedelta
import unittest
from unittest.mock import patch

from mcp_server.services.cache_service import get_cache
from mcp_server.tools.data_query import DataQueryTools
from mcp_server.utils.errors import DataNotFoundError


def _fake_day_data(day_map):
    """Build a fake read_all_titles_for_date callable backed by day_map."""
    def _read(date=None, platform_ids=None):
        key = (date or datetime.now()).strftime("%Y-%m-%d")
        if key not in day_map:
            raise DataNotFoundError(
                f"未找到 {key} 的 news 数据",
                suggestion="请先运行爬虫或检查日期是否正确",
            )
        return day_map[key]

    return _read


class GetNewsByDateRangeTest(unittest.TestCase):
    def setUp(self):
        get_cache().clear()
        self.tools = DataQueryTools()
        self.day_map = {
            "2026-12-20": (
                {
                    "zhihu": {
                        "Harbor City metro Line 9 opens": {"ranks": [1]},
                        "City library extends weekend hours": {"ranks": [2]},
                    }
                },
                {"zhihu": "知乎"},
                {},
            ),
            "2026-12-21": (
                {
                    "zhihu": {
                        "Riverbend FC signs goalkeeper Tomas Varga": {"ranks": [1]},
                        "Museum opens textile exhibition": {"ranks": [3]},
                    }
                },
                {"zhihu": "知乎"},
                {},
            ),
            "2026-12-22": (
                {
                    "zhihu": {
                        "Northwind Motors recalls e-scooters": {"ranks": [2]},
                        "Ferry timetable updated for holidays": {"ranks": [4]},
                    }
                },
                {"zhihu": "知乎"},
                {},
            ),
        }

    def test_range_object_returns_all_days(self):
        with patch.object(
            self.tools.data_service.parser,
            "read_all_titles_for_date",
            side_effect=_fake_day_data(self.day_map),
        ), patch(
            "mcp_server.utils.validators.get_supported_platforms",
            return_value=["zhihu"],
        ):
            result = self.tools.get_news_by_date(
                date_range={"start": "2026-12-20", "end": "2026-12-22"},
                platforms=["zhihu"],
                limit=50,
            )

        self.assertTrue(result["success"])
        self.assertEqual(result["summary"]["total"], 6)
        self.assertEqual(result["summary"]["date"], "2026-12-20 至 2026-12-22")
        self.assertEqual(
            result["summary"]["date_range"],
            {"start": "2026-12-20", "end": "2026-12-22"},
        )
        returned_dates = sorted({item["date"] for item in result["data"]})
        self.assertEqual(returned_dates, ["2026-12-20", "2026-12-21", "2026-12-22"])

    def test_range_with_missing_start_day_returns_existing_days(self):
        with patch.object(
            self.tools.data_service.parser,
            "read_all_titles_for_date",
            side_effect=_fake_day_data(self.day_map),
        ), patch(
            "mcp_server.utils.validators.get_supported_platforms",
            return_value=["zhihu"],
        ):
            result = self.tools.get_news_by_date(
                date_range={"start": "2026-12-19", "end": "2026-12-22"},
                platforms=["zhihu"],
                limit=50,
            )

        self.assertTrue(result["success"])
        self.assertEqual(result["summary"]["total"], 6)
        returned_dates = sorted({item["date"] for item in result["data"]})
        self.assertEqual(returned_dates, ["2026-12-20", "2026-12-21", "2026-12-22"])

    def test_range_with_no_data_returns_data_not_found(self):
        with patch.object(
            self.tools.data_service.parser,
            "read_all_titles_for_date",
            side_effect=_fake_day_data({}),
        ), patch(
            "mcp_server.utils.validators.get_supported_platforms",
            return_value=["zhihu"],
        ):
            result = self.tools.get_news_by_date(
                date_range={"start": "2026-12-18", "end": "2026-12-19"},
                platforms=["zhihu"],
            )

        self.assertFalse(result["success"])
        self.assertEqual(result["error"]["code"], "DATA_NOT_FOUND")

    def test_natural_language_range_expressions(self):
        today = datetime.now()
        yesterday = today - timedelta(days=1)
        day_map = {
            yesterday.strftime("%Y-%m-%d"): (
                {"zhihu": {"Yesterday headline": {"ranks": [1]}}},
                {"zhihu": "知乎"},
                {},
            ),
            today.strftime("%Y-%m-%d"): (
                {"zhihu": {"Today headline": {"ranks": [2]}}},
                {"zhihu": "知乎"},
                {},
            ),
        }

        with patch.object(
            self.tools.data_service.parser,
            "read_all_titles_for_date",
            side_effect=_fake_day_data(day_map),
        ), patch(
            "mcp_server.utils.validators.get_supported_platforms",
            return_value=["zhihu"],
        ):
            res_7d = self.tools.get_news_by_date(date_range="最近7天", platforms=["zhihu"])
            res_week = self.tools.get_news_by_date(date_range="本周", platforms=["zhihu"])

        self.assertTrue(res_7d["success"])
        self.assertEqual(res_7d["summary"]["total"], 2)
        self.assertTrue(res_week["success"])
        self.assertGreaterEqual(res_week["summary"]["total"], 1)

    def test_json_string_and_single_day_backward_compatibility(self):
        with patch.object(
            self.tools.data_service.parser,
            "read_all_titles_for_date",
            side_effect=_fake_day_data(self.day_map),
        ), patch(
            "mcp_server.utils.validators.get_supported_platforms",
            return_value=["zhihu"],
        ):
            res_json = self.tools.get_news_by_date(
                date_range='{"start": "2026-12-20", "end": "2026-12-22"}',
                platforms=["zhihu"],
            )
            res_single = self.tools.get_news_by_date(
                date_range="2026-12-20",
                platforms=["zhihu"],
            )
            res_invalid = self.tools.get_news_by_date(
                date_range={"start": "2026-12-22", "end": "2026-12-20"},
                platforms=["zhihu"],
            )

        self.assertTrue(res_json["success"])
        self.assertEqual(res_json["summary"]["total"], 6)
        self.assertTrue(res_single["success"])
        self.assertEqual(res_single["summary"]["date"], "2026-12-20")
        self.assertEqual(res_single["summary"]["total"], 2)
        self.assertFalse(res_invalid["success"])
        self.assertEqual(res_invalid["error"]["code"], "INVALID_PARAMETER")


if __name__ == "__main__":
    unittest.main()
