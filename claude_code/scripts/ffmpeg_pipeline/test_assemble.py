"""Run with: python -m unittest discover -s claude_code/scripts/ffmpeg_pipeline"""
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path[:0] = [str(HERE), str(REPO / "tools" / "verification")]
import assemble  # noqa: E402
import qc  # noqa: E402

MIX = {"target_lufs": -14, "limiter_dbtp": -1.5, "dialogue_lufs": -16, "duck_db": -6, "duck_ramp": 0.25}


def plain(text):
    return re.sub(r"\s+", " ", re.sub(r"[*_\\]", "", text).replace("\u2019", "'"))


class AssembleTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        # Deliberately different sizes and frame rates, as real generators produce.
        self.clip("a.mp4", "testsrc2=s=320x176:r=24", 3)
        self.clip("b.mp4", "testsrc2=s=200x300:r=30", 3)
        self.tone("speech.wav", 1000, 2)
        self.tone("music.wav", 200, 6)

    def clip(self, name, source, seconds):
        assemble.ffmpeg("-f", "lavfi", "-i", source, "-t", seconds, "-pix_fmt", "yuv420p", self.dir / name)

    def tone(self, name, hertz, seconds):
        assemble.ffmpeg("-f", "lavfi", "-i", f"sine=f={hertz}:r=48000", "-t", seconds, self.dir / name)

    def timeline(self, **changes):
        data = {"name": "t", "width": 384, "height": 160, "fps": 24, "mix": MIX, "shots": [
            {"id": "A", "seconds": 2.5, "source": "a.mp4"}, {"id": "B", "seconds": 3, "source": "b.mp4"},
            {"id": "C", "seconds": 0.5, "source": "a.mp4", "in": 1}], "audio": [
            {"id": "D1", "bus": "dialogue", "start": 2, "end": 4.5, "source": "speech.wav", "text": "Hello."},
            {"id": "M1", "bus": "music", "start": 0, "end": 6, "source": "music.wav"}]}
        data.update(changes)
        path = self.dir / "timeline.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def build(self, path, **options):
        return assemble.assemble(path, self.dir / "out.mp4", self.dir, quality="draft", **options)

    def tone_level(self, hertz, start, seconds):
        log = assemble.ffmpeg("-ss", start, "-t", seconds, "-i", self.dir / "out.mp4", "-vn", "-af",
                              f"bandpass=f={hertz}:w=60,bandpass=f={hertz}:w=60,volumedetect", "-f", "null", "-").stderr
        return float(re.search(r"mean_volume: (\S+) dB", log)[1])

    def test_output_passes_quality_check(self):
        report = self.build(self.timeline())
        self.assertEqual(report["frames"], 144)
        results = qc.check(self.dir / "out.mp4", 384, 160, 24, seconds=6, lufs=-14)
        self.assertEqual([r for r in results if not r["passed"]], [])

    def test_music_drops_six_db_under_speech(self):
        self.build(self.timeline())
        drop = self.tone_level(200, 0.5, 1) - self.tone_level(200, 2.5, 1)
        self.assertAlmostEqual(drop, 6, delta=0.7)

    def test_subtitles_are_written_and_embedded(self):
        self.build(self.timeline())
        srt = (self.dir / "out.srt").read_text(encoding="utf-8")
        self.assertEqual(srt, "1\n00:00:02,000 --> 00:00:04,500\nHello.\n")
        streams, _ = qc.probe(self.dir / "out.mp4")
        self.assertEqual(streams["subtitle"]["codec_name"], "mov_text")

    def test_missing_shot_is_an_error_unless_allowed(self):
        path = self.timeline(shots=[{"id": "X", "seconds": 6, "source": "nope.mp4", "note": "It's: 100%"}])
        with self.assertRaisesRegex(assemble.PipelineError, "X: missing media"):
            self.build(path)
        self.assertEqual(self.build(path, allow_missing=True)["missing_shots"], ["X"])

    def test_still_stands_in_for_a_missing_shot(self):
        stills = self.dir / "stills"
        stills.mkdir()
        assemble.ffmpeg("-f", "lavfi", "-i", "color=red:s=320x176", "-frames:v", 1, stills / "X.png")
        path = self.timeline(shots=[{"id": "X", "seconds": 3, "source": "nope.mp4"},
                                    {"id": "A", "seconds": 3, "source": "a.mp4"}])
        report = self.build(path, allow_missing=True, stills=stills)
        self.assertEqual((report["still_shots"], report["missing_shots"], report["frames"]), (["X"], [], 144))
        red, green, blue = self.pixel(1)
        self.assertGreater(red, 200)
        self.assertLess(max(green, blue), 50)

    def test_stills_never_replace_a_shot_in_a_strict_build(self):
        path = self.timeline(shots=[{"id": "X", "seconds": 6, "source": "nope.mp4"}])
        with self.assertRaisesRegex(assemble.PipelineError, "X: missing media"):
            self.build(path, stills=self.dir)

    def test_title_card_needs_no_source(self):
        shots = [{"id": "A", "seconds": 3, "source": "a.mp4"}, {"id": "T", "seconds": 3, "title": "IT'S: 100%"}]
        report = self.build(self.timeline(shots=shots))
        self.assertEqual((report["missing_shots"], report["frames"]), ([], 144))
        self.assertLess(max(self.pixel(4.5)), 40)
        self.assertGreater(max(self.frame(4.5)), 120)

    def frame(self, second):
        raw = self.dir / "frame.rgb"
        assemble.ffmpeg("-ss", second, "-i", self.dir / "out.mp4", "-frames:v", 1, "-pix_fmt", "rgb24",
                        "-f", "rawvideo", raw)
        return raw.read_bytes()

    def pixel(self, second):
        return tuple(self.frame(second)[:3])

    def test_short_source_is_an_error_unless_held(self):
        shot = {"id": "A", "seconds": 6, "source": "a.mp4"}
        with self.assertRaisesRegex(assemble.PipelineError, "needs 6 s"):
            self.build(self.timeline(shots=[shot]))
        self.build(self.timeline(shots=[{**shot, "hold_last_frame": True}]))
        results = {r["check"]: r["passed"] for r in qc.check(self.dir / "out.mp4", 384, 160, seconds=6)}
        self.assertTrue(results["frame count"])
        self.assertFalse(results["frozen picture"])

    def test_speech_longer_than_its_slot_is_an_error(self):
        cue = {"id": "D1", "bus": "dialogue", "start": 2, "end": 3, "source": "speech.wav"}
        with self.assertRaisesRegex(assemble.PipelineError, "slot is 1.00 s"):
            self.build(self.timeline(audio=[cue]))

    def test_shot_must_be_whole_frames(self):
        with self.assertRaisesRegex(assemble.PipelineError, "whole number of frames"):
            self.build(self.timeline(shots=[{"id": "A", "seconds": 1.01, "source": "a.mp4"}]))


