"""Câu trích đọc nguyên văn (check_script) và bản đánh dấu chỗ dừng (nhip_doc) — không cần audio."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_script as C
import nhip_doc as N


class QuoteTest(unittest.TestCase):
    def test_tokens_ignore_punctuation_and_case(self):
        self.assertEqual(C.quote_tokens("Cỏ non xanh tận chân trời,"), C.quote_tokens("cỏ non xanh... tận chân trời."))

    def test_added_linking_word_is_caught(self):
        text = C.quote_tokens("lần này tự nhiên tôi thấy lạ")
        speak = C.quote_tokens("Và lần này tự nhiên tôi thấy lạ.")
        self.assertNotEqual(text, speak)
        self.assertTrue(C.contiguous(text, speak))

    def test_changed_word_is_near_but_not_contiguous(self):
        text = C.quote_tokens("Cành lê trắng điểm một vài bông hoa")
        speak = C.quote_tokens("Cành lê trắng có một vài bông hoa")
        self.assertFalse(C.contiguous(text, speak))
        self.assertGreaterEqual(C.in_order(text, speak), 0.7 * len(text))


class VerseTest(unittest.TestCase):
    def test_comma_of_print_edition_is_not_the_reading_break(self):
        n, cuts, words = C.verse_breaks("Này, của Xuân Hương mới quệt rồi.")
        self.assertEqual((n, cuts), (7, [1]))
        self.assertEqual(C.verse_hint(words, [4, 3]), "Này của Xuân Hương, mới quệt rồi")

    def test_reading_break_matches_nhip(self):
        self.assertEqual(C.verse_breaks("Đừng xanh như lá, bạc như vôi.")[1], [4])


class MarkTest(unittest.TestCase):
    def test_bar_after_detected_word_keeps_punctuation(self):
        speak = "Tốc độ giảm đều, nên xe chuyển động chậm dần đều."
        # token 2 = "giảm": giọng dừng sau "giảm" thay vì sau "đều,"
        self.assertEqual(N.marked(speak, [(2, "lech", 0.3)]), "Tốc độ giảm | đều, nên xe chuyển động chậm dần đều.")


if __name__ == "__main__":
    unittest.main()
