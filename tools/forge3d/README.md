# Forge 3D

Offline scripts that model, paint and rig KARUKERA's fighters and spirits, paint the ground textures and render the menu pictures. The game does not need them at run time.

Needs `pip install numpy scipy numba opencv-python-headless xatlas fast-simplification`, and Playwright with Chromium for the two `.js` tools.

**Fighters**

- `python3 bake.py <id …>` writes `dist/art/models/<id>.js`. `FAST=1` gives a small texture in a few seconds.
- `mesh.py`: grids with thickness, texture sheet, painting, three detail levels, file format 3. `body.py`, `suit.py`, `extras.py`: anatomy and the shared wardrobe (tops, coats, skirts, armour, hair, straps, jewellery). `visage.py`: the living face and its proportions (`style()` sets the family look). `gear.py`: weapons and other carried things.
- One recipe per fighter: `hero_toussaint.py`, `founders.py`, `attack.py`, `defense.py`, `ranged.py`, `heal.py`.
- `glb.py`: out to Blender and back, see `Docs/fighter-modelling-spec.md`.

**Menu pictures**, from the running game on `http://localhost:8765`

- `node portraits.js <folder>` then `python3 portraits.py <folder>`: standing picture and face of each fighter. Angle, light, expression and pose of each face are in the `FACE` table; `FACES=1` renders only the faces.
- `node icons.js <from> <to> <folder>`: six button pictures per fighter.

**Spirits and ground**

- `beasts.py` with `kit.py`, `paint.py` and `wear.py`: the twenty-four spirits. `ground.py --pack` repaints the arena textures into `dist/art/textures.js`.
