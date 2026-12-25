# GENERATION PROMPTS: SCENE 2, THE MARKET OF WHISPERING LANTERNS

One entry per angle in `preproduction/shot_lists/scene_02_angles.md`. **Not tested yet:** no still has been made.
The format and the lessons are the same as in `scene_01_prompts.md`.

**Still prompt** = the identity blocks + the angle's still text + `LOOK`. **Clip prompt** = the motion text + `HOLD`.

## Order of work

These stills come first, because later angles use them as references:

1. `SH01-A` becomes `street`. 2. `SH04-A` becomes `scouts`, and needs the Executive Producer's approval, because no
reference image exists. 3. `SH07-A` becomes `stair`. 4. `SH08-A` becomes `door`. 5. `SH08-B` becomes `lock`.

Then test the two riskiest movements as clips, `SH07-A` (running) and `SH07-D` (diving), before the rest.

## Safety choices for the clips

- **Every character moves in every shot** (Executive Producer, 2026-12-25): breath, weight, face, hands or cloth.
- When Kaelen walks or runs, we see him from behind, or his head stays level. A turning head changes his face.
- In every shot from behind, use the mirrored reference, so the gauntlet and satchel are on the correct sides.
- Sparks and steam can be laid over a clip in FFmpeg if the model makes them badly.
- **Do not animate a still where the raven or a face touches the edge.** Nyx-7's head left the picture in Scene 1.

### LOOK

> Photorealistic live-action dark fantasy film still, anamorphic lens, natural skin and worn materials. Night in a wet stone city: pools of warm amber lantern light, deep cyan fog between them, reflections on wet cobblestones, deep charcoal shadows. Nothing important touches the top or bottom edge of the frame.

### HOLD

> Thin fog drifts slowly. Realistic texture and natural movement with weight. Everything keeps its shape.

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

### SCOUTS (no reference image: approved as dark shapes with hidden faces, 2026-12-25)

> Tall, thin figures in long ragged ash-grey cloaks that reach the ground, deep pointed hoods that are completely black inside with no face and no eyes, heavy blackened iron boots, white steam around their feet. They are dark silhouettes against the fog. No weapons in their hands.

## Angles

