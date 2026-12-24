"""Assemble a scene from a timeline JSON: conform shots, mix audio, add subtitles, export.

    python assemble.py editing/timelines/scene_01.json --out editing/exports/scene_01.mp4

Paths inside the timeline are relative to --root (default: current directory). With
--allow-missing, absent shots become labelled slates and absent sounds stay silent, which
gives a timed animatic. --stills DIR shows DIR/<shot id>.png instead of a slate. A shot with
"title" is a title card and needs no source. Standard library and FFmpeg only.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SAMPLE_RATE = 48000
FONT = "C\\:/Windows/Fonts/arial.ttf"
TITLE_FONT = "C\\:/Windows/Fonts/georgia.ttf"
TITLE_FADE = 0.75
ENCODERS = {
    "final": ["-c:v", "libx264", "-preset", "medium", "-crf", "16"],
    "draft": ["-c:v", "libx264", "-preset", "ultrafast", "-crf", "23"],
}
BUSES = ("dialogue", "sfx", "music")


class PipelineError(Exception):
    """A problem the user can fix; reported without a traceback."""


def run(args):
    result = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise PipelineError(f"{args[0]} failed:\n{result.stderr[-1500:]}")
    return result


def ffmpeg(*args):
    return run(["ffmpeg", "-hide_banner", "-nostdin", "-y", *map(str, args)])


def media_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)])
    return float(json.loads(out.stdout)["format"]["duration"])


def load_timeline(path):
    timeline = json.loads(Path(path).read_text(encoding="utf-8"))
    fps = timeline["fps"]
    for shot in timeline["shots"]:
        frames = shot["seconds"] * fps
        if frames <= 0 or abs(frames - round(frames)) > 1e-6:
            raise PipelineError(f"{shot['id']}: {shot['seconds']} s is not a whole number of frames")
        shot["frames"] = round(frames)
    timeline["frames"] = sum(s["frames"] for s in timeline["shots"])
    timeline["seconds"] = timeline["frames"] / fps
    for cue in timeline["audio"]:
        if cue["bus"] not in BUSES:
            raise PipelineError(f"{cue['id']}: unknown bus {cue['bus']!r}")
        if not 0 <= cue["start"] < cue["end"] <= timeline["seconds"]:
            raise PipelineError(f"{cue['id']}: {cue['start']}-{cue['end']} is outside the scene")
    return timeline


def resolve(item, root, allow_missing):
    """Return the item's media path, or None when it is missing and that is allowed."""
    path = root / item["source"] if item.get("source") else None
    if path and path.is_file():
        return path
    if allow_missing:
        return None
    raise PipelineError(f"{item['id']}: missing media {item.get('source')!r}")


def find_still(shot, stills):
    path = Path(stills) / f"{shot['id']}.png" if stills else None
    return path if path and path.is_file() else None


def title_picture(shot, work):
    # textfile avoids escaping quotes, colons and percent signs in the title.
    text = work / f"{shot['id']}.txt"
    text.write_text(shot["title"], encoding="utf-8")
    fade = min(TITLE_FADE, shot["seconds"] / 3)
    return (f"drawtext=fontfile='{TITLE_FONT}':textfile='{text.as_posix().replace(':', chr(92) + ':')}':"
            f"expansion=none:fontcolor=0xE0E0E0:fontsize=w/26:x=(w-tw)/2:y=(h-th)/2,"
            f"fade=t=in:d={fade:.3f},fade=t=out:st={shot['seconds'] - fade:.3f}:d={fade:.3f}")


