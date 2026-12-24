"""Make the immersive sound versions of a finished scene from its timeline JSON.

    python surround.py editing/timelines/scene_01.json --video scene_01.mp4 --out-dir editing/exports

Writes four files named after the video:
  <name>_7.1.4.wav     uncompressed master: 7 speakers around, 1 bass, 4 overhead
  <name>_eclipsa.mp4   the 7.1.4 sound as Eclipsa Audio (IAMF), which YouTube accepts
  <name>_5.1.mp4       Dolby Digital Plus 5.1, without height, for TVs and home cinemas
  <name>_headphones.mp4  the 7.1.4 sound around the listener on any headphones; height is weak

None of these is Dolby Atmos. Atmos needs a licensed encoder; the WAV is the input for one.
A cue's "place" names one of PLACES. "place_to" moves it: it sets off "leave" seconds into the cue
(default 0) and is there at "arrive" seconds.
"""
import argparse
import array
import cmath
import json
import math
import sys
import tempfile
import wave
from pathlib import Path

from assemble import (SAMPLE_RATE, PipelineError, ffmpeg, load_timeline, measure_loudness, mix_cues,
                      resolve)

LAYOUT = "7.1.4"
# Level of a cue in each speaker pair; the left sound goes to the left speaker. "C" is the centre.
PLACES = {
    "centre": {"C": 0.707},
    "front": {"F": 1.0},
    "wide": {"F": 0.85, "S": 0.4, "B": 0.25, "TF": 0.2},
    "around": {"F": 0.5, "S": 0.5, "B": 0.5, "TF": 0.4, "TB": 0.4},
    "overhead": {"F": 0.25, "TF": 0.8, "TB": 0.6},
    "above_behind": {"B": 0.3, "TF": 0.45, "TB": 0.8},
    "distant": {"F": 1.0, "S": 0.15, "B": 0.15, "TF": 0.1, "TB": 0.12},  # ahead, with a little echo
}
DEFAULT_PLACE = {"dialogue": "centre", "sfx": "front", "music": "wide"}
LFE_LEVEL, LFE_HZ = 0.5, 120
# Twelve speakers add up, so the mix is kept below the stereo target instead of being squeezed to it.
SURROUND_LUFS, HEADPHONE_LUFS = -18, -16
# Direction of each speaker in FFmpeg's 7.1.4 order: right, front, up. The bass has no direction.
SPEAKERS = {"FL": (-1, 1, 0), "FR": (1, 1, 0), "FC": (0, 1, 0), "LFE": None, "BL": (-1, -1, 0),
            "BR": (1, -1, 0), "SL": (-1, 0, 0), "SR": (1, 0, 0), "TFL": (-1, 1, 1), "TFR": (1, 1, 1),
            "TBL": (-1, -1, 1), "TBR": (1, -1, 1)}

# Order of the pairs is fixed by the IAMF specification; numbers are FFmpeg's 7.1.4 channel indices.
IAMF_STREAMS = ["0|1:stereo", "6|7:stereo", "4|5:stereo", "8|9:stereo", "10|11:stereo", "2:mono", "3:mono"]


def pan(place, bass):
    if place not in PLACES:
        raise PipelineError(f"unknown place {place!r}; choose from {', '.join(PLACES)}")
    outputs = []
    for pair, level in PLACES[place].items():
        if pair == "C":
            outputs.append(f"FC={level}*c0+{level}*c1")
        else:
            left, right = (f"T{pair[1]}L", f"T{pair[1]}R") if pair[0] == "T" else (f"{pair}L", f"{pair}R")
            outputs += [f"{left}={level}*c0", f"{right}={level}*c1"]
    if bass:
        outputs.append(f"LFE={LFE_LEVEL}*c0+{LFE_LEVEL}*c1")
    return f"pan={LAYOUT}|{'|'.join(outputs)}"


