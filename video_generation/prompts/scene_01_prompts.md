# GENERATION PROMPTS: SCENE 1, THE ASHFALL OBSERVATORY

**Version 2, 2026-12-24.** One entry per angle in `preproduction/shot_lists/scene_01_angles.md`. Replaces the
first version, which had one prompt per shot (still in Git history).

Still prompts here were rewritten for the storyboard batch on 2026-12-24.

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

> Place the man from image 1 and image 2 in a new scene. Keep his face exactly as in image 1: same nose, jaw, heavy brows, blue-grey eyes, short trimmed medium-brown beard, and very faint, healed, skin-coloured scratches on his forehead and cheeks. Keep his hair exactly as in image 1: tousled, messy, warm medium-brown, swept back with only short wisps at his temples, and one short thin braid hanging behind each ear to the collar. Keep his costume exactly as in image 2: navy-blue leather coat with upturned collar, layered brown leather shoulder pauldrons, brown laced tunic, and one wide brown leather strap crossing his chest diagonally.

### GAUNTLET (reference: `kaelen_gauntlet.png`)

> The gauntlet from image 1, exactly as shown: engraved golden-brass plates over a brown leather glove, large faceted glowing amber crystals on the forearm and knuckles, and jointed brass finger armour. It is worn on a man's left hand, with a navy-blue leather sleeve above it.

### NYX-7 (references: `nyx_head.png`, `nyx_body.png`)

> The mechanical raven from image 1 and image 2, exactly as shown: layered black-iron metal feathers, a curved dark gunmetal beak, a round glowing violet lens eye in a brass ring, an exposed brass ribcage full of gears with faint violet light inside, brass wing joints, and dark-metal legs and talons. It is the size of a real raven.

Talons are dark metal: Executive Producer decision, 2026-12-24.

### SET (reference: an approved observatory still, for angles with nobody in frame)

> A ruined circular observatory of dark basalt, its domed roof shattered open to a dim eclipse sky.

## Angles

