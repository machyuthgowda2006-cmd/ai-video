"""Make character voices and dialogue lines with VoxCPM2, on this PC.

    python voice_lines.py design kaelen --takes 3 --out C:/AI/voices
    python voice_lines.py lines editing/timelines/scene_01.json --voices C:/AI/voices --out audio/dialogue

"design" invents a voice from its description in audio/voice_profiles/voices.json. Pick one take and save
it as <voices>/<name>.wav. "lines" then speaks each dialogue cue's own text with that voice, so
the words always come from the timeline. Run it with C:/AI/venv_voice. It needs the graphics card.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

MODEL = "C:/AI/ComfyUI/models/voxcpm2"
PROFILES = Path(__file__).resolve().parents[2] / "audio" / "voice_profiles" / "voices.json"
TRIM = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05"
EFFECTS = {
    None: "anull",
    # Vaelith heard through Nyx-7's small metal speaker.
    "nyx_speaker": "highpass=f=350,lowpass=f=3200,acrusher=bits=10:mix=0.25,aecho=0.8:0.5:7|13:0.35|0.2",
}


def prompt(text, *directions):
    """VoxCPM2 reads directions from brackets in front of the words it speaks."""
    notes = ", ".join(d for d in directions if d)
    return f"({notes}){text}" if notes else text


def dialogue(timeline, only=None):
    cues = [c for c in timeline["audio"] if c["bus"] == "dialogue" and (not only or c["id"] in only)]
    for cue in cues:
        if not cue.get("voice"):
            raise SystemExit(f"error: {cue['id']} has no voice")
        if cue.get("effect") not in EFFECTS:
            raise SystemExit(f"error: {cue['id']} has unknown effect {cue['effect']!r}")
    return cues


def load_model():
    from voxcpm import VoxCPM
    return VoxCPM.from_pretrained(MODEL, load_denoiser=False, local_files_only=True, optimize=False)


def save(model, wav, effect, out):
    import soundfile
    raw = out.with_suffix(".raw.wav")
    out.parent.mkdir(parents=True, exist_ok=True)
    soundfile.write(raw, wav, model.tts_model.sample_rate)
    trimmed = f"{TRIM},areverse,{TRIM},areverse,{EFFECTS[effect]}"
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", raw, "-af", trimmed, "-ar", "48000",
                    "-c:a", "pcm_s24le", out], check=True)
    raw.unlink()
    print(f"{out}  {len(wav) / model.tts_model.sample_rate:.2f} s before trimming", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = p.add_subparsers(dest="command", required=True)
    design = commands.add_parser("design")
    design.add_argument("name")
    lines = commands.add_parser("lines")
    lines.add_argument("timeline", type=Path)
    lines.add_argument("--voices", type=Path, required=True, help="folder with the chosen <name>.wav files")
    lines.add_argument("--only", nargs="*", help="cue IDs; default is every dialogue cue")
    for command in (design, lines):
        command.add_argument("--takes", type=int, default=1)
        command.add_argument("--seed", type=int, default=1)
        command.add_argument("--out", type=Path, required=True)
    a = p.parse_args()

    if a.command == "design":
        profile = json.loads(PROFILES.read_text(encoding="utf-8"))[a.name]
        jobs = [(a.name, prompt(profile["sample"], profile["design"]), None, None)]
    else:
        jobs = []
        for cue in dialogue(json.loads(a.timeline.read_text(encoding="utf-8")), a.only):
            voice = a.voices / f"{cue['voice']}.wav"
            if not voice.is_file():
                sys.exit(f"error: no chosen voice {voice}")
            jobs.append((cue["id"], prompt(cue["text"], cue.get("style")), str(voice), cue.get("effect")))
    names = [f"_t{n}" if a.takes > 1 or a.command == "design" else "" for n in range(1, a.takes + 1)]
    taken = [out for job in jobs for name in names if (out := a.out / f"{job[0]}{name}.wav").exists()]
    if taken:
        sys.exit(f"error: {taken[0]} exists; choose another folder")
    model = load_model()
    for job, text, voice, effect in jobs:
        for number, name in enumerate(names):
            wav = model.generate(text=text, reference_wav_path=voice, cfg_value=2.0, inference_timesteps=10,
                                 seed=a.seed + number)
            save(model, wav, effect, a.out / f"{job}{name}.wav")


if __name__ == "__main__":
    main()
