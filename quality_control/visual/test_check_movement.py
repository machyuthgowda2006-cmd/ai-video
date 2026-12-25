"""Run: python -m unittest test_check_movement"""
import unittest

import numpy as np

from check_movement import H, W, measure

RNG = np.random.default_rng(1)
BIG = np.kron(RNG.integers(0, 255, (H // 4 + 40, W // 4 + 40)), np.ones((4, 4)))
SOFT = sum(np.roll(BIG, (y, x), (0, 1)) for y in range(-2, 3) for x in range(-2, 3)) / 25


def crop(zoom=1.0, dx=0.0):
    ys, xs = np.clip(80 + (np.arange(H) - H / 2) / zoom + H / 2, 0, None), np.clip(80 + (np.arange(W) - W / 2) / zoom + W / 2 + dx, 0, None)
    y, x = ys.astype(int), xs.astype(int)
    fy, fx = (ys - y)[:, None], (xs - x)[None]
    at = lambda j, i: SOFT[np.ix_(y + j, x + i)]
    return ((at(0, 0) * (1 - fx) + at(0, 1) * fx) * (1 - fy) + (at(1, 0) * (1 - fx) + at(1, 1) * fx) * fy).astype(np.uint8)


class MovementTest(unittest.TestCase):
    def test_frozen_photo(self):
        self.assertEqual(measure(np.stack([crop()] * 40))[2], "STILL")

    def test_zoomed_photo_is_not_animation(self):
        self.assertEqual(measure(np.stack([crop(1 + 0.002 * i) for i in range(40)]))[2], "PHOTO")

    def test_sliding_photo_is_not_animation(self):
        self.assertEqual(measure(np.stack([crop(dx=0.4 * i) for i in range(40)]))[2], "PHOTO")

    def test_part_that_moves_alone(self):
        frames = np.stack([crop()] * 40)
        for i in range(40):
            frames[i, 60:200, 200:360] = SOFT[300 - 200:300 - 60, 60 + i // 2:220 + i // 2]
        self.assertEqual(measure(frames)[2], "MOVING")


if __name__ == "__main__":
    unittest.main()
