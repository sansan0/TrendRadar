import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import MagicMock

from trendradar.ai.filter import AIFilter
from trendradar.ai.filter_pipeline import AIFilterPipeline


def _make_filter(debug: bool = False) -> AIFilter:
    ai_filter = object.__new__(AIFilter)
    ai_filter.debug = debug
    ai_filter.client = MagicMock()
    return ai_filter


class TestAIFilterParseClassifyResponse(unittest.TestCase):
    def setUp(self):
        self.titles = [
            {"id": 1, "title": "News A"},
            {"id": 2, "title": "News B"},
        ]
        self.tags = [{"id": 10, "tag": "AI"}]

    def test_empty_response_returns_none_and_logs(self):
        ai_filter = _make_filter(debug=False)
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = ai_filter._parse_classify_response("", self.titles, self.tags)
        self.assertIsNone(result)
        self.assertIn("分类响应解析失败", buf.getvalue())

    def test_non_json_response_returns_none_and_logs(self):
        ai_filter = _make_filter(debug=False)
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = ai_filter._parse_classify_response("not json at all", self.titles, self.tags)
        self.assertIsNone(result)
        self.assertIn("JSON 解析失败", buf.getvalue())

    def test_malformed_json_returns_none_and_logs(self):
        ai_filter = _make_filter(debug=False)
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = ai_filter._parse_classify_response('[{"id": 1, "tag_id":', self.titles, self.tags)
        self.assertIsNone(result)
        self.assertIn("JSON 解析失败", buf.getvalue())

    def test_non_list_top_level_json_returns_none_and_logs(self):
        ai_filter = _make_filter(debug=False)
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = ai_filter._parse_classify_response('{"id": 1, "tag_id": 10}', self.titles, self.tags)
        self.assertIsNone(result)
        self.assertIn("顶层不是数组", buf.getvalue())

    def test_valid_empty_array_returns_empty_list(self):
        ai_filter = _make_filter(debug=False)
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = ai_filter._parse_classify_response("[]", self.titles, self.tags)
        self.assertEqual(result, [])
        self.assertEqual(buf.getvalue(), "")

    def test_valid_matches_returned(self):
        ai_filter = _make_filter(debug=False)
        result = ai_filter._parse_classify_response(
            '[{"id": 1, "tag_id": 10, "score": 0.9}]', self.titles, self.tags
        )
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["news_item_id"], 1)
        self.assertEqual(result[0]["tag_id"], 10)

    def test_pipeline_does_not_mark_analyzed_on_parse_failure(self):
        pipeline = object.__new__(AIFilterPipeline)
        ai_filter = MagicMock()
        ai_filter.classify_batch.side_effect = [None, []]
        pending_news = [
            {"id": 1, "title": "Batch 1 item"},
            {"id": 2, "title": "Batch 2 item"},
        ]
        results, succeeded_news, succeeded_rss = pipeline._classify_batches(
            ai_filter=ai_filter,
            pending_news=pending_news,
            pending_rss=[],
            active_tags=self.tags,
            interests_content="AI",
            filter_config={"BATCH_SIZE": 1, "BATCH_INTERVAL": 0},
        )
        self.assertEqual(results, [])
        self.assertEqual(succeeded_news, [2])
        self.assertEqual(succeeded_rss, [])


if __name__ == "__main__":
    unittest.main()
