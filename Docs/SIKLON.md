# SIKLÒN

The second game in this repository: a duel in an arena, teams of three, one life bar, cinematic techniques. It has its own page (`dist/siklon.html`) and its own rules (`dist/siklon/`). It shares the twenty-four fighters, their techniques, spirits and effects (`dist/art/`) and a few systems with KARUKERA. KARUKERA itself is unchanged.

`python3 -m http.server 8000 --directory dist`, then open `http://localhost:8000/siklon.html`.

## How it plays

- **Teams of three** share one life bar, one breath (energy), one guard and four escapes. The leader fights, partners come in for one action or take over, also in the middle of a string.
- **Strings** use one button. A direction on the way changes the ending: towards the foe launches, away breaks a guard, sideways sweeps. After a launch the string goes on in the air.
- **Breath.** Hold to charge. Tap, then a button: a technique, a dash, or, tapped twice, the great technique.
- **Vanish** while being hit: you reappear behind the attacker. Four, one returns every 9 seconds.
- **Lévé (awakening)** below 42% life, once a round: stronger, faster, and the great technique costs 45 instead of 70.
- **Lyannaj:** hitting and calling partners fills the link. When it is full, the great technique brings all three.
- **Bokantaj:** two dashes that meet become a contest of the faster hand.
- Two rounds of 99 seconds. Modes: Versus, Chimen (six teams in a row), Dé jouè (two players), Antrénman (training). Three difficulties. Four arenas: eye of the cyclone, crater, beach at sundown, yard under the moon.

| Action | Player 1 | Second keyboard player | Controller (Xbox names) |
| --- | --- | --- | --- |
| Move | WASD (arrows too when alone) | Arrows | Left stick |
| String | J | Num 1 | B |
| Blades | K | Num 2 | X |
| Jump | Space | Num 0 | A |
| Breath: tap / hold | L | Num 3 | Y |
| Guard, with a direction: step | Shift or I | Num . | RT |
| Vanish | F | Num 5 | LT |
| Call a partner | Q / E | Num 4 / 6 | LB / RB |
| Hand over | X / C | Num 7 / 9 | Right stick left / right |
| Techniques | 1 2 3 4 | – | D-pad |
| Dash | L, Space | Num + | Y, A |
| Great technique | 5, or L L J | Num Enter | Y Y B |
| Awaken | R | Num 8 | Right stick up |
| Pause | P or Esc | | Menu |

Touch screens get a stick, seven buttons, the four technique pictures and the partners' portraits (tap to call, hold to hand over).

## Files

| File | What it holds |
| --- | --- |
| `main.js` | Phases, rounds, modes, loop, quality steps |
| `rules.js` | Teams, movement, strings, damage, breath, vanish, partners, awakening |
| `lens.js` | The duel camera that keeps both fighters in the picture, shots for scenes |
| `scenes.js` | Entrance, great techniques, awakening, clash, last blow, victory |
| `mind.js` | The computer opponent |
| `arenas.js`, `poses.js`, `sound.js`, `input.js`, `hud.js`, `style.css` | As named |

## Tests

`node tests/siklon.cjs` runs 32 tests of the rules with the real three.js maths and stand-ins for WebGL and the page. `node tests/siklon.cjs 2/4` runs a quarter, to split them over processes. `siklon.html?test` exposes `SiklonTest`; `&stay`, `&hold`, `&nointro`, `&watch` and `&nopost` help when looking at one thing.

## Known limits

- Never run on a real graphics card, phone or controller here: pictures come from a software renderer, the controller test uses a simulated pad. Frame rate and sound are unverified.
- In about 2 to 3% of the fight a fighter's middle is outside the picture for a moment, mostly after long throws.
- Balance was measured with the computer playing itself in a few dozen matches, not with people.
- No online play.
