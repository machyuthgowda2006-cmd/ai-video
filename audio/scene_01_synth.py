"""Synthesise the Scene 1 sound effects and music from the cue sheet. NumPy and SciPy only, no samples.

    python audio/scene_01_synth.py                 # every cue
    python audio/scene_01_synth.py S01-SFX-06      # chosen cues

Writes 48 kHz stereo WAV files to audio/sound_effects and audio/music, at the lengths in
editing/timelines/scene_01.json. Times inside each function are seconds from the start of that cue.
The same cue always comes out the same, because its random seed comes from its name.
"""
import sys
import zlib
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt, sosfiltfilt

SR = 48000
ROOT = Path(__file__).resolve().parent
NOTE = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}
rng = np.random.default_rng(0)


# --- building blocks -------------------------------------------------------------------------

def hz(name):
    return 440 * 2 ** ((NOTE[name[:-1]] + 12 * (int(name[-1]) + 1) - 69) / 12)


def clock(seconds):
    return np.arange(round(seconds * SR)) / SR


def curve(seconds, *points):
    """Straight lines through (time, value) points."""
    times, values = zip(*points)
    return np.interp(clock(seconds), times, values)


def band(x, low=None, high=None, order=2):
    if low and high:
        sos = butter(order, [low, high], "bandpass", fs=SR, output="sos")
    elif low:
        sos = butter(order, low, "highpass", fs=SR, output="sos")
    else:
        sos = butter(order, high, "lowpass", fs=SR, output="sos")
    return sosfilt(sos, x)


def noise(seconds):
    return rng.standard_normal(round(seconds * SR))


def drift(seconds, rate, low, high):
    """A slow random wander between two values."""
    count = max(4, int(seconds * rate) + 3)
    x = np.interp(clock(seconds) * rate, np.arange(count), rng.random(count))
    x = sosfiltfilt(butter(1, min(rate * 2, 200), fs=SR, output="sos"), x)
    return low + (high - low) * np.clip(x, 0, 1)


def tone(freq, seconds=None):
    """A sine; freq may be a number (with seconds) or a curve."""
    freq = np.full(round(seconds * SR), float(freq)) if np.isscalar(freq) else freq
    return np.sin(2 * np.pi * np.cumsum(freq) / SR + rng.random() * 6.28)


def saw(freq, seconds, wobble=0.0015):
    f = freq * (1 + drift(seconds, 3, -wobble, wobble))
    return 2 * ((np.cumsum(f) / SR + rng.random()) % 1) - 1


def struck(partials, seconds):
    """A struck object: (frequency, level, decay time) for each ringing mode."""
    t = clock(seconds)
    out = sum(level * np.sin(2 * np.pi * f * t) * np.exp(-t / decay) for f, level, decay in partials)
    return out * np.minimum(1, t / 0.0006)


def put(track, sound, at, gain=1.0, pan=0.0):
    """Add a mono or stereo sound to a stereo track. pan runs from -1 (left) to 1 (right)."""
    if sound.ndim == 1:
        angle = (pan + 1) * np.pi / 4
        sound = np.stack([sound * np.cos(angle), sound * np.sin(angle)], 1) * 1.2
    start = round(at * SR)
    end = min(len(track), start + len(sound))
    if end > start:
        track[start:end] += gain * sound[:end - start]


def silent(seconds):
    return np.zeros((round(seconds * SR), 2))


def hall(track, length=3.0, wet=0.35, dark=4500):
    """Stone-hall reverb: decaying noise, different on each side."""
    t = clock(length)
    out = track.copy()
    for side in (0, 1):
        impulse = band(noise(length) * np.exp(-6.9 * t / length), 90, dark, 1)
        impulse /= np.sqrt(np.sum(impulse ** 2))
        out[:, side] += wet * fftconvolve(track[:, side], impulse)[:len(track)]
    return out


