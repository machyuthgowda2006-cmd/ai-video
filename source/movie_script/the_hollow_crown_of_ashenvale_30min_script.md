# THE HOLLOW CROWN OF ASHENVALE
**30-Minute Cinematic Fantasy Thriller — Full Production Script & Blender 3D Bible**

| Field | Production Specification |
| :--- | :--- |
| **Title** | The Hollow Crown of Ashenvale |
| **Genre** | Dark Fantasy Thriller / Mystery |
| **Target Runtime** | 30 Minutes (30:00 at 24 fps — 43,200 frames) |
| **Aspect Ratio** | 2.39:1 Cinemascope (3840 × 1606) |
| **3D Pipeline** | TRELLIS.2 (Image-to-3D `.glb`) → Blender 4.x (Cycles / EEVEE Next, AgX Color Management) |
| **Core Visual Palette** | Deep Slate Blue, Ash Charcoal, Molten Amber, Pale Ice Prism, Emerald Rune Glow |

---

## Cast & TRELLIS.2 3D Asset Bible

Every character and hero prop below corresponds to the clean studio reference renders provided in chat for direct **TRELLIS.2** image-to-3D conversion.

| Asset Name | Role | Visual Signature & Blender Shader Notes |
| :--- | :--- | :--- |
| **Kaelen Voss** | Protagonist — Ashen Cartographer | Indigo leather coat, map satchel, brass-and-amber crystal gauntlet. Add an **Emission** mask (`Strength: 8.0`, Hex `#FF9B26`) on the gauntlet crystals. |
| **Vaelith, The Glass Oracle** | Enigmatic Seer & Former Betrayer | Layered ivory/silver robes, cracked porcelain-gold mask, crystal prism staff. Use **Subsurface Scattering** on porcelain mask and **Glass BSDF + Emission** (`#9EE6FF`) on staff prism. |
| **Thornback** | Ancient Basalt & Oak Forest Guardian | 9-foot stone/wood golem with moss, antlers, and emerald chest runes. Animate **Emission** (`#2EFF88`) driven by a slow Sine wave driver for breathing runes. |
| **Lord Malrik, The Cinder King** | Antagonist — Dark Monarch | Jagged blackened-iron gothic armor, fractured obsidian crown, crimson cape, greatsword. Add **Noise-driven Emission** (`#FF4500`) inside armor seam crevices + GPU ember particles. |
| **Nyx-7** | Clockwork Raven Automaton / Spy | Brass gears, obsidian blade-feathers, violet lens eyes. Parent wing segments to rigid-body/mechanical bones; set eye lens **Emission** (`#B34DFF`). |
| **The Eclipse Reliquary** | Central MacGuffin / Artifact | Floating obsidian-and-gold astrolabe cage with glowing eclipse core. Animate concentric rings rotating on X/Y/Z axes with opposing drivers. |

---

## Global Blender Cinematic Settings

- **Render Engine:** Cycles (GPU Compute, 128–256 samples + OpenImageDenoise) for hero close-ups; EEVEE Next with Raytracing enabled for fast previz/atmospheric wide shots.
- **Color Management:** View Transform = **AgX**, Look = **AgX - Punchy**, Exposure = `0.0` to `-0.3` for dark thriller contrast.
- **Atmosphere:** World Volume Scatter (`Density: 0.008–0.02`, `Anisotropy: 0.65`) or local bounded Fog Cubes around environments to keep render times fast.
- **Lens Grammar:** 24mm wide anamorphic for scale and dread; 50mm for character blocking; 85mm f/1.8 shallow depth-of-field for thriller tension and dialogue.

---

# ACT I: THE BROKEN MERIDIAN (00:00 – 07:30)

## SCENE 1: THE ASHFALL OBSERVATORY (00:00 – 02:30)
**Location:** Interior — Ruined Circular Stone Observatory atop a jagged cliff. Ash drifts through a shattered dome ceiling.  
**Characters:** Kaelen Voss, Nyx-7.  
**Blender Lighting:** Cold moonlit steel-blue key light (`6500K`) pouring through the broken dome; warm practical candlelight and Kaelen's amber gauntlet (`2400K`) creating stark warm-vs-cool contrast. Volumetric god-rays through drifting ash particles.

### 00:00 – 00:45 | COLD OPEN: THE BLACK SUN
**CAMERA:** Extreme wide crane shot (24mm) descending through falling gray ash toward the observatory dome. Above the clouds, a silver moon slowly slides across a pale winter sun.  
**SFX:** Low sub-bass rumble (38 Hz). Distant metallic creaking of an ancient brass orrery. Wind howling through stone arches.  