def conform_shot(shot, source, timeline, encoder, out, still=None):
    """Encode one shot at delivery size, frame rate and exact length."""
    width, height, fps = timeline["width"], timeline["height"], timeline["fps"]
    fill = (f"scale={width}:{height}:force_original_aspect_ratio=increase:"
            f"flags=lanczos:out_color_matrix=bt709:out_range=tv,crop={width}:{height}")
    if shot.get("title"):
        inputs = ["-f", "lavfi", "-i", f"color=black:s={width}x{height}:r={fps}"]
        picture = title_picture(shot, out.parent)
    elif source:
        start = shot.get("in", 0)
        available = media_duration(source) - start
        if available < shot["seconds"] - 0.5 / fps and not shot.get("hold_last_frame"):
            raise PipelineError(f"{shot['id']}: needs {shot['seconds']} s, source has {available:.2f} s")
        inputs = ["-ss", start, "-i", source]
        picture = f"fps={fps},{fill}"
        if shot.get("hold_last_frame"):
            picture += f",tpad=stop_mode=clone:stop_duration={shot['seconds']}"
    elif still:
        inputs = ["-loop", 1, "-framerate", fps, "-i", still]
        picture = fill
    else:
        inputs = ["-f", "lavfi", "-i", f"color=0x202428:s={width}x{height}:r={fps}"]
        label = re.sub(r"[^\w .-]", "", f"{shot['id']}  {shot.get('note', '')}")
        style = f"fontfile='{FONT}':fontcolor=white:x=(w-tw)/2"
        picture = (f"drawtext={style}:text='{label}':fontsize=h/18:y=(h-th)/2,"
                   f"drawtext={style}:text='%{{n}} of {shot['frames']}':fontsize=h/30:y=h*0.62")
    ffmpeg(*inputs, "-an", "-vf", f"{picture},setsar=1,format=yuv420p", "-frames:v", shot["frames"],
           *encoder, "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-color_range", "tv", "-video_track_timescale", fps * 512, out)