def wind(seconds, level=1.0):
    """Cold wind: broad air plus a hollow whistle that comes and goes, as through stone arches."""
    out = silent(seconds)
    for pan in (-0.7, 0.7):
        air = band(noise(seconds), 120, 900, 1) * drift(seconds, 0.5, 0.15, 1) ** 1.5
        whistle = tone(drift(seconds, 0.6, 330, 560)) * band(noise(seconds), high=18) * 14
        whistle *= drift(seconds, 0.35, 0, 1) ** 3
        put(out, air * 0.35 + whistle * 0.10, 0, level, pan)
    return out


def strings(names, seconds, bright=600, attack=3.0, release=3.0):
    """A slow bowed section: three detuned players per note, spread across the stage."""
    out = silent(seconds)
    env = curve(seconds, (0, 0), (min(attack, seconds / 2), 1), (max(seconds - release, seconds / 2), 1), (seconds, 0))
    for name in names:
        for cents, pan in ((-6, -0.6), (0, 0), (7, 0.6)):
            voice = band(saw(hz(name) * 2 ** (cents / 1200), seconds, 0.003), high=bright)
            put(out, voice * env * drift(seconds, 1.2, 0.75, 1), 0, 0.09, pan)
    return out


def bell_note(name, seconds=5.0):
    """A soft, distant felt-piano note."""
    f = hz(name)
    return band(struck([(f, 1, 1.6), (2 * f, 0.35, 0.9), (3.01 * f, 0.12, 0.5), (4.03 * f, 0.05, 0.3)], seconds), high=2600)


def drum(seconds=2.5, top=95, bottom=38):
    t = clock(seconds)
    body = tone(bottom + (top - bottom) * np.exp(-t / 0.06)) * np.exp(-t / 0.55)
    return body + 0.25 * band(noise(seconds), 80, 700) * np.exp(-t / 0.05)


def click(freqs=(2100, 3400, 5200), decay=0.012):
    return struck([(f, 1 / (i + 1), decay) for i, f in enumerate(freqs)], 0.15)


def whirr(seconds, start, end):
    """Small gears: a run of tiny ticks with a thin motor tone."""
    out = np.zeros(round((seconds + 0.2) * SR))
    at = 0.0
    while at < seconds:
        rate = start + (end - start) * at / seconds
        tick = click((1700 + 500 * rng.random(), 3900, 6100), 0.004) * (0.6 + 0.4 * rng.random())
        i = round(at * SR)
        out[i:i + len(tick)] += tick[:len(out) - i]
        at += 1 / rate
    motor = tone(curve(seconds, (0, start * 6), (seconds, end * 6))) * curve(seconds, (0, 0), (0.08, 1), (seconds - 0.1, 1), (seconds, 0))
    out[:len(motor)] += 0.10 * motor
    return out


def scrape(seconds, low=1800, high=6500):
    """Metal dragged over stone: rough noise broken up by fast random grabs."""
    grabs = np.clip(band(noise(seconds), high=55), 0, None) * 25
    return band(noise(seconds), low, high) * grabs * curve(seconds, (0, 0), (0.03, 1), (seconds * 0.7, 0.6), (seconds, 0))


def creak(seconds):
    """Old brass turning: slow stick-slip knocks ringing through heavy metal."""
    pulses, at = np.zeros(round(seconds * SR)), 0.0
    while at < seconds:
        pulses[min(len(pulses) - 1, round(at * SR))] = 0.5 + rng.random()
        at += 1 / (14 + 30 * np.sin(np.pi * at / seconds) + 6 * rng.random())
    body = struck([(233, 1, 0.09), (417, 0.8, 0.07), (689, 0.6, 0.05), (1130, 0.35, 0.03), (1870, 0.15, 0.02)], 0.5)
    return fftconvolve(pulses, body)[:len(pulses)] * curve(seconds, (0, 0), (seconds * 0.3, 1), (seconds, 0))


def crystal_hum(seconds, beat=1.15):
    """The gauntlet: a warm chord that swells like a heartbeat."""
    t = clock(seconds)
    phase = (t % beat) / beat
    pulse = 0.35 + 0.65 * (np.exp(-((phase - 0.12) / 0.07) ** 2) + 0.6 * np.exp(-((phase - 0.36) / 0.09) ** 2))
    pulse = band(pulse, high=12)
    chord = sum(level * tone(f, seconds) for f, level in ((110, 1), (220.6, 0.6), (330.4, 0.35), (881, 0.07), (1322, 0.04)))
    return chord * pulse


