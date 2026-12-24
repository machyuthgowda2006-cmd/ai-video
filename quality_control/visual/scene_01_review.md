# SCENE 1 VISUAL REVIEW

Judged by the creative chat. Files are in `C:\AI`, outside Git. A still is approved only when the Executive Producer
says so.

## Clip: `benchmarks/S01-SH05_test_clip.mp4`: rejected

Checked with `qc.py` (all passed) and at 8 frames per second for the first 3 s, 2 per second for the rest.

| Point | Verdict |
| :--- | :--- |
| Face, beard, braid, costume | **Pass** for all 5 s |
| Eye colour | **Pass** while visible, about the first 2 s. His eyelids then hide it |
| Forehead | **Fail.** A loose strand of hair becomes a white streak from about 2.4 s |
| Head | **Fail.** It sinks slowly instead of staying still |
| Widescreen crop | **Fail.** The top of his hair is cut off. The still already had this fault |

The technical chat reached the same verdict independently (`claude_code/reports/video_benchmark.md`).

## Test stills, 2026-12-24

| Subject | Pick | Matches | Still wrong |
| :--- | :--- | :--- | :--- |
| Kaelen, SH05-B | `stills/wide/S01-SH05-B_2.png` | Face, beard, braid, scratches, costume, set. Whole head in frame | Hair a little dark, scratches redder than the reference, eyes too low to judge their colour |
| Nyx-7, SH06-A | `stills/wide/S01-SH06-A_3.png` | Head, eye, ribs, violet light, mechanical legs, folded wings | Wall is rougher than the chosen set. Folded wings hide the brass wing gears |
| Gauntlet and map, SH02-A | `stills/S01-SH02-A_2.png` | Left hand, thumb and four fingers, engraving, crystals | Crystals slightly redder than the reference |
| Observatory, SH01-D | `stills/S01-SH01-D_2.png` | Broken dome, light shafts, stone table, orrery, arch | No canyon visible through the arch |

**Rejected:** SH02-A seed 1 (crystal instead of a thumb) and seed 3 (a right hand). SH01-D seed 3 (coiled cables).
SH05-B wide seed 3 (modern windows). SH06-A `v2` seed 1 (real bird legs).

## What we learned

1. **Generate stills at 1280x544, not 1280x704.** At 704, all 11 character stills checked were cut or touched by
   the widescreen crop, even with "empty space above the head" in the prompt. At 544, all 8 kept the whole head.
2. Before animating, add an 80-pixel mirrored band above and below to reach 1280x704. The final crop removes 84.
   The padding makes the right size. **Not tested yet in a clip.**
3. Give the chosen observatory still as an extra reference. The background then matches the set.
4. "Skylight" gives modern windows. Write "moonlight".
5. Name mechanical joints for Nyx-7, or its legs become real bird legs.
6. Check left and right hands in every gauntlet still.