**ACTION:**  
Cut to **EXTREME CLOSE-UP (85mm, f/1.8)**: A gloved hand unrolls a scorched vellum map across a stone drafting table. Dust scatters in slow motion. The brass-and-amber gauntlet on **KAELEN VOSS's** left forearm hums softly—its amber crystals pulsing like a heartbeat.  

**KAELEN (V.O.)** *(hushed, dry)*  
Every kingdom thinks the sky belongs to its kings. Until the sky closes.

### 00:45 – 01:40 | THE CLOCKWORK MESSENGER
**CAMERA:** Slow dolly-in (50mm) behind Kaelen's shoulder as he aligns a brass compass over a burned hole in the map. Suddenly, the shadow of wings sweeps across the parchment.  
**SFX:** Sharp mechanical *whir-click* of interlocking gears. Claws scraping basalt stone.  

**ACTION:**  
**NYX-7** drops onto the drafting table edge, folding its obsidian metal feathers with razor precision. Its violet glass eyes dilate with an audible shutter click. Clutched in its brass talons is a black wax cylinder sealed with a fractured crown.

**KAELEN** *(without looking up, hand hovering near his belt)*  
You're three days late, bird. And you smell like furnace ash.

**ACTION:**  
Nyx-7 tilts its head 45 degrees. A distorted, metallic whisper plays from a tiny speaker grille inside its brass ribcage—**VAELITH'S** voice, fractured by static.

**VAELITH (THROUGH NYX-7)**  
*"The Cinder King has crossed the Salt Ridge. If the meridian aligns before you reach the Glass Sanctum, the Reliquary wakes. Bring the gauntlet. Trust no shadow."*

### 01:40 – 02:30 | THE CIPHER IGNITES
**CAMERA:** Overhead top-down shot (35mm) rotating slowly.  
**ACTION:**  
Kaelen snaps the wax seal. Inside is a shard of translucent silver glass. The moment he touches it with his amber gauntlet, golden ley-lines ignite across his torn map—revealing a hidden route beneath the Sunken City of Verath.  
**VFX (Blender):** Animated shader mask revealing glowing emissive gold lines across the map texture; subtle heat-distortion shimmer.  

**SFX:** A sudden distant horn—deep, brassy, terrifying—echoes across the valley.  
**ACTION:**  
Kaelen rushes to the broken archway. Far across the fog-choked canyon, a column of burning crimson embers marches along the ridge. **LORD MALRIK'S** vanguard.  
Nyx-7's violet lens zooms in—and for a single frame, its iris flashes molten orange before snapping back to violet. Kaelen doesn't notice.

**KAELEN** *(snatching his satchel)*  
We leave now.

**CUT TO BLACK — TITLE CARD: *THE HOLLOW CROWN OF ASHENVALE*** *(02:25 – 02:30)*

---

## SCENE 2: THE MARKET OF WHISPERING LANTERNS (02:30 – 05:00)
**Location:** Exterior — Sunken City of Verath. Narrow rain-slicked cobblestone alleys, hanging paper-and-iron lanterns, steam rising from drainage grates.  
**Characters:** Kaelen Voss, Nyx-7, shadowy silhouettes of Malrik's Ash-Scouts.  
**Blender Lighting:** Moody noir wet-street reflections (low roughness `0.15` on cobblestone puddles). Alternating pools of warm amber lantern light and deep cyan fog shadows.

### 02:30 – 03:45 | STALKED THROUGH THE FOG
**CAMERA:** Handheld tracking shot (35mm) following Kaelen weaving through shuttered stalls. Shallow focus keeps the background ominously blurred.  
**SFX:** Boots splashing on wet stone. Distant iron chains dragging. Whispering wind through empty hanging lanterns.  

**ACTION:**  
The streets are eerily abandoned. Doors slam shut as Kaelen passes. Overhead, Nyx-7 glides silently from gargoyle to gargoyle, tracking movement.  
Nyx-7 lets out a sharp, mechanical *screech-click*—warning.  
Kaelen ducks into an alcove beneath a stone staircase. He presses his back against the wet brick and covers his glowing amber gauntlet with his indigo coat flap.

**CAMERA:** Tight profile close-up (85mm) on Kaelen's face. Sweat and mist cling to his stubble.  
**ACTION:**  
Three tall, ash-cloaked silhouettes glide past the alley mouth. Where their iron boots touch puddles, the water **hisses into steam**.  
**VFX (Blender):** Quick smoke simulation puffing from boot-contact points on wet planes.

