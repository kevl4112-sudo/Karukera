// Le fil des pigeons : chaque personne qui arrive ou écrit se voit à l'écran, tout de suite.
import * as THREE from 'three';
import { V, vinyl, mesh, ball, damp, ease } from './kit.js';
import { sculpt, ell, cap, mix, grain } from './sculpt.js';

const D = 3, GAP = 0.163, EDGE = 0.49, geo = {}, TINT = ['#a9b6cc', '#c9ccd6', '#8fa0bd', '#d8cfc4', '#b7a9c9'];
const shared = (k, f) => geo[k] ??= Object.assign(f(), { userData: { shared: true } });
const body = () => shared('body', () => sculpt((x, y, z) => {
  let d = cap(x, y, z, 0, 0.17, -0.12, 0, 0.23, 0.05, 0.1, 0.135); d = mix(d, cap(x, y, z, 0, 0.3, 0.08, 0, 0.42, 0.1, 0.085, 0.066), 0.09); d = mix(d, ell(x, y, z, 0, 0.47, 0.115, 0.105, 0.1, 0.108), 0.05);
  d = mix(d, ell(x, y, z, 0, 0.12, -0.3, 0.075, 0.03, 0.15), 0.06); return mix(d, ell(x, y, z, 0, 0.445, 0.225, 0.026, 0.024, 0.055), 0.012);
}, { lo: [-0.17, 0, -0.48], hi: [0.17, 0.6, 0.31], step: 0.0095, color: (c, x, y, z) => {
  if (z > 0.215 && y > 0.4) c.set(z < 0.235 ? '#ffffff' : '#ff9d57'); else if (y < 0.4 && y > 0.29) c.set('#4fb59a').lerp(new THREE.Color('#a56bd0'), Math.min(1, Math.max(0, (y - 0.3) * 11))); else if (z < -0.36) c.set('#4a546a'); else c.set('#ffffff');
} }));
const wing = () => shared('wing', () => sculpt((x, y, z) => mix(ell(x, y, z, 0, -0.03, 0, 0.026, 0.085, 0.13), ell(x, y, z, 0, -0.06, -0.14, 0.02, 0.045, 0.13), 0.05), { lo: [-0.05, -0.16, -0.3], hi: [0.05, 0.08, 0.16], step: 0.009, color: (c, x, y, z) => { c.set(z < -0.2 || Math.abs(z + 0.02) < 0.018 || Math.abs(z + 0.1) < 0.018 ? '#3c465c' : '#ffffff'); } }));
const plume = (k) => grain(vinyl(k, { vertexColors: true, roughness: 0.72, clearcoat: 0.1 }), 70, 0.003);
const M = { white: vinyl('#ffffff', { roughness: 0.15, clearcoat: 1 }), ink: vinyl('#1b1338', { roughness: 0.1, clearcoat: 1 }), leg: vinyl('#ff8a4a'), gold: new THREE.MeshPhysicalMaterial({ color: '#ffc531', metalness: 1, roughness: 0.2, emissive: '#7a4a00', emissiveIntensity: 0.4 }) };

function build(seed) {
  const g = new THREE.Group(), feather = plume(TINT[seed % TINT.length]); mesh(body(), feather, g);
  const wings = [-1, 1].map((k) => { const w = new THREE.Group(); w.position.set(k * 0.115, 0.27, -0.03); g.add(w); mesh(wing(), feather, w); return w; });
  for (const k of [-1, 1]) { mesh(ball(), M.white, g, [k * 0.064, 0.505, 0.185], 0.04); mesh(ball(), M.ink, g, [k * 0.062, 0.503, 0.216], 0.02); mesh(ball(), M.leg, g, [k * 0.05, 0.03, 0.03], [0.026, 0.03, 0.045]); }
  g.traverse((o) => { o.castShadow = o.receiveShadow = false; }); return { g, wings, feather };
}

