# Credits

Everything the games load from outside this project:

| What | Licence | Where |
| --- | --- | --- |
| three.js r160 | MIT | `dist/vendor/three.min.js`, `dist/vendor/LICENSE-three.txt` |
| Bangers (typeface) | SIL Open Font License 1.1 | `dist/vendor/fonts`, `LICENSE-bangers-OFL.txt` |
| Protest Revolution and Protest Strike (typefaces, used by SIKLÒN) | SIL Open Font License 1.1 | `dist/vendor/fonts`, `LICENSE-protest-OFL.txt`; from the npm packages `@fontsource/protest-revolution` and `@fontsource/protest-strike` 5.3.1 |
| Barlow Condensed (typeface) | SIL Open Font License 1.1 | `dist/vendor/fonts`, `LICENSE-barlow-condensed-OFL.txt` |

No third-party models, textures or animations are used, and no recording of a real performance. The fighters, spirits, weapons, arenas, icons and portraits are made by the scripts in `tools/` or by the game itself.

The sounds in `dist/sound` were made with these free programs. Nothing of the programs themselves ships with the games, only what they produced:

| Program or data | Licence | Used for |
| --- | --- | --- |
| Kokoro-82M (speech model, stock voices), through `kokoro-onnx` | Apache 2.0, MIT | The voices. Each fighter is a mix of two of its stock voices, reshaped afterwards; no real person is imitated |
| WORLD vocoder, through `pyworld` | BSD, MIT | Pitch, throat and shout of each voice |
| FluidR3 GM (instrument samples) with FluidSynth | MIT, LGPL 2.1 | Drums, flute, bass and percussion in the music and in some effects |
| NumPy, SciPy, SoundFile, FFmpeg | BSD, BSD, BSD, LGPL | Synthesis, mixing, MP3 |
| Blender 5 with Cycles, through `bpy` | GPL (its output is free of it) | Contact shadows and painted light on the fighters, the three shine balls in `dist/art/maps/matcap.webp` |

A new external asset must be CC0 or carry a similarly open licence, and must be added to this table with its source.
