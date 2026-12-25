"""Tell real movement from a still photograph, or from a photograph that only zooms or slides.

Usage: python check_movement.py CLIP...
"camera" is the average zoom/pan between frames 6 apart, in pixels at 640 wide.
"own movement" is the share of detailed tiles that still move after the camera move is removed.
A STILL or PHOTO result fails. MOVING only means something moves: a person must still look at the clip.
"""
import subprocess
import sys

import numpy as np

W, H, STEP = 640, 268, 6
TILE, REACH = 24, 10


def read_frames(path, start=None, seconds=None):
    cut = [] if start is None else ["-ss", str(start), "-t", str(seconds)]
    cmd = ["ffmpeg", "-v", "error", *cut, "-i", path, "-vf", f"scale={W}:{H}", "-pix_fmt", "gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


def _peak(left, centre, right):
    return 0.5 * (left - right) / max(left - 2 * centre + right, 1e-6)


def tile_shifts(a, b):
    """Match each detailed tile of a in b. Returns tile positions and their shifts."""
    a, b = a.astype(np.float32), b.astype(np.float32)
    places, shifts = [], []
    for y in range(REACH, H - TILE - REACH, 16):
        for x in range(REACH, W - TILE - REACH, 16):
            tile = a[y:y + TILE, x:x + TILE]
            gy, gx = np.gradient(tile)
            if min((gx ** 2).mean(), (gy ** 2).mean()) < 2:
                continue
            area = b[y - REACH:y + TILE + REACH, x - REACH:x + TILE + REACH]
            err = ((np.lib.stride_tricks.sliding_window_view(area, (TILE, TILE)) - tile) ** 2).mean((2, 3))
            j, i = np.unravel_index(err.argmin(), err.shape)
            dy = _peak(err[j - 1, i], err[j, i], err[j + 1, i]) if 0 < j < 2 * REACH else 0
            dx = _peak(err[j, i - 1], err[j, i], err[j, i + 1]) if 0 < i < 2 * REACH else 0
            places.append((x, y))
            shifts.append((i - REACH + dx, j - REACH + dy))
    return np.array(places, float), np.array(shifts, float)


def split_movement(a, b):
    """Return (camera pixels, percent of tiles moving on their own) between two frames."""
    places, shifts = tile_shifts(a, b)
    if len(places) < 12:
        return np.nan, np.nan
    grid, keep = np.c_[places, np.ones(len(places))], np.ones(len(places), bool)
    for _ in range(8):
        camera = grid @ np.linalg.lstsq(grid[keep], shifts[keep], rcond=None)[0]
        rest = np.linalg.norm(shifts - camera, axis=1)
        keep = rest <= max(np.median(rest) * 1.5, 0.15)
    return np.linalg.norm(camera, axis=1).mean(), 100 * (rest > 1).mean()


def measure(frames):
    starts = range(1, len(frames) - STEP - 1, max(1, (len(frames) - STEP - 2) // 4))
    camera, own = np.array([split_movement(frames[i], frames[i + STEP]) for i in starts]).T
    if np.isnan(own).all():
        return np.nan, np.nan, "UNKNOWN"
    camera, own = np.nanmean(camera), np.nanmean(own)
    kind = "MOVING" if own >= 1 else "PHOTO" if camera >= 0.1 else "STILL"
    return camera, own, kind


if __name__ == "__main__":
    failed = False
    for clip in sys.argv[1:]:
        camera, own, kind = measure(read_frames(clip))
        failed |= kind != "MOVING"
        print(f"{kind:8} camera {camera:5.2f} px  own movement {own:5.1f} %  {clip}")
    sys.exit(failed)