### 03:45 – 05:00 | THE CHASE TO THE SANCTUM GATE
**ACTION:**  
A loose pebble rolls from Kaelen's boot. The nearest scout freezes, head snapping toward the alcove.  
Kaelen doesn't wait—he slams his amber gauntlet against a rusted drainage grate. A pulse of kinetic amber light blasts the grate open and blinds the scouts in a flare of sparks.  
**CAMERA:** Fast whip-pan and low-angle chase cam (24mm) as Kaelen sprints up a spiral stone stairwell while Nyx-7 dives down, slashing a scout's hood with its metal wing-feathers.  
Kaelen reaches a towering silver-inlaid door set into the cliff face, slams his glowing palm against the carved prism lock, and dives inside just as a blackened spear embeds itself in the closing stone.

---

## SCENE 3: THE GLASS SANCTUM (05:00 – 07:30)
**Location:** Interior — Vast circular hall of frosted obsidian and hanging glass mirrors suspended on silver chains. A shallow pool of black water covers the floor.  
**Characters:** Kaelen Voss, Vaelith (The Glass Oracle), Nyx-7.  
**Blender Lighting:** Ethereal top-down pale-blue skylight (`8000K`) reflecting off the mirror-like black water floor (`Roughness: 0.02`). Vaelith's prism staff casts caustic light ripples across the walls.

### 05:00 – 06:10 | MEETING THE ORACLE
**CAMERA:** Symmetrical wide shot (24mm), Kubrick-style one-point perspective. Kaelen stands small in the foreground; at the far end of the mirror-pool stands **VAELITH**, motionless, her cracked porcelain mask catching the cold blue light.  
**SFX:** Every footstep ripples softly in the water. Gentle glass wind-chimes vibrating in disharmony.

**VAELITH** *(calm, resonant, slightly echoing)*  
You brought smoke into my house, Cartographer. And you still wear the gauntlet like a shield instead of a lockpick.

**KAELEN** *(stepping into the water, tense)*  
You sent the clockwork crow. You said Malrik is moving on the Reliquary. Tell me where the vault is, and I'll bury it before the eclipse peaks.

**CAMERA:** Slow orbit shot (50mm) circling Vaelith. Close-up on the gold-filled cracks across her porcelain eye-mask.

**VAELITH**  
You cannot bury what is already awake. Look at your wrist.

**ACTION:**  
Kaelen looks down. The amber crystals inside his gauntlet are no longer steady—they are **pulsing faster**, pulling magnetically toward the north wall of the Sanctum.

### 06:10 – 07:30 | THE THRILLER REVEAL
**ACTION:**  
Vaelith taps her twisted silver staff on the black water. A concentric ripple of pale blue light spreads across the pool, projecting a translucent 3D holographic map of Ashenvale into the air.  
**VFX (Blender):** Wireframe + glowing volumetric projection of a jagged mountain spire and an underground cathedral.

**VAELITH**  
Three hundred years ago, the Eclipse Reliquary was split into two halves to keep the Cinder King chained in ash. The **Cage** lies in the Sunken Vault beyond the Hollow Grove. The **Core**—the living spark—was forged into a brass gauntlet and lost to the cartographers' guild.

**KAELEN** *(realization hitting hard)*  
My father didn't find this gauntlet. He was hiding it.

**VAELITH**  
And Malrik can feel it calling home. By midnight, the eclipse reaches totality. If Malrik claims your gauntlet and unites it with the Reliquary, the sun does not return.

**CAMERA:** Tight two-shot (85mm). Kaelen eyes the hairline crack on Vaelith's mask suspiciously.

**KAELEN**  
Why didn't you destroy it yourself?

**VAELITH** *(a beat too long—subtle micro-hesitation)*  
Because the Guardian of the Grove will not let *me* pass. Come. The Petrified Causeway is the only road left.

---

# ACT II: THE ROOT-BOUND LABYRINTH (07:30 – 16:00)

## SCENE 4: THE PETRIFIED CAUSEWAY (07:30 – 10:00)
**Location:** Exterior — A razor-thin ancient stone bridge suspended over a bottomless chasm swirling with rising orange embers and black ash clouds.  
**Characters:** Kaelen Voss, Vaelith, Nyx-7.  
**Blender Lighting:** Dramatic under-lighting from the glowing lava/ember abyss below (`1800K` orange uplight) contrasting with a freezing slate-blue eclipse sky above. Heavy wind-blown volumetric dust.

### 07:30 – 08:50 | CROSSING THE ABYSS
**CAMERA:** Dizzying high-angle drone-style shot (24mm) looking straight down past Kaelen and Vaelith onto the crumbling narrow bridge.  
**SFX:** Roaring updraft wind. Stones tumbling into the void without ever hitting bottom.

**ACTION:**  
Kaelen leads, testing cracked flagstones. Vaelith glides behind him with eerie grace, her ivory hem barely brushing the soot. Nyx-7 perches on Kaelen's shoulder, gears whirring nervously against the gale.

**KAELEN** *(shouting over the wind)*  
How did you know my father's guild had the gauntlet?

