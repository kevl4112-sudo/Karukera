# KARUKERA — Island Clash

Version 1.1.1: fighters, places and ultimates redrawn as an animation, with sharp, slanted eyes, see section 8 of [Docs/ART_DIRECTION.md](Docs/ART_DIRECTION.md).

> This repository holds two games. **KARUKERA** (`dist/index.html`) is described below. **SIKLÒN** (`dist/siklon.html`) is a duel for teams of three with the same fighters and its own rules: see [Docs/SIKLON.md](Docs/SIKLON.md).

Original Caribbean anime action **browser prototype**, inspired by the movement and combat rhythm of the supplied reference clip. It runs without Unreal installation and remains separate from the UE5 source project at `/workspace/Karukera`.

Open the play URL, pick a mode (**1V1** or **4V4**), an arena and one of twenty-four fighters, then start. Click the game to capture the mouse. The explore option starts in Anse-aux-Bèts; the Morne des Esprits button goes to the rival. Use a modern browser with WebGL enabled. Pointer-lock alternatives include arrow-key camera rotation, a controller and touch dragging.

| Action | Keyboard / mouse | Controller (Xbox names) |
| --- | --- | --- |
| Move / camera | WASD / mouse | Left / right stick |
| Jump / double jump / wall jump | Space | A |
| Sprint | Hold Shift | Click L3 (stays on while the stick is held) |
| Wall run | Sprint into a wall, or jump beside one | Same |
| Light / heavy launcher | J or LMB (hold: the whole combo; far from the target: fly to it) / K or RMB | X / Y |
| Guard / timed parry | Q | LB |
| Dodge | Ctrl | B |
| Lock target | Tab | R3 |
| Next / previous target (4V4) | X or wheel / Z | Flick right stick while locked |
| Call your spirit | 6 | View, or hold RB and press RT |
| Four powers | 1 / 2 / 3 / 4 | Hold RB and press X / Y / B / A, or D-pad up / right / down / left |
| 3D aerial pursuit | E | RT |
| Dorlis escape | F | LT |
| Ultimate | 5 | LB + RB |
| Switch fighter / restart (1V1 only) / sound / pause | C / R / M / P | Pause via Menu |

Start with **Tab → E → K → J**: lock on, close the gap, launch, then follow up in the air. Use **F** when hit to escape. Two escape charges regenerate individually.

**Controller:** plug one in or pair it, then press any button. It drives everything, menus included: the stick or D-pad moves the focus, A chooses, B goes back, LB/RB change fighter, X previews a technique, the right stick turns the fighter. Button pictures follow the pad (Xbox, PlayStation, Nintendo). Vibration, inverted camera and camera speed are in the pause menu. Unplugging it pauses the fight. Code: `dist/systems/pad.js`.

## Modes, arenas, destruction and the twenty-four fighters