| Angle | Blocks | References, in order | Still | Clip |
| :--- | :--- | :--- | :--- | :--- |
| SH01-A | none | none | Extreme wide shot, 24mm, a narrow empty street of a sunken old city at night: wet cobblestones with puddles, shuttered wooden market stalls on both sides, rows of paper-and-iron lanterns hanging on chains between tall stone houses, steam rising from iron drainage grates, stone gargoyles on the roof edges, thick cyan fog at the far end. Nobody present, no readable signs | The lanterns sway slightly. Steam rises and fog drifts. The street stays empty |
| SH01-B | none | mirror, street | Medium shot from directly behind, 35mm. The man in the navy-blue leather coat with brown shoulder armour from image 1 walks away from us between shuttered stalls. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left down to the satchel at the right. Seen from behind, no face. His whole head is in the picture. The background is the wet lantern street from the last image, softly blurred | He walks steadily away from us. The camera follows slowly at the same distance |
| SH01-C | none | street | Low detail, 50mm. Two worn brown leather boots and the hem of a navy-blue leather coat step through a shallow puddle on wet cobblestones, amber lantern light reflected in the water. Only the boots and the hem are visible | One boot steps into the puddle and the water splashes |
| SH01-D | none | street | Medium shot, 35mm. A heavy old wooden door with iron bands in a wet stone house front, half open, warm light inside, a lantern hanging beside it. Nobody visible | The door slams shut in one quick move and the warm light is gone |
| SH01-E | KAELEN | face, upper, street | Medium close-up from the chest up, 50mm, a wide band of dark foggy street above his hair. He faces the camera, head level, wary, lips closed, blue-grey eyes looking to one side. The background is the wet lantern street from the last image, softly blurred | He walks slowly toward us with the natural sway of each step, his shoulders moving. His blue-grey eyes move warily to one side |
| SH01-F | none | street | Close-up, 85mm. Three empty paper-and-iron lanterns with torn paper hang on chains, unlit, one lit lantern far behind them, dark roofs and cyan fog. Nobody present | The empty lanterns sway gently in the wind |
| SH02-A | NYX-7 | nyx_head, nyx_body, street | Wide low-angle shot, 24mm, looking up between dark roofs. The raven glides with both wings spread wide between two stone gargoyles, a dark shape against pale cyan fog, its violet eye glowing. The whole bird is small and inside the picture | It glides slowly across the gap with its wings held out, not flapping |
| SH02-B | NYX-7 | nyx_head, nyx_body, street | Medium shot, 50mm. The raven stands on the head of a stone gargoyle, facing left, both wings folded flat. Its legs and toes are jointed dark-metal rods with round brass joints, not real bird legs. A wide band of dark sky above its head. The background is the wet lantern street from the last image, softly blurred | Its head turns slightly to look down, its chest rises and falls, and it shifts its weight on its legs |
| SH02-C | none | street | Wide high-angle shot, 24mm, from a roof edge down into the wet lantern street from image 1. One small lone man in a long navy-blue leather coat, seen from above and behind, stands far below between pools of amber light. No other people | The small figure walks slowly along the street. Fog drifts |
| SH02-D | none | nyx_eye | Extreme close-up, 85mm, filling the frame: the round glowing violet lens eye from image 1 in its brass ring, facing left, with the base of the dark gunmetal beak and black-iron feathers around it, cyan fog light on the metal. No body, no wings | The violet eye flashes brighter once and the beak opens a little, then closes |
| SH02-E | KAELEN | face, upper, street | Medium close-up from the chest up, 50mm, a wide band of dark foggy street above his hair. He stands still, head level, blue-grey eyes raised to something above the picture, alert. The background is the wet lantern street from the last image, softly blurred | His shoulders rise with a sharp breath, his brows tighten and his lips part slightly. His blue-grey eyes stay raised |
| SH03-A | none | mirror, street | Wide shot, 35mm. The man in the navy-blue leather coat with brown shoulder armour from image 1, seen from behind, steps into a dark brick alcove under an old stone staircase beside the wet street from image 2. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left down to the satchel at the right. Seen from behind, no face. His whole body is in the picture | He steps quickly into the dark alcove, his coat swinging, and presses one hand against the wall |
| SH03-B | KAELEN | face, upper | Medium shot from the waist up, 50mm, a wide band of dark wall above his hair. He stands with his back pressed against a wet dark brick wall in a narrow alcove, facing the camera, head level, tense, blue-grey eyes open, lips closed. Faint amber light from below on his chest, cyan fog light from the side | He presses his shoulders back against the bricks. His chest rises and falls quickly, his jaw tightens and his blue-grey eyes move to one side |
| SH03-C | GAUNTLET | gauntlet, upper | Close detail, 85mm. The gauntleted left forearm is held across a man's body while his bare right hand pulls the flap of his long navy-blue leather coat over it. Amber light glows from under the leather edge. Wet dark brick behind. No head | The bare hand draws the coat flap over the gauntlet and the amber glow dims until it is almost hidden |
| SH03-D | KAELEN | face, upper | Tight close-up in three-quarter view turned to the right, 85mm, against wet dark brick. Fine drops of sweat and mist on his cheek and trimmed beard, blue-grey eyes looking out of the picture to the right, lips closed. Space above his hair. Cyan fog light on his face, no amber light | His chest rises, his throat moves as he swallows, and his jaw tightens. A drop runs down his cheek. His blue-grey eyes stay open |
| SH04-A | SCOUTS | street | Wide shot, 35mm, from inside a dark alley looking out at the wet lantern street from image 1. Exactly three scouts cross the bright foggy opening one behind the other, moving from left to right, small, well apart | The three figures glide slowly past from left to right, evenly spaced. Fog drifts around them |
| SH04-B | none | street | Low detail, 85mm. One heavy blackened iron boot under the ragged hem of an ash-grey cloak stands in a shallow puddle on wet cobblestones, white steam bursting up around the iron. Only one boot and the hem are visible | The iron boot presses into the puddle and the water boils into white steam around it |
| SH04-C | none | mirror, scouts | Over-the-shoulder shot, 50mm. In the dark left foreground, out of focus, the back of the brown-haired man's head and his brown leather shoulder armour from image 1. Beyond him, in the bright foggy street, the three hooded ash-grey silhouettes from image 2, small and well apart | The three distant figures move slowly to the right. The man in front leans back a little and his shoulders rise and fall with his breath |
| SH04-D | none | face | Extreme close-up, 85mm, filling the frame: the blue-grey eyes and heavy brows of the man from image 1, very faint healed scratches on his forehead, mist on his skin, deep shadow around, cyan light in his eyes. Only the eyes and brows are visible | His blue-grey eyes move slowly from left to right, following something. The skin around his eyes tightens and his brows draw together |
| SH04-E | none | street | Wide shot, 35mm, from inside the dark alley looking out at the empty wet lantern street from image 1. White steam hangs over three puddles. Nobody present | The steam thins and drifts away. Nothing else moves |
| SH05-A | none | street | Low detail, 85mm. The toe of a worn brown leather boot on wet stone, a small round pebble just beside it at the edge of a stone step. Dark, a thin line of amber lantern light on the stone. No hands | The pebble rolls off the edge of the step |
| SH05-B | none | street | Low detail, 85mm. A shallow dark puddle on cobblestones reflecting one amber lantern, a small pebble at its centre, thin rings spreading around it. Nobody present | The rings spread slowly outward across the puddle |
| SH05-C | SCOUTS | scouts | Medium shot, 50mm. One scout alone, seen from the waist up, turned toward the camera, the hood completely black inside, steam around its shoulders, bright cyan fog behind it. No other figures | The hood turns sharply toward us and the figure leans forward. Its ragged cloak keeps swaying and steam curls around it |
| SH05-D | KAELEN | face, upper | Close-up, 85mm, against wet dark brick, space above his hair. He faces the camera, head level, brows lowered, jaw set, blue-grey eyes hard, lips closed. Cyan light from the side, faint amber light from below | His jaw tightens, his brows lower and he breathes in through his nose, his shoulders rising. His blue-grey eyes stay on us |
| SH05-E | SCOUTS | scouts, street | Wide shot, 35mm, from inside the alcove. Exactly three scouts stand in the foggy street facing us, well apart, black hoods, ash-grey cloaks to the ground, steam at their feet | The three figures take one slow step toward us |
| SH06-A | GAUNTLET | gauntlet, street | Detail, 50mm. The gauntleted left hand presses flat, palm down, on a rusted iron drainage grate set in wet cobblestones. Bright amber light glows between the iron bars and in the crystals. Thin steam | The metal fingers press down and spread, the forearm tenses and shakes. The amber light in the crystals and under the grate grows very bright |
| SH06-B | none | street | Wide low-angle shot, 24mm, on wet cobblestones. A rusted iron drainage grate is thrown up out of the ground by a burst of bright amber light, a fountain of orange sparks and white steam, amber light on the stone walls. Nobody visible | Amber light and sparks burst upward and the grate flies out of the picture. The sparks fall |
| SH06-C | SCOUTS | scouts | Medium shot, 50mm. Two scouts lit hard from below by bright amber light, their cloaked arms raised in front of their black hoods, orange sparks between us and them, fog glowing amber behind | They stagger half a step back behind their raised arms. Sparks fall |
| SH06-D | none | mirror, street | Medium shot from directly behind, 35mm. The man in the navy-blue leather coat with brown shoulder armour from image 1 runs away from us down the wet lantern street, orange sparks falling around him, glowing amber smoke at the sides. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left down to the satchel at the right. Seen from behind, no face. His whole head is in the picture | He runs straight away from us. The camera follows. Sparks fall |
| SH07-A | none | mirror | Wide low-angle shot, 24mm, at the bottom of a spiral stone staircase that climbs around the inside of a round open stone tower, wet steps, two hanging lanterns, cyan fog above. The man in the navy-blue leather coat from image 1 runs up the steps away from us, small in the picture. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left down to the satchel at the right. Seen from behind, no face | He runs up the curving steps away from us. The camera is steady |
| SH07-B | none | stair | Low detail, 35mm. Two worn brown leather boots and the hem of a navy-blue leather coat on the wet curved stone steps from image 1, water drops in the air. Only the boots and the hem are visible | The boots run up two steps and splash water |
| SH07-C | SCOUTS | stair, scouts | Wide high-angle shot, 24mm, looking down the middle of the round tower with the spiral stone steps from image 1. Far below, exactly two dark hooded scouts from image 2 climb the steps, small, steam behind them | The two dark figures climb steadily up the steps. Steam rises behind them |
| SH07-D | NYX-7 | nyx_head, nyx_body, stair | Medium shot, 50mm. The raven dives from upper right to lower left with both wings swept back, black-iron feathers, brass wing joints, violet eye glowing. The whole bird is inside the picture. Behind it the round stone tower from image 3, blurred | It dives down to the left in one smooth line, its wings held back |
| SH07-E | none | nyx_body, scouts | Close-up, 85mm. The spread black-iron wing of the mechanical raven from image 1, with sharp metal feathers and brass joints, cuts across the ash-grey hood of the scout from image 2. The cloth is torn, grey ash falls from the tear, orange sparks. The inside of the hood is completely black. No face, no blood | The metal wing sweeps past the hood once. Ash and torn cloth fall |
| SH07-F | SCOUTS | scouts, stair | Medium shot, 35mm. One scout leans far back on wet stone steps, its hood torn at one side and black inside, ash falling from the tear, thick cyan fog behind it. No other figures | The figure sways backward and sinks into the fog |
| SH08-A | none | mirror | Extreme wide shot, 24mm. A towering double door of dark stone set into a sheer black cliff, its surface covered with thin inlaid silver lines, a round carved lock shaped like a crystal prism at chest height in the middle. The man from image 1 in his navy-blue leather coat stands before it, very small, seen from behind. Cyan fog, two last amber lanterns at the sides, wet stone ground. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left down to the satchel at the right. Seen from behind, no face | Fog drifts across the door. The small man runs the last steps toward it |
| SH08-B | none | door | Detail, 85mm. The round carved prism lock of the silver-inlaid stone door from image 1: a clear faceted crystal prism in a ring of carved dark stone, thin silver lines running out from it, water drops on the stone. No hands | A faint light wakes inside the crystal prism |
| SH08-C | GAUNTLET | gauntlet, lock | Close-up, 50mm. The gauntleted left hand presses flat, palm down, on the round carved crystal lock in dark stone from image 2, amber light from the crystals spilling between the fingers onto the silver lines | The metal fingers press harder and turn slightly on the lock. Amber light spreads from under the hand into the silver lines |
| SH08-D | none | door | Wide shot, 24mm. The towering silver-inlaid stone door from image 1, its silver lines glowing bright silver-white, the two halves standing a little apart with cold pale light in the gap. Nobody visible | The light runs outward along the silver lines and the two halves open slowly |
| SH08-E | none | mirror, door | Medium shot from directly behind, 35mm. The man in the navy-blue leather coat from image 1 leaps through the narrow bright gap between the two halves of the silver-inlaid stone door from image 2. Copy the left and right sides exactly from image 1: the golden-brass gauntlet is only on the arm at the left of the picture, the arm at the right has only a plain dark brown leather bracer, and the strap runs from the shoulder at the left down to the satchel at the right. Seen from behind, no face. The mechanical raven, small, flies through the gap above him | He goes through the gap into the light. The raven follows him |
| SH08-F | none | door | Medium shot, 50mm, from inside, looking out through a narrow vertical gap between two thick dark stone door edges with thin silver lines. Outside, cyan fog. A long blackened iron spear flies through the fog straight at the gap, seen a little from the side. Nobody visible | The two stone edges move closer together. The spear flies toward the gap |
| SH08-G | none | door | Close-up, 85mm. The blackened iron head and shaft of a spear stand buried in the closed seam between two halves of the dark stone door from image 1, cracks around it, stone dust, silver lines fading. Nobody visible | The spear shaft trembles, then is still. Stone dust falls |