**VAELITH**  
I see fractures, Kaelen. In glass. In kingdoms. In bloodlines.

### 08:50 – 10:00 | THE ASH-STORM PATROL
**SFX:** A deafening *crack* of thunder—not lightning, but a wave of burning cinders rolling across the chasm like an avalanche.  
**CAMERA:** Rapid Dutch-angle close-ups (35mm).  

**ACTION:**  
High above the canyon rim, a silhouette appears against the half-eclipsed sun: **LORD MALRIK**, standing motionless on a rocky crag, his crimson cape whipping violently, embers streaming off his blackened armor.  
Vaelith grabs Kaelen's arm and pulls him flat beneath a broken stone parapet. She slams her prism staff into the bridge, raising a shimmering, translucent **ice-blue refraction veil** over them.  
**VFX (Blender):** Glass shader dome with animated fresnel distortion hiding them from view.

**CAMERA:** Extreme close-up on Nyx-7's brass chest. While Kaelen and Vaelith hold their breath, a tiny **violet-to-crimson pulse** leaks silently from Nyx-7's gears, drifting upward into the wind like a signal flare.  
Malrik's burning orange visor tilts slightly downward—as if listening—before turning away into the storm.  
Kaelen exhales shakily. They sprint the last fifty yards into the towering gnarled archway of the **Hollow Grove**.

---

## SCENE 5: THE HOLLOW GROVE (10:00 – 13:00)
**Location:** Exterior — A cathedral-like forest of petrified silver-barked giant trees and glowing emerald moss. Roots form natural gothic arches.  
**Characters:** Kaelen Voss, Vaelith, Thornback, Nyx-7.  
**Blender Lighting:** Deep mossy forest greens and soft shafts of silver-white eclipse light cutting through dense canopy fog. Bioluminescent emerald bounce light from moss and runes.

### 10:00 – 11:15 | AWAKENING THE GUARDIAN
**CAMERA:** Slow Steadicam push-in (35mm) through hanging vines. Every bird and insect is dead silent.  
**SFX:** A deep, tectonic *groan*—like a mountain shifting in its sleep. Falling gravel. Cracking timber.

**ACTION:**  
What looked like a mossy boulder blocking the vault staircase begins to **stand up**.  
Stone plates grind together. Roots coil like muscles. Asymmetric wooden antlers scrape the lower branches. **THORNBACK** rises to its full nine-foot height, glowing **emerald runes** igniting across its basalt chest one by one.

**CAMERA:** Low-angle hero shot (24mm) emphasizing Thornback's massive scale against Kaelen.  
**SFX:** Sub-bass resonance whenever Thornback steps. Its voice sounds like grinding tectonic plates mixed with creaking ancient oak.

**THORNBACK**  
*The stone remembers your step, Glass-Weaver. You swore never to return to the root-gate.*

**KAELEN** *(whipping his head toward Vaelith)*  
Wait—he knows you? You said he wouldn't let you pass because you're an Oracle!

### 11:15 – 13:00 | THE TRIAL OF TRUTH
**CAMERA:** Tense triangular blocking (50mm over-the-shoulder cuts between Kaelen, Vaelith, and Thornback).  

**THORNBACK** *(extending a massive stone hand toward Vaelith)*  
*She is no mere seer. She is the Architect who forged the Cinder King's crown.*

**ACTION:**  
Kaelen steps back, raising his glowing amber gauntlet defensively between himself and Vaelith. Nyx-7 flutters nervously onto a branch above.

**KAELEN**  
Start talking, Vaelith. Now.

**VAELITH** *(voice losing its calm, raw emotion cracking through)*  
Yes! I built Malrik's crown to save Ashenvale from the winter famine! When I saw what the eclipse fire turned him into, I shattered the Reliquary and hid the Core with your father's guild! That's why my face is hidden behind porcelain—because Malrik burned my eyes for betraying him!

**ACTION:**  
Silence hangs in the grove. Thornback lowers its massive stone face inches from Kaelen's glowing gauntlet. Emerald light reflects off Kaelen's eyes.

**THORNBACK**  
*Her blood carries guilt... but her words carry no lie. Yet a second shadow walks with you, mortal. Something made of brass and deceit.*

**ACTION:**  
Before Kaelen can turn to look at Nyx-7, the ground violently **shudders**—a distant shockwave of molten orange light flashes behind the trees. Malrik's army has breached the Causeway.  
Thornback slams both fists into the earth, parting the giant knotted roots to reveal the descending stone steps of the **Sunken Vault**.

**THORNBACK**  
*Go. Take the Cage before the Cinder King drinks the sun. I will hold the roots.*

---

