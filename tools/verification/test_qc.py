"""Run with: python -m unittest discover -s tools/verification"""
import subprocess
import tempfile
import unittest
from pathlib import Path

import qc

GOOD_AUDIO = "sine=f=440:r=48000,volume=3.8dB"


class QcTest(unittest.TestCase):
    """Every deliberately broken clip must fail its own check, and only that one."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "clip.mp4"

    def failures(self, picture="", size="384x160", rate=24, seconds=6, audio=GOOD_AUDIO, allowed=()):
        command = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=s={size}:r={rate}{picture}"]
        if audio:
            command += ["-f", "lavfi", "-i", audio, "-c:a", "aac"]
        subprocess.run([*command, "-t", str(seconds), "-pix_fmt", "yuv420p", str(self.path)], check=True)
        results = qc.check(self.path, 384, 160, 24, seconds=6, lufs=-18, allowed=allowed)
        return [r["check"] for r in results if not r["passed"]]

    def test_good_clip_passes(self):
        self.assertEqual(self.failures(), [])

    def test_wrong_size(self):
        self.assertEqual(self.failures(size="320x160"), ["size"])

    def test_wrong_frame_rate(self):
        self.assertEqual(self.failures(rate=30), ["frame rate", "frame count"])

    def test_wrong_length(self):
        self.assertEqual(self.failures(seconds=5), ["frame count", "duration"])

    def test_black_frames(self):
        black = ",drawbox=c=black:t=fill:enable='between(t,2,2.4)'"
        self.assertEqual(self.failures(black), ["black picture"])
        self.assertEqual(self.failures(black, allowed=[(2, 2.5)]), [])

    def test_frozen_until_the_end(self):
        self.assertEqual(self.failures(",trim=end=3,tpad=stop_mode=clone:stop_duration=3"), ["frozen picture"])

    def test_missing_audio(self):
        self.assertEqual(self.failures(audio=None), ["audio stream"])

    def test_too_quiet(self):
        self.assertEqual(self.failures(audio="sine=f=440:r=48000,volume=-10dB"), ["loudness"])

    def test_clipping(self):
        self.assertIn("true peak", self.failures(audio="sine=f=440:r=48000,volume=30dB"))

    def test_silent_gap(self):
        gap = GOOD_AUDIO + ",volume=0:enable='between(t,1,5)'"
        self.assertEqual(self.failures(audio=gap), ["silence"])


if __name__ == "__main__":
    unittest.main()
