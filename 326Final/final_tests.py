import json
import os
import tempfile
import unittest
from unittest.mock import patch

from Final_326 import MadLibsGame, StoryTemplate
class TestStoryTemplate(unittest.TestCase):
    """Tests for the StoryTemplate class."""

    def setUp(self):
        self.story = StoryTemplate(
            title="The Midnight Heist",
            raw_text="At midnight, a sneaky {} crept into the {} to steal a {} banana.",
            prompts=["noun", "place", "adjective"],
            answer_key=["raccoon", "museum", "golden"],
        )

    def test_generate_story_valid(self):
        result = self.story.generate_story([" cat ", "library", "shiny"])
        expected = "At midnight, a sneaky cat crept into the library to steal a shiny banana."
        self.assertEqual(result, expected)
        
    def test_generate_story_wrong_count(self):
        with self.assertRaises(ValueError):
            self.story.generate_story(["only_one"])

    def test_generate_story_empty_word(self):
        with self.assertRaises(ValueError):
            self.story.generate_story(["cat", "   ", "shiny"])

    def test_get_difficulty(self):
        easy_story = StoryTemplate(
            title="Short",
            raw_text="A {} sat on a {} in the big sunny park today with friends.",
            prompts=["noun", "noun"],
            answer_key=["cat", "mat"],
        )
        self.assertEqual(easy_story.get_difficulty(), "Standard")
        self.assertEqual(self.story.get_difficulty(), "Hard")

    def test_str_format(self):
        output = str(self.story)
        self.assertIn("Title: The Midnight Heist", output)
        self.assertIn("3 blanks", output)
        self.assertIn("1 noun", output)