class SceneOneTimelineTest(unittest.TestCase):
    def setUp(self):
        self.timeline = assemble.load_timeline(REPO / "editing/timelines/scene_01.json")

    def test_length_and_format(self):
        t = self.timeline
        self.assertEqual((t["seconds"], t["width"], t["height"], t["fps"]), (150, 3840, 1606, 24))

    def test_shots_match_the_approved_angle_plan(self):
        plan = (REPO / "preproduction/shot_lists/scene_01_angles.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| (SH\d\d(?:-[A-Z])?) \| (\d\d):([\d.]+) \| ([\d.]+) \|", plan, re.M)
        planned = [("S01-" + angle, int(m) * 60 + float(s), float(use)) for angle, m, s, use in rows]
        cut, start = [], 0
        for shot in self.timeline["shots"]:
            cut.append((shot["id"], start, shot["seconds"]))
            start += shot["seconds"]
        self.assertEqual(len(planned), 36)
        self.assertEqual(cut, planned)

    def test_dialogue_matches_the_screenplay_word_for_word(self):
        script = plain((REPO / "source/movie_script/the_hollow_crown_of_ashenvale_30min_script.md")
                       .read_text(encoding="utf-8"))
        lines = [cue["text"] for cue in self.timeline["audio"] if cue["bus"] == "dialogue"]
        self.assertEqual(len(lines), 6)
        for line in lines:
            self.assertIn(plain(line), script)


if __name__ == "__main__":
    unittest.main()
