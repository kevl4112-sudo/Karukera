# Art direction: the honest comparison, the prompt, and what changed

Reference point: *Shinobi Striker*, for how it **looks and reads**, never for its characters, names, symbols, places, music or levels. Everything in KARUKERA stays original and Caribbean.

## 1. Self-critique of the previous build

| What that genre does well | What KARUKERA did | Verdict |
| --- | --- | --- |
| Quiet, broad surfaces, so fighters are the loudest thing on screen | High-contrast cracks and ink lines on every stone, plank and leaf | The world shouted over the fighters |
| Each fighter readable from the silhouette alone | Sixteen fighters shared four repainted bodies with blobby hands and hair | They looked like recolours |
| Weapon and class visible from behind | Almost no weapons in hand | You could not tell a healer from a brawler |
| Illustrated technique buttons with radial cooldowns | Letters and symbols in pills, plus text boxes on every edge | Looked like a prototype |
| Summons are one huge blow, then gone | Spirits wandered for 14 seconds | Slow, and in the way |
| Attacks break the place apart | Seven crates broke. Nothing else did | A stage set, not an arena |
| Warm key light, long shadows, hazy distance | Flat noon light | No depth |
| Signs and props sit outside the fight | Signs hung in front of the camera | Careless |

Still short of a big-studio game after this pass: faces do not lip-sync or change expression much, cloth is springs and not a full simulation, there are no voices, and all animation is written by hand instead of motion-captured.

## 2. The prompt

> Third-person anime arena brawler set on an imaginary Guadeloupe. Late-afternoon sun, long soft shadows, turquoise haze in the distance. Surfaces are calm: two or three close tones in broad brush planes, thin ink that fades with distance. Fighters carry all the contrast: thick outline, two-step cel shading, one strong colour per class (red attack, blue defense, violet ranged, green heal), and a weapon or prop you can name from thirty metres behind.
>
> Every fighter is built from their own sheet: own body, hair, cloth, gear, own way to stand. Their techniques use what they carry. The hammer-bearer drops a hammer, the coral guardian grows coral, the marsh ninja pulls vines. Spirits are carved animals of the islands wearing the fighter's colours. They arrive in smoke, land one blow that fills the frame, and leave within four seconds.
>
> Everything a person could break, breaks: walls in bays, houses, bridges, masts, stalls, trees, statues. It cracks first, then bursts into chunks of its own material and leaves rubble. A body thrown hard enough goes through.
>
> The interface is a fight poster: cream paper, black ink, one dry brush stroke in the class colour, faces instead of labels, a painted picture on every button. In a fight only four things stay on screen: you, the score, your target, your buttons.
>
> Never: someone else's symbols, villages, names or characters; neon noise; text where a picture works; anything between the camera and the fight.

## 3. What was built from it

- **Twenty-four fighters**, six per class. Twenty come from the supplied sheets, four from the first concept sheets, each modelled, painted and rigged on its own (`tools/forge3d`, `dist/art/models`). The headband plates on the sheets carried an existing anime's leaf symbol, so they wear KARUKERA's own butterfly emblem instead.
- **Weapons and props** in hand and in the techniques: `dist/art/arsenal.js`.
- **Twenty-four carved spirits** (`dist/art/spirits`, `summons.js`): one blow, on the field for 1.5 to 4 seconds.
- **Destruction** (`dist/art/ruins.js`): about 180 breakable things on the island and 280 in the valley. All restored on a rematch.
- **Arenas**: repainted textures, a market street, carts, lanterns, canoes, scaffolds; warm low sun, light shafts and sea haze (`anime-post.js`).
- **Attacks as events**: each element has its own body (flame tongues, water sheets, carved stone, branching bolts), lights the ground and people around it, and goes through gather, release, contact and aftermath (`jutsu.js`, `rites.js`). Ultimates are staged: eyes, hands, the spirit rising, the burst, the strike.
- **Blows with weight**: the struck body is thrown into its reaction before the picture freezes, then rattles while time holds. Seven strikes, six reactions. The camera closes in and slides round to the side while blows are traded.
- **Drawn faces**: eyes, brows, jaw and head size follow drawn proportions, not a scan's; the paintings on the select screen are rendered from the same models.
- **Interface**: 144 illustrated buttons rendered from the real 3D models (`dist/art/icons`), a poster-style select screen, new fight HUD, ultimate cut-in with the fighter's own art, new pause and result screens, separate layouts for phones held sideways and upright.

