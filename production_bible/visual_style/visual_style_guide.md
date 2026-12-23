# VISUAL STYLE GUIDE — THE HOLLOW CROWN OF ASHENVALE

## 1. Format & Delivery Specifications
- **Target Resolution:** `3840 × 1606` (4K Cinemascope)
- **Aspect Ratio:** `2.39:1` (anamorphic widescreen; letterboxed or native scope framing)
- **Frame Rate:** `24 FPS` (cinematic motion cadence, 180° shutter feel)
- **Genre & Tone:** Dark Fantasy Thriller / Mystery — grounded, tactile, atmospheric, photorealistic live-action film aesthetic (never cartoon, anime, or plastic CGI).

## 2. Color & Lighting Grammar
Derived directly from the 6 official reference assets in `source/character_references/`:

| Palette Anchor | Key Hues | Motivated Light Sources |
| :--- | :--- | :--- |
| **Ashenvale / Kaelen** | Weathered navy blue, saddle brown, antique brass, warm amber | Warm lantern/gauntlet amber glow against cold slate/ashy ambient light |
| **Oracle / Vaelith** | Ivory, antique silver, porcelain white, gold filigree, ice blue | Soft diffused moonlight/mist, cool pale-blue crystal rim light |
| **Ancient Wild / Thornback** | Dark slate rock, earthy bark, moss green, emerald rune glow | Dappled canopy light, bioluminescent emerald rune/eye accents |
| **Cinder / Lord Malrik** | Charred obsidian iron, dark crimson, molten ember orange | Harsh under-lit ember/firelight, smoky backlit silhouettes |
| **Arcane / Clockwork** | Gunmetal iron, antique brass, royal violet/amethyst | Practical glowing violet-amethyst core light (Nyx-7 & Eclipse Reliquary) |

## 3. Cinematography & Lensing
- **Framing:** Compose for `2.39:1` width—use negative space, environmental scale, and rule-of-thirds placement so dialogue close-ups and wide establishing shots breathe naturally.
- **Depth of Field:** Shallow-to-medium cinematic DOF (anamorphic bokeh highlights on embers, ash particles, and arcane glows).
- **Camera Movement:** Deliberate, motivated motion—slow dolly-ins, subtle handheld tension in thriller beats, smooth crane/tilt reveals; avoid erratic AI morphing or whip-pans.
- **Atmosphere:** Physicalized air—falling ash, drifting dust motes, volumetric light shafts, mist, and wet/weathered surface micro-textures.

## 4. Prompting Standards (Antigravity → Video/Image Pipelines)
Every generated shot prompt in `video_generation/prompts/` must specify:
1. **Reference Anchor(s):** Exact filename(s) from `source/character_references/`.
2. **Framing & Lens:** Shot size (ECU, CU, MCU, MS, WS, EWS), angle, `2.39:1` scope composition.
3. **Camera Motion:** Explicit, single-axis or gentle compound movement.
4. **Subject & Action:** Concrete physical action + handedness/prop placement matching the reference.
5. **Lighting & Atmosphere:** Key/fill/rim direction, motivated practicals, particulate atmosphere.
6. **Negative / Drift Guards:** No extra limbs, no costume redesigns, no modern artifacts, no stylized/cartoon rendering.