export class Flock {
  constructor(stage, max = 7) {
    Object.assign(this, { stage, max, birds: [], golden: new Set(), streak: new Map(), tilt: 0, t: 0 }); const r = this.root = new THREE.Group(); stage.scene.add(stage.cam); stage.cam.add(r);
    const wire = mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(-0.9, 0.03, 0), V(0, -0.03, 0), V(0.9, 0.03, 0)), 40, 0.0055, 8), vinyl('#10182a', { roughness: 0.4 }), r); wire.castShadow = false; for (const g of ['body', 'wing']) g === 'body' ? body() : wing();
  }
  find(id) { return this.birds.find((b) => b.id === id); }
  /** rank : 0 arrivée, 1 commentaire, 2 cadeau. Une simple arrivée ne déloge jamais quelqu'un d'actif. */
  land(id, name, rank = 0) {
    let b = this.find(id); if (b) { b.at = this.t; b.rank = Math.max(b.rank, rank); b.hop = 1; return b; }
    if (this.birds.length >= this.max) { const old = [...this.birds].filter((x) => rank > 0 || x.rank === 0 || this.t - x.at > 45).sort((x, y) => x.rank - y.rank || x.at - y.at)[0]; if (!old) return null; this.drop(old); }
    let h = 7; for (const c of id) h = (h * 31 + c.codePointAt(0)) % 9973; const m = build(h); b = { id, name, rank, at: this.t, side: null, pos: V(h % 2 ? 0.95 : -0.95, 0.6, 0.2), u: 0, hop: 0, phase: h % 7, ...m }; b.from = b.pos.clone(); b.g.scale.setScalar(0.36); this.root.add(b.g); this.birds.push(b); if (this.golden.has(id)) this.gild(id); this.layout(); return b;
  }
  drop(b) { this.root.remove(b.g); b.feather.dispose(); this.birds.splice(this.birds.indexOf(b), 1); }
  gild(id) {
    this.golden.add(id); const b = this.find(id); if (!b || b.crown) return; b.feather.color.set('#ffd04a'); b.feather.metalness = 0.35; const c = b.crown = new THREE.Group(); c.position.set(0, 0.565, 0.1); b.g.add(c);
    mesh(shared('ring', () => new THREE.CylinderGeometry(0.06, 0.055, 0.03, 20)), M.gold, c); for (let i = 0; i < 5; i++) { const a = i * 1.257; mesh(shared('spike', () => new THREE.ConeGeometry(0.02, 0.06, 8)), M.gold, c, [Math.sin(a) * 0.048, 0.04, Math.cos(a) * 0.048]); } c.traverse((o) => { o.castShadow = false; });
  }
  say(id, text, d = 4) { const b = this.find(id); if (b) { b.text = text; b.until = this.t + d; } }
  vote(id, side) { const b = this.find(id); if (!b) return; b.hop = 1; if (b.side !== side) { b.side = side; b.text = null; this.layout(); } }
  clear() { for (const b of this.birds) b.side = null; this.layout(); }
  /** Résultat d'un vote : les gagnants fêtent ça, leur série augmente. */
  result(ballots, side) { for (const [id, s] of ballots) this.streak.set(id, s === side ? (this.streak.get(id) ?? 0) + 1 : 0); for (const b of this.birds) if (b.side !== null) { b.joy = b.side === side ? 1.6 : 0; b.sad = b.side === side ? 0 : 1.6; } }
  layout() {
    const L = this.birds.filter((b) => b.side === 0), R = this.birds.filter((b) => b.side === 1), C = this.birds.filter((b) => b.side === null), n = C.length, lo = -EDGE + L.length * GAP, hi = EDGE - R.length * GAP - (n - 1) * GAP, c0 = Math.max(lo, Math.min(hi, -(n - 1) * GAP / 2)), put = (b, x) => { if (b.x === undefined || Math.abs(b.x - x) > 0.004) { b.x = x; b.from = b.pos.clone(); b.u = 0; } };
    L.forEach((b, i) => put(b, -EDGE + i * GAP)); R.forEach((b, i) => put(b, EDGE - i * GAP)); C.forEach((b, i) => put(b, c0 + i * GAP));
  }
  /** Point de départ d'un lancer, dans la scène. */
  at(id) { const b = this.find(id), c = this.stage.cam; c.updateMatrixWorld(); return this.root.localToWorld((b?.pos ?? V(0, 0, 0)).clone().add(V(0, 0.15, 0))); }
  view(p) { const c = this.stage.cam, h = Math.tan(THREE.MathUtils.degToRad(c.fov / 2)) * D; return { x: 50 + 50 * p.x / (h * c.aspect), y: 50 - 50 * (p.y + this.root.position.y) / h }; }
  update(dt, wire) {
    this.t += dt; const h = Math.tan(THREE.MathUtils.degToRad(this.stage.cam.fov / 2)) * D, sum = this.birds.reduce((s, b) => s + (b.side === null ? 0 : b.side * 2 - 1), 0); this.root.position.set(0, (1 - 2 * wire) * h, -D); this.tilt = damp(this.tilt, -sum / this.max * 0.06, 3, dt); this.root.rotation.z = this.tilt;
    for (const b of this.birds) {
      b.u = Math.min(1, b.u + dt / 0.62); b.hop = Math.max(0, b.hop - dt * 2.4); b.joy = Math.max(0, (b.joy ?? 0) - dt); b.sad = Math.max(0, (b.sad ?? 0) - dt); const e = ease(b.u), air = b.u < 1, t = this.t + b.phase, up = Math.sin(Math.PI * e) * 0.13 + Math.sin(Math.PI * b.hop) * 0.05 + (b.joy ? Math.abs(Math.sin(t * 11)) * 0.045 : 0);
      b.pos.set(b.from.x + (b.x - b.from.x) * e, b.from.y * (1 - e) + (0.03 * (b.x / 0.9) ** 2) * e, b.from.z * (1 - e)); b.g.position.copy(b.pos); b.g.position.y += up; const dir = air ? Math.sign(b.x - b.from.x) * 0.9 : b.side === null ? Math.sin(t * 0.7) * 0.5 : b.side ? -0.45 : 0.45;
      b.g.rotation.y = damp(b.g.rotation.y, dir, 9, dt); b.g.rotation.x = b.sad ? 0.35 : air ? -0.15 : Math.sin(t * 2.2) * 0.04; const flap = air || b.joy ? 1.1 + Math.sin(t * 38) * 0.9 : 0.12; b.wings.forEach((w, i) => { w.rotation.z = (i ? 1 : -1) * flap; });
      if (b.text && this.t > b.until) b.text = null;
    }
  }
}
/** Une tarte à la crème, puis ce qu'il en reste sur un visage. */
const cream = grain(vinyl('#fffaf0', { roughness: 0.45, clearcoat: 0.6 }), 24, 0.006), crust = vinyl('#d48a43', { roughness: 0.7 }), cherry = vinyl('#ff2f4f', { roughness: 0.15, clearcoat: 1 });
export function makePie() {
  const g = new THREE.Group(); mesh(shared('tin', () => new THREE.CylinderGeometry(0.2, 0.15, 0.07, 28)), crust, g); for (let i = 0; i < 8; i++) { const a = i * 0.785; mesh(ball(), cream, g, [Math.sin(a) * 0.12, 0.05, Math.cos(a) * 0.12], 0.062); } mesh(ball(), cream, g, [0, 0.09, 0], 0.1); mesh(ball(), cherry, g, [0, 0.19, 0], 0.036); return g;
}
export function makeSplat() {
  const g = new THREE.Group(); for (const [x, y, z, a, b, c] of [[0, -0.1, 0.375, 0.105, 0.085, 0.06], [-0.13, -0.13, 0.33, 0.09, 0.075, 0.05], [0.14, -0.1, 0.33, 0.085, 0.09, 0.05], [0.02, 0.2, 0.33, 0.12, 0.07, 0.05], [-0.13, 0.19, 0.29, 0.07, 0.055, 0.045], [0.17, 0.17, 0.27, 0.055, 0.075, 0.04], [0.06, -0.24, 0.31, 0.05, 0.075, 0.04], [-0.2, -0.02, 0.27, 0.04, 0.06, 0.035]]) mesh(ball(), cream, g, [x, y, z], [a, b, c]); mesh(ball(), cherry, g, [0.03, 0.26, 0.37], 0.034); return g;
}
