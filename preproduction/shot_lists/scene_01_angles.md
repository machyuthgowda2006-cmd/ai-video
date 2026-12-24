# SCENE 1 ANGLE PLAN: THE ASHFALL OBSERVATORY

**Status:** Proposed. Waiting for Executive Producer approval.
**Why:** One generated clip lasts 5.04 s, but Scene 1 shots last 5 to 26 s. Each shot is split into angles, then
joined into one file named after the shot. Shot lengths still match `editing/timelines/scene_01.json`.

| | Count |
| :--- | :--- |
| Shots | 11 (10 generated, plus the title card made in FFmpeg) |
| Angles, one clip each | **35** |
| Generating time at about 20.5 min per clip, one take each | **about 12 hours** |
| If one clip in three needs a second take (a guess) | about 16 hours |

`Use` is the seconds kept from each clip. Prompts for every angle: `video_generation/prompts/scene_01_prompts.md`.

| Angle | Time | Use | Size, lens | What we see | Why it is there |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SH01-A | 00:00 | 4 | Extreme wide, 24mm | Silver moon slides over a pale winter sun above the clouds | The threat: the sky is closing |
| SH01-B | 00:04 | 4 | Extreme wide, 24mm | Observatory alone on its cliff, ash falling | Scale and isolation |
| SH01-C | 00:08 | 4 | Wide, high angle | Down through the shattered dome, one warm light inside | Draws us in |
| SH01-D | 00:12 | 4 | Wide, 24mm | Inside: brass orrery, god-rays, candles, empty table | Shows the set clearly |
| SH02-A | 00:16 | 5 | Extreme close, 85mm | Gauntleted left hand unrolls the scorched map | Meet him through his hands |
| SH02-B | 00:21 | 4 | Detail, 85mm | Dust lifts off the vellum; the burned hole | Something is missing |
| SH02-C | 00:25 | 5 | Macro | Amber crystals pulse like a heartbeat | The gauntlet is alive |
| SH03-A | 00:30 | 5 | Medium, over shoulder, 50mm | Behind Kaelen at the table, slow push in | Voice-over begins; face withheld |
| SH03-B | 00:35 | 5 | Close, 85mm | Bare right hand sets the compass over the hole | He is solving a problem |
| SH03-C | 00:40 | 5 | Close, three-quarter | First look at his face, eyes lowered | "Until the sky closes." |
| SH04-A | 00:45 | 3 | Detail, top-down | Shadow of wings crosses the map | Jolt |
| SH04-B | 00:48 | 5 | Medium, 50mm | Nyx-7 on the table edge, folding its wings | Meet Nyx-7 |
| SH04-C | 00:53 | 2.5 | Macro, 85mm | Violet lens dilates | It is watching |
| SH04-D | 00:55.5 | 2.5 | Detail, 85mm | Talons holding the black wax cylinder, crown seal | The message, and who it concerns |
| SH05-A | 00:58 | 2 | Detail, 50mm | Hand hovering near his belt | He is ready to fight |
| SH05-B | 01:00 | 5 | Close, front, 85mm | "You're three days late, bird." **Lip-sync** | Dry, guarded |
| SH05-C | 01:05 | 5 | Close, side, 85mm | "And you smell like furnace ash." **Lip-sync** | New angle hides the join |
| SH06-A | 01:10 | 4 | Medium close, 50mm | Nyx-7 tilts its head 45 degrees | Odd, birdlike |
| SH06-B | 01:14 | 5 | Extreme close, 85mm | Brass ribs glow violet with the voice | Vaelith speaks |
| SH06-C | 01:19 | 4 | Close, 85mm | Kaelen listens, very still | The words land |
| SH06-D | 01:23 | 4 | Macro | Violet eye, ash drifting past | "the Reliquary wakes" |
| SH06-E | 01:27 | 4 | Detail, 50mm | His hand closes; the crystals brighten | "Bring the gauntlet." |
| SH06-F | 01:31 | 5 | Wide, 24mm | Nyx-7 as a small silhouette under the dome | "Trust no shadow." Then silence |
| SH07-A | 01:36 | 4 | Close, 85mm | Hands snap the black wax | Release |
| SH07-B | 01:40 | 3 | Macro | Silver glass shard in his bare palm | Wonder |
| SH07-C | 01:43 | 4 | Close, 50mm | Gauntlet finger touches the shard; first gold spark | Cause |
| SH07-D | 01:47 | 5 | Top-down, 35mm | Gold lines race over the map; slow rotation | Effect; the scene's big image |
| SH07-E | 01:52 | 3 | Close, 85mm | Gold light on Kaelen's face | He understands the route |
| SH08-A | 01:55 | 5 | Wide, 24mm | From behind, Kaelen at the broken archway | The horn calls him |
| SH08-B | 02:00 | 5 | Extreme wide, 24mm | Column of crimson embers along the far ridge | Malrik's army is close |
| SH08-C | 02:05 | 5 | Medium close, 50mm | Kaelen framed by the arch, faint red on his face | Dread |
| SH09-A | 02:10 | 5 | Macro, 85mm | Lens zooms; **one orange frame**, added in editing | Betrayal clue |
| SH09-B | 02:15 | 3 | Medium, 50mm | Nyx-7 sharp in front, Kaelen blurred with his back to it | He does not notice |
| SH10-A | 02:18 | 2 | Detail, 50mm | Hand snatches the satchel | Decision |
| SH10-B | 02:20 | 5 | Medium close, 50mm | "We leave now." **Lip-sync** | Launches the story |
| SH11 | 02:25 | 5 | Title card | THE HOLLOW CROWN OF ASHENVALE | Made in FFmpeg |

## Set rules, so the angles cut together

- **Light:** cold skylight from above, camera right. Warm candle and gauntlet light from low, camera left.
- **Table line:** the camera stays on Kaelen's side. Kaelen looks right to Nyx-7; Nyx-7 looks left to Kaelen, as in its reference image.
- **Table order:** map in the centre, candle at the left, compass on the burned hole from SH03-B onward. Nyx-7 lands at the right.
- **Archway:** broken stone arch, always the way out and the view of the canyon.

## Risks

- **Not tested yet:** hands with fingers, wings folding, a top-down map, and two characters in one frame (SH09-B).
- **Lines that spread:** if SH07-D fails, make the finished map as a still and reveal the lines in FFmpeg.
- **Side view of Kaelen (SH05-C):** we only have a front reference. If his profile is wrong, use a three-quarter view.