- **1V1** is a duel to one K.O. **4V4** puts you and three AI comrades against four AI rivals: first team to 10 K.O., or the best score after 5 minutes. Fallen fighters return after 5 seconds.
- **Pace and readability of 4V4.** A fight runs at 0.84 of real time with eight fighters and 0.90 in a duel (the match clock and the blows of a combo stay in real seconds: a light blow every 0.41 s, a heavy one every 0.92 s), running, sprinting and pursuing are slower and lives longer. At most two rivals attack one fighter at a time, the others circle; techniques, spirits and ultimates of the AI take turns (`dist/systems/brain.js`). Allies wear a blue outline and ring, rivals a red one. Arrows at the edge of the picture show your target or a rival who is after you out of sight, a “!” warns of a heavy blow meant for you, a red disc fills where a strike will land. Effects of fights that are not yours are drawn quietly. Scenery and effects in front of the lens dissolve. Constants: `TEMPO`, `RUN`, `SPRINT`, `RUSH`, `DUEL_LIFE` in `dist/game.js`, `SEATS` in `brain.js`.
- **Language:** the whole interface is in French, technique names stay Creole (`dist/art/francais.js`).
- **Six arenas**, all open to both modes, each with its own sky, light, collision, wildlife and things to break. **Morne des Esprits** is the village and highlands. **Le Grand Cirque** is a 200 m wide vertical arena: a 48 m central rock with a shrine and waterfalls, a lagoon, a terraced town, giant trees, a wreck, a sea fort, an aqueduct, bridges, ziplines, updrafts and spring leaves. **Forêt des Fromagers** (`dist/art/forest.js`): giant leaning silk-cotton trees, huts and rope bridges in the branches, nets that throw you upwards, a stream, light falling through the leaves. **La Ville aux Ancêtres** (`town.js`): a dense Creole town of tall painted houses under a cliff carved with three giant faces, a red round house, roofs to run over. **L’Usine sous l’Orage** (`factory.js`): a sugar works at night in the rain, riveted towers, pipes, lamps and a six-sided platform. Shared pieces: `lush.js`; textures: `textures-lush.js`. **L’Arène des Épreuves** (`dist/art/arena.js`) is a round ring at sunset: a 13 m wall of cast lime concrete that can be run all the way round (a true circle in the collision code, `motion.limits.bowl`), a walk on its crown, four plank gates, broken columns, trees, rocks, a drum stand, and about a thousand spectators who hop, wave and roar when somebody is thrown hard.
- **Twenty-four fighters** (`dist/art/roster.js`) in four classes of six: attack, defense, ranged, heal. Each has its own sculpted body, weapon, four techniques, spirit and ultimate. Clothes with thickness, living faces, five-finger hands and gripped weapons, three detail levels. Models are built by `tools/forge3d` and load only when picked (`dist/boot.js`). `index.html?viewer=1` shows them one by one. [What changed, numbers and known flaws](Docs/character-upgrade.md); [how to take a fighter to Blender and back](Docs/fighter-modelling-spec.md).
- **Destruction** (`dist/art/ruins.js`): walls, houses, bridges, trees, masts, stalls and props crack, burst and leave rubble. Fighters thrown hard enough go through walls. A rematch restores everything.
- **Techniques** (`dist/systems/techniques.js`, looks in `dist/art/rites.js` and `arsenal.js`): shots, waves, sky strikes, fields, twisters, bindings, wards, pulls, doubles, blinks, heals and boosts. **Spirits** (`dist/art/summons.js`) arrive, land one blow and leave within four seconds.
- **Interface** (`dist/index.html`, `style.css`, `systems/interface.js`): poster-style select screen with the real fighter standing in it, who performs a technique when you pick it (`systems/showcase.js`; upright phones show the painting), torn-ink and gold frames (`dist/art/ui`), the chosen arena painted behind the fighter, tall fighter cards (`dist/art/cast/*_c.webp`), arena pictures (`dist/art/maps`) and round technique pictures (`dist/art/signs`; SIKLÒN keeps its square set in `dist/art/icons`). See [Docs/ART_DIRECTION.md](Docs/ART_DIRECTION.md).
- **Blows:** every technique has a wind-up in the hands, a release and a hit, and a blow during the wind-up breaks it. Struck bodies react to the strike that lands: head snapped aside, folded over a knee, chin up, legs swept, arched from behind.
- **AI** (`dist/systems/brain.js`): spreads over targets, leaps and wall-runs to reach them, guards, dodges, casts, summons and uses ultimates.
- **Camera:** when locked on, it tilts up at rivals above you and down at rivals below.
- **Endurance:** a wall run costs about 2 stamina a second, so a full breath lasts over half a minute.

## The four founders

The first four fighters, from the project's concept sheets. Like the rest of the cast they are now fully modelled (`tools/forge3d/hero_toussaint.py`, `founders.py`); the earlier bakes that projected the drawings came from `tools/sculpt`. The older hand-built bodies in `dist/art/heroes.js` remain as the fallback when the models cannot load.

| Hero | Look |
| --- | --- |
| **Toussaint** · Gadyen Fò | Steel pauldrons and plates, black long coat with crimson trim, rope belt and tabard, locs in a top bun, goatee |
| **Léo Zéklè** · Storm runner | Cropped black/yellow jacket with lightning bolts, cargo pants, patterned hip wrap, banded locs, grin |
| **Ansèlm** · Kenbwazè | Purple spirit-flame robe with wide sleeves, bead necklace, talismans, long mane over one eye |
| **Yana** · Fi Manman Dlo | White scale top, blue obi, gold rope, teal sea-dragon cape, golden horns and long wavy hair |

The island climbs to 34 m: cliffs with waterfalls, a giant silk-cotton tree with decks and rope bridges, and a sugar mill. Spring leaves, updraft columns, wall running and three ziplines (grab the gold ring) carry you between levels, and the rival leaps after you. Egrets, hummingbirds, iguanas, goats, crabs, butterflies, coconuts, lanterns, mimosa and grass react to fighters and to heavy blows. See `Docs/ANIME_LOOK.md` for the files behind it.

Pick a fighter and a rival on the title screen; **C** switches fighter mid-session. Ground, buildings, trees, cliffs, smoke and flames use the hand-painted-style texture set in `dist/art/textures.js`.

## Anime arena look (reference-clip pass)

The presentation now follows the look of the supplied gameplay clips — bright cel-shaded arena brawler — while staying original and Caribbean. See [Docs/ANIME_LOOK.md](Docs/ANIME_LOOK.md).