# --- sound effects ---------------------------------------------------------------------------

def sfx_01():
    """00:00 rumble under the eclipse, wind, distant orrery."""
    n = 16
    out = wind(n, 1.0)
    low = 0.5 * tone(38, n) + 0.22 * tone(76.3, n) + 0.10 * tone(114.2, n) + 0.5 * band(noise(n), 25, 75)
    put(out, low * drift(n, 0.8, 0.6, 1) * curve(n, (0, 0), (3, 1), (11, 0.8), (n, 0.25)), 0, 0.55)
    far = silent(n)
    put(far, creak(2.6), 5.2, 0.20, 0.4)
    put(far, creak(3.0), 12.2, 0.34, -0.3)
    return out + hall(far, 4, 0.9, 2500)


def sfx_02():
    """00:16 vellum unrolls, dust, crystals pulse."""
    n = 14
    out = silent(n)
    for at in np.sort(rng.random(150)) ** 0.8 * 3.6 + 0.3:
        length = 0.012 + 0.05 * rng.random()
        low = 900 + 2200 * rng.random()
        crackle = band(noise(length), low, low * 2.6) * np.hanning(round(length * SR))
        put(out, crackle, at, 0.10 + 0.28 * rng.random() ** 2, 0.5 * at / 4 - 0.25)
    rub = band(noise(3.8), 700, 3800, 1) * drift(3.8, 5, 0, 1) ** 2
    put(out, rub * curve(3.8, (0, 0), (0.4, 1), (3, 0.6), (3.8, 0)), 0.2, 0.09)
    dust = band(noise(3.5), 3500, 9000, 1) * curve(3.5, (0, 0), (0.6, 1), (3.5, 0))
    put(out, dust, 5.0, 0.03)
    put(out, crystal_hum(n) * curve(n, (0, 0.1), (8, 0.3), (10, 1), (13.4, 1), (n, 0)), 0, 0.16, -0.15)
    return hall(out, 1.8, 0.22)


def sfx_03():
    """00:30 the compass is set down over the burned hole."""
    n = 15
    out = silent(n)
    put(out, crystal_hum(n) * curve(n, (0, 0.2), (3, 0.3), (13, 0.2), (n, 0)), 0, 0.10, -0.2)
    slide = band(noise(0.7), 1200, 5000) * curve(0.7, (0, 0), (0.2, 1), (0.7, 0))
    put(out, slide, 6.1, 0.05, 0.1)
    brass = [(1240, 1, 0.10), (2310, 0.7, 0.14), (3720, 0.5, 0.09), (5480, 0.25, 0.05)]
    put(out, struck(brass, 0.8), 6.8, 0.30, 0.1)
    put(out, drum(0.4, 210, 130), 6.8, 0.16, 0.1)
    put(out, struck(brass, 0.6), 6.93, 0.10, 0.1)
    return hall(out, 2.2, 0.3)


def sfx_04():
    """00:45 wings sweep over, claws land, gears settle, the lens opens, talons tick on wax."""
    n = 13
    out = silent(n)
    for at, level, pan in ((0.15, 0.5, -0.8), (0.75, 0.8, -0.3), (1.35, 1.0, 0.2), (1.95, 1.0, 0.5), (2.5, 0.8, 0.5)):
        beat = band(noise(0.55), 140, 1100, 1) * np.hanning(round(0.55 * SR)) ** 2
        blades = band(noise(0.55), 3000, 8000, 1) * np.hanning(round(0.55 * SR)) ** 4
        put(out, beat + 0.25 * blades, at, 0.75 * level, pan)
    put(out, drum(0.7, 160, 70), 3.0, 0.5, 0.45)
    put(out, scrape(0.55), 3.02, 0.35, 0.45)
    put(out, scrape(0.35, 2400, 7500), 3.75, 0.22, 0.5)
    put(out, whirr(1.1, 28, 75), 4.3, 0.60, 0.45)
    for at in (4.25, 5.45, 5.6, 6.6, 6.72):
        put(out, click(), at, 0.60, 0.45)
    put(out, whirr(0.6, 90, 40), 8.0, 0.16, 0.2)
    put(out, click((2700, 4300, 7100), 0.008), 8.65, 0.95, 0.2)
    put(out, click((1900, 3300, 5900), 0.010), 8.72, 0.75, 0.2)
    put(out, scrape(0.3, 1500, 4200), 10.9, 0.32, 0.3)
    put(out, click((900, 1500), 0.02), 11.3, 0.50, 0.3)
    return hall(out, 2.2, 0.3)