## SCENE 6: THE SUNKEN VAULT OF MIRRORS (13:00 – 16:00)
**Location:** Interior — A cavernous underground cathedral half-submerged in still obsidian water. At the center, suspended by four ancient bronze chains over a stone dais, floats **THE ECLIPSE RELIQUARY**.  
**Characters:** Kaelen Voss, Vaelith, Nyx-7.  
**Blender Lighting:** Dramatic centerpiece rim-lighting from the floating Reliquary's swirling amber-and-violet core. Dark cavernous pillars fading into deep blue-black void.

### 13:00 – 14:30 | APPROACHING THE RELIQUARY
**CAMERA:** Sweeping 180-degree orbital crane shot (35mm) around the suspended astrolabe cage of **THE ECLIPSE RELIQUARY**.  
**SFX:** Harmonic crystalline humming—hypnotic, slightly unsettling, rising in pitch as Kaelen approaches.

**ACTION:**  
Kaelen wades onto the dry central dais. The amber crystals on his gauntlet strain violently, sparks arcing across the air toward the empty socket inside the Reliquary's spinning gold rings.  
Vaelith stands at the base of the steps, her prism staff glowing brightly as she chants a containment ward.

**KAELEN**  
If I lock the gauntlet into the Reliquary, does it destroy it—or seal it?

**VAELITH**  
Neither! It transfers the eclipse charge into my prism so I can disperse it before totality! Hurry—the alignment is less than twelve minutes away!

### 14:30 – 16:00 | THE MIDPOINT TWIST: THE SPY UNMASKED
**CAMERA:** Rack focus (85mm) from Kaelen's hand reaching for the Reliquary to **Nyx-7** perched on a bronze chain directly above him.  
**ACTION:**  
Kaelen's eyes catch a reflection in the still water at his feet: Nyx-7's brass chest has split open, revealing a **glowing crimson ember-stone** nested inside its gears—the exact same molten orange as Lord Malrik's armor.

**KAELEN** *(freezing inches from the Reliquary)*  
Nyx... wait. That's not an alchemical battery.

**SFX:** A harsh metallic screech. Nyx-7's violet lenses snap completely **blood-orange**.  
**ACTION:**  
The clockwork raven's speaker crackles—not with Vaelith's voice, but with the cold, resonant bass of **LORD MALRIK**.

**MALRIK (THROUGH NYX-7)**  
*"Thank you for opening the roots, Cartographer. And thank you, Vaelith, for leading my key right to the altar."*

**ACTION:**  
Nyx-7 fires a concentrated lance of violet-orange energy from its chest, severing one of the massive bronze chains!  
The ceiling of the Sunken Vault **explodes inward** in a rain of shattered basalt and swirling fire.

---

# ACT III: THE CINDER KING'S RECKONING (16:00 – 24:00)

## SCENE 7: AMBUSH IN THE MIRROR HALL (16:00 – 18:30)
**Location:** Interior — The Sunken Vault, now raining ash, rubble, and molten sparks.  
**Characters:** Kaelen Voss, Vaelith, Thornback, Lord Malrik, Nyx-7.  
**Blender Lighting:** High-contrast action lighting—blinding molten orange explosions and firelight slicing through thick volumetric smoke clouds.

### 16:00 – 17:15 | THE DESCENT OF THE CINDER KING
**CAMERA:** Slow-motion (60 fps conformed to 24 fps) low-angle shot (35mm).  
**ACTION:**  
Through the shattered vault dome, **LORD MALRIK** drops thirty feet onto the flooded marble floor. The impact sends a ring of boiling steam and shattered stone outward. He rises slowly, his jagged blackened-iron armor glowing like cooling magma, his greatsword humming with searing heat.

**MALRIK** *(voice deep, echoing like steel dragged over coal)*  
Give me the gauntlet, boy. And I will let you keep the arm.

**ACTION:**  
Vaelith steps in front of Kaelen, swinging her silver staff. A wall of jagged crystalline ice erupts from the flooded floor—Malrik cleaves straight through it with one effortless backhand swing of his greatsword, showering the chamber in sparkling shards.

### 17:15 – 18:30 | STONE AGAINST IRON
**SFX:** An earth-shaking roar of splintering oak and grinding stone.  
**ACTION:**  
Just as Malrik's greatsword descends toward Vaelith, **THORNBACK** crashes through the vault archway and catches the molten blade bare-handed between its massive basalt palms!  
**CAMERA:** Kinetic handheld close-ups (24mm) with subtle camera shake.  
**VFX (Blender):** Sparks and burning moss erupting where Malrik's superheated blade bites into Thornback's stone fists.

**THORNBACK**  
*Take the Reliquary to the Spire! Break it in the eclipse light! Go!*

