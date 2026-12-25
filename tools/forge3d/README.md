# Forge 3D

Offline scripts that carve, paint and rig KARUKERA's fighters and spirits, paint the ground textures and render the button pictures. The game does not need them at run time.

Needs: `pip install numpy numba opencv-python-headless xatlas fast-simplification`, and Playwright with Chromium for `icons.js`. Set `FORGE_WORK` to a scratch folder (default `./work`); face crops cut from the character sheets go in `$FORGE_WORK/art`.

- `kit.py`, `paint.py`, `body.py`, `wear.py`: distance-field modelling, fabric and face paint, anatomy and bones, hair, clothes and gear.
- `cast_attack.py`, `cast_defense.py`, `cast_ranged.py`, `cast_heal.py`: one recipe per fighter. `beasts.py`: the twenty-four spirits.
- `run.py <names>` builds, `check.py` dry-runs every garment in seconds.
- `ground.py --pack` repaints the arena textures into `dist/art/textures.js`.
- `icons.js <from> <to> <out>` renders six pictures per fighter from the running game.