## 4. The French edition: ink and gold, five places

Six reference photos set the direction. What was taken is the staging, never a design: no character, costume, sign, gate or building from them appears here.

| Photo shows | In KARUKERA |
| --- | --- |
| Pale leaning trunks, torn moss, ropes and nets in green gloom | Forêt des Fromagers: silk-cotton trees, fishermen's nets as springboards, huts in the branches |
| Pointed spires with ledges in blue haze | Limestone spires around the Grand Cirque, the Morne and the town (`A.crag`) |
| A cliff carved with heads above a town | La Ville aux Ancêtres: three ancestors with cowrie eyes, locs of stone and spiral ears, over Creole houses |
| Night, rain, towers of metal, a six-sided floor | L'Usine sous l'Orage: a sugar works with boilers, pipes, cane wagons |
| Round pictures in ragged ink, black flame, lime life bar, gold ends | The whole HUD, drawn as our own vectors (`tools/forge3d/ui.py`) with a spiral motif |
| Huge sound words with a white edge | BIM! VLAN! BADAM! in dark red |

**Rules of the interface.** Dark ink holds the text, gold marks what is chosen or ready, one brush colour per class, blue for allies and red for rivals. Pictures grow from the first technique to the ultimate. The menu always shows the arena you are about to fight in.

## 5. Calm enough to read: eight fighters on one screen

The complaint was fair: too fast, and in 4V4 nobody could tell what was going on. Measured on a simulated 90-second match with a fighting player, before and after (four arenas, two random seeds):

| | Before | After |
| --- | --- | --- |
| K.O. per minute | 9 to 20 | 3 to 9 |
| AI techniques per minute | 48 to 61 | 20 to 23 |
| AI ultimates per minute | 15 to 29 | 1 to 2 |
| Average speed of the player | 10 to 13 m/s | 4 to 6 m/s |
| Effects alive at once | 65 to 89 | 24 to 37 |

**Rules for a crowd.**

- Colour says the side: blue outline and floor ring for allies, red for rivals, cream for you. The fighter's own colours stay inside the line.
- Loudness follows relevance: your fight at full strength, a fight that does not concern you at a fraction of the light, smoke, shake and size.
- One great moment at a time. Spirits and ultimates queue, techniques keep a gap, two attackers per body.
- A strike announces itself: a filling disc on the floor, a “!” over the head, an arrow when it comes from outside the picture.
- Nothing that floats over a head may cover the score, the player's bars or the buttons.
- Whatever stands between the lens and the player dissolves.
- The lens never sits on top of the player: with the back to a wall it keeps about three metres and looks through the wall. Before, a cornered player was hidden or out of the picture for 4 to 6 % of a match on three of four arenas; now 0 % in the same runs.

**The finish** (`anime-post.js`, option `painted`): the distance is softer, paler and thinner in line, figures are a little lighter than the ground they stand on, and soft contact shadows sit where things meet. Flat walls, boards and roofs get brush work in the shader (`BRUSH` in `game.js`) instead of one flat colour.

**Cost and limits.** The new passes make a frame about 30 % dearer in this software renderer. Contact shadows, the dearest part, are off on touch devices and are the first thing dropped when a device is slow. Real graphics chips and real phones were not measured. Big brawls on one spot are still busy, and a lens backed into a house shows the house cut open.

## 6. The round ring, a deeper print, a clearer screen