def sfx_05():
    """01:36 wax snaps, glass chimes, one spark, then the gold lines race across the map."""
    n = 19
    out = silent(n)
    for at, level in ((1.60, 1.0), (1.63, 0.6), (1.71, 0.35), (1.86, 0.2)):
        put(out, band(noise(0.05), 700, 6000) * np.exp(-clock(0.05) / 0.008), at, 0.9 * level)
    for i, f in enumerate((2093, 2794, 3520, 4699)):
        put(out, struck([(f, 1, 1.3), (2.76 * f, 0.3, 0.5)], 4), 4.3 + 0.07 * i, 0.10, 0.4 * (i % 2) - 0.2)
    put(out, struck([(3136, 1, 0.8), (8650, 0.3, 0.3)], 3), 8.0, 0.16, 0.2)
    put(out, band(noise(0.4), 2500, 9000) * np.exp(-clock(0.4) / 0.07), 8.0, 0.25)
    rise = 10.5
    glide = sum(level * tone(curve(rise, (0, f), (4, f * 1.06), (7, f * 1.5), (rise, f * 1.5)))
                for f, level in ((110, 1), (164.8, 0.7), (220.5, 0.6), (440.8, 0.25), (881, 0.10)))
    put(out, glide * curve(rise, (0, 0), (3, 0.35), (5.5, 1), (8, 0.7), (rise, 0)), 8.2, 0.17)
    for at in 10.8 + 4.6 * rng.random(46):
        f = 1760 * 2 ** (rng.choice([0, 2, 4, 7, 9, 12, 14, 16]) / 12)
        put(out, struck([(f, 1, 0.35), (2.7 * f, 0.2, 0.12)], 1.2), at, 0.03 + 0.03 * rng.random(), 1.6 * rng.random() - 0.8)
    return hall(out, 3.5, 0.45, 8000)


def sfx_06():
    """01:55 Malrik's horn across the canyon, then the march."""
    n = 15
    far = silent(n)
    for at, seconds, level in ((0.25, 4.4, 1.0), (5.6, 5.2, 0.8)):
        bend = curve(seconds, (0, 0.90), (0.35, 1), (seconds - 0.7, 1), (seconds, 0.93))
        swell = curve(seconds, (0, 0), (0.3, 0.7), (seconds * 0.6, 1), (seconds, 0))
        call = np.zeros(round(seconds * SR))
        for f, part in ((hz("D2"), 1), (hz("A2") * 0.997, 0.55), (hz("D3") * 1.004, 0.4), (hz("Eb2"), 0.22)):
            phase = np.cumsum(f * bend * (1 + drift(seconds, 5, -0.003, 0.003))) / SR
            for k in range(1, 15):
                call += part * np.sin(2 * np.pi * k * phase) * swell ** (1 + 0.22 * k) / k ** 0.75
        call = np.tanh(0.7 * call)
        put(far, call, at, 0.36 * level, -0.25)
        put(far, band(call, high=900), at + 0.95, 0.15 * level, 0.6)
        put(far, band(call, high=600), at + 1.9, 0.08 * level, -0.7)
    out = hall(far, 5, 0.8, 1800)
    for i, at in enumerate(np.arange(5.0, 14.6, 0.62)):
        put(out, band(drum(0.9, 80, 45), high=260), at + 0.02 * rng.random(), 0.12 + 0.045 * i, 0.3)
    return out + wind(n, 0.7) * curve(n, (0, 0.3), (2, 1), (13, 1), (n, 0.3))[:, None]


