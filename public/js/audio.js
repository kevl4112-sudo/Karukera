// Son entièrement synthétisé : ambiance, valse musette, effets, voix.
let ctx, out, music, noise;
export const sound = { on: false, voice: true };

export function unlock() {
  if (!ctx) {
    ctx = new (window.AudioContext || window.webkitAudioContext)();
    const comp = ctx.createDynamicsCompressor(); out = ctx.createGain(); out.gain.value = 0.9; out.connect(comp).connect(ctx.destination);
    music = ctx.createGain(); music.gain.value = 0.5; music.connect(out);
    noise = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate); const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    next = ctx.currentTime + 0.1; setInterval(schedule, 120);
  }
  ctx.resume?.(); sound.on = true; out.gain.value = 0.9;
}
export function mute() { sound.on = false; if (out) out.gain.value = 0; speechSynthesis?.cancel?.(); }
export const running = () => ctx?.state === 'running';

function tone(f0, f1, d, { type = 'sine', vol = 0.2, at = 0, to = out } = {}) {
  if (!ctx || !sound.on) return; const t = Math.max(ctx.currentTime, at || 0), o = ctx.createOscillator(), g = ctx.createGain();
  o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(20, f1), t + d);
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + 0.006); g.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(g).connect(to); o.start(t); o.stop(t + d + 0.02);
}
function hiss(f, d, { vol = 0.2, at = 0, q = 1, to = out, f1 } = {}) {
  if (!ctx || !sound.on) return; const t = Math.max(ctx.currentTime, at || 0), s = ctx.createBufferSource(), b = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = noise; b.type = 'bandpass'; b.Q.value = q; b.frequency.setValueAtTime(f, t); if (f1) b.frequency.exponentialRampToValueAtTime(f1, t + d);
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + d); s.connect(b).connect(g).connect(to); s.start(t, Math.random() * 0.4); s.stop(t + d + 0.02);
}
let next = 0, step = 0;
// Valse musette : basse, accords et accordéon (deux anches légèrement désaccordées).
const CH = [[110, 262, 330], [110, 262, 330], [147, 294, 349], [147, 294, 349], [165, 247, 415], [165, 247, 415], [110, 262, 330], [110, 262, 330]], TUNE = [659, 0, 587, 523, 0, 494, 587, 0, 523, 440, 0, 0, 494, 523, 587, 659, 0, 494, 523, 0, 587, 440, 0, 0];
const reed = (f, d, vol, at) => { for (const k of [0.996, 1.004]) tone(f * k, f * k, d, { type: 'sawtooth', vol: vol / 2, at, to: music }); };
function schedule() {
  if (!sound.on || ctx.state !== 'running') { next = ctx.currentTime + 0.1; return; }
  if (next < ctx.currentTime - 0.5) next = ctx.currentTime + 0.05;
  while (next < ctx.currentTime + 0.3) { const i = step++ % 48, c = CH[Math.floor(i / 3) % 8], b = i % 3; if (!b) tone(c[0], c[0], 0.3, { type: 'triangle', vol: 0.16, at: next, to: music }); else { reed(c[1], 0.13, 0.03, next); reed(c[2], 0.13, 0.03, next); hiss(5200, 0.03, { vol: 0.015, at: next, to: music }); } const n = TUNE[i % 24]; if (n && i < 42) reed(n, 0.42, 0.045, next); next += 0.31; }
}
const seq = (notes, gap, o) => notes.forEach((n, i) => tone(n, n, o.d ?? 0.25, { ...o, at: ctx ? ctx.currentTime + i * gap : 0 }));
export const sfx = {
  pop: () => tone(380, 760, 0.1, { vol: 0.14 }), step: () => hiss(420, 0.06, { vol: 0.1 }),
  whoosh: () => hiss(500, 0.4, { vol: 0.5, f1: 2600, q: 1.4 }), bonk: () => { tone(210, 60, 0.28, { vol: 0.6, type: 'triangle' }); hiss(1900, 0.1, { vol: 0.55 }); }, fly: () => tone(520, 1500, 0.8, { vol: 0.1, type: 'triangle' }),
  splat: () => { hiss(900, 0.22, { vol: 0.55, f1: 240 }); tone(170, 70, 0.16, { vol: 0.3, type: 'triangle' }); }, coo: () => { tone(330, 390, 0.12, { vol: 0.06 }); hiss(1500, 0.12, { vol: 0.08 }); },
  tick: () => tone(900, 880, 0.04, { vol: 0.07, type: 'square' }), win: () => seq([523, 659, 784, 1047, 1319], 0.085, { vol: 0.17, type: 'triangle' }), lose: () => seq([330, 294, 262, 175], 0.13, { vol: 0.15, type: 'sawtooth', d: 0.2 }),
  gift: () => seq([784, 988, 1175, 1568], 0.06, { vol: 0.13 }), door: () => { tone(150, 260, 0.32, { vol: 0.05, type: 'sawtooth' }); hiss(300, 0.15, { vol: 0.25 }); }, rage: () => { tone(70, 190, 1.1, { vol: 0.35, type: 'sawtooth' }); hiss(200, 1, { vol: 0.4, f1: 900 }); }, 
};

