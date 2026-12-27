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