def sfx_07():
    """02:10 the lens zooms, one wrong note, the lens snaps back."""
    n = 8
    out = silent(n)
    put(out, whirr(1.7, 35, 120), 0.4, 0.20, 0.1)
    put(out, click((2700, 4300, 7100), 0.008), 2.2, 0.35, 0.1)
    sting = struck([(466, 1, 1.0), (494, 0.9, 1.1), (1318, 0.5, 0.8), (1397, 0.5, 0.7), (2217, 0.25, 0.5)], 4)
    put(out, sting, 2.5, 0.15)
    put(out, drum(2, 75, 41), 2.5, 0.35)
    put(out, click((1900, 3300, 5900), 0.010), 2.75, 0.30, 0.1)
    put(out, whirr(0.4, 110, 45), 2.8, 0.14, 0.1)
    return hall(out, 3, 0.4)


def sfx_08():
    """02:18 the satchel is snatched up, a buckle clinks, boots on stone."""
    n = 7
    out = silent(n)
    put(out, band(noise(0.45), 250, 2600, 1) * np.hanning(round(0.45 * SR)) ** 2, 0.25, 0.9, -0.1)
    leather = band(noise(0.7), 300, 1500) * np.clip(band(noise(0.7), high=70), 0, None) * 22
    put(out, leather * np.hanning(len(leather)), 0.5, 0.35)
    for at, level in ((0.72, 1), (0.81, 0.5), (1.32, 0.6)):
        put(out, struck([(2850, 1, 0.07), (4620, 0.7, 0.09), (7300, 0.3, 0.04)], 0.5), at, 0.16 * level, 0.15)
    for i, at in enumerate((4.9, 5.27, 5.62, 5.95, 6.27, 6.58)):
        step = drum(0.25, 170, 85) + 0.7 * band(noise(0.25), 900, 4200) * np.exp(-clock(0.25) / 0.018)
        put(out, step, at, 1.0 - 0.07 * i, 0.15 * i - 0.2)
    return hall(out, 2, 0.28)


# --- music, in D minor -----------------------------------------------------------------------

def mus_01():
    """00:00 cold drone; a four-note theme appears once Kaelen does."""
    n = 45
    out = wind(n, 0.22)
    chords = ((0, 17, ("D1", "D2", "A2"), 380, 4), (14, 17, ("D1", "Bb1", "F2", "D3"), 450, 4),
              (28, 18, ("D1", "D2", "A2", "E3", "F3"), 560, 2))
    for at, seconds, names, bright, release in chords:
        put(out, strings(names, seconds, bright, 4, release), at, 0.52)
    put(out, tone(hz("D1"), n) * curve(n, (0, 0), (5, 1), (40, 1), (n, 0.4)), 0, 0.08)
    keys = silent(n)
    for at, name in ((17, "D4"), (19.2, "A4"), (21.4, "F4"), (24.2, "E4"),
                     (31, "D4"), (33.2, "A4"), (35.4, "Bb4"), (39.2, "E4"), (42, "D4")):
        put(keys, bell_note(name), at, 0.13, 0.2)
    return out + hall(keys, 4.5, 0.9)


