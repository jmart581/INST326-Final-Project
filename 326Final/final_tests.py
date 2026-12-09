import json
import os
import unittest
from unittest.mock import patch

from Final_326_Draft import MadLibsGame, StoryTemplate


class TestMadLibs(unittest.TestCase):
    """Unit tests for StoryTemplate and MadLibsGame."""

    def setUp(self):
        self.story = StoryTemplate(
            "The Shibuya Incident",
            "At Shibuya, a {} sorcerer used {} to defeat a {} curse.",
            ["adjective", "noun", "adjective"],
            ["limitless", "hollow", "special"],
        )
        self.story_file = "temp_stories.json"
        self.summary_file = "temp_summary.txt"

        data = {
            "high_score": 10,
            "stories": [{
                "title": "The Shibuya Incident",
                "raw_text": "A {} appeared in {} with {} energy.",
                "prompts": ["noun", "place", "adjective"],
                "answer_key": ["sukuna", "shibuya", "cursed"],
            }],
        }
        with open(self.story_file, "w", encoding="utf-8") as f:
            json.dump(data, f)

        self.game = MadLibsGame(["Gojo", "Yuji"], 2, self.story_file)

    def tearDown(self):
        for path in (self.story_file, self.summary_file):
            if os.path.exists(path):
                os.remove(path)

    def test_story_template(self):
        self.assertEqual(
            self.story.generate_story([" strong ", "domain", "wild"]),
            "At Shibuya, a strong sorcerer used domain to defeat a wild curse.",
        )
        with self.assertRaises(ValueError):
            self.story.generate_story(["gojo"])
        with self.assertRaises(ValueError):
            self.story.generate_story(["strong", "   ", "wild"])

        easy = StoryTemplate("Jujutsu High", "Yuji found a {} at the {} in Tokyo today.", ["noun", "place"], ["orb", "gym"])
        self.assertEqual(easy.get_difficulty(), "Standard")
        self.assertEqual(self.story.get_difficulty(), "Hard")

        card = str(self.story)
        self.assertIn("Title: The Shibuya Incident", card)
        self.assertIn("3 blanks", card)
        self.assertIn("2 adjective", card)

    def test_load_and_scoring(self):
        self.assertEqual(self.game.high_score, 10)
        self.assertEqual(self.game.stories[0].title, "The Shibuya Incident")

        pts, notes = self.game.answer_matching(
            ["sukuna", "fighting", "shibya", "ramen"],
            ["sukuna", "fight", "shibuya", "domain"],
        )
        self.assertEqual(pts, 11)  # 5 + 3 + 2 + 1
        self.assertEqual(len(notes), 4)
        with self.assertRaises(ValueError):
            self.game.answer_matching(["sukuna"], ["sukuna", "shibuya"])

        self.assertEqual(self.game.check_word_variety(["gojo", "yuji", "megumi"]), 3)
        self.assertEqual(self.game.check_word_variety(["gojo", "YUJI", "nobara"]), 1)

    def test_scores_and_rounds(self):
        top = self.game.update_scores({"Gojo": 15, "Yuji": 8})
        self.assertEqual(self.game.high_score, 15)
        self.assertEqual(top[0], ("Gojo", 15))

        self.assertTrue(self.game.increase_round())
        self.assertEqual(self.game.current_round, 2)
        self.assertFalse(self.game.increase_round())
        self.assertEqual(self.game.current_round, 1)

    @patch("builtins.input", side_effect=["sukuna", "shibuya", "cursed", "panda", "kyoto", "strong"])
    def test_play_round_and_save(self, mock_input):
        scores = self.game.play_round(self.game.stories[0])
        self.assertEqual(scores, {"Gojo": 18, "Yuji": 6})

        self.game.update_scores(scores)
        self.game.save_summary(self.summary_file)
        with open(self.summary_file, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("Gojo: 18 points", content)
        self.assertIn("Yuji: 6 points", content)


if __name__ == "__main__":
    unittest.main()