**Blows.** The slower pace of section 5 also slowed the regular combos, and that felt heavy. Blows, their lunge, their hit stop and the stagger they cause now run on real time; everything else keeps the slower pace. Measured through the real frame loop: a light blow every 0.408 s and a heavy one every 0.92 s, the same as before section 5.

**The picture.** The world was too bright and too even: average brightness 135 to 142 against 78 to 119 in the reference pictures.

- The world is exposed lower than the figures, its brightest patches are held back and its loudest colours calmed (`grade` in `anime-post.js`, one setting per arena).
- The haze used to be laid over the darker world at full brightness and drowned the distance. It is now as deep as the world it lies on, and the blur of the distance starts farther out.
- The ground is painted flat: two or three soft greens, bare earth with a crisp ragged edge, paving with fine joints. Grass is a few drawn blades instead of a carpet (`A.quietGround`, `A.tuft`).
- Walls, roofs and boards mix their texture with a blurred copy of itself, so that they read as brush work from a few metres away.

**L’Arène des Épreuves.** A place of examination needs four things: a wall one cannot leave, open ground, gates that promise an opponent, and eyes. Ours is Guadeloupean: lime concrete with rain streaks and pen cracks, the spiral of the first islanders in bronze and on the banners, madras tiles, straw hats and head scarves on the tiers, gwo-ka drums over the north gate, carved ancestors behind them. No sign, statue, name or place comes from an existing series.

**The screen during a fight.** It follows the layout habits of arena fighters: who is where on the left, time on the right, yourself bottom left, techniques bottom right.

| Place | What |
| --- | --- |
| Top left | A slanted plate per side with its points; under it a row per fighter: portrait, name, life line, seconds until the return |
| Top right | The time on a swirl of ink |
| Bottom left | Portrait in an ink flame, lime life bar, breath and energy |
| Bottom right | One row of round emblems in ink rings, yellow dots for the charges left, the key underneath. On a touch screen they fan out round the strike button |
| Middle | Sentences on a dry brush stroke; names in the colour of their side with the sign of their class |

The emblems (`tools/forge3d/icons.js`) are bold signs that can be told apart at 40 pixels: one motif each, gold on blue for movement, violet for wards, green for healing, the colour of the element for strikes.

**Cost and limits.** The ring draws about as much as the forest (410 calls, 670 000 triangles). Real graphics chips, phones, tablets and controllers were not measured.

## 7. Eight buttons, twenty-four voices, a cleaner light

**The thumbs.** A phone showed seventeen round buttons, all the same size and many of them needed at the same moment. Now there are eight, in one fan round the thumb: a big one to strike, two small ones to jump and dodge, four techniques on an arc, one round button at the tip for the spirit and then the ultimate. What was a button of its own became the second use of another: guard is a held dodge, escape is a dodge under blows, the heavy blow and the launcher are part of the held combo, pursuit is a strike from far away. The game picks the nearest rival, a tap on a fighter picks another. Keyboard and controller keep every key.

**The ears.** Every sound was synthesized while playing and nobody spoke. Now each fighter calls out the names of their techniques; the look of a technique, its name and its sound start together. Two rules keep eight fighters intelligible: one mouth says one thing at a time and never more than three mouths speak, and the names called by the player always pass.

**The figures.** What was wrong: the painted contact shadows were guessed from nearby points and left purple stains and dots on cloth; faces stood against the sun and went flat; metal, leather, hair and cloth answered the light in the same way.

- Blender traces the contact shadows and the light of the sky for each fighter, and the forge paints them into the skin (`tools/forge3d/rays.py`).
- The key light leans towards the camera, a little on cloth and more on skin, so no face is lost against the sun. Skin has a warm half-tone before the shadow; cloth has two steps with pencil strokes at the edge.
- Metal, leather and hair look their shine up on three balls rendered in Blender (`matcap.py`): steel has a horizon, locks have a ring of light.
- Faces got a light on the cheekbone, the ridge of the nose and the lower lip, and a hollow under the cheek. Locks bend instead of breaking at an angle, with the same number of triangles.