def place_filter(cue):
    """Filters that spread one cue's stereo sound over the 7.1.4 speakers."""
    bass = cue.get("bass", False)
    start = cue.get("place", DEFAULT_PLACE[cue["bus"]])
    if "place_to" in cue:
        leave = cue.get("leave", 0)
        name, share = cue["id"].replace("-", ""), f"clip((t-{leave})/{cue['arrive'] - leave},0,1)*PI/2"
        spread = (f"asplit[{name}a][{name}b];"
                  f"[{name}a]{pan(start, bass)},volume='cos({share})':eval=frame[{name}c];"
                  f"[{name}b]{pan(cue['place_to'], bass)},volume='sin({share})':eval=frame[{name}d];"
                  f"[{name}c][{name}d]amix=inputs=2:normalize=0")
    else:
        spread = pan(start, bass)
    return f",{spread}" + (f",lowpass=f={LFE_HZ}:channels=LFE" if bass else "")


def stereo_loudness(path, work):
    """Loudness and true peak of the stereo fold-down, which is what most listeners hear."""
    folded = work / "folded.wav"
    sides = [f"F{s}=F{s}+0.707*FC+0.707*S{s}+0.707*B{s}+0.5*TF{s}+0.5*TB{s}" for s in "LR"]
    ffmpeg("-i", path, "-af", f"pan=stereo|{'|'.join(sides)}", "-c:a", "pcm_f32le", folded)
    return measure_loudness(folded)


def set_level(raw, out, target, ceiling, measure):
    """Bring a mix to a loudness, or lower if its peaks would pass the ceiling. Returns what was measured."""
    gain = target - measure(raw)[0]
    for _ in range(4):
        ffmpeg("-i", raw, "-af", f"volume={gain:.3f}dB,aresample=192000,alimiter=limit={10 ** (ceiling / 20):.5f}:"
               f"level=false:attack=5:release=80,aresample={SAMPLE_RATE}", "-c:a", "pcm_s24le", out)
        loudness, peak = measure(out)
        excess = peak - ceiling
        if excess <= 0.3 and (loudness >= target - 0.2 or excess > -0.5) and loudness <= target + 0.2:
            break
        gain += min(target - loudness, -excess)
    return loudness, peak


def master(timeline, sources, work, out):
    """Write the 7.1.4 WAV."""
    raw = work / "raw.wav"
    if not mix_cues(timeline, sources, raw, place_filter):
        raise PipelineError("the timeline has no sound to place")
    loudness, folded_peak = set_level(raw, out, SURROUND_LUFS, timeline["mix"]["limiter_dbtp"],
                                      lambda path: stereo_loudness(path, work))
    return {"lufs_stereo_folddown": loudness, "true_peak_stereo_folddown": folded_peak,
            "true_peak_7.1.4": measure_loudness(out)[1]}


