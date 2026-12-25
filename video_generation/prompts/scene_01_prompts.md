# GENERATION PROMPTS: SCENE 1, THE ASHFALL OBSERVATORY

**Version 2, 2026-12-24.** One entry per angle in `preproduction/shot_lists/scene_01_angles.md`. Replaces the
first version, which had one prompt per shot (still in Git history).

Still prompts here were rewritten for the storyboard batch on 2026-12-24.

## Lessons built in

1. Name every identity detail. A vague prompt gave Kaelen black slicked hair and no chest strap.
2. Say "blue-grey eyes" in the still **and** the clip prompt. No blinks in close-ups.
3. Heads turn or tip only a few degrees. A new head angle needs a new still. **But a still head is not a frozen man:** every shot with a character needs breath and one clear action of the face, hand or body.
4. Generate stills at 1280x544, the film's own shape, so heads are not cut off. Then add 80-pixel mirrored bands above and below to make the 1280x704 clip input. The final crop removes them.
5. One main movement per clip. After making a clip, run `quality_control/visual/check_movement.py` on it, then watch it.
6. Kaelen's right hand is bare. Only the left wears the gauntlet. Check this in every still.
7. Add the set still `S01-SH01-D_2.png` as the last reference when the observatory is visible.
8. Do not mention hair moving. A loose strand became a white streak in the first clip.

9. Never mention a face, clothes or a person in the clip prompt of an empty shot. A figure walked into the sky in SH01-A.

## How a prompt is built

**Still prompt** = the identity block for whoever is in frame + the angle's still text + `LOOK` (or `OUTDOOR`).
**Clip prompt** = the angle's motion text + `HOLD`.

### LOOK

> Photorealistic live-action dark fantasy film still, anamorphic lens, natural skin and worn materials. Dim, cold steel-blue light falls from high on the right, from a source outside the picture, a warm amber glow from low on the left, deep charcoal shadows, fine gray ash falling through the air. Nothing important touches the top or bottom edge of the frame.

### OUTDOOR (use instead of LOOK for exterior shots)

> Photorealistic live-action dark fantasy film still, anamorphic lens. Cold slate-blue eclipse twilight, no warm light in the foreground, drifting fog, fine gray ash falling through the air.

### HOLD

> The camera is steady. Fine gray ash drifts down. Realistic texture and natural movement with weight. Everything keeps its shape.

### PERSON-CLIP (added to HOLD only when Kaelen's face or body is in the picture)

> His face and clothes keep their shape.

### EMPTY-CLIP (added to HOLD only when nobody is in the picture)

> Only the scenery moves.

### KAELEN (references: `kaelen_face.png`, `kaelen_upper.png`)

> Place the man from image 1 and image 2 in a new scene. Keep his face exactly as in image 1: same nose, jaw, heavy brows, blue-grey eyes, short trimmed medium-brown beard, and very faint, healed, skin-coloured scratches on his forehead and cheeks. Keep his hair exactly as in image 1: tousled, messy, warm medium-brown, swept back with only short wisps at his temples, and one short thin braid hanging behind each ear to the collar. Keep his costume exactly as in image 2: navy-blue leather coat with upturned collar, layered brown leather shoulder pauldrons, brown laced tunic, and one wide brown leather strap crossing his chest diagonally.

### GAUNTLET (reference: `kaelen_gauntlet.png`)

> The gauntlet from image 1, exactly as shown: engraved golden-brass plates over a brown leather glove, large faceted glowing amber crystals on the forearm and knuckles, and jointed brass finger armour. It is worn on a man's left hand, with a navy-blue leather sleeve above it.

### NYX-CLIP (added to the clip prompt of every shot that shows Nyx-7)

> This is a clockwork machine shaped like a bird, not a living animal. Its head is rigid dark gunmetal plates riveted together, its beak is dark gunmetal, and its eye is one round glass lens that glows bright violet the whole time. Every part keeps its metal shape. The head stays seen from the side.

