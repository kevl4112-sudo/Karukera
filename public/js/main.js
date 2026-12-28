import { Stage } from './scene.js';
import { Hud } from './hud.js';
import { Show } from './show.js';
import { prepare } from './characters.js';
import { unlock, mute, sound, sfx } from './audio.js';
import { isClean, isExcuse } from './moderation.js';

const $ = (id) => document.getElementById(id), query = new URLSearchParams(location.search), LIVE = query.has('live');
document.body.classList.toggle('live', LIVE);

async function boot() {
  const cfg = await (await fetch('config.json')).json();
  await Promise.race([Promise.all([document.fonts.load('40px "Titan One"'), document.fonts.load('700 16px "Nunito"')]), new Promise((r) => setTimeout(r, 2500))]).catch(() => {});
  const mobile = matchMedia('(pointer: coarse)').matches, stage = new Stage($('gl'), { mobile }), hud = new Hud(cfg);
  await prepare((u) => { $('load').textContent = `Mamie met ses bigoudis… ${Math.round(u * 100)} %`; });
  let online = false;
  const judge = async (excuse) => { if (!online) return null; const r = await fetch('/api/judge', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ excuse }), signal: AbortSignal.timeout(11000) }); return r.ok ? r.json() : null; };
  const show = new Show(stage, hud, cfg, { judge }); window.jeu = { show, stage };

  const fit = () => { const b = $('stage').getBoundingClientRect(); if (b.width && b.height) stage.resize(b.width, b.height); }; const ro = new ResizeObserver(fit); ro.observe($('stage')); fit();
  let last = performance.now(); const frame = (now) => { const raw = (now - last) / 1000, dt = Math.min(0.1, raw); last = now; show.update(dt); stage.update(dt); stage.render(dt); requestAnimationFrame(frame); }; requestAnimationFrame(frame);
  $('load').remove();

  /* — Démo : faux spectateurs, uniquement sans compte TikTok — */
  const BOTS = [['Lola_75', 'Mamie pardon, un escargot traversait la rue et je l’ai attendu', 'escargot'], ['kenzo_93', 'Il n’y avait plus de métro'], ['Jules.lyon', 'J’ai ramené des croissants tout chauds pour toi, la plus belle des mamies', 'fromage'], ['naomie', 'Mon téléphone n’avait plus de batterie'], ['Jordan59', 'Un coq a chanté trop tôt, alors je croyais que c’était déjà demain', 'coq'], ['Maëva', 'J’étais à la bibliothèque pour réviser'], ['Teddy_13', 'Un pigeon m’a volé mon ticket, j’ai dû négocier avec toute sa famille', 'pigeon'], ['clara', 'J’ai aidé un touriste à retrouver la tour Eiffel, elle avait bougé', 'fraise'], ['Enzo', 'C’est la faute de mon cousin je te jure'], ['Anaïs', 'Je suis parti chercher ton cadeau d’anniversaire, mais c’est une surprise', 'requin']];
  let demo = false, bi = 0, nextBot = 1; const bots = () => { if (demo && !document.hidden) { if (show.queue.length < 2 && --nextBot <= 0) { const [name, text, costume] = BOTS[bi++ % BOTS.length]; show.event({ type: 'comment', id: `${name}${bi}`, name, text, costume }); nextBot = 3; } if (Math.random() < 0.6) show.event({ type: 'like', name: 'démo', count: 1 + Math.floor(Math.random() * 6) }); } }; setInterval(bots, 1000);

  /* — Régie : tout est cliquable pour tester — */
  let test = 0;
  $('form').addEventListener('submit', (ev) => { ev.preventDefault(); const t = $('excuse').value.trim(); if (!t) return; const ok = isExcuse(t); $('hint').textContent = !isClean(t) ? 'Ce message est filtré, il ne passera pas à l’antenne.' : !ok ? 'Il faut au moins trois mots pour convaincre Mamie.' : 'Ton excuse passe en priorité.'; if (!ok) return; const id = `moi${++test}`; show.pass.add(id); show.event({ type: 'comment', id, name: $('who').value || 'Toi', text: t }); $('excuse').value = ''; $('excuse').blur(); });
  if (!LIVE) { $('gifts').addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (!b) return; const g = cfg.cadeaux.find((x) => x.action === b.dataset.action); show.event({ type: 'gift', id: `don${++test}`, name: $('who').value || 'Toi', gift: g.exemple, coins: g.piecesMin, count: 1 }); }); $('gl').addEventListener('pointerdown', () => show.event({ type: 'like', name: 'Toi', count: 10 })); }
  const paint = () => { $('sound').setAttribute('aria-pressed', sound.on); $('sound').querySelector('span').textContent = sound.on ? 'Son activé' : 'Activer le son'; };
  $('sound').addEventListener('click', () => { sound.on ? mute() : (unlock(), sfx.win()); paint(); });
  if (LIVE) { unlock(); addEventListener('pointerdown', unlock); } window.speechSynthesis?.getVoices?.(); if (query.get('voix') === 'non') sound.voice = false;

  /* — Liaison avec le serveur local — */
  const apply = (m) => { online = true; demo = m.state === 'demo'; const s = { demo: ['Démo', 'demo'], live: ['En direct', 'live'], connecting: ['Connexion…', 'wait'], waiting: ['En attente du live', 'wait'] }[m.state] ?? ['…', 'wait']; hud.mode(...s); };
  const offline = () => { hud.mode('Démo', 'demo'); demo = true; };
  if (!/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) return offline();
  const link = () => { const ws = new WebSocket(`ws://${location.host}/ws`); ws.onmessage = (e) => { const m = JSON.parse(e.data); m.type === 'status' ? apply(m) : show.event(m); }; ws.onclose = () => { online = false; hud.mode('Serveur arrêté', 'wait'); demo = false; setTimeout(link, 2000); }; }; link();
}
boot().catch((e) => { console.error(e); const l = $('load'); if (l) l.textContent = 'La 3D ne démarre pas sur cet appareil. Essaie avec Chrome ou Edge à jour.'; });
