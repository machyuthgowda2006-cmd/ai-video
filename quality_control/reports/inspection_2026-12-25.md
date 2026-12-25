# VIDEO INSPECTION REPORT

**Inspector:** Claude, creative chat · **Date:** 2026-12-25 · **Verdict: FAIL. The film is not finished.**

This is not an independent inspection: Claude also made the pictures. ChatGPT has not seen this footage, because
nothing was uploaded.

## What was inspected

| Footage | Length | Result |
| :--- | :--- | :--- |
| Scene 1 preview, `C:\AI\animatics\scene_01_animatic_v2.mp4` | 2:30, 36 angles | **Fail.** A storyboard with sound. All 35 picture angles are frozen |
| Clip `S01-SH05-B_t1.mp4` | 5.0 s | **Weak pass.** Real movement, but the acting is too small |
| Clip `S01-SH06-A_t1.mp4` | 4.4 s | **Fail**, already rejected |
| Scenes 2 to 12 | - | **No footage exists.** Scene 2 has a plan and untested prompts only |

**How:** movement was measured with `quality_control/visual/check_movement.py`, which separates a zoom or slide from
real movement. Its four tests pass. The first and last frame of every angle were looked at, and both clips were looked at through their
whole length. Pictures were compared with the approved stills. **Not checked:** the sound by ear. The Blender film is
a separate project and is not covered.

## Main findings, in order

| # | Severity | Finding | Real cause | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Critical** | 35 of 35 picture angles do not move. No walking, blinking, breathing or acting | The preview uses stills, because the clips are not made: the graphics card is busy with Blender | **Open**, needs the card for about 9 hours |
| 2 | **High** | Movement prompts were too stiff: "head still", "face still", "nothing else changes" | Written to protect his face. It would have given frozen acting | **Prompts rewritten**, 12 angles. Not tested |
| 3 | **High** | No voices and no moving lips: four dialogue recordings missing | Voice model downloaded or downloading, not run; lip-sync tool not installed | Open |
| 4 | **High** | SH09-A has no orange frame, and SH04-A has no wing shadow. Both are story points | They are added with the clips | Open |
| 5 | **High** | SH09-B shows Kaelen in the wrong costume | He was described only in words | Open, needs a new still |
| 6 | **High** | Preview v2 showed old pictures in SH04-D and SH06-A | Two prepared pictures were not refreshed after approval | **Fixed** in preview v3, seen by the technical chat |
| 7 | Medium | The crown seal differs between SH04-D and SH07-A | Made separately, without a shared reference | Open |
| 8 | Medium | Picture size is 1280x536, not 3840x1606 | Upscaling comes last | Open |

**No fault found:** missing files, unplanned black frames (only the title card), clipping sound (-14.1 LUFS, peak
-1.4 dB), loss of the shard's shape between angles.

## The two moving clips

| Check | SH05-B, Kaelen | SH06-A, Nyx-7 |
| :--- | :--- | :--- |
| Own movement | 6 % of the picture detail | 30 % |
| Identity | Holds for all 5 s | **Fails** after the turn: becomes an ordinary bird |
| Eyes | Lowered throughout, as the script asks. No clear blink; colour cannot be judged | The lens turns into a normal eye |
| Head and body | Tiny head and shoulder movement | Head leaves the frame, then spins round |
| Mouth | Barely moves: not enough for speech | - |
| Verdict | Usable only as a backup. Make take 2 | Rejected. Take 2 has a gentler prompt |

## Every angle

"Critical" in every row is finding 1. A second level is an extra fault in that angle.

