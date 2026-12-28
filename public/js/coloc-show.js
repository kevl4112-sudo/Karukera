// La Coloc : les spectateurs emménagent, l'IA écrit les scènes, le chat vote.
import { V, damp } from './kit.js';
import { Show } from './show.js';
import { ROOM } from './coloc-scene.js';
import { EVICT, ROOMS, allowed, flaw, writeLocal } from './coloc-local.js';
import { safeName, tidy } from './moderation.js';
import { sfx } from './audio.js';

const S = 0.6, any = (l) => l[Math.floor(Math.random() * l.length)], key = (a, b) => [a.id, b.id].sort().join('|');
const REST = [V(-0.3, 0, -0.72), V(0.32, 0, -0.5), V(-0.78, 0, -0.42)], STREET = V(4.1, 0.24, -0.5), MAMIE = ROOM.entree.clone().add(V(0.52, 0, -0.62));

export class Coloc extends Show {
  constructor(stage, hud, cfg, { post }) {
    super(stage, hud, cfg, {}); this.post = post; this.slip = 0.8; this.mam.group.scale.setScalar(0.53); this.mam.group.position.copy(MAMIE); this.mam.group.rotation.y = -0.5;
    this.home = []; this.links = {}; this.log = []; this.day = 1; this.scene = 0; this.moved = 0; this.ballots = null; this.fete = null; this.shield = new Set(); this.gone = new Map(); this.focus = []; this.hud.house(1, 0, cfg.places); this.hud.queue(0);
  }
  update(dt) {
    this.clock += dt; for (const k of [...this.tasks]) { k.t += dt; const u = Math.min(1, k.t / k.d); k.f(u); if (u >= 1) { this.tasks.delete(k); k.r(); } }
    this.mam.update(dt); for (const a of this.actors) { a.update(dt); a.face.gaze.set(damp(a.face.gaze.x, a.eyes ?? Math.sin(this.clock * 0.5 + a.slot) * 0.3, 6, dt), 0.05, 0); }
    this.stage.rage = damp(this.stage.rage, this.raging ? 1 : 0, 4, dt); this.mam.rage = damp(this.mam.rage, this.raging || this.hot ? 0.7 : 0, 6, dt); this.tags();
  }
  tags() {
    const close = this.focus.length > 0, L = close ? this.focus : [...this.actors];
    this.hud.tags(L.filter((a) => !a.vel && a.group.scale.x > 0.4).map((a, i) => ({ name: (a.shield ? '🛡 ' : '') + a.name, big: close, ...this.stage.project(a.group.position.clone().add(close ? V(0, -0.1, 0.25) : V(0, (a.costume === 'escargot' ? 1.5 : 1.4) + (i % 2) * 0.17, 0))) })).filter((o) => o.x > 4 && o.x < 97 && (close || o.y > 25)));
  }
  /* — Chat — */
  comment(id, name, raw, costume) {
    const text = String(raw ?? '').trim();
    if (this.ballots) { const m = /^([12])[\s!.]*$/.exec(text); if (m) { this.ballots.set(id, +m[1] - 1); return 'vote'; } }
    const me = this.home.find((v) => v.id === id);
    if (me) { const o = tidy(text, 60); if (o.split(' ').length < 2 || !allowed(o)) return false; me.order = o; this.hud.toast(`${me.name} reçoit un ordre`, 'follow'); return 'ordre'; }
    const f = flaw(text); if (!f || this.banned(id)) return false; const q = this.queue.find((x) => x.id === id); if (q) { q.flaw = f; return 'file'; }
    const item = { id, name, flaw: f, costume, vip: this.pass.delete(id) }; if (item.vip) this.queue.splice(this.queue.filter((x) => x.vip).length, 0, item); else if (this.queue.length < this.cfg.fileMax) this.queue.push(item); else return false;
    this.hud.queue(this.queue.length, this.queue[0].name); return 'file';
  }
  gift(id, name, e) {
    const total = (e.coins || 1) * (e.count || 1), tier = [...this.cfg.cadeaux].sort((a, b) => b.piecesMin - a.piecesMin).find((g) => total >= g.piecesMin) ?? this.cfg.cadeaux[0], me = this.home.find((v) => v.id === id), i = this.queue.findIndex((q) => q.id === id); sfx.gift(); this.hud.flash(tier.action);
    if (tier.action === 'fete') { this.fete = name; this.hud.toast(`${name} lance une fête`, 'gift'); }
    else if (tier.action === 'immunite') { if (me) me.shield = true; else this.shield.add(id); this.hud.toast(me ? `${name} est à l’abri du vote` : `${name} : immunité dès ton arrivée`, 'gift'); }
    else this.hud.toast(me ? `Merci ${name} !` : i >= 0 ? `${name} emménage en premier` : `${name} : écris « je suis… » + ton défaut`, 'gift');
    if (!me) { if (i > 0) { const [q] = this.queue.splice(i, 1); q.vip = true; this.queue.splice(this.queue.filter((x) => x.vip).length, 0, q); this.hud.queue(this.queue.length, this.queue[0].name); } else if (i < 0) this.pass.add(id); }
  }
  /** Une personne expulsée laisse sa place pendant une journée entière. */
  banned(id) { return this.gone.has(id) && this.day < this.gone.get(id) + 2; }
  /* — Saison : gardée d'un live à l'autre — */
  async online(state) {
    if (state === 'demo' || this.keep) return; this.keep = true;
    try { const s = await (await fetch('/api/saison')).json(); if (!s || this.home.length) return; this.day = Number(s.day) || 1; this.links = s.links ?? {}; this.log = Array.isArray(s.log) ? s.log.slice(-60) : []; for (const r of (s.home ?? []).slice(0, this.cfg.places)) { const f = flaw(r.flaw); if (f) this.settle({ id: String(r.id), name: safeName(r.name), flaw: f, costume: r.costume, shield: r.shield, since: r.since }); } this.hud.house(this.day, this.home.length, this.cfg.places); } catch (e) { console.warn('saison', e); }
  }
  save() { if (this.keep) this.post('/api/saison', { day: this.day, links: this.links, log: this.log.slice(-60), home: this.home.filter((v) => v.id !== 'moi').map(({ id, name, flaw: f, costume, shield, since }) => ({ id, name, flaw: f, costume, shield, since })) }).catch(() => {}); }
  /* — Déplacements — */
  settle(q, at) { const room = this.freeRoom(), v = this.spawn(q, at ?? ROOM[room].clone().add(REST[this.home.filter((x) => x.room === room).length % 3])); Object.assign(v, { id: q.id, flaw: q.flaw, shield: q.shield, since: q.since ?? this.day, last: this.clock + Math.random(), room, slot: 0 }); v.group.scale.setScalar(S); this.home.push(v); return v; }
  freeRoom(not) { const n = (r) => this.home.filter((v) => v.room === r).length; return ROOMS.filter((r) => r !== not && r !== 'entree' && r !== 'confessionnal').sort((a, b) => n(a) - n(b) || Math.random() - 0.5)[0]; }
  stroll(v, to, k = 1, face) { return this.walk(v, to, Math.max(0.3, v.group.position.distanceTo(to) * 0.62) * k, face); }
  async go(v, room, spot, face = 0) {
    const to = ROOM[room].clone().add(spot); v.act = 'idle'; v.eyes = undefined;
    if (v.room !== room) { await this.stroll(v, this.stage.door3(v.room)); await this.tween(0.16, (u) => v.group.scale.setScalar(S * (1 - u * 0.95))); v.room = room; v.group.position.copy(this.stage.door3(room)); sfx.pop(); await this.tween(0.16, (u) => v.group.scale.setScalar(S * (0.05 + u * 0.95))); v.bump(3); }
    await this.stroll(v, to, 1, face);
  }
  clear(room, keep) { return Promise.all(this.home.filter((v) => v.room === room && !keep.includes(v)).map((v) => { const r = this.freeRoom(room), i = this.home.filter((x) => x.room === r).length; return this.go(v, r, REST[i % 3], (Math.random() - 0.5) * 0.8); })); }
  /* — Déroulé — */
  async loop() {
    await this.wait(0.4);
    for (;;) {
      try {
        const n = this.home.length, room = n < this.cfg.places;
        if (this.rageAsked) await this.inspection(); else if (this.fete) await this.party();
        else if (this.queue.length && room && (n < 3 || this.moved < 2)) { this.moved++; await this.moveIn(this.queue.shift()); }
        else if (n < 2) await this.ad(); else if (this.scene >= this.cfg.scenesParJour) await this.night(); else { this.moved = 0; this.scene++; await this.play(); }
      } catch (e) { console.error('[coloc]', e); this.wide(); await this.wait(0.5); }
    }
  }
  wide() { this.focus = []; this.hud.bubble(null); this.hud.headline(null); this.hud.vote(null); this.stage.shot(null); this.hot = false; for (const v of this.home) { v.act = 'idle'; v.face.set('neutral'); v.face.talk = 0; v.eyes = undefined; } this.mam.pose('idle'); this.mam.mood('neutral'); }
  mamie(text, timbre = 0.8) { return this.say('mam', this.mam, text, { real: true, pitch: 0.95, timbre }); }
  async ad() { this.stage.shot('entree'); this.mam.pose('welcome'); this.mam.mood('happy'); await this.mamie(any(['Chambre à louer ! Écrivez « je suis », et votre pire défaut.', 'Il me reste des lits. Les gens parfaits, passez votre chemin !', 'Qui emménage ? Je veux un défaut, et un loyer.'])); this.wide(); await this.tween(2.2, () => {}); }
  async moveIn(q) {
    this.hud.queue(this.queue.length, this.queue[0]?.name); if (this.shield.delete(q.id)) q.shield = true; this.stage.shot('entree'); const v = this.settle(q, STREET); v.room = 'entree'; v.group.rotation.y = -PI2; this.hud.house(this.day, this.home.length, this.cfg.places);
    sfx.door(); this.mam.pose('listen'); this.mam.mood('listen'); await this.walk(v, ROOM.entree.clone().add(V(0.95, 0, -0.12)), 0.8); await this.walk(v, ROOM.entree.clone().add(V(-0.36, 0, -0.3)), 0.75, 0.45); this.focus = [v]; this.hud.headline(`Nouveau coloc : ${v.name}`);
    v.act = 'talk'; await this.say('viz', v, `Bonjour, ${v.flaw}.`, this.voice(v)); v.act = 'party'; v.face.set('happy'); this.mam.pose('soft'); this.mam.mood('think'); await this.mamie(any(['Au moins, c’est honnête. Tiens, tes clés.', 'Encore un cas. Troisième étage, et sans bruit !', 'Magnifique. Les autres vont adorer. Ou pas.', 'Je note ça dans le bail. Allez, monte.']));
    sfx.win(); this.stage.confetti(v.group.position.clone().add(V(0, 1.3, 0.4)), 40); this.hud.toast(`${v.name} emménage`, 'follow'); this.wide(); const r = this.freeRoom(); await this.go(v, r, REST[this.home.filter((x) => x.room === r).length % 3]); this.save();
  }
  voice(v) { let h = 0; for (const c of v.id) h = (h * 31 + c.codePointAt(0)) % 997; return { real: true, pitch: 1.2 + h % 7 * 0.12, timbre: 0.75 + h % 9 * 0.12 }; }
  /** Prépare la scène suivante pendant que la précédente se joue : pas de blanc à l'antenne. */
  draft() {
    const L = [...this.home].sort((a, b) => Boolean(b.order) - Boolean(a.order) || a.last - b.last), a = L[0], solo = Math.random() < 0.24 && !this.wasSolo, b = solo ? null : any(L.slice(1, 5)); this.wasSolo = solo; a.last = this.clock; if (b) b.last = this.clock - 5;
    const order = a.order; a.order = null; const ids = [a.id, b?.id], card = (v) => v && { name: v.name, flaw: v.flaw }, req = { a: card(a), b: card(b), link: b ? this.links[key(a, b)] ?? 0 : 0, order, memories: this.log.filter((m) => m.ids.some((i) => ids.includes(i))).slice(-6).map((m) => m.text) };
    return { a, b, text: this.post('/api/scene', req).catch(() => null).then((r) => r ?? writeLocal(req)) };
  }
  async play() {
    const ok = (d) => d && this.home.includes(d.a) && (!d.b || this.home.includes(d.b)), d = ok(this.next) ? this.next : this.draft(), { a, b } = d; this.next = null; const s = await d.text; this.next = this.draft();
    this.stage.shot(s.room, !b); this.hud.headline(s.title); await Promise.all([this.clear(s.room, [a, b]), this.go(a, s.room, b ? V(-0.44, 0, -0.22) : V(0, 0, -0.35), b ? 0.62 : 0), b && this.go(b, s.room, V(0.44, 0, -0.22), -0.62)]);
    this.focus = b ? [a, b] : [a]; if (b) { a.eyes = 0.45; b.eyes = -0.45; }
    for (const l of s.lines) { const v = l.who === 'B' && b ? b : a, o = v === a ? b : a; v.act = 'talk'; v.face.set(s.link < 0 ? 'angry' : 'happy'); if (o) { o.act = 'idle'; o.face.set(any(s.link < 0 ? ['shock', 'angry', 'think'] : ['happy', 'think', 'soft'])); } await this.say(v === a ? 'viz' : 'mam', v, l.text, this.voice(v)); v.face.talk = 0; v.act = 'idle'; await this.wait(0.2); }
    if (b) { const k = key(a, b); this.links[k] = Math.max(-3, Math.min(3, (this.links[k] ?? 0) + s.link)); if (s.link > 0) { a.act = b.act = 'party'; sfx.win(); this.hud.stamp('ALLIANCE', `${a.name} + ${b.name}`, true); } else if (s.link < 0) { this.stage.kick(0.5); sfx.bonk(); this.stage.burst(ROOM[s.room].clone().add(V(0, 0.95, 0.1)), 'star', 9); this.hud.stamp('EMBROUILLE', `${a.name} ⚡ ${b.name}`, false); } }
    this.log.push({ ids: [a.id, b?.id].filter(Boolean), text: s.memory }); this.log = this.log.slice(-60); this.save(); await this.wait(1.3); this.wide(); await this.wait(1.1);
  }
  async night() {
    this.scene = 0; const pop = (v) => this.home.reduce((n, o) => n + (o === v ? 0 : this.links[key(v, o)] ?? 0), Math.random() * 0.5), N = this.home.filter((v) => !v.shield).sort((a, b) => pop(a) - pop(b)).slice(0, 2);
    if (this.home.length > 2 && N.length === 2) {
      this.stage.shot('salon'); this.hud.headline('Qui reste dans la coloc ?'); await Promise.all([this.clear('salon', N), ...N.map((v, i) => this.go(v, 'salon', V(i ? 0.44 : -0.44, 0, -0.22), i ? -0.3 : 0.3))]); this.focus = N; for (const v of N) { v.act = 'scared'; v.face.set('scared'); }
      this.ballots = new Map(); const n = () => { const c = [0, 0]; for (const i of this.ballots.values()) c[i]++; return c; }; sfx.rage();
      for (let t = this.cfg.dureeVote; t > 0; t--) { this.hud.vote({ names: N.map((v) => v.name), n: n(), left: t }); if (t <= 5) sfx.tick(); await this.wait(1); }
      const c = n(), tie = c[0] === c[1]; this.ballots = null; this.hud.vote(null);
      if (tie && !this.queue.length) { this.hud.stamp('ÉGALITÉ', 'tout le monde reste', true); sfx.win(); await this.wait(1.6); } else await this.evict(N[tie ? Math.floor(Math.random() * 2) : c[0] < c[1] ? 0 : 1], c);
    }
    this.wide(); this.day++; for (const v of this.home) v.shield = false; this.hud.house(this.day, this.home.length, this.cfg.places); this.hud.banner(`JOUR ${this.day}`); this.save(); await this.wait(2);
  }
  async evict(v, c) {
    const m = this.mam; this.focus = [v]; this.stage.shot('entree'); this.hud.headline(`${v.name} quitte la coloc`); await this.go(v, 'entree', V(-0.5, 0, -0.1), 0.5); v.act = 'scared'; v.face.set('scared'); m.pose('angry'); m.mood('angry'); this.hot = true; await this.mamie(any(EVICT)); m.face.talk = 0;
    m.pose('windup'); await this.wait(0.42); m.pose('release'); sfx.whoosh(); await this.wait(0.1); const from = m.savate.getWorldPosition(V()), to = v.group.position.clone().add(V(0, 0.85, 0.15)); m.savate.visible = false; await this.fly(from, to, 0.24, 0.1);
    sfx.bonk(); sfx.fly(); this.stage.kick(1); this.stage.burst(to); this.focus = []; this.home = this.home.filter((x) => x !== v); this.gone.set(v.id, this.day); v.launch(V(1.2, 6.2, 3.4)); this.stage.shot(null); this.hud.bubble(null); const days = this.day - v.since + 1; this.hud.stamp('DEHORS', `${days} jour${days > 1 ? 's' : ''} dans la coloc`, false); this.hud.house(this.day, this.home.length, this.cfg.places); if (this.next && (this.next.a === v || this.next.b === v)) this.next = null;
    for (const k of Object.keys(this.links)) if (k.split('|').includes(v.id)) delete this.links[k]; for (const o of this.home) if (Math.random() < 0.5) { o.act = 'party'; o.face.set('happy'); } await this.wait(1.6); m.savate.visible = true; this.drop(v); await this.wait(0.6);
  }
  async party() {
    const who = this.fete; this.fete = null; this.wide(); this.hud.banner('FÊTE SURPRISE'); this.stage.disco = 7; sfx.win(); for (const v of this.home) { v.act = 'party'; v.face.set('happy'); } this.mam.dance = 1; this.mam.mood('happy');
    for (let i = 0; i < 6; i++) { this.stage.confetti(ROOM[any(ROOMS)].clone().add(V(0, 1.3, 0.2)), 26); if (i === 2) sfx.gift(); await this.wait(1.1); } this.mam.dance = 0; this.log.push({ ids: this.home.map((v) => v.id), text: `${who} a payé une fête à tout l’immeuble` }); this.wide(); await this.wait(0.6);
  }
  async inspection() {
    this.rageAsked = false; this.wide(); this.raging = true; this.hud.likes(0); this.hud.banner('MAMIE DÉBARQUE'); sfx.rage(); this.stage.kick(1); this.mam.pose('furious'); this.mam.mood('furious'); for (const v of this.home) { v.act = 'scared'; v.face.set('shock'); }
    const cry = this.mamie('INSPECTION ! Qui a caché de la vaisselle sous son lit ?', 0.7), all = [];
    for (let i = 0; i < 12; i++) { const to = ROOM[any(ROOMS)].clone().add(V((Math.random() - 0.5) * 1.7, 0.1, 0)); all.push(this.fly(to.clone().add(V(1, 5, 3)), to, 0.55, 0).then(() => { sfx.bonk(); this.stage.kick(0.4); this.stage.burst(to, 'puff', 5); })); await this.wait(0.18); }
    await Promise.all([cry, ...all]); this.raging = false; this.wide(); await this.wait(0.6);
  }
}
const PI2 = Math.PI / 2;
