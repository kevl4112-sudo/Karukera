// La Coloc : on arrive, on se voit, on tape 1 ou 2, ça réagit. Tout le cycle tient en deux minutes environ.
import { V, damp } from './kit.js';
import { Show } from './show.js';
import { ROOM } from './coloc-scene.js';
import { EVICT, NPC, ROOMS, allowed, choice, flaw, writeLocal } from './coloc-local.js';
import { safeName, tidy } from './moderation.js';
import { Flock, makePie, makeSplat } from './pigeons.js';
import { sfx } from './audio.js';

const S = 0.6, any = (l) => l[Math.floor(Math.random() * l.length)], key = (a, b) => [a.id, b.id].sort().join('|');
const REST = [V(-0.3, 0, -0.72), V(0.32, 0, -0.5), V(-0.78, 0, -0.42)], STREET = V(4.1, 0.24, -0.5), MAMIE = ROOM.entree.clone().add(V(0.52, 0, -0.62));

export class Coloc extends Show {
  constructor(stage, hud, cfg, { post }) {
    super(stage, hud, cfg, {}); this.post = post; this.slip = 0.8; this.mam.group.scale.setScalar(0.53); this.mam.group.position.copy(MAMIE); this.mam.group.rotation.y = -0.5;
    this.home = []; this.links = {}; this.log = []; this.day = 1; this.moved = 0; this.ballots = null; this.pair = null; this.gone = new Map(); this.focus = []; this.known = new Set(); this.fresh = []; this.arrived = null;
    this.deadline = cfg.dureeJour; this.partyEnd = 0; this.lastGift = -1e3; this.lastHello = -1e3; this.lastJoin = -1e3; this.wasSolo = true; this.flock = new Flock(stage, cfg.pigeons); this.fill(); hud.queue(0);
  }
  update(dt) {
    this.clock += dt; for (const k of [...this.tasks]) { k.t += dt; const u = Math.min(1, k.t / k.d); k.f(u); if (u >= 1) { this.tasks.delete(k); k.r(); } }
    this.mam.update(dt); for (const a of this.actors) { a.update(dt); a.face.gaze.set(damp(a.face.gaze.x, a.eyes ?? Math.sin(this.clock * 0.5 + a.slot) * 0.3, 6, dt), 0.05, 0); }
    this.stage.rage = damp(this.stage.rage, this.raging ? 1 : 0, 4, dt); this.mam.rage = damp(this.mam.rage, this.raging || this.hot ? 0.7 : 0, 6, dt); this.hud.timer(this.voting ? 0 : this.deadline - this.clock);
    if (this.clock < this.partyEnd) { for (const v of this.home) if (v.act !== 'talk' && !v.vel) v.act = 'party'; if (this.clock > this.nextPop) { this.nextPop = this.clock + 0.7; const e = this.stage.view; this.stage.confetti(V(e.x + (Math.random() - 0.5) * 2, e.y + 1.2, 0.3), 26); } } else if (this.partyEnd) { this.partyEnd = 0; for (const v of this.home) if (v.act === 'party') v.act = 'idle'; }
    for (const v of this.actors) if (v.cream) { const c = v.cream; c.t += dt; c.g.scale.setScalar(c.k * Math.min(1, c.t * 14) * (c.t > 6 ? Math.max(0.01, 1 - (c.t - 6) * 2) : 1)); if (c.t > 6.5) { c.g.removeFromParent(); v.cream = null; } }
    this.flock.update(dt, this.hud.wire); this.tags();
  }
  score() { const c = [0, 0]; for (const i of this.ballots?.values() ?? []) c[i]++; return c; }
  tags() {
    const close = this.focus.length > 0, L = close ? this.focus : [...this.actors], n = this.score(), sum = n[0] + n[1], pc = (i) => (sum ? ` · ${Math.round(n[i] / sum * 100)} %` : ''), P = this.pair;
    const list = L.filter((a) => !a.vel && a.group.scale.x > 0.4).map((a, i) => { const k = P ? P.indexOf(a) : -1; return { name: k >= 0 ? `${k + 1}  ${a.name}${pc(k)}` : (a.shield ? '🛡 ' : '') + a.name + (a.npc ? ' (IA)' : ''), big: close, cls: k >= 0 ? `c${k + 1}` : '', ...this.stage.project(a.group.position.clone().add(close ? V(k < 0 ? 0 : k ? 0.17 : -0.17, 0.2, 0.3) : V(0, (a.costume === 'escargot' ? 1.5 : 1.4) + (i % 2) * 0.17, 0))) }; }).filter((o) => o.x > 4 && o.x < 97 && (close || o.y > 24));
    if (this.choices && !P) this.choices.forEach((c, i) => list.push({ name: `${i + 1}  ${c}${pc(i)}`, big: true, cls: `c${i + 1}`, x: i ? 76 : 24, y: 46 }));
    this.hud.tags(list); const F = this.flock, said = []; for (const b of [...F.birds].filter((x) => x.text).sort((x, y) => y.until - x.until)) if (said.every((o) => Math.abs(o.x - b.x) > 0.3)) said.push(b);
    this.hud.perch(F.birds.map((b) => { const s = F.streak.get(b.id) ?? 0; return { ...F.view(b.pos), name: b.name + (s > 1 ? ` ×${s}` : ''), text: said.includes(b) ? b.text : null, cls: `${b.side === null ? '' : `c${b.side + 1}`} ${b.crown ? 'gold' : ''} ${b.id === 'moi' ? 'me' : ''}` }; }));
  }
  /* — Arrivées, cadeaux, likes — */
  event(e) {
    const id = String(e.id || e.name || 'invité'), name = safeName(e.name || e.id || '');
    if (e.type === 'combo') return this.combo(id, name, e); if (e.type === 'gift') return e.test ? this.combo(id, name, { ...e, total: e.count }) : undefined;
    if (e.type === 'join') { if (this.clock - this.lastJoin < 1.1) return; this.lastJoin = this.clock; if (this.flock.land(id, name, 0)) { this.flock.say(id, this.ballots ? 'Tape 1 ou 2 !' : 'Coucou !', 5); this.arrived = name; } return; }
    if (e.type === 'follow' || e.type === 'share') this.flock.land(id, name, 1); super.event(e);
  }
  /* — Chat — */
  /** N'importe quel message fait quelque chose à l'écran : voter, emménager, diriger son personnage, ou parler par son pigeon. */
  comment(id, name, raw, costume) {
    const text = String(raw ?? '').trim(), F = this.flock; F.land(id, name, 1); if (!this.known.has(id)) { this.known.add(id); if (name !== 'Invité') this.fresh.push(name); }
    const c = choice(text, this.pair?.map((v) => v.name) ?? []); if (c !== null) { if (!this.ballots) { F.say(id, 'Prêt pour le vote !', 3); return 'tard'; } this.ballots.set(id, c); F.vote(id, c); sfx.coo(); return 'vote'; }
    const me = this.home.find((v) => v.id === id), f = flaw(text);
    if (me) { const o = tidy(text, 60); if (!allowed(o)) return false; if (me.auto && f) { me.flaw = f; me.auto = false; F.say(id, 'C’est noté !'); return 'file'; } if (o.split(' ').length < 2) return false; me.order = o; F.say(id, 'Ordre reçu !'); return 'ordre'; }
    if (!f) { const t = tidy(text, 32); if (t && allowed(t)) F.say(id, t); return false; }
    if (this.banned(id)) { F.say(id, 'Reviens au prochain jour'); return false; }
    let q = this.queue.find((x) => x.id === id); if (q) q.flaw = f; else if (this.queue.length < this.cfg.fileMax) this.queue.push(q = { id, name, flaw: f, costume }); else return false;
    const n = this.queue.indexOf(q); F.say(id, n || !this.room() ? `N° ${n + 1} sur la liste` : 'Tu emménages !', 5); this.hud.queue(this.queue.length, this.queue[0].name); return 'file';
  }
  /** Un cadeau agit dans la seconde, avec le pseudo en grand. Il ne donne jamais de voix. */
  combo(id, name, e) {
    const unit = e.coins || 1, d = Math.max(1, e.count || 1), all = unit * Math.max(e.total || d, d), before = all - unit * d, T = [...this.cfg.cadeaux].sort((a, b) => b.piecesMin - a.piecesMin), first = T.at(-1), one = T.find((g) => unit >= g.piecesMin), step = T.find((g) => all >= g.piecesMin && before < g.piecesMin), act = (one && one !== first ? one : step ?? first).action;
    this.lastGift = this.clock; this.flock.land(id, name, 2); this.flock.gild(id); sfx.gift(); this.hud.flash(act);
    if (act === 'fete') { this.partyEnd = this.clock + 7; this.nextPop = 0; this.stage.disco = 7; sfx.win(); this.hud.shout(name, 'LANCE LA FÊTE !'); this.log.push({ ids: this.home.map((v) => v.id), text: `${name} a payé une fête à tout l’immeuble` }); return; }
    if (act === 'emmenage') { const me = this.home.find((v) => v.id === id); if (me) { me.shield = true; this.hud.shout(name, 'EST À L’ABRI DU VOTE'); return; } this.gone.delete(id); const i = this.queue.findIndex((q) => q.id === id), q = i >= 0 ? this.queue.splice(i, 1)[0] : { id, name, flaw: 'j’arrive toujours sans prévenir', auto: true }; q.vip = true; this.queue.splice(this.queue.filter((x) => x.vip).length, 0, q); this.hud.queue(this.queue.length, this.queue[0].name); this.hud.shout(name, 'EMMÉNAGE !'); return; }
    this.pies(id, name, Math.min(5, d));
  }
  async pies(id, name, n) { for (let i = 0; i < n; i++) { const v = this.target(id); if (!v) return; this.hud.shout(name, 'TARTE !'); this.pie(this.flock.at(id), v); await this.wait(0.2); } }
  /** La tarte vise le camp d'en face, sinon quelqu'un à l'écran. */
  target(id) { const s = this.ballots?.get(id), ok = (v) => v && !v.vel && this.home.includes(v), foe = this.pair && s !== undefined ? this.pair[1 - s] : null; if (ok(foe)) return foe; const L = (this.focus.length ? this.focus : this.home).filter(ok); return any(L.filter((v) => v.id !== id)) ?? L[0]; }
  async pie(from, v) {
    const p = makePie(), to = V(); p.scale.setScalar(1.25); this.stage.scene.add(p); sfx.whoosh(); await this.tween(0.42, (u) => { v.head.getWorldPosition(to); to.z += 0.2; p.position.lerpVectors(from, to, u); p.position.y += Math.sin(Math.PI * u) * 0.5; p.rotation.set(u * 1.57, 0, u * 7); }); this.stage.scene.remove(p); if (!this.actors.has(v) || v.vel) return;
    sfx.splat(); this.stage.kick(0.3); this.stage.burst(to, 'puff', 8); v.bump(6); v.face.set('shock'); if (v.cream) { v.cream.t = 0.1; v.cream.k = Math.min(1.35, v.cream.k * 1.1); } else { const g = makeSplat(); g.scale.setScalar(0.01); v.head.add(g); v.cream = { g, t: 0, k: 1 }; }
  }
  /** Une personne expulsée laisse sa place pendant une journée entière. */
  room() { return this.home.length < this.cfg.places || this.home.some((v) => v.npc && !this.focus.includes(v)); }
  /** Jamais d'immeuble vide : les colocs maison comblent les trous. */
  fill() { while (this.home.length < 3) { const q = NPC.find((x) => !this.home.some((v) => v.id === x.id) && !this.banned(x.id)) ?? NPC.find((x) => !this.home.some((v) => v.id === x.id)); this.settle(q); } this.hud.house(this.home.length, this.cfg.places); }
  banned(id) { return this.gone.has(id) && this.day < this.gone.get(id) + 2; }
  /* — Saison : gardée d'un live à l'autre — */
  async online(state) {
    if (state === 'demo' || this.keep) return; this.keep = true;
    try { const s = await (await fetch('/api/saison')).json(); if (!s) return; this.day = Number(s.day) || 1; this.links = s.links ?? {}; this.log = Array.isArray(s.log) ? s.log.slice(-60) : []; for (const r of (s.home ?? []).slice(0, this.cfg.places)) { const f = flaw(r.flaw); if (f) this.settle({ id: String(r.id), name: safeName(r.name), flaw: f, costume: r.costume, shield: r.shield, since: r.since }); } this.hud.house(this.home.length, this.cfg.places); } catch (e) { console.warn('saison', e); }
  }
  save() { if (this.keep) this.post('/api/saison', { day: this.day, links: this.links, log: this.log.slice(-60), home: this.home.filter((v) => v.id !== 'moi' && !v.npc).map(({ id, name, flaw: f, costume, shield, since }) => ({ id, name, flaw: f, costume, shield, since })) }).catch(() => {}); }
  /* — Déplacements — */
  settle(q, at) { const room = this.freeRoom(), v = this.spawn(q, at ?? ROOM[room].clone().add(REST[this.home.filter((x) => x.room === room).length % 3])); Object.assign(v, { id: q.id, flaw: q.flaw, npc: q.npc, auto: q.auto, shield: q.shield, since: q.since ?? this.day, last: this.clock + Math.random(), room, slot: 0 }); v.group.scale.setScalar(S); this.home.push(v); return v; }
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
    await this.wait(0.3);
    for (;;) {
      try {
        this.fill(); const left = this.deadline - this.clock, q = this.queue[0], can = q && (this.room() || (q.vip && this.home.length < this.cfg.places + 2));
        if (this.rageAsked) await this.inspection(); else if (left <= 6) await this.night();
        else if (can && (q.vip || this.moved < (this.queue.length > 2 ? 2 : 1))) { this.moved++; await this.moveIn(this.queue.shift()); }
        else if (!can && this.moved < 1 && this.queue.some((x) => !x.read)) { this.moved++; await this.intercom(this.queue.find((x) => !x.read)); }
        else if (left < 12) await this.tease(); else { this.moved = 0; await this.play(); }
      } catch (e) { console.error('[coloc]', e); this.wide(); await this.wait(0.5); }
    }
  }
  wide() { this.focus = []; this.pair = this.choices = this.ballots = null; this.hud.cta(null); this.hud.bubble(null); this.hud.headline(null); this.hud.vote(null); this.stage.shot(null); this.hot = false; for (const v of this.home) { v.act = 'idle'; v.face.set('neutral'); v.face.talk = 0; v.eyes = undefined; } this.mam.pose('idle'); this.mam.mood('neutral'); }
  mamie(text, timbre = 0.8) { return this.say('mam', this.mam, text, { real: true, pitch: 0.95, timbre }); }
  /** Ouvre un vote : la même règle partout, 1 ou 2 pour soutenir. */
  open(q, choices, pair) { this.ballots = new Map(); this.choices = choices; this.pair = pair; this.question = q; this.flock.clear(); this.hud.cta(q); }
  async count(d) { this.hud.bubble(null); this.hud.headline(null); for (let t = d; t > 0; t--) { this.hud.vote({ q: this.question, names: this.choices, n: this.score(), left: t }); if (t <= 5) sfx.tick(); await this.wait(1); } const n = this.score(); this.hud.vote(null); return n; }
  /** Pendant que les personnages se placent, Mamie salue les nouveaux par leur nom. */
  async hello() {
    const L = this.fresh.splice(0, 3); this.fresh.length = Math.min(this.fresh.length, 6); if (this.clock - this.lastHello < 14 || !(L.length || this.arrived)) return; this.lastHello = this.clock; const who = L.length > 1 ? `${L.slice(0, -1).join(', ')} et ${L.at(-1)}` : L[0] ?? this.arrived; this.arrived = null;
    await this.mamie(L.length ? any([`Bonsoir ${who} ! Choisis${L.length > 1 ? 'sez votre' : ' ton'} camp : un, ou deux ?`, `Tiens, ${who} ! Tu tombes bien, on a besoin d’un vote.`]) : any([`${who} vient d’arriver ! Tape un, ou deux.`, `Bonsoir ${who} ! Ici, c’est toi qui décides.`]));
  }
  async tease() { this.stage.shot('entree'); this.mam.pose('think'); this.mam.mood('think'); await this.mamie(any(['Dans quelques secondes, quelqu’un prend la porte. Préparez-vous à voter !', 'Ma pantoufle chauffe. Qui allez-vous sauver ?', 'Une chambre va se libérer. Écrivez vite votre défaut !'])); this.wide(); await this.wait(0.3); }
  async intercom(q) {
    q.read = true; this.stage.shot('entree'); this.hud.headline(`${q.name} sonne à la porte`); this.mam.pose('listen'); this.mam.mood('listen'); sfx.door();
    await this.mamie(`${q.name} écrit : « ${q.flaw} ». ${any(['C’est complet, mais ça me plaît.', 'Encore pire que les autres. Patience !', 'Votez, et je te libère une chambre.', 'J’ai connu pire. Reste dans le coin !'])}`); this.wide();
  }
  async moveIn(q) {
    this.hud.queue(this.queue.length, this.queue[0]?.name);
    if (this.home.length >= this.cfg.places) { const out = this.home.find((v) => v.npc); if (out) { this.home = this.home.filter((v) => v !== out); this.hud.toast(`${out.name} laisse sa chambre à ${q.name}`, 'follow'); this.stroll(out, this.stage.door3(out.room)).then(() => this.tween(0.16, (u) => out.group.scale.setScalar(S * (1 - u * 0.95)))).then(() => this.drop(out)); } }
    this.stage.shot('entree'); const v = this.settle(q, STREET); v.room = 'entree'; v.group.rotation.y = -PI2; this.hud.house(this.home.length, this.cfg.places); this.hud.headline(`Nouveau coloc : ${v.name}`); sfx.door(); this.mam.pose('listen'); this.mam.mood('listen');
    await this.walk(v, ROOM.entree.clone().add(V(0.95, 0, -0.12)), 0.6); await this.walk(v, ROOM.entree.clone().add(V(-0.36, 0, -0.3)), 0.6, 0.45); this.focus = [v];
    v.act = 'talk'; await this.say('viz', v, `Bonjour, ${v.flaw}.`, this.voice(v)); v.act = 'party'; v.face.set('happy'); sfx.win(); this.stage.confetti(v.group.position.clone().add(V(0, 1.3, 0.4)), 40); this.mam.pose('soft'); this.mam.mood('think');
    if (this.queue.length < 3) await this.mamie(any(['Au moins, c’est honnête. Tiens, tes clés.', 'Encore un cas. Troisième étage, et sans bruit !', 'Magnifique. Les autres vont adorer. Ou pas.', 'Je note ça dans le bail. Allez, monte.'])); else await this.wait(0.7);
    this.wide(); const r = this.freeRoom(); this.go(v, r, REST[this.home.filter((x) => x.room === r).length % 3]).catch(() => {}); this.save(); await this.wait(0.5);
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
    this.stage.shot(s.room, !b); this.hud.headline(s.title); await Promise.all([this.hello(), this.clear(s.room, [a, b]), this.go(a, s.room, b ? V(-0.44, 0, -0.22) : V(0, 0, -0.35), b ? 0.62 : 0), b && this.go(b, s.room, V(0.44, 0, -0.22), -0.62)]);
    this.hud.headline(s.title); this.focus = b ? [a, b] : [a]; if (b) { a.eyes = 0.45; b.eyes = -0.45; } this.open(b ? (s.link > 0 ? 'Ton préféré ?' : 'Qui a raison ?') : `Tu crois ${a.name} ?`, b ? [a.name, b.name] : ['Oui', 'Menteur !'], b ? [a, b] : null);
    for (const l of s.lines) { const v = l.who === 'B' && b ? b : a, o = v === a ? b : a; v.act = 'talk'; v.face.set(s.link < 0 ? 'angry' : 'happy'); if (o) { o.act = 'idle'; o.face.set(any(s.link < 0 ? ['shock', 'angry', 'think'] : ['happy', 'think', 'soft'])); } await this.say(v === a ? 'viz' : 'mam', v, l.text, this.voice(v)); v.face.talk = 0; v.act = 'idle'; await this.wait(0.15); }
    const n = await this.count(this.cfg.dureeVerdict), tie = n[0] === n[1], w = tie ? (Math.random() < 0.5 ? 0 : 1) : n[0] > n[1] ? 0 : 1; if (tie) await this.mamie(n[0] ? 'Égalité ! Alors c’est moi qui tranche.' : 'Personne ne vote ? Alors c’est moi qui tranche !');
    this.flock.result(this.ballots, tie ? -1 : w); this.hud.bubble(null); const loser = b ? [a, b][1 - w] : w ? a : null, winner = b ? [a, b][w] : w ? null : a;
    if (winner) { winner.act = 'party'; winner.face.set('happy'); } if (b) this.hud.stamp(winner.name, 'gagne la manche', true); else this.hud.stamp(w ? 'MENTEUR' : 'ON TE CROIT', a.name, !w); sfx.win();
    if (loser) { loser.act = 'scared'; await this.wait(0.35); if (this.clock - this.lastGift > 40) { const g = this.cfg.cadeaux.find((x) => x.action === 'tarte'); if (g) { this.hud.flash('tarte'); this.hud.headline(`${g.exemple} = une tarte comme ça`); } } await this.pie(ROOM[s.room].clone().add(V(1.9, 2.1, 2.2)), loser); } else this.stage.confetti(a.group.position.clone().add(V(0, 1.4, 0.4)), 60);
    if (b) { const k = key(a, b); this.links[k] = Math.max(-3, Math.min(3, (this.links[k] ?? 0) + s.link)); } this.log.push({ ids: [a.id, b?.id].filter(Boolean), text: tidy(b ? `${s.memory} : le chat a soutenu ${winner.name}` : s.memory, 90) }); this.log = this.log.slice(-60); this.save(); await this.wait(1.7); this.wide(); await this.wait(0.35);
  }
  async night() {
    this.voting = true; const pop = (v) => this.home.reduce((n, o) => n + (o === v ? 0 : this.links[key(v, o)] ?? 0), Math.random() * 0.5), N = this.home.filter((v) => !v.shield).sort((a, b) => pop(a) - pop(b)).slice(0, 2);
    if (this.home.length > 2 && N.length === 2) {
      this.stage.shot('salon'); this.hud.headline('Une personne va sortir'); sfx.rage(); await Promise.all([this.clear('salon', N), ...N.map((v, i) => this.go(v, 'salon', V(i ? 0.44 : -0.44, 0, -0.22), i ? -0.3 : 0.3))]); this.focus = N; for (const v of N) { v.act = 'scared'; v.face.set('scared'); }
      this.open('Qui reste ?', N.map((v) => v.name), N); const c = await this.count(this.cfg.dureeVote), tie = c[0] === c[1], out = tie ? Math.floor(Math.random() * 2) : c[0] < c[1] ? 0 : 1; this.flock.result(this.ballots, tie ? -1 : 1 - out); this.pair = this.choices = this.ballots = null; this.hud.cta(null); await this.evict(N[out], c);
    }
    this.wide(); this.day++; this.voting = false; this.deadline = this.clock + this.cfg.dureeJour; for (const v of this.home) v.shield = false; this.fill(); this.hud.banner(`JOUR ${this.day}`); this.save(); await this.wait(1.2);
  }
  async evict(v, c) {
    const m = this.mam; this.focus = [v]; this.stage.shot('entree'); this.hud.headline(`${v.name} quitte la coloc`); await this.go(v, 'entree', V(-0.5, 0, -0.1), 0.5); v.act = 'scared'; v.face.set('scared'); m.pose('angry'); m.mood('angry'); this.hot = true; await this.mamie(any(EVICT)); m.face.talk = 0;
    m.pose('windup'); await this.wait(0.42); m.pose('release'); sfx.whoosh(); await this.wait(0.1); const from = m.savate.getWorldPosition(V()), to = v.group.position.clone().add(V(0, 0.85, 0.15)); m.savate.visible = false; await this.fly(from, to, 0.24, 0.1);
    sfx.bonk(); sfx.fly(); this.stage.kick(1); this.stage.burst(to); this.focus = []; this.home = this.home.filter((x) => x !== v); this.gone.set(v.id, this.day); v.launch(V(1.2, 6.2, 3.4)); this.stage.shot(null); this.hud.bubble(null); const days = this.day - v.since + 1; this.hud.stamp('DEHORS', `${days} jour${days > 1 ? 's' : ''} dans la coloc`, false); this.hud.house(this.home.length, this.cfg.places); if (this.next && (this.next.a === v || this.next.b === v)) this.next = null;
    for (const k of Object.keys(this.links)) if (k.split('|').includes(v.id)) delete this.links[k]; for (const o of this.home) if (Math.random() < 0.5) { o.act = 'party'; o.face.set('happy'); } await this.wait(1.6); m.savate.visible = true; this.drop(v); await this.wait(0.6);
  }
  async inspection() {
    this.rageAsked = false; this.wide(); this.raging = true; this.hud.likes(0); this.hud.banner('MAMIE DÉBARQUE'); sfx.rage(); this.stage.kick(1); this.mam.pose('furious'); this.mam.mood('furious'); for (const v of this.home) { v.act = 'scared'; v.face.set('shock'); }
    const cry = this.mamie('INSPECTION ! Qui a caché de la vaisselle sous son lit ?', 0.7), all = [];
    for (let i = 0; i < 12; i++) { const to = ROOM[any(ROOMS)].clone().add(V((Math.random() - 0.5) * 1.7, 0.1, 0)); all.push(this.fly(to.clone().add(V(1, 5, 3)), to, 0.55, 0).then(() => { sfx.bonk(); this.stage.kick(0.4); this.stage.burst(to, 'puff', 5); })); await this.wait(0.18); }
    await Promise.all([cry, ...all]); this.raging = false; this.wide(); await this.wait(0.6);
  }
}
const PI2 = Math.PI / 2;
