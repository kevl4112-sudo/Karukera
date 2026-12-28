// Le déroulé du jeu : file d'attente, jugement, pantoufle, porte.
import { V, lerp, ease, damp } from './kit.js';
import { Mamie, Visitor, makeSlipper, COSTUMES } from './characters.js';
import { sfx, speak } from './audio.js';
import { judgeLocal, TAUNTS } from './brain-local.js';
import { isExcuse, safeName, tidy } from './moderation.js';

const SPOT = V(-1.08, 0, 0.6), WAIT = [V(-1.72, 0, -0.65), V(-2.55, 0, -0.35)], HOME = V(0.92, 0, 0), DOOR = V(-0.42, 0.2, -2.3), STEP = V(-0.42, 0.07, -1.35);

export class Show {
  constructor(stage, hud, config, { post } = {}) {
    Object.assign(this, { stage, hud, cfg: config, judge: post && ((excuse) => post('/api/judge', { excuse })) });
    this.mam = new Mamie(); this.mam.group.position.copy(HOME); this.mam.group.rotation.y = -0.42; stage.scene.add(this.mam.group);
    this.queue = []; this.actors = new Set(); this.waiting = []; this.tasks = new Set(); this.pass = new Set(); this.seen = new Map(); this.done = { out: 0, in: 0 }; this.likes = 0; this.goal = config.likesPourColere; this.idle = 0; this.clock = 0; this.rageAsked = false; this.look = V(-0.4, 0, 0); this.loop();
  }
  /* — Temps — */
  tween(d, f) { return new Promise((r) => this.tasks.add({ t: 0, d, f, r })); }
  wait(d) { return this.tween(d, () => {}); }
  update(dt) {
    this.clock += dt;
    for (const k of [...this.tasks]) { k.t += dt; const u = Math.min(1, k.t / k.d); k.f(u); if (u >= 1) { this.tasks.delete(k); k.r(); } }
    this.mam.update(dt); for (const a of this.actors) a.update(dt);
    const tgt = this.cur?.vel ? V(-0.6, 0.5, 0) : this.cur ? V(-0.42, -0.24, 0) : V(-0.25 + Math.sin(this.clock * 0.4) * 0.3, -0.05, 0), g = this.mam.face.gaze;
    g.x = damp(g.x, tgt.x, 8, dt); g.y = damp(g.y, tgt.y, 8, dt);
    for (const a of this.actors) a.face.gaze.set(0.4, 0.22, 0);
    this.stage.rage = damp(this.stage.rage, this.raging ? 1 : 0, 4, dt); this.mam.rage = damp(this.mam.rage, this.raging ? 1 : this.hot ? 0.5 : 0, 6, dt);
    this.tags(); if (!this.cur && !this.raging && !this.queue.length) this.idle += dt; else this.idle = 0;
  }
  tags() {
    const L = []; if (this.cur && !this.cur.vel && this.cur.group.visible) L.push([this.cur, 1]);
    this.hud.tags(L.map(([a, big]) => ({ name: a.name, big, ...this.stage.project(a.group.position.clone().add(V(0, a.costume === 'escargot' ? 2.42 : 2.24, 0))) })).filter((o) => o.x > 4));
  }
  /* — Événements du live — */
  event(e) {
    const id = String(e.id || e.name || 'invité'), name = safeName(e.name || e.id || '');
    if (e.type === 'comment') this.comment(id, name, e.text, e.costume);
    else if (e.type === 'like') { this.likes += e.count; this.hud.hearts(Math.min(5, e.count)); if (this.likes >= this.goal) { this.likes = 0; this.goal = Math.round(this.goal * 1.35); this.rageAsked = true; } this.hud.likes(this.likes / this.goal); }
    else if (e.type === 'gift') this.gift(id, name, e);
    else if (e.type === 'follow') this.hud.toast(`${name} rejoint la famille`, 'follow');
    else if (e.type === 'share') this.hud.toast(`${name} réveille tout l’immeuble`, 'share');
  }
  comment(id, name, raw, costume) {
    if (!isExcuse(raw)) return false; const now = this.clock, wait = this.cfg.delaiEntreExcusesMemeViewer;
    if (this.queue.some((q) => q.id === id) || (now - (this.seen.get(id) ?? -1e9) < wait && !this.pass.has(id))) return false;
    const item = { id, name, text: tidy(raw, 95), costume };
    if (this.pass.delete(id)) this.queue.splice(this.queue.filter((q) => q.vip).length, 0, { ...item, vip: true }); else if (this.queue.length < this.cfg.fileMax) this.queue.push(item); else return false;
    this.seen.set(id, now); this.hud.queue(this.queue.length, this.queue[0]?.name); this.fillWait(); return true;
  }
  gift(id, name, e) {
    const total = (e.coins || 1) * (e.count || 1), tier = [...this.cfg.cadeaux].sort((a, b) => b.piecesMin - a.piecesMin).find((g) => total >= g.piecesMin) ?? this.cfg.cadeaux[0]; if (!tier) return;
    sfx.gift(); this.hud.flash(tier.action); const i = this.queue.findIndex((q) => q.id === id);
    const say = { devant: i >= 0 ? `${name} passe devant tout le monde` : `${name} passe devant : écris ton excuse !`, pancarte: `La rue porte le nom de ${name}`, colere: `${name} déclenche la pluie de pantoufles`, tatie: `Papi ouvre la porte à ${name}` }[tier.action]; this.hud.toast(say, 'gift');
    if (tier.action === 'pancarte') { this.stage.addName(name.toUpperCase()); this.stage.confetti(V(-1.1, 3.4, -1.8), 40); }
    if (tier.action === 'colere') this.rageAsked = true;
    if (tier.action === 'tatie') { if (i >= 0) this.queue.splice(i, 1); this.queue.unshift({ id, name, free: true, vip: true }); }
    else if (i >= 0) { const [q] = this.queue.splice(i, 1); q.vip = true; this.queue.splice(this.queue.filter((x) => x.vip).length, 0, q); } else this.pass.add(id);
    this.hud.queue(this.queue.length, this.queue[0]?.name); this.fillWait();
  }
  /* — Acteurs — */
  spawn(item, at) { let v = new Visitor(item.id + item.name, COSTUMES.includes(item.costume) ? item.costume : undefined); if (v.costume === this.lastCostume) { v.dispose(); v = new Visitor(item.id + item.name, COSTUMES[(COSTUMES.indexOf(v.costume) + 1) % COSTUMES.length]); } this.lastCostume = v.costume; v.name = item.name; v.item = item; v.group.position.copy(at); this.stage.scene.add(v.group); this.actors.add(v); return v; }
  drop(v) { this.stage.scene.remove(v.group); this.actors.delete(v); v.dispose(); }
  walk(v, to, d, face) { const from = v.group.position.clone(), a0 = v.group.rotation.y, a = Math.atan2(to.x - from.x, to.z - from.z); return this.tween(d, (u) => { v.walk = Math.sin(Math.PI * Math.min(1, u * 1.02)) ** 0.4 || 0; v.group.position.lerpVectors(from, to, ease(u)); v.group.rotation.y = u < 0.75 ? lerp(a0, a, Math.min(1, u * 5)) : lerp(a, face ?? a, (u - 0.75) * 4); if (u >= 1) v.walk = 0; }); }
  fillWait() {
    const want = this.queue.slice(0, 2);
    for (const w of [...this.waiting]) if (!want.includes(w.item)) { this.waiting.splice(this.waiting.indexOf(w), 1); this.walk(w, V(-3.6, 0, 0), 0.8).then(() => this.drop(w)); }
    this.waiting = want.map((q, i) => { const old = this.waiting.find((w) => w.item === q), v = old ?? this.spawn(q, V(-3.6, 0, -0.3)); if (v.slot !== i) { v.slot = i; v.move = this.walk(v, WAIT[i], old ? 0.6 : 1.1, 0.75); } return v; });
  }
  /* — Le déroulé — */
  async loop() {
    for (;;) {
      try {
        if (this.rageAsked) await this.rage(); else if (this.queue.length) await this.round(this.queue[0]); else if (this.idle > 11) await this.taunt(); else await this.wait(0.15);
      } catch (err) { console.error('[show]', err); if (this.cur) { this.drop(this.cur); this.cur = null; } this.hud.bubble(null); this.stage.doorTo = 0; await this.wait(0.5); }
    }
  }
  async say(who, actor, text, opt) { this.hud.bubble({ who, text }); sfx.pop(); actor.bump(2.4); await speak(text, { ...opt, onLevel: (l) => { actor.face.talk = l; } }); }
  async taunt() { this.idle = 0; this.mam.pose('listen'); this.mam.mood('listen'); await this.say('mam', this.mam, TAUNTS[Math.floor(Math.random() * TAUNTS.length)], { real: true, pitch: 0.95 }); this.hud.bubble(null); this.mam.pose('idle'); this.mam.mood('neutral'); }
  async round(item) {
    this.fillWait(); const v = this.waiting.find((w) => w.item === item) ?? this.spawn(item, V(-3.6, 0, 0)); this.queue.splice(this.queue.indexOf(item), 1); this.waiting = this.waiting.filter((w) => w !== v); await v.move; this.cur = v; this.hud.queue(this.queue.length, this.queue[0]?.name);
    this.mam.mood('listen'); await this.walk(v, SPOT, 0.75, 0.72); this.fillWait();
    if (item.free) return this.enter(v, { score: 100, reply: 'Papi t’a donné les clés ? Bon… je n’ai rien vu. Entre vite !', mood: 'soft' }, true);
    const verdict = this.judge ? this.judge(item.text).catch(() => null) : null;
    this.mam.pose('listen'); v.act = 'talk'; v.face.set('scared'); await this.say('viz', v, item.text, { pitch: 1.75 });
    v.act = 'scared'; this.mam.pose('think'); this.mam.mood('think'); this.stage.zoom = 1; this.stage.focus = 0.3; this.hud.gauge('think'); const t0 = this.clock; let res;
    Promise.resolve(verdict).then((r) => { res = r ?? judgeLocal(item.text, { threshold: this.cfg.noteMinimum }); });
    while (!res || this.clock - t0 < 1.25) { sfx.tick(); await this.wait(0.14); }
    this.hud.gauge(res.score, res.score >= this.cfg.noteMinimum); return res.enter ? this.enter(v, res) : this.reject(v, res);
  }
  async enter(v, res) {
    const m = this.mam; m.pose('soft'); m.mood(res.mood === 'love' ? 'love' : 'soft'); await this.say('mam', m, res.reply, { real: true, pitch: 1.05 }); m.face.talk = 0;
    this.stage.zoom = 0; this.stage.focus = -0.2; m.pose('welcome'); m.mood('happy'); m.dance = 1; v.act = 'party'; v.face.set('happy'); sfx.win(); this.done.in++; this.hud.score(this.done); this.hud.stamp('RENTRÉ', res.score, true); this.stage.doorTo = 1; sfx.door(); this.stage.party = 1; this.stage.confetti(V(-0.9, 1.6, 0.6)); this.stage.confetti(V(-0.4, 2.2, -1.4), 60); v.bump(5);
    await this.wait(0.95); this.hud.bubble(null); await this.walk(v, STEP, 0.65); await this.walk(v, DOOR, 0.6); await this.tween(0.3, (u) => v.group.scale.setScalar(1 - u * 0.6)); this.drop(v); this.cur = null; this.stage.doorTo = 0; m.dance = 0; this.reset(); await this.wait(0.35);
  }
  async reject(v, res) {
    const m = this.mam; m.pose(res.mood === 'furious' ? 'furious' : 'angry'); m.mood(res.mood === 'furious' ? 'furious' : 'angry'); this.hot = res.mood === 'furious'; this.stage.kick(0.35); v.face.set('shock'); await this.say('mam', m, res.reply, { real: true, pitch: 0.82 }); m.face.talk = 0;
    this.stage.zoom = 0.2; this.stage.focus = -0.3; m.pose('windup'); await this.wait(0.42); m.pose('release'); sfx.whoosh(); await this.wait(0.1);
    const from = m.savate.getWorldPosition(V()), to = v.group.position.clone().add(V(0, 1.35, 0.25)); m.savate.visible = false; await this.fly(from, to, 0.26, 0.25, true);
    sfx.bonk(); sfx.fly(); this.stage.kick(1); this.stage.burst(to); this.stage.burst(V(to.x, 0.15, to.z), 'puff', 9); v.launch(V(-2.3, 7.6, 1.4)); this.done.out++; this.hud.score(this.done); this.hud.stamp('DEHORS', res.score, false); m.mood('furious');
    const back = this.fly(to, HOME.clone().add(V(-0.75, 1.5, 0.75)), 0.55, 1.3).then(() => { m.savate.visible = true; m.bump(2); sfx.pop(); m.pose('idle'); }); await this.wait(0.85); sfx.lose(); await back; this.hud.bubble(null); await this.wait(0.3); this.drop(v); this.cur = null; this.reset(); await this.wait(0.3);
  }
  reset() { this.hot = false; this.stage.zoom = this.stage.focus = 0; this.mam.pose('idle'); this.mam.mood('neutral'); }
  fly(a, b, d, arc, keep) { const s = makeSlipper(); s.scale.setScalar(this.slip ?? 1.35); this.stage.scene.add(s); return this.tween(d, (u) => { s.position.lerpVectors(a, b, u); s.position.y += Math.sin(Math.PI * u) * arc; s.rotation.set(u * 9, u * 5, u * 14); if (u >= 1) { this.stage.scene.remove(s); s.traverse((o) => { if (o.isMesh) o.material.dispose(); }); } }); }
  async rage() {
    this.rageAsked = false; this.raging = true; const m = this.mam; m.pose('furious'); m.mood('furious'); sfx.rage(); this.stage.kick(1); this.hud.likes(0); this.hud.banner('PLUIE DE PANTOUFLES'); for (const w of this.waiting) { w.act = 'scared'; w.face.set('shock'); }
    const cry = this.say('mam', m, 'NON MAIS DITES DONC ! Vous avez réveillé tout l’immeuble !', { real: true, pitch: 0.75 }), all = [];
    for (let i = 0; i < 16; i++) { const x = -1.7 + Math.random() * 3.1, z = 0.4 + Math.random() * 2.2, to = V(x, 0.08, z); all.push(this.fly(V(x + 1.6, 6.5, z - 1), to, 0.62, 0).then(() => { sfx.bonk(); this.stage.kick(0.45); this.stage.burst(to, 'puff', 6); this.stage.burst(to.clone().setY(0.4), 'star', 4); })); await this.wait(0.16); }
    await Promise.all([cry, ...all]); m.face.talk = 0; this.hud.bubble(null); for (const w of this.waiting) { w.act = 'idle'; w.face.set('neutral'); } this.raging = false; this.reset(); await this.wait(0.4);
  }
}
