# Fighter upgrade: audit and plan

The brief was written for an earlier build. This is what the code and the running game show on 25 December 2026. "Before" captures of all 24 fighters (front, side, back, face, heavy attack) are in `character-upgrade/before/`. They were taken with the new viewer, `index.html?viewer=1`.

## What is still true

| Point in the brief | Today |
|---|---|
| Front and back pictures smear on the sides | True for the four founders only: Toussaint, Léo Zéklè, Ansèlm, Yana. The side view of Toussaint's head shows it best. |
| Clothing detail is mostly painted | True for the founders. The other twenty have modelled clothes, but thin edges and soft shapes. |
| Faces are static | True for all 24. A flat drawing is projected on the head: no eyelids, blink, gaze or mouth. |
| One finger bone per hand | True for all 24. |
| One cel ramp for every material | True: one ramp, one shadow colour, near-black ink of constant width. |

## What differs from the brief

- There are 24 fighters, not 20, and they no longer share four bodies. The twenty from the *Island Shinobi* sheets have their own body, outfit and unwrapped texture, made by `tools/forge3d`.
- `forge.js`, `faces.js` and the 512 px canvas faces are gone.
- There are two detail levels, not three. The far one drops the ink.
- The documents folder is `Docs/`, so this file lives there.
- Several headbands carry a metal plate. The emblem is ours, but the object is too close to a well-known ninja series. They will be replaced by madras wraps, carved combs and shells during the rollout.

## Plan

1. **Viewer** (`dist/viewer.js`): done.
2. **New modelling tools** (`tools/forge3d/`): `mesh.py` for structured surfaces with clean loops, real thickness and rectangular unwraps; `visage.py` for the head, eyes, mouth, expressions; `hands.py` for five fingers; `hero_toussaint.py` for his outfit.
3. **Loader and material** (`dist/art/sculpted.js`): model format 3 with a mask atlas, face morph targets, finger and cloth bones, three detail levels, ramps by material, coloured shadows and tinted ink. Formats 1 and 2 keep working as a fallback.
4. **Ink** (`dist/systems/anime-post.js`): the depth lines read a strength that the fighter writes, so a face never gets two lines.
5. **Movement** (`dist/art/motion.js`): expressions, blinking, gaze, finger poses, coat tails with leg collision. Clip timings, hit frames, reach and `collisionHeight` do not change.
6. **Rollout**: Léo Zéklè, Ansèlm, Yana, then the rest in roster order.

Not touched: saves, controls, combat values, arenas.
