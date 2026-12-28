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
2. **New modelling tools** (`tools/forge3d/`): `mesh.py` for structured surfaces with clean loops, real thickness and rectangular unwraps; `visage.py` for the head, eyes, mouth, expressions; `hands.py` for five fingers; a recipe of his own for Toussaint (since 1.2.0 in `founders.py`).
3. **Loader and material** (`dist/art/sculpted.js`): model format 3 with a mask atlas, face morph targets, finger and cloth bones, three detail levels, ramps by material, coloured shadows and tinted ink. Formats 1 and 2 keep working as a fallback.
4. **Ink** (`dist/systems/anime-post.js`): the depth lines read a strength that the fighter writes, so a face never gets two lines.
5. **Movement** (`dist/art/motion.js`): expressions, blinking, gaze, finger poses, coat tails with leg collision. Clip timings, hit frames, reach and `collisionHeight` do not change.
6. **Rollout**: Léo Zéklè, Ansèlm, Yana, then the rest in roster order.

Not touched: saves, controls, combat values, arenas.

---

# Result

All 24 fighters are rebuilt on the new model format. Pictures: `character-upgrade/compare_1.jpg` and `compare_2.jpg` (twelve fighters, before and after), `character-upgrade/after/` (all 24, same five views as `before/`).

## What changed

- **Bodies and outfits**: every garment is its own surface with a turned edge, on one shared, parameterised wardrobe. The projected drawings of the four founders are gone, so sides and backs are as finished as fronts.
- **Faces**: real eyelids, lips, teeth and brows, nine face shapes, eyes that follow the rival, blinking, and an expression for every state of the fight. Proportions are drawn, not realistic: large low eyes, short nose, light jaw.
- **Hands**: five fingers with poses for fist, open palm, signs and grips.
- **Weapons**: modelled with the fighter, gripped in the fist, slung on the back between blows, dropped on a K.O.
- **Shading**: a light ramp per material (skin, cloth, leather, steel, hair, glow), coloured shadows, tinted ink that thins on faces and stays stable at a distance.
- **Movement**: springs on hair, sashes, coat tails, capes, cords and earrings, breathing and weight shifts. Clip timings, hit frames, reach and all combat values are as they were.
- **Menu**: standing pictures, faces and 144 button pictures retaken from the new models; the ultimate cut-in frames every head the same way.
- Plate headbands are replaced by madras, shells, circlets, combs and own-emblem bands.

## Numbers

| Fighter | Near triangles | Mid | Far | Vertices | File, KB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Toussaint | 48,144 | 12,340 | 3,824 | 31,523 | 1,411 |
| Léo Zéklè | 35,224 | 8,224 | 2,616 | 22,949 | 1,038 |
| Ansèlm | 51,254 | 13,142 | 3,896 | 32,687 | 1,342 |
| Yana | 46,042 | 11,500 | 3,608 | 29,356 | 1,364 |
| Kairo | 39,166 | 9,374 | 2,808 | 25,058 | 1,138 |
| Zaria | 44,410 | 10,254 | 2,982 | 29,394 | 1,261 |
| Makoa | 43,964 | 11,282 | 2,930 | 29,841 | 1,228 |
| Amara | 41,190 | 10,200 | 3,070 | 25,777 | 1,185 |
| Diego | 35,160 | 8,590 | 2,744 | 22,827 | 1,019 |
| Jabari | 46,924 | 12,064 | 3,428 | 30,790 | 1,478 |
| Darius | 45,360 | 11,182 | 3,648 | 29,314 | 1,326 |
| Kalina | 45,528 | 11,516 | 3,620 | 29,928 | 1,331 |
| Baptiste | 49,550 | 12,640 | 3,588 | 30,781 | 1,317 |
| Taneisha | 43,050 | 10,804 | 3,296 | 28,060 | 1,281 |
| Nyla | 47,800 | 11,784 | 3,080 | 30,671 | 1,488 |
| Malik | 34,764 | 8,294 | 2,566 | 22,916 | 965 |
| Solène | 44,234 | 11,064 | 2,752 | 27,618 | 1,425 |
| Rafael | 33,134 | 8,076 | 2,516 | 21,295 | 1,261 |
| Aaliyah | 40,368 | 9,684 | 2,980 | 25,684 | 1,184 |
| Imani | 45,294 | 9,818 | 2,844 | 29,487 | 1,420 |
| Celeste | 47,852 | 11,766 | 3,066 | 29,895 | 1,425 |
| Kwame | 40,976 | 9,686 | 2,902 | 26,125 | 1,216 |
| Anya | 46,932 | 12,010 | 3,768 | 30,841 | 1,239 |
| Lucien | 45,038 | 10,942 | 3,140 | 28,375 | 1,217 |

Near counts include the face and everything carried. The whole cast is 31.3 MB; a match loads only the fighters in it (two in 1V1, eight in 4V4). Bones: 64 or fewer. Near fighter: 4 draw calls including ink. Phones use 1024 px textures.

Measured in a full 4V4, in headless Chromium:

| | Desktop 1280×720 | Phone 844×390 |
| --- | --- | --- |
| Game and animation code per frame, island | 1.1 ms (95th percentile 3.3) | 1.2 ms (3.0) |
| Game and animation code per frame, valley | 0.8 ms (1.5) | 0.8 ms (2.3) |
| Triangles drawn per frame | 1.0 to 1.35 million | 1.0 to 1.46 million |
| Draw calls per frame | 540 to 620 | 420 to 900 |
| Share of the eight fighters, from the first camera | 0.19 to 0.28 million triangles, 55 to 65 calls | the same |

**Frame rate on a real graphics chip was not measured**: this machine draws in software. A frame at 60 fps has 16.7 ms and the code uses about one, so the graphics chip decides. If a device stays under about 40 fps, the game lowers its resolution step by step. The target of 30 fps on a mid-range phone still has to be confirmed on one.

## Checked by looking at renders

Front, side, back, above, face close-up and black silhouette for all 24. Idle, run, jump, guard, heavy, techniques, ultimate, hurt, dodge, K.O. and victory. Expressions and blinks. 1V1 and 4V4 in both arenas, desktop and touch layouts, with no console errors. Menu at 1440×810, 844×390 and 390×844. `node tests/gameplay.cjs`: 104 of 104.

## How close is it to the reference quality?

At fight distance and in the menu the cast looks finished and coherent. **In extreme close-up it does not reach hand-sculpted commercial models**, and more generated geometry will not close that gap: hair clumps are regular tubes and blades rather than drawn locks, folds follow rules rather than gravity and gesture, and fingers are simple. That last step needs an artist.

The road for it is ready: `tools/forge3d/glb.py` takes any fighter to Blender with skeleton, weights, face shapes and distance models, and brings the edited file back. It was tested through Blender 5.3.1. The rules are in `fighter-modelling-spec.md`.

## Known flaws

1. Twelve fighters are over 45,000 near triangles; Ansèlm (51,254) and Baptiste (49,550) most. It costs little, since only near fighters use that model.
2. Fingers are low in detail; thin cords and straps have three sides at middle distance.
3. Toussaint and Yana have the least distinctive silhouettes in black.
4. The print on the back of Celeste's gown is slightly stretched, and her upper hair waves are loopy. Her water orbs are plain spheres with a glass shader.
5. One of Imani's locks is wide and crosses her headband. Baptiste's scarf forms a thick roll at the nape.
6. Fans and shields can hide the face in some stances (Zaria, Jabari).
7. Beyond 33 m the far model loses eyes and thin belts. It is a few pixels tall there.
8. Missiles thrown by techniques still use the simple drawn shapes of `arsenal.js`.