| Angle | Blocks | References, in order | Still | Clip |
| :--- | :--- | :--- | :--- | :--- |
| SH01-A | none | sky | Extreme wide view above a sea of dark storm clouds. A pale winter sun low in a slate-blue sky, partly covered by a dark silver-rimmed moon. No land, no people | The moon slides slowly across the sun and the light dims. Clouds drift |
| SH01-B | SET | set | Extreme wide exterior view from outside, at a great distance. The same ruined domed building as image 1, seen from outside, stands alone on a jagged cliff above a fog-filled canyon, small in the frame, one faint warm light in a window, a partly eclipsed pale sun behind cloud. Nobody present | Slow descending crane move toward the observatory |
| SH01-C | SET | set | High bird's-eye view from above the broken dome, looking straight down through the ragged stone hole to the round floor far below, where candles glow on the stone table from image 1. Nobody present | The camera sinks slowly toward the opening |
| SH01-D | SET | set | Wide interior at eye level. A large ancient brass orrery on the right, a heavy stone drafting table with lit candles in the centre, a broken stone archway on the left, pale light shafts through ash. Nobody present | The orrery turns very slowly. The camera drifts gently forward |
| SH02-A | GAUNTLET | gauntlet | Extreme close-up, 85mm. The gauntleted hand rests on a half-unrolled scorched vellum map on a rough stone table, candle at the left | The hand pushes the map open, slowly and smoothly. Dust lifts |
| SH02-B | none | map_hand | Detail, 85mm. The old vellum map from image 1 lies flat on the rough stone table with no hand on it. A burned hole with blackened edges near its centre, scorched borders, faded ink coastlines, no readable words, dust floating in candlelight. No people, no hands | Dust swirls up in slow motion |
| SH02-C | GAUNTLET | gauntlet | Macro of the largest amber crystal in its engraved brass setting, light glowing deep inside | The crystal's glow swells and fades twice, like a slow heartbeat |
| SH03-A | KAELEN | face, upper, set | Medium shot from behind his right shoulder, 50mm, only the back of his head and coat visible, face not visible. He leans over the stone table with an old map spread on it. The background is the round stone hall from image 3, softly blurred | Very slow push in over his shoulder. He leans slightly closer |
| SH03-B | none | satchel, map | Close-up, 85mm. The bare weathered right hand and brown leather bracer from image 1 hold a small round brass compass just above the burned hole in the map from image 2. No satchel in the picture | The hand lowers the compass and turns it a little |
| SH03-C | KAELEN | face, upper, set | Close-up of head and shoulders, 85mm, three-quarter view turned to the right, his eyes lowered. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | He studies the map, breathing slowly. His head stays still, his eyes stay lowered |
| SH04-A | none | map | Straight top-down view of the map from image 1 on the stone table, a small round brass compass lying on the burned hole, a lit candle at the left edge. No hands | The dark shadow of large wings sweeps across the map once |
| SH04-B | NYX-7 | nyx_head, nyx_body, set | Medium shot, 50mm, side view facing left. The raven stands on the edge of the stone table beside an old map, wings half open showing brass gears and pistons, jointed metal legs. Its whole head is in the picture. The background is the round stone hall from image 3, softly blurred | It folds both wings tightly against its body, then is still |
| SH04-C | NYX-7 | nyx_head | Macro of the violet lens eye and the metal feathers around it | The iris inside the lens opens wider and glows brighter |
| SH04-D | NYX-7 | nyx_head, nyx_body | Low close detail of its jointed dark-metal talons on a basalt table edge, gripping a small black wax cylinder stamped with a cracked crown. Only the legs and lower ribs are visible | The talons tighten slightly. The cylinder turns a little |
| SH05-A | none | waist | Detail at waist height, 50mm, head out of frame. The man's belt, brown tunic, navy-blue leather coat and golden-brass gauntlet from image 1, exactly as shown. His gauntleted left hand hovers, tense, beside the small brass tubes on his belt. Dark ruined stone hall behind | The hand hangs still, ready. The fingers flex slightly |
| SH05-B | KAELEN | face, upper, set | Medium close-up from the waist up, 50mm, the camera set well back. His whole head sits in the middle of the picture with a tall band of empty dark wall above it. He faces the camera, head tilted slightly down, eyes lowered, guarded and dry. Only short wisps of hair at his temples, none across his forehead. Behind him, softly blurred, is the round stone hall from image 3 with its low square windows | He speaks quietly without looking up. His head stays still, his eyes stay lowered |
| SH05-C | KAELEN | face, upper, set | Close-up of head and shoulders, 85mm, three-quarter view turned to the right, eyes lowered to a table below the frame, dry and guarded, mouth slightly open as if about to speak. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | He speaks quietly without looking up. His head stays still, his eyes stay lowered |
| SH06-A | NYX-7 | nyx_head, nyx_body, set | Medium shot, 50mm, the whole raven standing on a stone table, facing left, both wings folded against its body with their brass gears and pistons still showing. Its legs are clearly mechanical, with jointed dark-metal rods, round brass knee joints and jointed metal toes. Its whole head is in the picture. The background is the round stone hall from image 3, softly blurred | It tilts its head 45 degrees in one sharp move, then is still |
| SH06-B | NYX-7 | nyx_body | Extreme close-up of the brass ribcage, a small round speaker grille behind the ribs, violet light inside | Violet light flickers like speech. Small gears turn |
| SH06-C | KAELEN | face, upper, set | Close-up of head and shoulders, 85mm, three-quarter view turned to the right, listening, jaw tight, clear blue-grey eyes open and looking to the right. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | He listens without moving. Only his breath shows |
| SH06-D | NYX-7 | nyx_head | Macro of the violet eye in profile, ash falling in front | The violet glow pulses. Ash drifts past |
| SH06-E | GAUNTLET | gauntlet, map | Detail, 50mm. The gauntleted left hand rests open, palm down, on the map from image 2, crystals glowing brightly | The fingers close slowly into a fist and the crystals brighten |
| SH06-F | none | nyx_body, set | Wide interior view, 24mm, of the ruined round stone hall from image 2. The mechanical raven from image 1, wings folded, stands small and dark on the stone table under one tall shaft of pale light, its violet eye glowing. Nobody else present | Ash falls through the light. The violet eye glows, then dims |
| SH07-A | GAUNTLET | gauntlet, satchel | Close-up, 85mm. The gauntleted left hand and the bare right hand with a brown bracer from image 2 hold a small black wax cylinder between them. No satchel in the picture | The hands snap the cylinder in two. Crumbs of wax fall |
| SH07-B | none | satchel | Macro. A thin shard of clear silver glass lies on the open palm of a man's bare weathered right hand, with crumbs of broken black wax. The wrist wears the brown leather bracer from image 1. No satchel in the picture | Light slides across the glass |
| SH07-C | GAUNTLET | gauntlet, map | Close-up, 50mm. One brass-armoured fingertip of the gauntleted left hand touches a thin shard of clear silver glass lying on the map from image 2. A small gold spark at the touch | A gold spark appears at the touch and spreads into the paper |
| SH07-D | none | map | Straight top-down view, 35mm, of the whole map from image 1 on the stone table. A thin shard of clear silver glass lies at its centre and glowing golden lines branch out from it across the whole map. No hands | The golden lines grow outward over the map. The camera turns slowly |
| SH07-E | KAELEN | face, upper, set | Close-up of head and shoulders, 85mm, facing the camera, lit from below by strong golden light, blue-grey eyes lowered and wide with wonder. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | The golden light on his face grows brighter. His head stays still |
| SH08-A | KAELEN | face, upper, set | Wide shot, 24mm, from behind, full figure, face not visible. He stands in a broken stone archway of the ruined hall from image 3, looking out over a deep canyon full of blue fog | He takes one step to the edge and stops. His coat moves in the wind |
| SH08-B | none | sky | Extreme wide view over a deep canyon full of slate-blue fog. Along the far jagged ridge, a long column of tiny crimson embers, like torches of a marching army | The column creeps along the ridge. Fog drifts |
| SH08-C | KAELEN | face, upper, set | Medium close-up, 50mm, three-quarter view turned to the left, framed by a broken stone arch, blue-grey eyes open and looking far away, faint crimson light on one cheek, blue fog behind him. His whole head is in the picture | Wind moves his hair and collar. His face stays still |
| SH09-A | NYX-7 | nyx_head | Macro of the violet lens eye, iris rings visible | The lens rings turn and the iris narrows. The orange frame is added in FFmpeg |
| SH09-B | none | nyx_body, upper, set | Medium shot, 50mm, very shallow focus, in the ruined stone hall from image 3. In the right foreground, large and sharp, the mechanical raven from image 1, wings folded, facing left, violet eye glowing. Far behind it, small and out of focus, a man in the navy-blue leather coat and brown shoulder armour from image 2 stands with his back to us in a stone archway | Nyx-7 turns its head slightly. The man does not move |
| SH10-A | none | satchel | Detail, 50mm. The bare right hand and brown bracer from image 1 grip the strap of the worn brown leather satchel from image 1, holding rolled scrolls, with a small round brass compass hanging from it. Dark ruined stone hall behind | The hand pulls the satchel up and out of frame |
| SH10-B | KAELEN | face, upper, set | Medium close-up, 50mm, facing the camera, urgent, clear blue-grey eyes open and level, a stone archway behind him. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | He says three short words, firmly. His head stays still |

**SH11:** made in FFmpeg. Black, then `THE HOLLOW CROWN OF ASHENVALE` in pale silver serif letters.

`set` is `S01-SH01-D_2.png`, `map_hand` is `S01-SH02-A_2.png`, `map` is the chosen SH02-B still, and `sky` is a plain
slate-blue gradient, used because the tool needs at least one reference.

Reference crops are in `C:\AI\refs`, cut from `source/character_references/` without the corner watermark:

| File | Source | FFmpeg filter |
| :--- | :--- | :--- |
| `kaelen_face.png` | 01 | `crop=400:400:550:100,scale=1024:1024` |
| `kaelen_upper.png` | 01 | `crop=1000:1150:260:60` |
| `kaelen_gauntlet.png` | 01 | `crop=280:460:970:730,scale=840:1380` |
| `kaelen_waist.png` | 01 | `crop=880:560:320:700,scale=1408:896` |
| `kaelen_satchel_hand.png` | 01 | `crop=300:460:310:760,scale=900:1380` |
| `nyx_head.png` | 05 | `crop=760:760:480:180,scale=1024:1024` |
| `nyx_body.png` | 05 | `crop=1860:1480:120:180` |
