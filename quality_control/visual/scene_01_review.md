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

## Clip: `clips/S01-SH05-B_t1.mp4`: backup only (inspection 2026-12-25: acting too small)

Face, scratches, beard, braid, costume and set hold for all 5 s. The mirrored strips never enter the crop. The lips
barely move, so it needs lip-sync. The picture gets slightly sharper and higher in contrast towards the end.

## Clip: `clips/S01-SH06-A_t1.mp4`: rejected

| Point | Verdict |
| :--- | :--- |
| Body, brass ribs, metal legs, folded wings, set | **Pass** for all 4.4 s |
| Head in the picture | **Fail** from about 0.7 to 1.8 s. The top of the head and the beak leave the frame |
| Movement | **Fail.** The head turns right round instead of tilting |
| Design | **Fail** after the turn. The eye is no longer a glowing lens, and the beak grows bristles |

**Lesson:** a mechanical head may move only a little within a clip, like Kaelen's. Use a new still for a new angle.

## Clip: `clips/S01-SH06-A_t2.mp4`: rejected, 2026-12-25

| Point | Verdict |
| :--- | :--- |
| Movement | **Pass.** 23 % of the detail moves; head and body move |
| Head in the picture | **Pass** for all 4.4 s |
| Design | **Fail** from about 0.4 s. The plates become soft feathers, the beak turns yellow, the violet lens goes dark |

**Cause, as far as we can tell:** the clip prompt said only "raven" and "feathers", so the model drew a living bird.
The next take uses the new `NYX-CLIP` text. If take 3 also fails, stop and tilt the head by layers in 2D instead.

## Clip: `clips/S01-SH08-A_t1.mp4`: walking works, retake advised, 2026-12-25

| Point | Verdict |
| :--- | :--- |
| Walking | **Pass.** Legs step, arms swing, coat and satchel move with him, for about 2.5 s |
| Costume and sides | **Pass** for about 2.5 s: gauntlet left, satchel right, strap correct |
| Place | **Pass.** The arch and cliffs hold still |
| Story | **Weak.** He goes about seven steps, far past the arch, and becomes small |
| Last 2 s | **Fail.** He folds his arms in front, so the gauntlet disappears; hair and coat lose detail; he hardly moves |

Take 2 asks for two steps, arms at his sides, and wind until the end.

## Clip: `clips/S01-SH01-A_t1.mp4`: rejected, 2026-12-25

| Point | Verdict |
| :--- | :--- |
| Clouds and light | **Pass.** Clouds roll naturally, no flicker seen |
| Unwanted figure | **Fail.** A dark person walks in from the right at about 3.7 s. The angle needs 4 s |
| Moon | **Fail.** It does not slide over the sun, so the eclipse does not grow |

**Likely cause:** `HOLD` said "Face, clothes ... keep their shape" in every clip, even this empty sky. It is now split.
If the moon stays fixed in take 2, slide it in FFmpeg over the moving clouds. SH01-B was stopped after 5 minutes.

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
   The padding makes the right size. Tested in SH05-B: it never shows.
   If the sun or another bright object is near the edge, use plain sky instead: mirroring made a second sun in SH01-B.
3. Give the chosen observatory still as an extra reference. The background then matches the set.
4. "Skylight" gives modern windows. Write "moonlight".
5. Name mechanical joints for Nyx-7, or its legs become real bird legs.
6. Check left and right hands in every gauntlet still.

## Storyboard, 2026-12-24: approved by the Executive Producer

SH01-B and SH04-D were redone after approval, as announced: the dome is broken and the talons grip the wax. The look stays photorealistic.

Pages: `stills/storyboard/storyboard_page_1.png` to `_3.png`. Stills: `stills/board/S01-<ANGLE>_<version>.png`, all
1280x544. The `.json` beside each still holds the prompt it was made with; that can be older than the prompts file.

> SH01-A v8, SH01-B v8, SH01-C v1, SH01-D v9, SH02-A v1, SH02-B v3, SH02-C v4
> SH03-A v7, SH03-B v3, SH03-C v7, SH04-A v3, SH04-B v7, SH04-C v4, SH04-D v6
> SH05-A v5, SH05-B v1, SH05-C v7, SH06-A v9 (v5 with more room above), SH06-B v5, SH06-C v1, SH06-D v5
> SH06-E v1, SH06-F v6, SH07-A v8, SH07-B v4, SH07-C v5, SH07-D v6, SH07-E v1
> SH08-A v8, SH08-B v9, SH08-C v1, SH09-A v4, SH09-B v4, SH10-A v8, SH10-B v1

Every pick was checked by eye on contact sheets: face, hands, left and right sides, head in frame, props.

**Small faults left in the picks**

| Angle | Fault |
| :--- | :--- |
| SH02-A | The candle is redder and the map differs slightly from the master map |
| SH03-A | The plain right bracer has a little brass on it |
| SH05-A | The hand hangs near the belt rather than hovering over it |
| SH06-C, SH07-E | Little space above his hair |
| SH06-F | Four candles still stand on the table |
| SH07-C | The shard is mostly hidden by the spark |
| SH09-B | Wings partly open; bright gap in the wall at top right |

**What we learned**

1. The model copies shapes from the reference and ignores words that disagree. To change a shape, paint a rough
   sketch over the picture and use that as the reference (round table, army on the ridge).
2. For a shot from behind, use a mirrored copy of the front reference. The strap, satchel and gauntlet then land on
   the correct sides.
3. For extreme close-ups, use a tight crop of the reference. With the whole body as reference, the shot stays wide.
4. Exterior shots need their own light block (`OUTDOOR`), or a candle appears in the landscape.
5. "Moonlight" puts a full moon in the picture. Describe cold light from outside the picture. This replaces the
   earlier advice to write "moonlight".
6. The PC sleeps when idle and stops a batch. Keep it awake during long runs.