/** Meilleure voix française disponible sur la machine (Edge propose les plus naturelles). */
function frenchVoice() {
  const v = window.speechSynthesis?.getVoices?.().filter((x) => /^fr/i.test(x.lang)) ?? [];
  const rank = (x) => (/natural|neural|premium|enhanced/i.test(x.name) ? 4 : 0) + (/denise|eloise|vivienne|amelie|audrey|aurelie|hortense|marie|google/i.test(x.name.normalize('NFD')) ? 2 : 0) + (/fr-FR/i.test(x.lang) ? 1 : 0);
  return v.sort((a, b) => rank(b) - rank(a))[0];
}
/** Durée de lecture confortable, en secondes. */
export const readTime = (text) => Math.min(6, 0.9 + text.length * 0.047);

/** Fait parler un personnage. onLevel(0..1) anime la bouche. Résout quand c'est fini. */
export function speak(text, { pitch = 1, real = false, timbre = 0.8, onLevel = () => {} } = {}) {
  const dur = readTime(text), t0 = performance.now(); let done = false, max = dur;
  return new Promise((resolve) => {
    const end = () => { if (done) return; done = true; onLevel(0); resolve(); };
    const voice = real && sound.on && sound.voice ? frenchVoice() : null;
    if (voice) {
      const u = new SpeechSynthesisUtterance(text); Object.assign(u, { voice, lang: voice.lang, pitch: timbre, rate: 1.08 }); max = dur * 2 + 3;
      u.onend = () => setTimeout(end, 250); u.onerror = () => { max = dur; }; speechSynthesis.cancel(); speechSynthesis.speak(u);
    }
    let last = -1;
    const loop = () => {
      if (done) return; const t = (performance.now() - t0) / 1000; if (t >= max) return end();
      const k = Math.floor(t / 0.105), ch = text[Math.floor(k * 2.2)] ?? '', quiet = /[\s,.!?…:]/.test(ch) || (!voice && t > dur - 0.4);
      if (k !== last) { last = k; if (!voice && !quiet && ch) { const f = (150 + (ch.toLowerCase().charCodeAt(0) % 13) * 9) * pitch; tone(f, f * (0.86 + Math.random() * 0.3), 0.11, { type: 'sawtooth', vol: 0.05 }); tone(f * 2.5, f * 2.2, 0.08, { type: 'triangle', vol: 0.05 }); } }
      onLevel(quiet ? 0.08 : 0.35 + 0.6 * Math.abs(Math.sin(k * 2.3 + (t % 0.105) * 14))); requestAnimationFrame(loop);
    };
    loop();
  });
}
