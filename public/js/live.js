// Socle commun des lives : rendu, régie, démo et liaison avec le serveur.
import { prepare } from './characters.js';
import { unlock, mute, sound, sfx } from './audio.js';

const $ = (id) => document.getElementById(id), query = new URLSearchParams(location.search), LIVE = query.has('live');
document.body.classList.toggle('live', LIVE);

async function boot({ Stage, Hud, Show, config, demoTick, submit }) {
  const cfg = await (await fetch(config)).json();
  await Promise.race([Promise.all([document.fonts.load('40px "Titan One"'), document.fonts.load('700 16px "Nunito"')]), new Promise((r) => setTimeout(r, 2500))]).catch(() => {});
  const mobile = matchMedia('(pointer: coarse)').matches, stage = new Stage($('gl'), { mobile }), hud = new Hud(cfg);
  await prepare((u) => { $('load').textContent = `Mamie met ses bigoudis… ${Math.round(u * 100)} %`; });
  let online = false;
  const post = async (path, body) => { if (!online) return null; const r = await fetch(path, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(16000) }); return r.ok ? r.json() : null; };
  const show = new Show(stage, hud, cfg, { post }); window.jeu = { show, stage };

  const fit = () => { const b = $('stage').getBoundingClientRect(); if (b.width && b.height) stage.resize(b.width, b.height); }; const ro = new ResizeObserver(fit); ro.observe($('stage')); fit();
  let last = performance.now(); const frame = (now) => { const raw = Math.max(0, (now - last) / 1000), dt = Math.min(0.1, raw); last = now; show.update(dt); stage.update(dt); stage.render(dt); requestAnimationFrame(frame); }; requestAnimationFrame(frame);
  $('load').remove();

  /* — Démo : faux spectateurs, uniquement sans compte TikTok — */
  let demo = false; setInterval(() => { if (demo && !document.hidden) { demoTick(show); if (Math.random() < 0.6) show.event({ type: 'like', name: 'démo', count: 1 + Math.floor(Math.random() * 6) }); } }, 1000);

  /* — Régie : tout est cliquable pour tester — */
  let test = 0;
  $('form').addEventListener('submit', (ev) => { ev.preventDefault(); const t = $('excuse').value.trim(); if (!t) return; const { ok, hint } = submit(show, t, $('who').value || 'Toi', ++test); $('hint').textContent = hint; if (ok) { $('excuse').value = ''; $('excuse').blur(); } });
  if (!LIVE) { $('gifts').addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (!b) return; const g = cfg.cadeaux.find((x) => x.action === b.dataset.action); show.event({ type: 'gift', id: show.me ?? `don${++test}`, name: $('who').value || 'Toi', gift: g.exemple, coins: g.piecesMin, count: 1, test: true }); }); $('gl').addEventListener('pointerdown', () => show.event({ type: 'like', name: 'Toi', count: 10 })); }
  const paint = () => { $('sound').setAttribute('aria-pressed', sound.on); $('sound').querySelector('span').textContent = sound.on ? 'Son activé' : 'Activer le son'; };
  $('sound').addEventListener('click', () => { sound.on ? mute() : (unlock(), sfx.win()); paint(); });
  if (LIVE) { unlock(); addEventListener('pointerdown', unlock); } window.speechSynthesis?.getVoices?.(); if (query.get('voix') === 'non') sound.voice = false;

  /* — Liaison avec le serveur local — */
  const apply = (m) => { online = true; demo = m.state === 'demo'; show.online?.(m.state); const s = { demo: ['Démo', 'demo'], live: ['En direct', 'live'], connecting: ['Connexion…', 'wait'], waiting: ['En attente du live', 'wait'] }[m.state] ?? ['…', 'wait']; hud.mode(...s); };
  const offline = () => { hud.mode('Démo', 'demo'); demo = true; };
  if (!/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) return offline();
  const link = () => { const ws = new WebSocket(`ws://${location.host}/ws`); ws.onmessage = (e) => { const m = JSON.parse(e.data); m.type === 'status' ? apply(m) : show.event(m); }; ws.onclose = () => { online = false; hud.mode('Serveur arrêté', 'wait'); demo = false; setTimeout(link, 2000); }; }; link();
}
export const start = (o) => boot(o).catch((e) => { console.error(e); const l = $('load'); if (l) l.textContent = 'La 3D ne démarre pas sur cet appareil. Essaie avec Chrome ou Edge à jour.'; });