def measure_loudness(path):
    """Integrated loudness in LUFS and true peak in dBTP."""
    log = ffmpeg("-i", path, "-vn", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-").stderr
    summary = log[log.rindex("Summary:"):]
    integrated = float(re.search(r"I:\s+(\S+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s+(\S+) dBFS", summary)[1])
    return integrated, peak


def duck_expression(speech, duck_db, ramp):
    """Gain over time: duck_db lower while anyone speaks, with linear ramps either side."""
    if not speech:
        return "1"
    depth = "0"
    for start, end in speech:
        depth = (f"max({depth},clip(min((t-{start - ramp:.4f})/{ramp},"
                 f"({end + ramp:.4f}-t)/{ramp}),0,1))")
    return f"pow(10,{duck_db / 20:.6f}*{depth})"


def mix_cues(timeline, sources, out, place=lambda cue: ""):
    """Mix every cue at its level, ducked under speech. Returns False when there is no sound.

    place(cue) may add filters that turn the cue's stereo sound into another channel layout.
    """
    mix, seconds = timeline["mix"], timeline["seconds"]
    inputs, graph, speech = [], [], []
    buses = {bus: [] for bus in BUSES}
    for cue in timeline["audio"]:
        source = sources[cue["id"]]
        if source is None:
            continue
        slot, length = cue["end"] - cue["start"], media_duration(source)
        gain = cue.get("gain_db", 0)
        if cue["bus"] == "dialogue":
            if length > slot + 0.02:
                raise PipelineError(f"{cue['id']}: speech lasts {length:.2f} s, slot is {slot:.2f} s")
            gain += mix["dialogue_lufs"] - measure_loudness(source)[0]
            speech.append((cue["start"], cue["start"] + length))
        used = min(slot, length)
        fade = min(cue.get("fade", 0.01), used / 2)
        index, label = len(inputs) // 2, f"c{len(inputs) // 2}"
        inputs += ["-i", source]
        graph.append(
            f"[{index}:a]aresample={SAMPLE_RATE},aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"atrim=0:{used:.4f},afade=t=in:d={fade:.4f},afade=t=out:st={used - fade:.4f}:d={fade:.4f},"
            f"volume={gain:.3f}dB{place(cue)},adelay={round(cue['start'] * 1000)}:all=1[{label}]")
        buses[cue["bus"]].append(f"[{label}]")

    if not inputs:
        return False
    duck = duck_expression(speech, mix["duck_db"], mix["duck_ramp"])
    used_buses = [bus for bus in BUSES if buses[bus]]
    for bus in used_buses:
        effect = "" if bus == "dialogue" else f",asetnsamples=240,volume='{duck}':eval=frame"
        graph.append(f"{''.join(buses[bus])}amix=inputs={len(buses[bus])}:normalize=0{effect}[{bus}]")
    graph.append("".join(f"[{bus}]" for bus in used_buses) +
                 f"amix=inputs={len(used_buses)}:normalize=0,apad=whole_dur={seconds},atrim=0:{seconds}[out]")
    ffmpeg(*inputs, "-filter_complex", ";".join(graph), "-map", "[out]", "-c:a", "pcm_f32le", out)
    return True


def mix_audio(timeline, sources, work):
    """Mix every cue to a loudness-normalised WAV. Returns the path and what was measured."""
    mix, raw, final = timeline["mix"], work / "mix_raw.wav", work / "mix.wav"
    if not mix_cues(timeline, sources, raw):
        ffmpeg("-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=stereo", "-t", timeline["seconds"], final)
        return final, {"silent": True}

    # Limiting lowers loudness a little, so the gain is corrected from what the first pass achieved.
    target, ceiling = mix["target_lufs"], 10 ** (mix["limiter_dbtp"] / 20)
    gain = target - measure_loudness(raw)[0]
    for _ in range(3):
        ffmpeg("-i", raw, "-af", f"volume={gain:.3f}dB,aresample=192000,alimiter=limit={ceiling:.5f}:"
               f"level=false:attack=5:release=80,aresample={SAMPLE_RATE}", "-c:a", "pcm_s24le", final)
        integrated, peak = measure_loudness(final)
        if abs(integrated - target) <= 0.2:
            break
        gain += target - integrated
    return final, {"silent": False, "lufs": integrated, "true_peak_dbtp": peak, "gain_db": round(gain, 2)}


def srt_time(seconds):
    ms = round(seconds * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def subtitles(timeline):
    cues = sorted((c for c in timeline["audio"] if c.get("text")), key=lambda c: c["start"])
    return "\n".join(f"{n}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c['text']}\n"
                     for n, c in enumerate(cues, 1))


def assemble(timeline_path, out, root=Path("."), allow_missing=False, quality="final", stills=None):
    timeline, out, root = load_timeline(timeline_path), Path(out), Path(root)
    # Resolve everything first, so a missing file fails before any slow encoding.
    shots = [(shot, None if shot.get("title") else resolve(shot, root, allow_missing))
             for shot in timeline["shots"]]
    absent = [shot for shot, source in shots if source is None and not shot.get("title")]
    standins = {shot["id"]: find_still(shot, stills) for shot in absent}
    sounds = {cue["id"]: resolve(cue, root, allow_missing) for cue in timeline["audio"]}
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="assemble_") as folder:
        work = Path(folder)
        mix, levels = mix_audio(timeline, sounds, work)
        parts = []
        for number, (shot, source) in enumerate(shots):
            parts.append(work / f"{number:03}.mp4")
            conform_shot(shot, source, timeline, ENCODERS[quality], parts[-1],
                         standins.get(shot["id"]))
        listing = work / "shots.txt"
        listing.write_text("".join(f"file '{p.name}'\n" for p in parts), encoding="utf-8")
        inputs = ["-f", "concat", "-i", listing, "-i", mix]
        maps = ["-map", "0:v", "-map", "1:a"]
        text = subtitles(timeline)
        if text:
            out.with_suffix(".srt").write_text(text, encoding="utf-8")
            inputs += ["-i", out.with_suffix(".srt")]
            maps += ["-map", "2:s", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng"]
        partial = work / "finished.mp4"
        ffmpeg(*inputs, *maps, "-c:v", "copy", "-c:a", "aac", "-b:a", "320k",
               "-movflags", "+faststart", partial)
        out.write_bytes(partial.read_bytes())
    return {
        "output": str(out), "frames": timeline["frames"], "seconds": timeline["seconds"], "audio": levels,
        "still_shots": [name for name, still in standins.items() if still],
        "missing_shots": [name for name, still in standins.items() if not still],
        "missing_audio": [cue for cue, source in sounds.items() if source is None],
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("timeline", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--allow-missing", action="store_true")
    p.add_argument("--stills", type=Path, help="with --allow-missing, folder of <shot id>.png stand-ins")
    p.add_argument("--quality", choices=ENCODERS, default="final")
    a = p.parse_args()
    try:
        print(json.dumps(assemble(a.timeline, a.out, a.root, a.allow_missing, a.quality,
                                  a.stills), indent=2))
    except PipelineError as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