- **Rendering:** `dist/systems/anime-post.js` adds depth-based ink outlines, soft bloom on VFX, a vivid colour grade, vignette and impact flash. Falls back to plain rendering automatically; add `?nopost` to the URL to force it off.
- **World:** painted blue sky dome, cel-shaded cumulus clouds, lush grass with dirt paths, flamboyant and mango trees, brighter stone, vivid lagoon sea.
- **Fighters:** heavier ink outlines, a Madras-cloth cape, rim-lit flame auras during pursuit, casting, dashes and the ultimate.
- **VFX:** Kalinago petroglyph-inspired casting circles, comic impact stars with ink streaks, thicker pursuit streaks, ink-smear strokes on the ultimate.
- **HUD:** points scoreboard, clock, class-coloured portrait and bars, illustrated buttons with radial cooldowns, lock-on ring, hit counter, Creole onomatopoeia pops (BIM! KOUT! KABOUM!), K.O. stamp and ultimate cut-in. Lettering uses the bundled Bangers and Barlow Condensed fonts (SIL OFL, `dist/vendor/fonts`).

## Shinobi movement, camera and touch pass

- **Walls:** sprint straight at a wall to run up it, or jump beside one to run along it. Steer in any direction, stop to cling, vault over the top edge (rooftops included), jump to flip off, or strike to dive at the rival. The rival runs walls too. Code: `dist/systems/wallrun.js`.
- **Movement:** momentum, skids, somersaults, evasive flips, hard landings, strikes that glide into range, knockback, wall slams and aerial spikes.
- **Animation:** a guard stance per hero, distance-driven strides, strafing, a second light combo, simulated madras scarves and light trails on striking limbs.
- **Camera:** `dist/systems/camera-director.js` gives each state its own framing, punches in on impacts and stages the ultimate and the K.O. Reduced-motion settings calm it down.
- **Touch:** floating analog joystick (`dist/systems/touch.js`); push to the rim to sprint. The pause menu can force it on or off. Eight buttons in one fan, each doing what the moment calls for:

| Button | Tap | Hold |
| --- | --- | --- |
| **COUP** (big) | Strike; far from your target you fly to it and strike | The whole combo, launcher included |
| **ESQUIVE** | Dodge; under blows you break out of them | Guard |
| **SAUT** | Jump, twice for a double jump | |
| Four techniques | Cast; pressed during a blow, it leaves right after | |
| **The round one at the tip** | Your spirit, and your ultimate as soon as it is full | |

  The nearest rival is targeted by itself. Tap another rival to choose them.

## Current milestone

- Shaped, jointed anime fighters with original faces, locs, Madras/linen clothing, half-capes and varied combat poses.
- Morne des Esprits carved coastal-ruins court, stelae, tropical vegetation, fort/Creole skyline, sea animation and roof gallery; village exploration remains available.
- Pursuit through 3D space, hitstun escape, charged multi-impact ultimate and existing offline battle mechanics.
- Filled elemental effects, curved pursuit streaks, afterimages, spirit petals, landing dust and optional synthesized percussion/combat sound.
- Exact movement/camera obstruction queries and substepped gameplay time.

See [video milestone details, file inventory and remaining work](Docs/VIDEO_MILESTONE.md). Prior milestone notes are preserved in [UPGRADE.md](Docs/UPGRADE.md).

## Sound and voices

`dist/systems/sound.js` plays everything; the older synthesizer (`systems/audio.js`) stays as the fallback and for SIKLÒN.

- **Voices:** every fighter calls out the names of their four techniques, their spirit and their ultimate in Creole, grunts, cries when hit, and has an opening and a victory line. An announcer opens and closes the fight. Never more than three mouths at once, and the player always has room. *Pause → Voix* turns them off.
- **Effects:** 93 short sounds: blows by weight, blades, steps by ground, one gathering, one cast and one burst per element, one call per spirit, crowd, interface.
- **Music:** gwo-ka drums at 148 beats a minute with a second layer that comes in when the fight gets tight, and a slower piece in the menu. *Pause → Musique* turns it off.
- Everything is made by `tools/sound` ([how](tools/sound/README.md)) and packed into 14 MP3 files, 4.7 MB. Only the voices of the fighters on the field are loaded.

## Verification

`node tests/gameplay.cjs` passes **143 checks and gameplay simulations** (add `1/4` … `4/4` to split the suite over processes) using real Three.js geometry/transforms/math with mocked DOM/WebGL. All application JavaScript files pass `node --check`. These checks do not establish rendered appearance or hardware compatibility. CPU pose projections help inspect geometry but omit textures and WebGL shading. The game has also been rendered and screenshotted in headless Chromium with software WebGL, at desktop and phone sizes. Real GPU frame rate, real phones, physical controllers and audible sound remain unverified.
