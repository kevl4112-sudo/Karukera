# Forge 3D

Offline scripts that model, paint and rig KARUKERA's fighters and spirits, paint the ground textures and render the menu pictures. The game does not need them at run time.

Needs `pip install numpy scipy numba scikit-image pillow opencv-python-headless xatlas fast-simplification`, `bpy` (Blender as a Python module) for the light, and Playwright with Chromium for the two `.js` tools.

**Fighters**

- `python3 bake.py <id …>` writes `dist/art/models/<id>.js`. `FAST=1` gives a small texture in a few seconds.
- `mesh.py`: grids with thickness, texture sheet, painting, three detail levels, file format 3; it smooths the surface directions (`_calm`) so that shadows fall in large shapes, and lays the traced light in flat steps. `body.py`, `suit.py`, `extras.py`: anatomy and the shared wardrobe (tops, coats, skirts, armour, hair, straps, jewellery). `visage.py`: the living face and its proportions (`style()` sets the family look, `face_paint()` draws the shadows and lines of the face). `gear.py`: weapons and other carried things.
- One recipe per fighter: `founders.py`, `attack.py`, `defense.py`, `ranged.py`, `heal.py`. What the character sheets have in common (skin and leather colours, hoops, harem trousers over shin wraps, sandals, pouches, sashes, large plain emblems) is in `look.py`.
- `rays.py`: Blender's Cycles traces the contact shadows and the light of the sky on each fighter; `mesh.py` paints them into the skin. About a minute per fighter. Without `bpy` the forge falls back on an estimate that is quicker and dirtier (`FORGE_NOBPY=1` forces it).
- `matcap.py`: three balls rendered in Cycles, metal, leather and hair, that the figure shader looks its shines up on (`dist/art/maps/matcap.webp`).
- `glb.py`: out to Blender and back, see `Docs/fighter-modelling-spec.md`.

**Menu pictures**, from the running game on `http://localhost:8765`

- `node portraits.js <folder>` then `python3 portraits.py <folder>`: standing picture and face of each fighter. Angle, light, expression and pose of each face are in the `FACE` table; `FACES=1` renders only the faces.
- `CARDS=1 node portraits.js <folder>` then `python3 portraits.py <folder>`: the tall card of each fighter (`<id>_c.webp`).
- `node icons.js <from> <to> <folder>`: six button pictures per fighter, composed for round frames; copy them to `dist/art/signs`.
- `node maps.js <folder>` then `python3 maps.py <folder>`: the picture of each arena, large and small.
- `python3 ui.py`: ink rings, flame, gold frames and button plates (`dist/art/ui/*.svg`).

**Spirits and ground**

- `beasts.py` with `kit.py`, `paint.py` and `wear.py`: the twenty-four spirits. `ground.py --pack` repaints the arena textures into `dist/art/textures.js`. `lush.py` paints the second set (house fronts, nets, plates, ferns) into `dist/art/textures-lush.js`, `sky.py` the painted skies.
