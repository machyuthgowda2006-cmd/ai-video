"""Run with: python -m unittest discover -s claude_code/scripts/ffmpeg_pipeline"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
import assemble  # noqa: E402
import surround  # noqa: E402

NAMES = "FL FR FC LFE BL BR SL SR TFL TFR TBL TBR".split()
MIX = {"target_lufs": -14, "limiter_dbtp": -1.5, "dialogue_lufs": -16, "duck_db": -6, "duck_ramp": 0.25}


class SurroundTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.dir = Path(folder.name)
        assemble.ffmpeg("-f", "lavfi", "-i", "testsrc2=s=128x64:r=24", "-t", 6, "-pix_fmt", "yuv420p",
                        cls.dir / "film.mp4")
        for name, hertz in (("speech", 1000), ("bird", 2000), ("rumble", 60)):
            assemble.ffmpeg("-f", "lavfi", "-i", f"sine=f={hertz}:r=48000", "-t", 6, cls.dir / f"{name}.wav")
        timeline = {"name": "t", "width": 128, "height": 64, "fps": 24, "mix": MIX, "shots": [
            {"id": "A", "seconds": 6}], "audio": [
            {"id": "D-1", "bus": "dialogue", "start": 0, "end": 6, "source": "speech.wav"},
            {"id": "S-1", "bus": "sfx", "start": 0, "end": 6, "source": "bird.wav",
             "place": "above_behind", "place_to": "front", "leave": 2, "arrive": 3},
            {"id": "S-2", "bus": "sfx", "start": 0, "end": 6, "source": "rumble.wav", "bass": True}]}
        path = cls.dir / "t.json"
        path.write_text(json.dumps(timeline), encoding="utf-8")
        cls.report = surround.build(path, cls.dir / "film.mp4", cls.dir / "out", cls.dir)
        cls.wav, cls.eclipsa, cls.home, cls.headphones = map(Path, cls.report["outputs"])

    def level(self, path, hertz, channel=0, stream=0, start=0, seconds=6):
        log = assemble.ffmpeg("-ss", start, "-t", seconds, "-i", path, "-map", f"0:a:{stream}", "-af",
                              f"pan=mono|c0=c{channel},bandpass=f={hertz}:w=40,bandpass=f={hertz}:w=40,"
                              "volumedetect", "-f", "null", "-").stderr
        return float(re.search(r"mean_volume: (\S+) dB", log)[1])

    def probe(self, path, *show):
        out = subprocess.run(["ffprobe", "-v", "error", *show, "-of", "json", str(path)],
                             capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    def test_speech_is_only_in_the_centre(self):
        levels = {name: self.level(self.wav, 1000, n) for n, name in enumerate(NAMES)}
        centre = levels.pop("FC")
        self.assertGreater(centre - max(levels.values()), 20, levels)

    def test_sound_moves_from_overhead_to_the_front(self):
        top, front = NAMES.index("TFL"), NAMES.index("FL")
        self.assertGreater(self.level(self.wav, 2000, top, start=1.3, seconds=0.5),
                           self.level(self.wav, 2000, front, start=1.3, seconds=0.5) + 20)
        self.assertGreater(self.level(self.wav, 2000, front, start=4, seconds=1),
                           self.level(self.wav, 2000, top, start=4, seconds=1) + 20)

    def test_bass_channel_gets_only_the_tagged_rumble(self):
        bass = NAMES.index("LFE")
        self.assertGreater(self.level(self.wav, 60, bass) - self.level(self.wav, 2000, bass), 20)

    def test_loudness_and_peak(self):
        self.assertAlmostEqual(self.report["audio"]["lufs_stereo_folddown"], surround.SURROUND_LUFS, delta=0.3)
        self.assertLessEqual(self.report["audio"]["true_peak_7.1.4"], -1.0)
        self.assertLessEqual(self.report["audio"]["true_peak_stereo_folddown"], -1.0)

    def test_eclipsa_file_holds_7_1_4_in_the_right_order(self):
        groups = self.probe(self.eclipsa, "-show_stream_groups")["stream_groups"]
        self.assertTrue(any("IAMF Audio Element" in g["type"] for g in groups), groups)
        self.assertIn("7.1.4", json.dumps(groups))
        # Stream 5 is the centre and 3 is the front overhead pair.
        self.assertGreater(self.level(self.eclipsa, 1000, stream=5) - self.level(self.eclipsa, 1000, stream=0), 20)
        self.assertGreater(self.level(self.eclipsa, 2000, stream=3, seconds=0.5),
                           self.level(self.eclipsa, 2000, stream=1, seconds=0.5) + 20)

    def test_5_1_file(self):
        stream = self.probe(self.home, "-select_streams", "a", "-show_streams")["streams"][0]
        self.assertEqual((stream["codec_name"], stream["channels"]), ("eac3", 6))
        self.assertAlmostEqual(assemble.media_duration(self.home), 6, delta=0.05)

    def test_peaks_win_over_loudness(self):
        raw, out = self.dir / "clicks.wav", self.dir / "clicks_level.wav"
        assemble.ffmpeg("-f", "lavfi", "-i", "sine=f=300:r=48000:d=6,volume='if(lt(mod(t,1),0.02),1,0.02)':eval=frame,"
                        "aformat=channel_layouts=stereo", raw)
        _, peak = surround.set_level(raw, out, -10, -1.5, assemble.measure_loudness)
        self.assertLessEqual(peak, -1.0)

    def test_each_speaker_is_heard_on_its_own_side(self):
        for name, spot in surround.SPEAKERS.items():
            left, right = (sum(v * v for v in surround.ear_response(spot, ear)) for ear in (-1, 1))
            if name.endswith("L"):
                self.assertGreater(left, right * 2, name)
            elif name.endswith("R"):
                self.assertGreater(right, left * 2, name)
            else:
                self.assertAlmostEqual(left, right, msg=name)

    def test_headphone_filter_keeps_left_and_right(self):
        for channel, name in enumerate(NAMES):
            one, out = self.dir / "one.wav", self.dir / "ears.mp4"
            assemble.ffmpeg("-f", "lavfi", "-i", "anoisesrc=r=48000:d=1:a=0.3:seed=1", "-af",
                            f"pan=7.1.4|{name}=c0", one)
            surround.write_headphones(one, self.dir / "film.mp4", -1.5, self.dir, out)
            left, right = self.level(out, 4000, 0, seconds=1), self.level(out, 4000, 1, seconds=1)
            if name.endswith("L"):
                self.assertGreater(left, right + 3, name)
            elif name.endswith("R"):
                self.assertGreater(right, left + 3, name)

    def test_unknown_place_is_refused(self):
        with self.assertRaisesRegex(assemble.PipelineError, "unknown place"):
            surround.place_filter({"id": "X", "bus": "sfx", "place": "moon"})

    def test_scene_timelines_use_known_places(self):
        for path in (REPO / "editing" / "timelines").glob("*.json"):
            for cue in assemble.load_timeline(path)["audio"]:
                surround.place_filter(cue)


if __name__ == "__main__":
    unittest.main()
