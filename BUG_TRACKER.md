# BUG TRACKER

| ID | Problem | Cause | Fix | Status |
| :--- | :--- | :--- | :--- | :--- |
| `B-01` | Kaelen's face changes when his head turns far | The reference shows only his front | Head nearly still; a new still for each head angle | Avoided |
| `B-02` | His eyes go brown after a blink | The clip model loses the colour | Eyes lowered, or no blink; check every clip | Watch |
| `B-03` | White streak on the forehead in the first SH05 clip | A loose strand of hair in the still | New still without hair on the forehead | Fixed in SH05-B take 1 |
| `B-04` | The widescreen crop cut off his hair | Stills were made at 1280x704 | Stills at 1280x544, with mirrored strips added for the clip | Fixed in SH05-B take 1 |
| `B-05` | A batch of stills stopped at night | The PC went to sleep | Keep awake during long runs | Fixed |
| `B-06` | The first sound mix hid the map and gear sounds | Opening music too loud | Music lowered, effects raised, measured again | Fixed |
| `B-07` | The continuity rules kept the gauntlet whole after Scene 11 | The rule said "always" | List of changes by scene | Fixed |
| `B-08` | Clips get slightly sharper and higher in contrast towards the end | Clip model | Compare joins between clips | Open |
| `B-09` | Approved SH01-A and SH01-B stills show a total eclipse | The still model drew a full ring; the review missed it | Sun repainted as a partial eclipse, version 8 | Fixed, approved 2026-12-25 |
| `B-10` | SH09-B: no strap or satchel, brass on both arms | Kaelen was described only in words, small and out of focus; the review missed it | Redo with the mirrored reference | Open |
| `B-11` | Nyx-7's head in SH06-A leaves the picture, spins round and becomes an ordinary bird's head | "45 degrees in one sharp move" asks for too much; little room above the head | Smaller move in the prompt; a still with more room above | Open |
| `B-12` | Free memory fell to 0.03 GB while SH06-A was generated | Clip model and Blender together | Never run both at once | Watch |
| `B-13` | Preview showed old SH04-D and SH06-A pictures | `clip_input` was not refreshed after approval | Both replaced; old ones kept in `clip_input/old` | Preview must be rebuilt |
| `B-14` | Movement prompts would give frozen acting | "Head still", "nothing else changes" | 12 prompts and `HOLD` rewritten | Not tested |
| `B-15` | Crown seal differs between SH04-D and SH07-A | No shared reference | Redo SH07-A | Open |
