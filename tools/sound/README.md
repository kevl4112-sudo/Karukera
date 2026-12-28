# The sound workshop

Makes everything in `dist/sound`. Nothing here is needed to play.

```
pip install kokoro-onnx pyworld scipy soundfile "setuptools<81"      # voices
apt install fluidsynth fluid-soundfont-gm ffmpeg                      # instruments, MP3
node names.cjs out/voices/names.json                                  # the names to call out
python voices.py kokoro.onnx voices.bin out/voices [fighter ids|ring] # model files: releases of github.com/thewh1teagle/kokoro-onnx
python sfx.py out/effects [name ...]
python music.py out/music
python pack.py out/effects out/voices out/music <version>             # writes dist/sound
```

- **voices.py** turns Creole spelling into phonemes (`ipa`), speaks them with a mix of two stock voices per fighter (table `W`: mix, tempo, pitch, throat, roughness), then `shout` raises the pitch curve and the effort with the WORLD vocoder. The model does not know Creole: names are pronounced by rule, and a speaker of Creole has not checked them yet.
- **sfx.py** builds each effect from layers (noise, struck metal, skins, sampled instruments). `master` in `kit.py` moves the energy to where small loudspeakers can play it and brings all effects to one loudness.
- **music.py** writes the drum patterns, bass and flute as notes, renders them and cuts exact loops.
- **pack.py** joins the clips into a few files and writes `map.js` with the start and length of each one.