| Angle | Time | Who | What should happen | Works | Extra fault | Real animation? | Severity | Correction |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SH01-A | 00:00 | Nobody | Silver moon slides over a pale winter sun above the clouds | Partial eclipse, as in the script | - | **No**: frozen | Critical | Make the clip: the moon slides, the clouds drift |
| SH01-B | 00:04 | Nobody | Observatory alone on its cliff, ash falling | Scale, broken dome, one warm window | - | **No**: frozen | Critical | Make the clip: slow crane move, moving fog |
| SH01-C | 00:08 | Nobody | Down through the shattered dome, one warm light inside | High view, warm table in a dark hall | Table is empty here, but holds a map from 00:16 | **No**: frozen | Critical + Low | Make the clip. Accept, or add the map to the still |
| SH01-D | 00:12 | Nobody | Inside: brass orrery, god-rays, candles, empty table | Light shafts, orrery, depth | Five candles in the middle of the table; later angles have one at the edge | **No**: frozen | Critical + Low | Make the clip: turning orrery, flickering candles |
| SH02-A | 00:16 | Kaelen's gauntlet | Gauntleted left hand unrolls the scorched map | Correct hand, engraving, crystals | Candle redder than in other angles | **No**: frozen | Critical + Low | Make the clip: the hand must push the map open |
| SH02-B | 00:21 | Nobody | Dust lifts off the vellum; the burned hole | Map and burned hole | - | **No**: frozen | Critical | Make the clip: dust and flame move |
| SH02-C | 00:25 | Kaelen's gauntlet | Amber crystals pulse like a heartbeat | Crystal and metal detail | - | **No**: frozen | Critical | Make the clip: glow swells twice |
| SH03-A | 00:30 | Kaelen, back | Behind Kaelen at the table, slow push in | Strap, satchel and gauntlet on the correct sides | A little brass on the plain bracer | **No**: frozen | Critical + Low | New prompt: he leans in and breathes |
| SH03-B | 00:35 | Kaelen's right hand | Bare right hand sets the compass over the hole | Bare hand, compass, hole | - | **No**: frozen | Critical | Make the clip: the hand must lower the compass |
| SH03-C | 00:40 | Kaelen | First look at his face, eyes lowered | Face, braid, costume, light | - | **No**: frozen | Critical | New prompt: breath, brows, moving eyes |
| SH04-A | 00:45 | Nyx-7's shadow | Shadow of wings crosses the map | Map and compass | **No wing shadow at all**, so the jolt is missing | **No**: frozen | Critical + High | Make the clip; if the shadow fails, add it in FFmpeg |
| SH04-B | 00:48 | Nyx-7 | Nyx-7 on the table edge, folding its wings | Design, mechanical legs, eye | - | **No**: frozen | Critical | Make the clip: the wings must fold |
| SH04-C | 00:53 | Nyx-7 | Violet lens dilates | Lens and beak | - | **No**: frozen | Critical | Make the clip: the lens opens |
| SH04-D | 00:55.5 | Nyx-7's talons | Talons holding the black wax cylinder, crown seal | Light and depth | **Old picture in the preview**: the talons do not hold the cylinder and the table has a square edge | **No**: frozen | Critical + High | Prepared picture replaced with approved v6; rebuild the preview |
| SH05-A | 00:58 | Kaelen's gauntlet | Hand hovering near his belt | Belt, coat, gauntlet | The hand hangs down instead of reaching for the belt | **No**: frozen | Critical + Medium | New prompt: the fingers curl toward the belt |
| SH05-B | 01:00 | Kaelen | 'You're three days late, bird.' Lip-sync | Face and costume match | No voice, no moving lips | **No**: frozen | Critical + High | New take with a clearer speaking movement, then lip-sync |
| SH05-C | 01:05 | Kaelen | 'And you smell like furnace ash.' Lip-sync | Face and costume match | No voice, no moving lips | **No**: frozen | Critical + High | New prompt, then lip-sync |
| SH06-A | 01:10 | Nyx-7 | Nyx-7 tilts its head 45 degrees | Design, legs, light | **Old picture in the preview**, too little room above the head | **No**: frozen | Critical + Medium | Prepared picture replaced with approved v9; take 2 with a small head move |
| SH06-B | 01:14 | Nyx-7 (Vaelith speaks) | Brass ribs glow violet with the voice | Ribs, gears, violet light | No voice; the light does not follow speech | **No**: frozen | Critical + High | Make the clip; match the light to the voice in editing |
| SH06-C | 01:19 | Kaelen | Kaelen listens, very still | Blue-grey eyes, good listening face | Little space above his hair | **No**: frozen | Critical + Low | New prompt: swallow, jaw, brows, one deep breath |
| SH06-D | 01:23 | Nyx-7 | Violet eye, ash drifting past | Eye, ash | - | **No**: frozen | Critical | Make the clip: glow pulses, ash drifts |
| SH06-E | 01:27 | Kaelen's gauntlet | His hand closes; the crystals brighten | Gauntlet and map | The hand is flat; the plan says it closes | **No**: frozen | Critical + Medium | Make the clip: the fingers must close |
| SH06-F | 01:31 | Nyx-7 | Nyx-7 as a small silhouette under the dome | Scale, silhouette, light | Four candles stay on the table | **No**: frozen | Critical + Low | Make the clip |
| SH07-A | 01:36 | Kaelen's hands | Hands snap the black wax | Correct bare and armoured hands | Crown seal is gold and whole here, but scratched and broken in SH04-D | **No**: frozen | Critical + Medium | Make the clip: the hands must snap it. Redo the still with the broken crown |
| SH07-B | 01:40 | Kaelen's right hand | Silver glass shard in his bare palm | Shard shape matches SH07-D | - | **No**: frozen | Critical | Make the clip: light slides over the glass |
| SH07-C | 01:43 | Kaelen's gauntlet | Gauntlet finger touches the shard; first gold spark | Spark, finger contact | The spark hides the shard | **No**: frozen | Critical + Low | Make the clip |
| SH07-D | 01:47 | Nobody | Gold lines race over the map; slow rotation | Gold lines, matching shard | Lines do not grow, so the big moment has no effect yet | **No**: frozen | Critical + High | Make the clip; if the lines jump about, reveal them with a mask in FFmpeg |
| SH07-E | 01:52 | Kaelen | Gold light on Kaelen's face | Gold light fits the map | Little space above his hair | **No**: frozen | Critical + Low | New prompt: lips part, brows rise, a breath |
| SH08-A | 01:55 | Kaelen, back | From behind, Kaelen at the broken archway | Sides correct, strong shape | The script says he **rushes**; he only stands | **No**: frozen | Critical + High | New prompt: two quick steps, swinging coat |
| SH08-B | 02:00 | Malrik's army | Column of crimson embers along the far ridge | Ember line, scale, fog | The soldiers look large for a distant column | **No**: frozen | Critical + Low | Make the clip: the column creeps along |
| SH08-C | 02:05 | Kaelen | Kaelen framed by the arch, faint red on his face | Red light from the army | - | **No**: frozen | Critical | New prompt: brows, jaw, breath, wind |
| SH09-A | 02:10 | Nyx-7 | Lens zooms; one orange frame, added in editing | Lens detail | **The single orange frame is missing** (120 of 120 frames are the same) | **No**: frozen | Critical + High | Make the clip, add exactly one orange frame, check frame by frame |
| SH09-B | 02:15 | Nyx-7 and Kaelen | Nyx-7 sharp in front, Kaelen blurred with his back to it | Depth, story idea | **Kaelen is wrong**: no strap, satchel or braid, brass on both arms | **No**: frozen | Critical + High | New still with the mirrored reference, then the new prompt |
| SH10-A | 02:18 | Kaelen's right hand | Hand snatches the satchel | Bare hand, satchel, compass | He already wears the satchel in SH03-A and SH08-A | **No**: frozen | Critical + Low | Make the clip: he pulls it up quickly |
| SH10-B | 02:20 | Kaelen | 'We leave now.' Lip-sync | Eyes, face, resolve | No voice, no moving lips | **No**: frozen | Critical + High | New prompt, then lip-sync |
| SH11 | 02:25 | Title | Title card | Readable, fades in and out | - | Not needed | - | None |

## Instructions for Claude

1. Never use a zoom or slide on a still instead of animation. The approved method is AI image-to-video (Wan 2.2).
   The project rules exclude Blender and 3D rigs from this film.
2. First test: SH01-A, SH01-B, SH06-A take 2. Then the hardest movement, **SH08-A (walking)**, and SH05-B take 2.
3. If walking or speaking fails three times, stop and choose another method before making the other clips.
4. For each clip: `qc.py`, then `check_movement.py`, then watch it at 5 frames a second. Check face, eye colour, hands,
   feet, edges of the picture and left/right.
5. Redo the SH09-B still. Make SH07-A again with the broken crown from SH04-D.
6. Keep every old take. Nothing goes to `video_generation/approved/` before the Executive Producer has seen it.
7. After clips: voices, lip-sync, orange frame, upscale, join. Then repeat this inspection on the whole scene.

## Limits of the method

- Each clip is about 4 to 5 seconds long. Long unbroken walks and fights are not possible in one clip.
- A large head turn changes his face, and a blink can change his eye colour. Large turns need a new still.
- Movement checks prove that something moves, not that it looks natural. A person must watch it.

## Final result

**Not passed.** One of 35 angles has a usable backup clip, and none is approved. Repeat after the next clips are made.