**ACTION:**  
Kaelen grabs the floating Eclipse Reliquary—the bronze chains snap free—and hooks it onto his belt beside his humming gauntlet. He pulls Vaelith up and sprints toward the spiral escape stairs behind the altar as Thornback hurls Malrik across the flooded hall into a collapsing stone pillar.

---

## SCENE 8: THE FRACTURED TRUTH (18:30 – 21:00)
**Location:** Interior/Exterior — A crumbling stone stairwell and wind-swept balcony halfway up the Spire of the Eclipse.  
**Characters:** Kaelen Voss, Vaelith, Nyx-7 (damaged).  
**Blender Lighting:** High-altitude twilight; the eclipse is now 85% total. An eerie deep violet-indigo sky with a razor-thin ring of blinding silver corona light.

### 18:30 – 19:50 | CONFRONTATION ON THE BALCONY
**CAMERA:** Tight claustrophobic two-shot (85mm, f/1.8) against the wind-whipped stone railing.  
**ACTION:**  
Kaelen slams the heavy iron stairwell door shut and jams a broken spear through the handles. He turns on Vaelith, breathing hard, holding the glowing Reliquary away from her.

**KAELEN**  
Malrik called you by name! And that mechanical bird you sent me had his ember-stone wired straight into its chest!

**VAELITH** *(collapsing to one knee, clutching her cracked mask)*  
I didn't know! Nyx was my familiar—Malrik must have captured and rewired it after I fled the citadel!

**KAELEN**  
And what about the Reliquary?! Thornback said *break it in the eclipse light*—you told me to transfer its power into your staff! Which one is it, Vaelith?!

### 19:50 – 21:00 | UNMASKING THE ORACLE
**CAMERA:** Slow, intimate push-in (85mm) on Vaelith's hands rising to her face.  
**SFX:** Wind drops to a haunting whisper. Solo cello enters on a sustained minor note.

**ACTION:**  
Vaelith unclasps the cracked white porcelain mask and lets it fall to the stone. Beneath it, pale silver-white scar lines radiate from her eyes—blinded by arcane fire, shimmering faintly like cracked glass.

**VAELITH** *(quiet, devastated)*  
If you shatter the Reliquary during totality, the backlash will kill whoever holds the gauntlet. I couldn't ask your father to die for my mistake... and I couldn't ask you. I thought if I absorbed it into my staff, I could carry the curse instead.

**ACTION:**  
Kaelen stares at her—the anger draining into grim resolve.  
Suddenly, a metallic *clatter* echoes from the parapet. **NYX-7** tumbles onto the stone, one obsidian wing bent and sparking. Its eye flickers violently between **corrupted orange** and **original violet** as its gears grind against Malrik's control signal.

**NYX-7** *(glitching, mechanical voice)*  
*Pro—protocol... corrupted... Mistress... Malrik... ascending...*

**ACTION:**  
With a violent shudder, Nyx-7 drives its own brass claw into its chest cavity and **rips out the glowing crimson ember-stone**, tossing it off the cliff into the abyss. Its lens stabilizes—pure, dim violet.

---

## SCENE 9: THE COLLAPSE OF THE CAUSEWAY (21:00 – 24:00)
**Location:** Exterior — The upper crumbling stone bridge connecting the Vault Tower to the Spire of the Eclipse.  
**Characters:** Kaelen Voss, Vaelith, Thornback, Lord Malrik, Nyx-7.  
**Blender Lighting:** Nearly pitch-black totality approaching; primary illumination comes from emerald runes, amber gauntlet glow, and Malrik's blazing fire-trails.

### 21:00 – 22:45 | THORNBACK'S LAST STAND
**CAMERA:** Dramatic wide crane shot (24mm) as the lower vault tower erupts in a geyser of orange ash.  
**ACTION:**  
Thornback climbs onto the upper arch, one stone shoulder sheared off, glowing emerald sap leaking from its cracks. Behind it, Lord Malrik marches relentlessly up the crumbling steps, his armor burning white-hot along the seams.

**MALRIK**  
You are relics of mud and timber, Guardian. The age of ash has already begun!

**ACTION:**  
Malrik drives his greatsword into the bridge's central keystone. A fissure of molten fire tears across the stone—the entire archway begins to collapse!  
Thornback plants its feet across the widening chasm, bracing the falling stone lintel with its massive arms and antlers. Its emerald runes flare to blinding intensity.

**THORNBACK** *(roaring over the crumbling stone)*  
*Run, Cartographer! Finish the map!*

