# KARUKERA — Island Clash

Original Caribbean anime action **browser prototype**, inspired by the movement and combat rhythm of the supplied reference clip. It runs without Unreal installation and remains separate from the UE5 source project at `/workspace/Karukera`.

Open the existing private play URL and choose **PLAY — ISLAND CLASH**. Click the game to capture the mouse. The explore option starts in Anse-aux-Bèts; the Morne des Esprits button goes to the rival. Use a modern browser with WebGL enabled. Pointer-lock alternatives include arrow-key camera rotation, gamepad sticks and touch dragging.

| Action | Keyboard / mouse | Standard gamepad |
| --- | --- | --- |
| Move / camera | WASD / mouse | Left / right stick |
| Jump / double jump / wall jump | Space | A |
| Sprint / wall run | Hold Shift beside wall | Hold L3 |
| Light / heavy launcher | J or LMB / K or RMB | X / Y |
| Guard / timed parry | Q | LB |
| Dodge | Ctrl | B |
| Lock target | Tab | R3 |
| Four powers | 1 / 2 / 3 / 4 | D-pad up / right / down / left |
| 3D aerial pursuit | E | RT |
| Dorlis escape | F | LT |
| Cœur des Îles ultimate | 5 | RB |
| Outfit / restart / sound / pause | C / R / M / P | Pause via Menu |

Start with **Tab → E → K → J**: acquire the rival, close the gap, launch, then follow up in the air. Use **F** when hit to escape. The ultimate begins half-charged in training; build it through combat, then press **5**. Light input can queue once near the end of recovery. Use **2** for Manman Dlo healing. Guard faces forward, and a well-timed guard can parry. Two escape charges regenerate individually.

## Playable heroes (concept-sheet pass)

Four original fighters modelled directly from the project's concept sheets: each front and back drawing is baked into a skinned mesh that wears the original artwork as its texture (`dist/art/models`, `dist/art/sculpted.js`, bake tools in `tools/sculpt`). They have their own fighting stances, trailing-arm run, strikes, casts and springy hair and cloth. The older hand-built bodies in `dist/art/heroes.js` remain as the fallback when the models cannot load.

| Hero | Look |
| --- | --- |
| **Toussaint** · Gadyen Fò | Steel pauldrons and plates, black long coat with crimson trim, rope belt and tabard, locs in a top bun, goatee |
| **Léo Zéklè** · Storm runner | Cropped black/yellow jacket with lightning bolts, cargo pants, patterned hip wrap, banded locs, grin |
| **Ansèlm** · Kenbwazè | Purple spirit-flame robe with wide sleeves, bead necklace, talismans, long mane over one eye |
| **Yana** · Fi Manman Dlo | White scale top, blue obi, gold rope, teal sea-dragon cape, golden horns and long wavy hair |

Pick a fighter and a rival on the title screen; **C** switches fighter mid-session. Ground, buildings, trees, cliffs, smoke and flames use the hand-painted-style texture set in `dist/art/textures.js`.

## Anime arena look (reference-clip pass)

The presentation now follows the look of the supplied gameplay clips — bright cel-shaded arena brawler — while staying original and Caribbean. See [Docs/ANIME_LOOK.md](Docs/ANIME_LOOK.md).

- **Rendering:** `dist/systems/anime-post.js` adds depth-based ink outlines, soft bloom on VFX, a vivid colour grade, vignette and impact flash. Falls back to plain rendering automatically; add `?nopost` to the URL to force it off.
- **World:** painted blue sky dome, cel-shaded cumulus clouds, lush grass with dirt paths, flamboyant and mango trees, brighter stone, vivid lagoon sea.
- **Fighters:** heavier ink outlines, a Madras-cloth cape, rim-lit flame auras during pursuit, casting, dashes and the ultimate.
- **VFX:** Kalinago petroglyph-inspired casting circles, comic impact stars with ink streaks, thicker pursuit streaks, ink-smear strokes on the ultimate.
- **HUD:** points scoreboard (real damage dealt + finish bonus), big italic clock, portrait medallion with long health/energy bars, circular ability buttons, red lock-on ring and overhead rival nameplate, comic "HITS" counter that follows the rival, Creole onomatopoeia pops (BIM! KOUT! KABOUM!), K.O. stamp, Madras ultimate cut-in, speed lines. Comic lettering uses the bundled Bangers font (SIL OFL, `dist/vendor/fonts`).

## Current milestone

- Shaped, jointed anime fighters with original faces, locs, Madras/linen clothing, half-capes and varied combat poses.
- Morne des Esprits carved coastal-ruins court, stelae, tropical vegetation, fort/Creole skyline, sea animation and roof gallery; village exploration remains available.
- Pursuit through 3D space, hitstun escape, charged multi-impact ultimate and existing offline battle mechanics.
- Filled elemental effects, curved pursuit streaks, afterimages, spirit petals, landing dust and optional synthesized percussion/combat sound.
- Exact movement/camera obstruction queries and substepped gameplay time.

See [video milestone details, file inventory and remaining work](Docs/VIDEO_MILESTONE.md). Prior milestone notes are preserved in [UPGRADE.md](Docs/UPGRADE.md).

## Verification

`node tests/gameplay.cjs` passes **51 gameplay simulations** using real Three.js geometry/transforms/math with mocked DOM/WebGL. All application JavaScript files pass `node --check`. These checks do not establish rendered appearance or hardware compatibility. CPU pose projections help inspect geometry but omit textures and WebGL shading. The game has also been rendered and screenshotted in headless Chromium with software WebGL, at desktop and phone sizes. Real GPU frame rate, real phones, physical controllers and audible sound remain unverified.