def ear_response(spot, ear, size=256):
    """How one ear (-1 left, 1 right) hears a speaker: delay and shadow of a sphere-shaped head."""
    if spot is None:
        return [0.5] + [0.0] * (size - 1)
    head = 0.0875 / 343
    angle = math.acos(max(-1, min(1, ear * spot[0] / math.hypot(*spot))))
    delay = head * (1 - math.cos(angle) if angle < math.pi / 2 else 1 + angle - math.pi / 2) + 0.001
    shade = 1.05 + 0.95 * math.cos(math.degrees(angle) / 150 * math.pi)
    spectrum = []
    for k in range(size // 2 + 1):
        hertz = k * SAMPLE_RATE / size
        w = 1j * math.pi * hertz * head
        value = (1 + shade * w) / (1 + w) * cmath.exp(-2j * math.pi * hertz * delay)
        spectrum.append(value / (1 + 1j * hertz / 9000) if spot[1] < 0 else value)  # duller from behind
    return [(spectrum[0].real + (-1) ** n * spectrum[-1].real + 2 * sum(
        (spectrum[k] * cmath.exp(2j * math.pi * k * n / size)).real for k in range(1, size // 2))) / size
        for n in range(size)]


def write_headphones(wav, video, ceiling, work, out):
    ears = [ear_response(spot, ear) for spot in SPEAKERS.values() for ear in (-1, 1)]
    head, raw, level = work / "head.wav", work / "ears.wav", work / "ears_level.wav"
    with wave.open(str(head), "wb") as file:
        file.setnchannels(len(ears))
        file.setsampwidth(2)
        file.setframerate(SAMPLE_RATE)
        file.writeframes(array.array("h", (round(max(-1, min(1, v / 2)) * 32767)
                                           for frame in zip(*ears) for v in frame)).tobytes())
    ffmpeg("-i", wav, "-i", head, "-filter_complex",
           f"[0:a][1:a]headphone=map={'|'.join(SPEAKERS)}:hrir=multich:type=time[out]",
           "-map", "[out]", "-c:a", "pcm_f32le", raw)
    loudness, peak = set_level(raw, level, HEADPHONE_LUFS, ceiling, measure_loudness)
    ffmpeg("-i", video, "-i", level, "-map", "0:v:0", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
           "-b:a", "320k", "-movflags", "+faststart", out)
    return {"lufs_headphones": loudness, "true_peak_headphones": peak}


def write_eclipsa(wav, video, levels, out):
    """Put the 7.1.4 sound beside the untouched picture as IAMF with Opus."""
    count = len(IAMF_STREAMS)
    graph = f"[0:a]asplit={count}" + "".join(f"[i{n}]" for n in range(count))
    graph += "".join(f";[i{n}]channelmap={m}[s{n}]" for n, m in enumerate(IAMF_STREAMS))
    maps = [part for n in range(count) for part in ("-map", f"[s{n}]")]
    members = ":".join(f"st={n}" for n in range(count))
    ids = [part for n in range(count + 1) for part in ("-streamid", f"{n}:{n}")]
    peak = min(levels["true_peak_stereo_folddown"], 0)
    ffmpeg("-i", wav, "-i", video, "-filter_complex", graph, *maps, "-map", "1:v:0", "-c:v", "copy",
           "-stream_group", f"type=iamf_audio_element:id=1:{members}:audio_element_type=channel,"
                            f"layer=ch_layout={LAYOUT}",
           "-stream_group", "type=iamf_mix_presentation:id=3:stg=0:annotations=en-us=default_mix_presentation,"
                            "submix=parameter_id=100:parameter_rate=48000:default_mix_gain=0.0|"
                            f"element=stg=0:headphones_rendering_mode=binaural:annotations=en-us={LAYOUT}:"
                            "parameter_id=101:parameter_rate=48000:default_mix_gain=0.0|"
                            f"layout=sound_system=stereo:integrated_loudness={levels['lufs_stereo_folddown']}:"
                            f"digital_peak={peak}",
           *ids, "-c:a", "libopus", "-b:a", "96k", "-movflags", "+faststart", out)


def write_5_1(wav, video, out):
    folds = [f"F{s}=F{s}+0.5*TF{s}" for s in "LR"] + ["FC=FC", "LFE=LFE"]
    folds += [f"S{s}=0.707*S{s}+0.707*B{s}+0.5*TB{s}" for s in "LR"]
    ffmpeg("-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a", "-c:v", "copy",
           "-af", f"pan=5.1(side)|{'|'.join(folds)},alimiter=limit=0.84:level=false",
           "-c:a", "eac3", "-b:a", "640k", "-movflags", "+faststart", out)


def build(timeline_path, video, out_dir, root=Path("."), allow_missing=False):
    timeline, video, out_dir = load_timeline(timeline_path), Path(video), Path(out_dir)
    if not video.is_file():
        raise PipelineError(f"missing video {video}")
    sources = {cue["id"]: resolve(cue, Path(root), allow_missing) for cue in timeline["audio"]}
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = [out_dir / f"{video.stem}_{end}"
               for end in (f"{LAYOUT}.wav", "eclipsa.mp4", "5.1.mp4", "headphones.mp4")]
    wav, eclipsa, home, headphones = outputs
    with tempfile.TemporaryDirectory(prefix="surround_") as folder:
        levels = master(timeline, sources, Path(folder), wav)
        levels |= write_headphones(wav, video, timeline["mix"]["limiter_dbtp"], Path(folder), headphones)
    write_eclipsa(wav, video, levels, eclipsa)
    write_5_1(wav, video, home)
    return {"outputs": [str(path) for path in outputs], "audio": levels,
            "missing_audio": [cue for cue, source in sources.items() if source is None]}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("timeline", type=Path)
    p.add_argument("--video", type=Path, required=True, help="the finished scene; its picture is copied")
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--allow-missing", action="store_true")
    a = p.parse_args()
    try:
        print(json.dumps(build(a.timeline, a.video, a.out_dir, a.root, a.allow_missing), indent=2))
    except PipelineError as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