### 22:45 – 24:00 | THE LEAP TO THE SPIRE
**CAMERA:** Fast tracking shot (35mm) alongside Kaelen and Vaelith sprinting across the tilting flagstones.  
**ACTION:**  
Kaelen leaps the final gap onto the Spire's obsidian ledge and hauls Vaelith up. Behind them, Malrik vaults off Thornback's collapsing shoulder—his cape flaring like burning wings—landing heavily on the Spire's lower ring.  
With a final, sorrowful pulse of emerald light, Thornback's stone fingers slip. The ancient guardian plunges into the mist-filled gorge below, pulling the ruined bridge down with it.  
**SFX:** Complete audio drop—only a high, ringing tinnitus tone and Kaelen's ragged breathing.

---

# ACT IV: THE HOLLOW CROWN (24:00 – 28:30)

## SCENE 10: THE SPIRE OF THE ECLIPSE (24:00 – 26:30)
**Location:** Exterior — The summit of the Spire. A circular obsidian ritual platform ringed by broken monoliths, floating above a sea of clouds directly beneath the **Total Eclipse**.  
**Characters:** Kaelen Voss, Vaelith, Lord Malrik, Nyx-7.  
**Blender Lighting:** Iconic eclipse lighting—a blinding silver-white ring in a pitch-black sky casting crisp rim-lights around every silhouette. Swirling ash particles catch the rim light like silver snow.

### 24:00 – 25:20 | THE FINAL STANDOFF
**CAMERA:** Wide heroic silhouette shot (24mm) with the giant black sun centered directly behind the circular obsidian altar.  
**SFX:** Deep orchestral brass swells mixed with the crackling static of the eclipse corona.

**ACTION:**  
At the center of the platform stands the **Eclipse Altar**—a pedestal of carved obsidian waiting for the Reliquary.  
Kaelen places the Reliquary onto the pedestal. Its golden rings spin faster, levitating three feet into the air.  
**LORD MALRIK** steps onto the platform, greatsword dragging sparks across the obsidian.

**MALRIK**  
Look up, Cartographer. Totality. Give me the Core, and I will remake this dying world in fire that never fades.

**KAELEN** *(stepping between Malrik and the altar)*  
A world of ash isn't a kingdom, Malrik. It's a grave.

### 25:20 – 26:30 | DUEL UNDER THE BLACK SUN
**CAMERA:** Dynamic sweeping orbit and tight kinetic cuts (35mm & 85mm).  
**ACTION:**  
Malrik charges with terrifying speed. Kaelen can't match his strength—he uses agility and his amber gauntlet to deflect a crushing blow, sending a shockwave of amber-and-orange sparks across the platform.  
Vaelith channels the last of her magic through her prism staff, binding Malrik's ankles in crystalline ice—Malrik shatters it and sends Vaelith sliding across the stone with a brutal shockwave.  
Malrik pins Kaelen to the obsidian floor, his armored boot pressing down on Kaelen's chest, reaching for Kaelen's glowing left gauntlet.

**MALRIK**  
Your father couldn't hold it. Neither can you.

**ACTION:**  
From above, a streak of brass and obsidian dives straight down—**NYX-7**! Using its last remaining power, the clockwork raven slams talon-first into Malrik's burning visor, unleashing a blinding flash of violet arc-electricity from its fractured core!  
**VFX (Blender):** Electric violet arc lightning dancing across Malrik's blackened iron helmet.  
Malrik staggers backward, roaring, slashing Nyx-7 aside—the brave automaton crashes smoking against a monolith.

---

## SCENE 11: THE CHOICE OF ASH OR LIGHT (26:30 – 28:30)
**Location:** Exterior — The Spire of the Eclipse (Peak Totality).  
**Characters:** Kaelen Voss, Vaelith, Lord Malrik.  
**Blender Lighting:** Intense blinding white-gold flare erupting from the center altar, washing out the dark shadows as the climax peaks.

### 26:30 – 27:40 | OVERLOADING THE RELIQUARY
**CAMERA:** Slow-motion push-in (50mm) on Kaelen scrambling to the Eclipse Altar as Malrik recovers and charges with his greatsword raised high.  
**ACTION:**  
Kaelen sees the spinning golden rings of the Reliquary aligning with the black sun overhead. Instead of fitting his gauntlet cleanly into the socket to *unlock* it, Kaelen **clenches his fist and drives his amber gauntlet sideways into the spinning gears**, forcing the Core and Cage into a catastrophic overload!

**VAELITH** *(screaming)*  
Kaelen, no—the backlash!

**KAELEN** *(gritting his teeth as golden lightning climbs his arm)*  
Let it burn!

### 27:40 – 28:30 | THE SHATTERING OF THE CINDER KING
**VFX (Blender):** Massive radial shockwave sphere (refraction + emissive gold/violet ring), slow-motion debris suspension, and particle disintegration of Malrik's armor.  
**SFX:** A deafening crystalline *SHATTER* followed by a colossal sub-bass detonation that sucks all sound out of the air for two full seconds.

