import unittest
from difflib import SequenceMatcher
from unittest.mock import patch

from mcp_server.tools.search_tools import SearchTools


class SearchSimilarityTests(unittest.TestCase):
    def test_disjoint_titles_skip_sequence_matcher(self) -> None:
        tools = SearchTools()
        with patch("mcp_server.tools.search_tools.SequenceMatcher") as matcher:
            self.assertEqual(tools._calculate_similarity("特斯拉", "今日天气"), 0.0)
            matcher.assert_not_called()

    def test_scores_match_difflib(self) -> None:
        tools = SearchTools()
        for left, right in [
            ("", ""), ("AI", ""), ("", "AI"),
            ("AI", "今日ai新闻"), ("İ", "i"), ("特斯拉", "特价"),
            ("tide", "diet"), ("diet", "tide"),
        ]:
            with self.subTest(left=left, right=right):
                expected = SequenceMatcher(None, left.lower(), right.lower()).ratio()
                self.assertEqual(tools._calculate_similarity(left, right), expected)
