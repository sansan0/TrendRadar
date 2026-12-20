import unittest
from unittest.mock import patch

from trendradar.ai.translator import AITranslator


class BatchTranslationTests(unittest.TestCase):
    def setUp(self):
        with patch("trendradar.ai.translator.AIClient"):
            self.translator = AITranslator({"ENABLED": True}, {})

    def test_missing_item_preserves_original_without_reporting_success(self):
        self.translator.client.chat.return_value = "[1] 第一条\n[3] 第三条"
        batch = self.translator.translate_batch(["First", "Second", "Third"])

        self.assertEqual((batch.success_count, batch.fail_count), (2, 1))
        self.assertEqual([item.translated_text for item in batch.results], ["第一条", "Second", "第三条"])
        self.assertFalse(batch.results[1].success)
        self.assertTrue(batch.results[1].error)

    def test_empty_response_only_fails_nonempty_inputs(self):
        self.translator.client.chat.return_value = ""
        batch = self.translator.translate_batch(["First", " ", "Second"])

        self.assertEqual((batch.success_count, batch.fail_count), (1, 2))
        self.assertEqual([item.success for item in batch.results], [False, True, False])
