# GENERATION PROMPTS: SCENE 1, THE ASHFALL OBSERVATORY

**Version 2, 2026-12-24.** One entry per angle in `preproduction/shot_lists/scene_01_angles.md`. Replaces the
first version, which had one prompt per shot (still in Git history).

## Lessons built in

1. Name every identity detail. A vague prompt gave Kaelen black slicked hair and no chest strap.
2. Say "blue-grey eyes" in the still **and** the clip prompt. No blinks in close-ups.
3. Heads stay almost still. A new head angle needs a new still.
4. Generate stills at 1280x544, the film's own shape, so heads are not cut off. Then add 80-pixel mirrored bands above and below to make the 1280x704 clip input. The final crop removes them.
5. One movement per clip.
6. Kaelen's right hand is bare. Only the left wears the gauntlet. Check this in every still.
7. Add the set still `S01-SH01-D_2.png` as the last reference when the observatory is visible.
8. Do not mention hair moving. A loose strand became a white streak in the first clip.

## How a prompt is built

**Still prompt** = the identity block for whoever is in frame + the angle's still text + `LOOK`.
**Clip prompt** = the angle's motion text + `HOLD`.

### LOOK

> Photorealistic live-action dark fantasy film still, anamorphic lens, natural skin and worn materials. Cold steel-blue moonlight from above right, warm amber candlelight from low left, deep charcoal shadows, fine gray ash falling through the air. Nothing important touches the top or bottom edge of the frame.

### HOLD

> The camera is steady. Fine gray ash drifts down. Realistic texture, subtle natural movement, nothing else changes.

### KAELEN (references: `kaelen_face.png`, `kaelen_upper.png`)

> Place the man from image 1 and image 2 in a new scene. Keep his face exactly as in image 1: same nose, jaw, heavy brows, blue-grey eyes, short trimmed medium-brown beard, and faint healed scratches on his forehead and cheeks. Keep his hair exactly as in image 1: tousled, messy, warm medium-brown, swept back with loose strands, and one short thin braid hanging behind each ear to the collar. Keep his costume exactly as in image 2: navy-blue leather coat with upturned collar, layered brown leather shoulder pauldrons, brown laced tunic, and one wide brown leather strap crossing his chest diagonally.

### GAUNTLET (reference: `kaelen_gauntlet.png`)

> The gauntlet from image 1, exactly as shown: engraved golden-brass plates over a brown leather glove, large faceted glowing amber crystals on the forearm and knuckles, and jointed brass finger armour. It is worn on a man's left hand, with a navy-blue leather sleeve above it.

### NYX-7 (references: `nyx_head.png`, `nyx_body.png`)

> The mechanical raven from image 1 and image 2, exactly as shown: layered black-iron metal feathers, a curved dark gunmetal beak, a round glowing violet lens eye in a brass ring, an exposed brass ribcage full of gears with faint violet light inside, brass wing joints, and dark-metal legs and talons. It is the size of a real raven.

Talons are dark metal: Executive Producer decision, 2026-12-24.

### SET (reference: an approved observatory still, for angles with nobody in frame)

> A ruined circular observatory of dark basalt, its domed roof shattered open to a dim eclipse sky.

## Angles