**ACTION:**  
The Eclipse Reliquary **explodes in a sphere of pure blinding white-gold light**.  
The shockwave hits Lord Malrik mid-strike. The molten orange fire inside his armor cracks **extinguishes instantly**. His fractured obsidian crown splits in half. Without the Reliquary's eclipse curse sustaining him, Malrik's blackened plate armor collapses inward—dissolving into a swirling pillar of cold gray ash that blows away into the breaking clouds.  
Kaelen is thrown backward, his brass gauntlet shattered and dark, smoking softly—alive, protected at the last second by Vaelith's shattered prism shield.

---

# EPILOGUE: THE NEW MERIDIAN (28:30 – 30:00)

## SCENE 12: DAWN OVER ASHENVALE (28:30 – 30:00)
**Location:** Exterior — The Spire of the Eclipse & The Misty Gorge below.  
**Characters:** Kaelen Voss, Vaelith, Nyx-7, Thornback (tease).  
**Blender Lighting:** Warm golden sunrise (`3500K`) breaking past the edge of the moon. Volumetric golden shafts cutting through clearing mist.

### 28:30 – 29:25 | FIRST LIGHT
**CAMERA:** Slow crane pull-back (24mm) as the first blazing diamond-ring beam of sunlight breaks around the dark moon.  
**SFX:** Gentle morning wind. Warm, restrained orchestral strings rising softly.

**ACTION:**  
Kaelen sits upright, cradling his scarred, un-glowing left hand. Beside him, Vaelith lifts her unmasked face toward the returning warmth of the sun.  
Kaelen walks over to the monolith and gently picks up the battered, silent frame of **Nyx-7**, tucking the clockwork raven carefully into his leather map satchel.

**KAELEN**  
The roads are gone. The maps are all wrong now.

**VAELITH** *(a faint, genuine smile)*  
Then you'll just have to draw new ones, Cartographer.

### 29:25 – 30:00 | THE CLIFFHANGER STING
**CAMERA:** Smooth aerial dive down from the Spire into the mossy, sunlit gorge where the collapsed bridge lies buried in mist.  
**ACTION:**  
Push into an **EXTREME CLOSE-UP (85mm)** on a pile of shattered basalt rubble and tangled oak roots.  
Silence.  
Then—*THUMP*. A single **emerald rune** on a buried stone hand flickers brightly back to life.  
Cut to **EXTREME CLOSE-UP** inside Kaelen's leather satchel: Nyx-7's cracked violet glass eye slowly rotates open—reflecting a **second, unseen star** pulsing faintly in the daylight sky.

**SFX:** Sharp metallic camera-shutter *CLICK*.  
**CUT TO BLACK — END CREDITS (30:00).**

---

## TRELLIS.2 → Blender 3D Production Workflow

Follow this exact workflow to turn each character/prop image into a cinematic Blender asset:

1. **Generate 3D Mesh in TRELLIS.2:**
   - Upload each provided studio image individually into **TRELLIS.2**.
   - Use standard foreground extraction (the plain light-gray studio background ensures razor-clean alpha segmentation).
   - Export as **GLB (`.glb`)** with PBR textures (Base Color, Roughness, Metallic, Normal).
2. **Import & Optimize in Blender:**
   - Go to `File → Import → glTF 2.0 (.glb/.gltf)`.
   - Apply `Shade Smooth` (with Auto-Smooth / Weighted Normals for hard-surface armor on Lord Malrik and gears on Nyx-7).
   - If polygon count is dense for animation, duplicate the mesh, run **Decimate** or **Quad Remesh** on the low-poly copy, and bake the Normal/Albedo maps from the high-poly TRELLIS mesh.
3. **Add Cinematic Emission Shaders:**
   - In Blender's **Shader Editor**, isolate glowing regions (Kaelen's amber crystals, Vaelith's blue prism, Thornback's emerald runes, Malrik's molten armor seams, Nyx-7's violet lenses) using a `ColorRamp` or simple vertex-painted mask plugged into the **Emission Strength** input of the `Principled BSDF`.
   - Enable **Compositor → Glare (Fog Glow)** so emissive details bloom naturally like real cinema lenses.
4. **Rigging & Animation:**
   - **Humanoid Characters (Kaelen, Vaelith, Malrik, Thornback):** Because all four are generated in clean neutral A-poses, upload the `.glb`/`.fbx` directly to **Mixamo** for instant auto-rigging or use Blender's built-in **Rigify** meta-rig.
   - **Nyx-7 (Clockwork Raven):** Separate the wings and head into mechanical pivot empties or simple 3-bone wing rigs for crisp, robotic bird motion.
   - **The Eclipse Reliquary:** Separate the outer brass/obsidian rings and add `#frame * 0.02` rotation drivers in the Transform panel for effortless continuous rotation.
