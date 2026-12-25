"""Run with: python -m unittest discover -s claude_code/scripts -p test_voice_lines.py"""
import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import voice_lines  # noqa: E402

SCRIPT = REPO / "source" / "movie_script" / "the_hollow_crown_of_ashenvale_30min_script.md"


def plain(text):
    return re.sub(r"\s+", " ", re.sub(r"[*_\\>]", "", text).replace("\u2019", "'"))


class VoiceLinesTest(unittest.TestCase):
    def test_directions_go_in_front_and_leave_the_words_alone(self):
        self.assertEqual(voice_lines.prompt("We leave now.", "urgent", None), "(urgent)We leave now.")
        self.assertEqual(voice_lines.prompt("We leave now."), "We leave now.")

    def test_every_line_has_a_known_voice_and_the_script_words(self):
        profiles = json.loads(voice_lines.PROFILES.read_text(encoding="utf-8"))
        script = plain(SCRIPT.read_text(encoding="utf-8"))
        for path in (REPO / "editing" / "timelines").glob("*.json"):
            for cue in voice_lines.dialogue(json.loads(path.read_text(encoding="utf-8"))):
                self.assertIn(cue["voice"], profiles)
                for sentence in re.split(r"(?<=[.?!]) ", cue["text"]):
                    self.assertIn(sentence, script, cue["id"])

    def test_cue_without_a_voice_is_refused(self):
        with self.assertRaises(SystemExit):
            voice_lines.dialogue({"audio": [{"id": "X", "bus": "dialogue"}]})


if __name__ == "__main__":
    unittest.main()
