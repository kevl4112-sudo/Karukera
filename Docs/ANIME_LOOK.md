# Anime arena look — reference-clip pass

## What the clips show

Three vertical phone captures of third-person anime arena brawlers. Shared traits: bright saturated cel shading with dark ink outlines, blue skies with big white cumulus, grass training grounds and stone pillars, glowing elemental VFX with bloom, blue pursuit streaks, character auras, purple/red ground circles under fighters, a points scoreboard top-left, an italic match clock top-right, a portrait + long health bar bottom-left, circular ability icons bottom-right, enemy nameplates with small bars, a red lock-on ring, a comic-lettered hit counter ("3 HITS") beside the target, a "K.O." stamp and "Finish +20" score text, and ink-smear/speed-line impact frames on specials.

These are genre conventions. Nothing from the clips (characters, names, art, UI assets, levels) is copied; every element is redrawn as an original Caribbean interpretation.

## Caribbean translation

| Genre element | KARUKERA version |
| --- | --- |
| Casting circle | Kalinago petroglyph-inspired faces and spirals (after the rock carvings of Trois-Rivières) |
| Hit onomatopoeia | Creole/French comic words: BIM!, BAP!, PAW!, KOUT!, KRAK!, BLAM!, KABOUM!, PARÉ!, BLOK! |
| Cut-in banner, ultimate gauge, portrait ring, player chips | Madras plaid stripes |
| Training-ground trees | Flamboyant (Delonix regia) and mango trees |
| Skyline | Blue anime sky over a turquoise lagoon, palms, Creole houses and the volcano |
| Fighter cape | Madras cloth instead of plain linen |

## Files

- `dist/systems/anime-post.js` (new): HDR scene target with MSAA + depth texture, bright-pass and two-iteration separable blur bloom, composite with reciprocal-depth second-derivative ink lines, saturation and contrast grade, soft shoulder, vignette, flash. Falls back to `renderer.render` if render targets are unavailable or a pass throws; `?nopost` disables it.
- `dist/game.js`: sky dome, brighter lighting and toon ramp, grass island with beach rim and dirt patches, the presentation layer (lock ring, auras, pops, points, K.O., cut-in, speed lines, nameplate), hooks in damage/parry/K.O./ultimate/cast/heavy, a wider camera, the result screen delayed so the K.O. stamp shows first.
- `dist/art/effects.js`: `hitSpark`, `sigil`, `makeAura`, bolder streaks and slashes, ink-smear strokes in the ultimate.
- `dist/art/islands.js`: `tree` (flamboyant and mango), cel-shaded cloud ring, grass arena floor, brighter stone, a sea shader with foam bands.
- `dist/art/fighters.js`: thicker outline hull, Madras cape.
- `dist/index.html`, `dist/style.css`: new HUD markup and stylesheet.
- `dist/vendor/fonts`: Bangers woff2 (latin and latin-ext) plus its OFL license.

## Verification

- `node tests/gameplay.cjs`: 49 passing (43 earlier tests plus 6 new ones covering the post fallback, points and pops, the K.O. bonus, the cut-in and auras, the lock ring and the effect cap).
- Rendered in headless Chromium (SwiftShader WebGL) at 1280×720: the post pass compiles and runs (`supported: true`) with no console errors. Menu, village, arena, combo, eruption, ultimate cut-in and K.O. screens were checked by eye.
- Not verified: real-GPU frame rate (SwiftShader is software), mobile and touch layout on a real device, gamepads.

## Painted pass

- **Heroes:** skinned meshes carrying the concept-sheet art, two-tone light, rim light and an ink hull. After-images are frozen copies of the real pose.
- **Ground:** one shader blends grass, earth and broken paving along ragged inked borders (`groundAt` in `dist/art/islands.js` decides where each goes).
- **World:** timber-framed Creole houses with cracked plaster, tin roofs, shutters and awnings; leaf-card trees; ridged volcanic mountains; cumulus clouds.
- **Effects:** cel smoke balls, drawn flame tongues, ground slabs that break upward and flying rock.
- **Camera:** closer and lower, pulling back as the rivals separate.

The look follows the genre. No characters, logos, symbols, places or art from any existing game are used.

## Motion, techniques and the living island

- `dist/art/motion.js`: keyed poses blended by damped springs, two-bone IK for arms and legs, a gait driven by ground speed, and one clip per strike, technique and reaction. `dist/art/sculpted.js` refits proportions and adds spine, neck, clavicle, toe and joint-helper bones on load.
- `dist/art/jutsu.js`: one cel-banded energy shader with a palette per element (iron, storm, spirit, sea, fire, wind, gold). Every hit, technique, aura and ultimate is built from it. `dist/art/effects.js` keeps at most 120 effects alive.
- `dist/art/highlands.js`: cliffs, waterfalls, giant tree, bridges, mill, ziplines, updrafts, spring leaves and lanterns. Static parts join the scenery batches; moving parts carry `userData.dynamic`.
- `dist/art/wildlife.js`: instanced animals and loose props. `scare(point, power)` is called by heavy blows through `stir` in `dist/game.js`.
- `dist/systems/camera-director.js`: heavy attacks tighten to a 43 degree lens on the wind-up and open to 72 on impact. In an updraft the camera turns to the side with the most room.
- If frames stay slower than about 38 per second, `adapt` in `dist/game.js` lowers the render resolution step by step.