| Angle | Blocks | Still | Clip |
| :--- | :--- | :--- | :--- |
| SH01-A | none | Extreme wide view above a sea of dark storm clouds. A pale winter sun low in a slate-blue sky, partly covered by a dark silver-rimmed moon. No land, no people | The moon slides slowly across the sun and the light dims. Clouds drift |
| SH01-B | SET | Extreme wide exterior. The observatory stands alone on a jagged cliff above a fog-filled canyon, small in the frame, one faint warm light inside, the partly eclipsed sun behind cloud | Slow descending crane move toward the observatory |
| SH01-C | SET | High angle looking down through the broken edge of the dome to the round stone floor far below, where candles glow beside a stone table | The camera sinks slowly toward the opening |
| SH01-D | SET | Wide interior at eye level. A large ancient brass orrery on the right, a heavy stone drafting table with lit candles in the centre, a broken stone archway on the left, pale light shafts through ash. Nobody present | The orrery turns very slowly. The camera drifts gently forward |
| SH02-A | GAUNTLET | Extreme close-up, 85mm. The gauntleted hand rests on a half-unrolled scorched vellum map on a rough stone table, candle at the left | The hand pushes the map open, slowly and smoothly. Dust lifts |
| SH02-B | none | Detail, 85mm. The old vellum map with a burned hole near its centre, scorched edges, faded ink coastlines without readable words, dust in candlelight | Dust swirls up in slow motion |
| SH02-C | GAUNTLET | Macro of the largest amber crystal in its engraved brass setting, light glowing deep inside | The crystal's glow swells and fades twice, like a slow heartbeat |
| SH03-A | KAELEN | Medium shot from behind his right shoulder, 50mm, face not visible. He leans over the stone table and the map | Very slow push in over his shoulder. He leans slightly closer |
| SH03-B | none | Close-up, 85mm. A man's bare, weathered right hand in a brown leather bracer holds a brass compass above the burned hole in the map | The hand lowers the compass and turns it a little |
| SH03-C | KAELEN | Close-up, 85mm, three-quarter view, his eyes lowered to the map, wide empty space above his hair | He studies the map, breathing slowly. His head stays still, his eyes stay lowered |
| SH04-A | none | Top-down detail of the map on the stone table, brass compass on the burned hole, candle at the left edge | The dark shadow of large wings sweeps across the map once |
| SH04-B | NYX-7 | Medium shot, 50mm, side view facing left. Nyx-7 stands on the edge of the stone table beside the map, wings half open | It folds both wings tightly against its body, then is still |
| SH04-C | NYX-7 | Macro of the violet lens eye and the metal feathers around it | The iris inside the lens opens wider and glows brighter |
| SH04-D | NYX-7 | Low close detail of the talons on basalt, gripping a small black wax cylinder stamped with a cracked crown | The talons tighten slightly. The cylinder turns a little |
| SH05-A | KAELEN | Detail at waist height, 50mm, head out of frame. His hand hovers near his leather belt and its small brass tubes | The hand hangs still, ready. The fingers flex slightly |
| SH05-B | KAELEN | Medium close-up from the waist up, 50mm, the camera set well back. His whole head sits in the middle of the picture with a tall band of empty dark wall above it. He faces the camera, head tilted slightly down, eyes lowered, guarded and dry. Only short wisps of hair at his temples, none across his forehead. Behind him, softly blurred, is the round stone hall from image 3 with its low square windows | He speaks quietly without looking up. His head stays still, his eyes stay lowered |
| SH05-C | KAELEN | Close-up of head and shoulders, 85mm, three-quarter side view, eyes lowered to the table, wide empty space above his hair | He speaks quietly without looking up. His head stays still, his eyes stay lowered |
| SH06-A | NYX-7 | Medium shot, 50mm, the whole raven standing on a stone table, facing left, both wings folded against its body with their brass gears and pistons still showing. Its legs are clearly mechanical, with jointed dark-metal rods, round brass knee joints and jointed metal toes. Empty space above its head, ruined stone wall softly blurred behind | It tilts its head 45 degrees in one sharp move, then is still |
| SH06-B | NYX-7 | Extreme close-up of the brass ribcage, a small round speaker grille behind the ribs, violet light inside | Violet light flickers like speech. Small gears turn |
| SH06-C | KAELEN | Close-up, 85mm, three-quarter view, listening, jaw tight, blue-grey eyes looking off to the right, wide empty space above his hair | He listens without moving. Only his breath shows |
| SH06-D | NYX-7 | Macro of the violet eye in profile, ash falling in front | The violet glow pulses. Ash drifts past |
| SH06-E | GAUNTLET | Detail, 50mm. The gauntleted hand open on the map | The fingers close slowly into a fist and the crystals brighten |
| SH06-F | NYX-7, SET | Wide interior, 24mm. Nyx-7 is a small dark silhouette on the table under a tall shaft of pale light | Ash falls through the light. The violet eye glows, then dims |
| SH07-A | GAUNTLET | Close-up, 85mm. The gauntleted left hand and a bare right hand hold a small black wax cylinder | The hands snap the cylinder in two. Crumbs of wax fall |
| SH07-B | none | Macro. A thin shard of clear silver glass on a man's bare weathered palm, with broken black wax | Light slides across the glass |
| SH07-C | GAUNTLET | Close-up, 50mm. One brass-armoured fingertip touches the silver glass shard lying on the map | A gold spark appears at the touch and spreads into the paper |
| SH07-D | none | Straight top-down view, 35mm. Glowing golden lines branch across the whole vellum map from the silver shard at its centre | The golden lines grow outward over the map. The camera turns slowly |
| SH07-E | KAELEN | Close-up, 85mm, lit from below by golden light, blue-grey eyes lowered and wide, empty space above his hair | The golden light on his face grows brighter. His head stays still |
| SH08-A | KAELEN | Wide shot, 24mm, from behind, full figure. He stands in the broken stone archway above a fog-filled canyon | He takes one step to the edge and stops. His coat moves in the wind |
| SH08-B | none | Extreme wide view over a deep canyon full of slate-blue fog. Along the far jagged ridge, a long column of tiny crimson embers, like torches of a marching army | The column creeps along the ridge. Fog drifts |
| SH08-C | KAELEN | Medium close-up, 50mm, framed by the broken arch, three-quarter view, looking out of frame, faint crimson light on one cheek, empty space above his hair | Wind moves his hair and collar. His face stays still |
| SH09-A | NYX-7 | Macro of the violet lens eye, iris rings visible | The lens rings turn and the iris narrows. The orange frame is added in FFmpeg |
| SH09-B | NYX-7, KAELEN | Medium shot, 50mm, shallow focus. Nyx-7 sharp in the right foreground, facing left; far behind, out of focus, Kaelen with his back to us at the archway | Nyx-7 turns its head slightly. The man does not move |
| SH10-A | none | Detail, 50mm. A bare right hand grips the strap of a worn brown leather satchel holding rolled scrolls, with a small brass compass hanging from it | The hand pulls the satchel up and out of frame |
| SH10-B | KAELEN | Medium close-up, 50mm, facing the camera, urgent, blue-grey eyes level, archway behind him, wide empty space above his hair | He says three short words, firmly. His head stays still |

**SH11:** made in FFmpeg. Black, then `THE HOLLOW CROWN OF ASHENVALE` in pale silver serif letters.

Reference crops are in `C:\AI\refs`, cut from `source/character_references/` without the corner watermark:

| File | Source | FFmpeg filter |
| :--- | :--- | :--- |
| `kaelen_face.png` | 01 | `crop=400:400:550:100,scale=1024:1024` |
| `kaelen_upper.png` | 01 | `crop=1000:1150:260:60` |
| `kaelen_gauntlet.png` | 01 | `crop=280:460:970:730,scale=840:1380` |
| `kaelen_satchel_hand.png` | 01 | `crop=300:460:310:760,scale=900:1380` |
| `nyx_head.png` | 05 | `crop=760:760:480:180,scale=1024:1024` |
| `nyx_body.png` | 05 | `crop=1860:1480:120:180` |