The finer light is switched on by the game (`A.fine` in `game.js`); SIKLÒN keeps the older one.

**Limits.** The sounds were checked by measuring (loudness, attack, a speech recogniser on the names), not by ear, and the Creole has not been checked by a speaker. Real phones, tablets and graphics chips were not measured.

## 8. Version 1.1: drawn, not modelled

What was wrong: the fighters were well modelled and looked it. Soft half-tones, a round nose, round cheeks and small eyes say "statue"; an animation drawing says the same thing with a flat colour, one shadow with a hard edge and a line.

**The face.**

- Eyes are sharp, never round (1.1.1): a long narrow shape, slanted, with a point at both corners. One heavy brush stroke makes the upper lid, thin at the nose and thick outside, and runs out into a spike. The iris hangs under the lid, which cuts its top off; it is dark above and bright below, with a tall pupil and a splinter of light instead of a round spot. The lower line only grows towards the outer corner, and the brows are slanted wedges. The shape lives in `style`, `contours` and the lash strokes of `tools/forge3d/visage.py`, the iris in `dist/art/sculpted.js`.
- The jaw is a V. The nose is a ridge and a small shadow under its tip, the mouth one ink line that opens only to speak or shout.
- Skin is one colour. Shadows are shapes painted by hand under the nose, the lip and the chin. Women have three short strokes on the cheek, the heaviest fighters hard planes.
- Heads are a fifth larger, so that a face can be read across the ring.

**The body.** Light falls in two tones with one crisp edge per material, and a thin warm line where skin turns into shadow. Before the light is computed, the directions of the surface are smoothed (`_calm` in `mesh.py`), so that a shadow is one large shape instead of every fold of the model. The traced contact shadows are laid in two flat steps. Hair is a flat colour with dark partings, and its shine is a zigzag band painted by hand.

**The lines.** Ink is thicker. A fighter near the camera keeps black ink; the colour of their side comes in with distance, where it is needed to tell the sides apart.

**The places.** The world is laid down in a few tones with an edge between them, like the background plate of an animation: blue-violet in the shade, warm in the sun, clear skies. Bare earth is the one colour that is held back, because it would compete with the fighters (`CEL` in `anime-post.js`, on with `{cel:true}`).

**The ultimate.** Behind the eyes, the hands and the name, the place disappears and only drawn lines of speed are left, in the colour of the technique, redrawn twelve times a second (`streak`). With reduced motion they stand still.

SIKLÒN uses the same fighters, so their faces changed there as well; its light and its places did not.

## 9. Version 1.2: the character sheets

The line-ups of twenty fighters are now the measure: the models are compared with them side by side, same height, same angle, until face, hair, clothes, colours, weapon and stance agree. Toussaint, Léo Zéklè, Ansèlm and Yana are on none of the sheets; they keep who they were and were redrawn in the same hand.

**What the sheets have in common** (`look.py`). Warm brown skin in one tone. Heavy slanted brows, brown irises, visible ears with gold hoops. Broad shoulders and forearms, harem trousers gathered under the knee, white shin wraps, deep sandals. Matte cloth with a few large painted planes instead of small folds, wide pale or gold borders, one large plain emblem on the hanging cloth, leather pouches.

**The stance is part of the drawing.** Each fighter stands the way the sheet shows them (`SHOW` in `motion.js`): fists up, hands folded, bow drawn, a spear in each hand. `HELD` in `visage.js` says where fingers and palm point while they are calm, `rest` in `arsenal.js` how the weapon lies in the hand; both fade out as soon as a fight starts.

**Own signs.** Emblems are drawn for this game: snail spiral, wave, flame, leaf, crescent, sun with separate rays, flower, turtle, hummingbird, fort and star. Rafael's sash carries a heart-shaped snail spiral over a line and three dots. The mark in the picture he was modelled after was too close to the emblem of an existing series and was not used.

SIKLÒN uses the same fighters, so they changed there as well.
