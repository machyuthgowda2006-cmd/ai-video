"""Technical quality check for a rendered clip. Exits 1 when any check fails.

    python qc.py editing/exports/scene_01.mp4 --seconds 150 --lufs -14

Checks size, frame rate, frame count, black and frozen stretches, loudness, true peak and
unexpected silence. Intentional stretches are declared with --allow, for example --allow 145-150.
It measures the file only; it cannot judge whether a shot looks right.
"""
import argparse
import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

BLACK_SECONDS = 0.1
FREEZE_SECONDS = 1.0
SILENCE_SECONDS = 3.0
LUFS_TOLERANCE = 1.0
MAX_TRUE_PEAK = -1.0


def run(args):
    result = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        sys.exit(f"error: {args[0]} could not read the file:\n{result.stderr[-800:]}")
    return result


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    data = json.loads(out.stdout)
    streams = {}
    for stream in data["streams"]:
        streams.setdefault(stream["codec_type"], stream)
    return streams, float(data["format"]["duration"])


def analyse(path, has_audio):
    """Decode the whole file once and return FFmpeg's measurement log."""
    # Detection runs on a small copy of the picture; noise at full size would hide a freeze.
    graph = (f"[0:v]scale=480:-2,blackdetect=d={BLACK_SECONDS}:pix_th=0.10,"
             f"freezedetect=n=-60dB:d={FREEZE_SECONDS}[v]")
    maps = ["-map", "[v]"]
    if has_audio:
        graph += f";[0:a]silencedetect=n=-60dB:d={SILENCE_SECONDS},ebur128=peak=true:framelog=quiet[a]"
        maps += ["-map", "[a]"]
    return run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-filter_complex", graph,
                *maps, "-f", "null", "-"]).stderr


def stretches(log, name, end_of_file):
    """Pair start and end marks; a stretch still open at the end of the file has no end mark."""
    starts = [float(x) for x in re.findall(rf"{name}_start: ?(-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(rf"{name}_end: ?(-?[\d.]+)", log)]
    ends += [end_of_file] * (len(starts) - len(ends))
    return [(max(start, 0.0), end) for start, end in zip(starts, ends)]


def unexpected(found, allowed):
    slack = 0.1
    return [f"{s:.2f}-{e:.2f}" for s, e in found
            if not any(a - slack <= s and e <= b + slack for a, b in allowed)]


def check(path, width=3840, height=1606, fps=24, seconds=None, lufs=None, allowed=()):
    streams, duration = probe(path)
    results = []

    def add(name, passed, detail):
        results.append({"check": name, "passed": bool(passed), "detail": detail})

    video, audio = streams.get("video"), streams.get("audio")
    if not video:
        add("video stream", False, "none")
        return results
    log = analyse(path, audio is not None)
    frames = int(re.findall(r"frame=\s*(\d+)", log)[-1])
    rate = Fraction(video["avg_frame_rate"])

    add("size", (video["width"], video["height"]) == (width, height), f"{video['width']}x{video['height']}")
    add("frame rate", rate == fps, f"{float(rate):.3f}")
    if seconds is not None:
        add("frame count", frames == round(seconds * fps), f"{frames}, expected {round(seconds * fps)}")
        add("duration", abs(duration - seconds) <= 1 / fps, f"{duration:.3f} s")
    for name, label in (("black", "black picture"), ("freeze", "frozen picture")):
        bad = unexpected(stretches(log, name, duration), allowed)
        add(label, not bad, ", ".join(bad) or "none")

    if lufs is None:
        return results
    add("audio stream", audio, "present" if audio else "none")
    if audio:
        summary = log[log.rindex("Summary:"):]
        level = float(re.search(r"I:\s+(\S+) LUFS", summary)[1])
        peak = float(re.search(r"Peak:\s+(\S+) dBFS", summary)[1])
        bad = unexpected(stretches(log, "silence", duration), allowed)
        add("loudness", abs(level - lufs) <= LUFS_TOLERANCE, f"{level} LUFS")
        add("true peak", peak <= MAX_TRUE_PEAK, f"{peak} dBTP")
        add("silence", not bad, ", ".join(bad) or "none")
    return results


def time_range(text):
    start, end = text.split("-")
    return float(start), float(end)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", type=Path)
    p.add_argument("--width", type=int, default=3840)
    p.add_argument("--height", type=int, default=1606)
    p.add_argument("--fps", type=Fraction, default=Fraction(24))
    p.add_argument("--seconds", type=float)
    p.add_argument("--lufs", type=float, help="also check audio against this loudness")
    p.add_argument("--allow", type=time_range, action="append", default=[], metavar="START-END")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    results = check(a.file, a.width, a.height, a.fps, a.seconds, a.lufs, a.allow)
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(f"{'PASS' if r['passed'] else 'FAIL'}  {r['check']}: {r['detail']}")
    sys.exit(0 if all(r["passed"] for r in results) else 1)


if __name__ == "__main__":
    main()