### NYX-7 (references: `nyx_head.png`, `nyx_body.png`)

> The mechanical raven from image 1 and image 2, exactly as shown: layered black-iron metal feathers, a curved dark gunmetal beak, a round glowing violet lens eye in a brass ring, an exposed brass ribcage full of gears with faint violet light inside, brass wing joints, and dark-metal legs and talons. It is the size of a real raven.

Talons are dark metal: Executive Producer decision, 2026-12-24.

### SET (reference: an approved observatory still, for angles with nobody in frame)

> A ruined circular observatory of dark basalt, its domed roof shattered open to a dim eclipse sky.

## Angles

| Angle | Blocks | References, in order | Still | Clip |
| :--- | :--- | :--- | :--- | :--- |
| SH01-A | OUTDOOR | sky | Extreme wide view high above an endless sea of dark storm clouds. In the sky hangs a partial solar eclipse: a dark moon covers about a third of a pale winter sun. No land, no people, no full moon | The moon slides slowly across the sun and the light dims. Clouds drift |
| SH01-B | OUTDOOR | dome_sketch | Turn image 1 into a finished photograph and keep its layout: an extreme wide view of a small ruined round stone observatory alone on a jagged cliff above a fog-filled canyon, its dome shattered with a large jagged hole open to the sky and broken stone edges, one faint warm light in its doorway. In the sky a partial solar eclipse: a dark moon covers about a third of a pale winter sun. Nobody present, no fence, no candles outside | Slow descending crane move toward the observatory |
| SH01-C | SET | set | High bird's-eye view from above the broken dome, looking straight down through the ragged stone hole to the round floor far below, where candles glow on the stone table from image 1. Nobody present | The camera sinks slowly toward the opening |
| SH01-D | none | table_sketch | Turn image 1 into a finished photograph and keep its layout: a ruined round stone hall, 24mm. In the centre stands the large circular basalt table on one thick round pillar, its whole round top visible from slightly above, five lit cream candles standing on it. The large brass orrery at the right, the broken stone archway at the left, clear shafts of pale light from the broken dome, a stone floor with natural shadow under the table. Nobody present | The orrery turns very slowly. The camera drifts gently forward |
| SH02-A | GAUNTLET | gauntlet, map | Extreme close-up, 85mm. The gauntleted left hand spreads open the scorched old map from image 2 on the round stone table, one edge of the map still rolled up, a cream candle at the left | The hand pushes the map open, slowly and smoothly. Dust lifts |
| SH02-B | none | map_hand | Detail, 85mm. The old vellum map from image 1 lies flat on the rough stone table with no hand on it. A burned hole with blackened edges near its centre, scorched borders, faded ink coastlines, no readable words, dust floating in candlelight. No people, no hands | Dust swirls up in slow motion |
| SH02-C | none | crystal, gauntlet | Extreme macro photograph filling the whole frame: the large faceted amber crystal from image 1 in its engraved golden-brass setting, glowing deep inside like a slow ember. Only the crystal and the engraved brass around it are visible. No hand, no fingers, no candle | The crystal's glow swells and fades twice, like a slow heartbeat |
| SH03-A | none | mirror, set | Medium shot from directly behind, 50mm. The man in the navy-blue leather coat with brown shoulder armour from image 1, tousled brown hair, leans over a round stone table with an old map spread on it. Seen from behind, his back to us, no face. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right of the picture has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left of the picture down to the satchel at the right of the picture. The background is the ruined round stone hall from image 2, softly blurred. No bright window | Very slow push in over his shoulder. He leans closer over the map and his shoulders rise and fall as he breathes |
| SH03-B | none | satchel, map | Close-up, 85mm. The bare weathered right hand and brown leather bracer from image 1 hold a small round brass compass just above the burned hole in the map from image 2. No satchel in the picture | The hand lowers the compass and turns it a little |
| SH03-C | KAELEN | face, upper, set | Medium shot from the waist up, 40mm, the man placed low in the picture with a wide band of dark empty hall above his hair, three-quarter view turned to the right, eyes lowered to a table below the frame, one thin braid visible behind his ear. The background is the round stone hall from image 3, softly blurred. No bright window | He studies the map. His chest and shoulders rise and fall as he breathes, his brows tighten a little and his lowered eyes follow a line across the map. His head tips down very slightly |
| SH04-A | none | map | Straight top-down view of the map from image 1 on the stone table, a small round brass compass lying on the burned hole, a lit candle at the left edge. No hands | The dark shadow of large wings sweeps across the map once |
| SH04-B | NYX-7 | nyx_head, nyx_body, set | Medium shot, 50mm, side view facing left. The raven stands on the edge of a round stone table beside an old map, wings half open showing brass gears and pistons. Its legs and toes are made of jointed dark-metal rods with round brass joints, not real bird legs. Its whole head is in the picture, with dark space above it. The background is the round stone hall from image 3, softly blurred. No bright window | It folds both metal wings against its body, the black-iron plates sliding over each other and the brass wing gears turning. The leg joints flex as it shifts its weight |
| SH04-C | none | nyx_eye | Extreme macro photograph filling the whole frame: the round glowing violet lens eye from image 1 in its brass ring, facing left, with black-iron metal feathers and the base of the dark beak around it. Only the eye area is visible. No body, no wings, no candle | The iris inside the lens opens wider and glows brighter |
| SH04-D | none | talons_sketch | Turn image 1 into a finished photograph and keep its layout: a macro detail of the dark-metal mechanical raven talons with small brass joints, closed tightly around a thick black wax cylinder stamped with a cracked crown, just above a dark basalt table. The cylinder is matte black wax, with no brass and no metal parts. Only the lower legs, the talons and the cylinder are visible | The talons open a little, then grip the cylinder tighter and roll it slightly. The leg joints flex |
| SH05-A | none | belt | Tight detail at waist height, 85mm. The leather belt with small brass tubes, the navy-blue leather coat and the golden-brass gauntlet from image 1. The gauntleted left hand is raised and hovers just beside the brass tubes, fingers slightly spread, ready to grab. No head, no legs. Dark stone hall behind | The gauntleted fingers spread, then curl slowly toward the brass tubes on the belt, ready to grab |
| SH05-B | KAELEN | face, upper, set | Medium close-up from the waist up, 50mm, the camera set well back. His whole head sits in the middle of the picture with a tall band of empty dark wall above it. He faces the camera, head tilted slightly down, eyes lowered, guarded and dry. Only short wisps of hair at his temples, none across his forehead. Behind him, softly blurred, is the round stone hall from image 3 with its low square windows | He speaks quietly without looking up, his jaw and lips moving clearly. His brows lift slightly, and he breathes. His eyes stay lowered |
| SH05-C | KAELEN | face, upper, set | Medium shot from the waist up, 40mm, the man placed low in the picture with a wide band of dark empty hall above his hair, three-quarter view turned to the right, his eyes lowered to a table below the frame, dry and guarded, lips slightly parted. The background is the round stone hall from image 3, softly blurred. No bright window | He speaks quietly without looking up, his jaw and lips moving clearly. One corner of his mouth tightens at the end. He breathes, and his eyes stay lowered |
| SH06-A | NYX-7 | nyx_head, nyx_body, set | Medium shot, 50mm, the whole raven standing on a round stone table, facing left, both wings folded flat and closed against its body, not spread. Its legs and toes are made of jointed dark-metal rods with round brass joints, not real bird legs. Its whole head is in the picture. The background is the round stone hall from image 3, softly blurred | The clockwork head tips a few degrees to one side in one small mechanical click, then slowly tips back. The brass ribs open and close slightly, the violet light inside them pulses, and the leg joints flex as it shifts its weight |
| SH06-B | none | nyx_ribs | Extreme close-up filling the whole frame: the curved brass ribcage from image 1 with interlocking gears behind the ribs, a small round speaker grille among the gears, and bright violet light glowing inside. Only the ribcage is visible. No head, no wings, no candle | Violet light flickers like speech. Small gears turn |
| SH06-C | KAELEN | face, upper, set | Close-up of head and shoulders, 85mm, three-quarter view turned to the right, listening, jaw tight, clear blue-grey eyes open and looking to the right. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | He listens. He swallows, his jaw tightens and his brows draw slowly together. His chest rises with one deep breath. His blue-grey eyes stay on the same point |
| SH06-D | none | nyx_head | Tight close-up of only the head and neck of the mechanical raven from image 1, seen from the side and facing left, violet lens eye glowing brightly, gray ash drifting past in front. No wings, no legs, no candle | The violet glow pulses. Ash drifts past |
| SH06-E | GAUNTLET | gauntlet, map | Detail, 50mm. The gauntleted left hand rests open, palm down, on the map from image 2, crystals glowing brightly | The fingers close slowly into a fist and the crystals brighten |
| SH06-F | none | nyx_body, set_round | Wide interior view, 24mm, of the ruined round stone hall from image 2 with its round stone table, the candles on the table now gone. The mechanical raven from image 1 perches small and dark on the round table, facing left, its wings folded tight against its body like a resting crow, one bright violet eye glowing, under a tall shaft of pale light. Nobody else present | The small clockwork bird shifts its weight and lowers its head slightly, and the violet light in its ribs glows, then dims. Ash falls through the light. The candle flames flicker |
| SH07-A | GAUNTLET | gauntlet, satchel | Close-up, 85mm. Two hands grip the two ends of one small black wax cylinder stamped with a cracked crown and bend it until a crack opens in the middle: the brass-armoured gauntleted left hand holds the left end, the bare right hand with the brown leather bracer from image 2 holds the right end. Both hands touch the cylinder. No satchel in the picture | The hands snap the cylinder in two. Crumbs of wax fall |
| SH07-B | none | satchel, shard | Macro. The thin sliver of clear silver glass from image 2 lies on the open palm of a man's bare weathered right hand, thumb visible, with crumbs of broken black wax. The wrist wears the brown leather bracer from image 1. No satchel in the picture | Light slides across the glass |
| SH07-C | GAUNTLET | gauntlet, map, shard | Close-up, 50mm. One brass-armoured fingertip of the gauntleted left hand touches the thin sliver of clear silver glass from image 3, lying on the map from image 2. A small gold spark at the touch | A gold spark appears at the touch and spreads into the paper |
| SH07-D | none | map, shard | Straight top-down view, 35mm, of the whole map from image 1 on a round stone table. The small thin sliver of clear silver glass from image 2 lies over the burned hole, and bright glowing golden lines branch out from it along the inked roads across the whole map, lighting the paper gold. A small round brass compass, moved aside, lies near the right edge of the map. One candle at the left. No hands | The golden lines grow outward over the map. The camera turns slowly |
| SH07-E | KAELEN | face, upper, set | Close-up of head and shoulders, 85mm, facing the camera, lit from below by strong golden light, blue-grey eyes lowered and wide with wonder. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | The golden light on his face grows brighter. His lips part, his brows rise and he draws a breath of wonder. His blue-grey eyes stay lowered |
| SH08-A | none | mirror, set | Wide shot, 24mm, from directly behind. The man in the long navy-blue leather coat with brown shoulder armour from image 1, tousled brown hair, stands on the threshold of a broken stone archway in the ruined hall from image 2. Seen from behind, his back to us, no face. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right of the picture has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left of the picture down to the satchel at the right of the picture. Through the arch, in front of him, a vast deep canyon full of blue fog under a slate-blue sky | He takes two steps away from us to the edge of the arch and stays large in the picture. He stops under the arch, both arms hanging at his sides, the brass gauntlet in plain view. His shoulders rise with his breath, and the wind moves his hair and the hem of his coat until the end |
| SH08-B | OUTDOOR | army_sketch | Turn image 1 into a finished photograph and keep its layout: an extreme wide view across a deep canyon full of slate-blue fog. The far side is one solid jagged rock ridge from the left edge to the right edge. Marching along the very top of that ridge, seen from miles away, is a huge dense army of hundreds of tiny dark soldiers carrying tiny crimson torches, an uneven living river of red sparks, their red glow staining the fog. Dark rocks at the bottom corners. No bridge, no road, no lamp posts, no moon | The column creeps along the ridge. Fog drifts |
| SH08-C | KAELEN | face, upper, set | Medium close-up, 50mm, three-quarter view turned to the left, framed by a broken stone arch, blue-grey eyes open and looking far away, faint crimson light on one cheek, blue fog behind him. His whole head is in the picture | His brows lower, his jaw sets and he breathes out slowly. Wind moves his collar and the fog behind him. His blue-grey eyes stay fixed on something far away |
| SH09-A | none | nyx_eye | Extreme macro photograph filling the whole frame, even closer than image 1: only the round violet glass lens in its brass ring, facing left, fine mechanical iris rings visible inside the glowing glass, a few metal feathers at the edges. No body, no candle | The lens rings turn and the iris narrows |
| SH09-B | none | nyx_body, upper, set | Medium shot, 50mm, very shallow focus, in the ruined stone hall from image 3. In the right foreground, large and sharp, the mechanical raven from image 1, wings folded, facing left, violet eye glowing. Far behind it, small and out of focus, the back of a man in a long navy-blue leather coat walking away from us toward a stone archway; only the back of his head and coat are visible, never his face | The clockwork bird turns its head a few degrees. Far behind it the man takes one slow step away from us, his coat moving |
| SH10-A | none | satchel | Detail, 50mm. The bare right hand and brown bracer from image 1 grip the strap of the worn brown leather satchel from image 1, holding rolled scrolls, with a small round brass compass hanging from it. Solid dark stone wall behind, no window | The hand grips the satchel and pulls it quickly up and out of frame. The straps swing |
| SH10-B | KAELEN | face, upper, set | Medium close-up, 50mm, facing the camera, urgent, clear blue-grey eyes open and level, a stone archway behind him. His whole head is in the picture. The background is the round stone hall from image 3, softly blurred | He says three short words, firmly, his jaw and lips moving clearly. His brows are set, and his head dips slightly on the last word. His blue-grey eyes stay on us |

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
| `gauntlet_crystal.png` | 01 | `crop=200:130:1025:750`, enlarged to 1280 wide |
| `kaelen_mirror.png` | 01 | `crop=900:1440:310:110`, mirrored; a left and right guide for shots from behind only |
| `round_table_sketch.png` | SH01-D version 7 | a round table painted roughly over the long one, as a shape guide |
| `army_sketch.png` | drawn by script | the far ridge and the line of torches, as a shape guide |
| `dome_sketch.png` | SH01-B version 5 | a broken dome painted over the whole one, as a shape guide |
| `talons_sketch.png` | `nyx_talons.png` | the brass perch painted as the black wax cylinder, as a shape guide |
| `set_round.png` | chosen SH01-D still | the hall with its round table |
| `kaelen_belt.png` | 01 | `crop=420:340:780:790`, enlarged to 1280 wide |
| `nyx_eye.png` | 05 | `crop=520:300:560:165`, enlarged to 1280 wide |
| `nyx_ribs.png` | 05 | `crop=760:440:640:640`, enlarged to 1280 wide |
| `nyx_talons.png` | 05 | `crop=700:420:640:1200`, enlarged to 1280 wide |
| `shard.png` | first SH07-B still | `crop=200:110:610:265`, enlarged to 1000 wide |
| `nyx_head.png` | 05 | `crop=760:760:480:180,scale=1024:1024` |
| `nyx_body.png` | 05 | `crop=1860:1480:120:180` |
