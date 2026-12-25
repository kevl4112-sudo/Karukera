# Art bake tools

Offline scripts that produced the four original fighters in `dist/art/models/` and the first texture set. Portraits and textures have since been replaced (see `tools/forge3d`). The game does not need them at run time.

Needs: `pip install numpy scipy scikit-image opencv-python-headless pillow fast-simplification ncnn`, the four concept sheets (set `KARUKERA_SHEETS` to their folder; file names are listed in `seg.py`), and the Real-ESRGAN x4plus-anime ncnn weights for `up.py`. Run from this folder.

1. `up.py`: cuts each figure out of its sheet and upscales it.
2. `sculpt.py <toussaint|leo|yana|anselm>`: registers back view onto front view, inflates it into a volume, skins it and writes `out_<name>.js`; copy to `dist/art/models/<name>.js`.
3. `port.py`: menu and HUD portraits.
4. `paint.py <name...>` then `pack.py`: the procedural painted texture set.