def mus_02():
    """00:45 clockwork ticks under a mystery pad; it opens out when the map lights up at 01:47."""
    n = 70
    out = wind(n, 0.12)
    chords = ((0, 15, ("D2", "A2", "Eb3"), 480), (13, 15, ("D2", "Bb2", "F3"), 480),
              (26, 15, ("C2", "G2", "Eb3"), 480), (39, 15, ("D2", "A2", "E3"), 520),
              (52, 9, ("Bb1", "F2", "D3", "A3"), 900), (59, 11, ("C2", "G2", "E3", "C4", "G4"), 1700))
    for at, seconds, names, bright in chords:
        put(out, strings(names, seconds, bright, 2.5 if at else 0.8, 3), at, 0.62 if at < 52 else 0.78)
    clockwork = silent(n)
    level = curve(n, (0, 0), (3, 1), (13, 0.9), (28, 0.5), (48, 0.5), (56, 0.9), (62, 0.4), (n, 0))
    pattern = ("D4", "A4", "D4", "Bb4", "D4", "A4", "Eb4", "A4")
    for i, at in enumerate(np.arange(0.5, n - 1.5, 0.5)):
        gain = level[round(at * SR)]
        pitches = (1500, 2900) if i % 2 else (1150, 2300)
        put(clockwork, click(pitches, 0.010), at, 0.15 * gain, 0.35 if i % 2 else -0.35)
        if i % 16 < 8 and at > 4:
            put(clockwork, bell_note(pattern[i % 8], 1.5), at, 0.04 * gain, -0.2)
    out += hall(clockwork, 2, 0.35)
    glow = silent(n)
    for at, name in ((58, "D5"), (62, "G5"), (62.5, "C5"), (63.5, "E5"), (65, "G4"), (66.5, "D5")):
        put(glow, bell_note(name), at, 0.13)
    return out + hall(glow, 5, 0.9)


def mus_03():
    """01:55 the horn is answered by low strings and brass; it climbs, then stops dead at 02:25."""
    n = 30
    out = silent(n)
    climb = curve(n, (0, 0.25), (6, 0.45), (15, 0.6), (18, 0.45), (n, 1.15))[:, None]
    put(out, strings(("D1", "D2", "A2"), n, 520, 3, 0.02), 0, 0.9)
    put(out, strings(("Eb3", "Bb2"), 10, 600, 5, 4), 8, 0.6)
    put(out, strings(("D2", "A2", "D3", "F3", "Ab3"), 9, 1300, 6, 0.02), 21, 0.95)
    out *= climb
    low = ("D2", "D2", "Eb2", "D2", "D2", "F2", "Eb2", "D2")
    for i, at in enumerate(np.arange(5, 29.9, 0.31)):
        stroke = band(saw(hz(low[i % 8]), 0.26), high=500 + 25 * at) * np.exp(-clock(0.26) / 0.09)
        put(out, stroke, at, 0.05 + 0.006 * at, -0.35 if i % 2 else 0.35)
    for at in (5, 10, 15, 20, 22.5, 25, 26.24, 27.48, 28.72, 29.34):
        put(out, drum(2, 90, 40), at, 0.18 + 0.012 * at)
    return hall(out, 2.5, 0.25, 3500)


def mus_04():
    """02:25 one impact under the title, falling away to nothing."""
    n = 5
    out = silent(n)
    put(out, drum(5, 120, 31), 0.0, 1.1)
    put(out, band(noise(2), 60, 1500, 1) * np.exp(-clock(2) / 0.25), 0.0, 0.35)
    for name, level in (("D2", 0.30), ("A2", 0.16), ("D4", 0.10), ("E4", 0.05)):
        put(out, bell_note(name), 0.02, level)
    return hall(out, 4, 0.5, 3000) * curve(n, (0, 1), (3.2, 0.8), (n, 0))[:, None]


CUES = {f"S01-SFX-0{i}": f for i, f in enumerate((sfx_01, sfx_02, sfx_03, sfx_04, sfx_05, sfx_06, sfx_07, sfx_08), 1)}
CUES |= {f"S01-MUS-0{i}": f for i, f in enumerate((mus_01, mus_02, mus_03, mus_04), 1)}


def render(cue):
    global rng
    rng = np.random.default_rng(zlib.crc32(cue.encode()))
    track = CUES[cue]()
    peak = np.abs(track).max()
    if not np.isfinite(peak) or peak == 0:
        raise ValueError(f"{cue}: the sound is silent or broken")
    if peak > 0.95:
        track *= 0.95 / peak
    folder = ROOT / ("music" if "MUS" in cue else "sound_effects")
    wavfile.write(folder / f"{cue}.wav", SR, np.round(track * 32767).astype(np.int16))
    print(f"{cue}  {len(track) / SR:.2f} s  raw peak {peak:.2f}")


if __name__ == "__main__":
    for name in sys.argv[1:] or CUES:
        render(name)
