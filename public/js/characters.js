import * as THREE from 'three';
import { V, vinyl, mesh, ball, box, madras, Limb, Spring, seeded, clamp, lerp, damp, canvasTexture } from './kit.js';
import { Face } from './face.js';

const cone = (r, h, s = 24) => new THREE.ConeGeometry(r, h, s);
const lathe = (pts, s = 56) => new THREE.LatheGeometry(new THREE.SplineCurve(pts.map((p) => new THREE.Vector2(...p))).getPoints(48), s);

/** La savate : semelle deux tons, lanière en Y. */
export function makeSavate(a = '#16c5b5', b = '#ffd23f') {
  const g = new THREE.Group(), s = new THREE.Shape();
  s.moveTo(-0.12, -0.3); s.bezierCurveTo(-0.13, -0.42, 0.13, -0.42, 0.12, -0.3); s.bezierCurveTo(0.09, -0.08, 0.2, 0.08, 0.17, 0.26);
  s.bezierCurveTo(0.14, 0.44, -0.12, 0.44, -0.16, 0.26); s.bezierCurveTo(-0.19, 0.08, -0.1, -0.08, -0.12, -0.3);
  const ex = (d) => new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02, bevelSegments: 4, curveSegments: 20 });
  mesh(ex(0.035), vinyl(b), g); mesh(ex(0.02), vinyl(a), g, [0, 0, 0.06]);
  const strap = vinyl(b);
  for (const k of [-1, 1]) mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(0, 0.22, 0.1), V(k * 0.1, 0.12, 0.25), V(k * 0.14, -0.08, 0.1)), 14, 0.026, 8), strap, g);
  return g;
}

function hand(mat, size) {
  const g = new THREE.Group();
  mesh(ball(), mat, g, [0, 0.01, 0], [size, size * 1.08, size * 0.85]);
  for (let i = -1; i <= 1; i++) mesh(ball(), mat, g, [i * size * 0.55, size * 0.95, 0], [size * 0.36, size * 0.62, size * 0.38]);
  mesh(ball(), mat, g, [size * 0.95, size * 0.2, size * 0.2], [size * 0.55, size * 0.34, size * 0.34]).rotation.z = 0.7;
  return g;
}

// Pose : mains dans le repère du corps (x>0 = sa gauche), penché, torsion, tête (x,y,z), hauteur.
const M = {
  idle: { r: [-0.98, 1.3, 0.5], l: [0.66, 1.2, 0.3], lean: 0, twist: 0, head: [0, 0, 0.04], rw: 0.35 },
  listen: { r: [-0.88, 1.12, 0.45], l: [0.8, 2.36, 0.25], lean: 0.12, twist: 0.12, head: [0.05, -0.05, 0.2], rw: 0.2 },
  think: { r: [-0.72, 1.45, 0.62], l: [0.3, 1.86, 0.78], lean: -0.05, twist: 0.05, head: [-0.1, 0.12, -0.14], rw: 0.3 },
  angry: { r: [-1.12, 2.45, 0.3], l: [0.66, 1.2, 0.3], lean: 0.14, twist: 0.1, head: [0.1, 0, 0], rw: 0 },
  furious: { r: [-1.12, 2.65, 0.2], l: [1.1, 2.55, 0.25], lean: 0.18, twist: 0, head: [0.12, 0, 0], rw: 0 },
  windup: { r: [-0.95, 2.6, -0.62], l: [0.7, 1.9, 0.75], lean: -0.2, twist: -0.6, head: [0, 0.35, 0], rw: -0.8 },
  release: { r: [-0.45, 1.75, 1.15], l: [0.75, 1.3, -0.2], lean: 0.32, twist: 0.6, head: [0, -0.35, 0], rw: 1.4 },
  soft: { r: [-0.6, 1.5, 0.75], l: [0.55, 1.62, 0.72], lean: 0.05, twist: 0, head: [0.06, 0, 0.16], rw: 0.8 },
  welcome: { r: [-1.18, 1.75, 0.05], l: [0.5, 1.6, 0.7], lean: -0.03, twist: -0.35, head: [0, 0, 0.12], rw: 1.2 },
};

export class Manman {
  constructor() {
    const g = this.group = new THREE.Group(), body = this.body = new THREE.Group(); g.add(body);
    const skin = '#8f5434', S = vinyl(skin), cloth = (r, b) => vinyl('#fff', { map: madras(r, b), roughness: 0.85, clearcoat: 0, sheen: 0.8 });
    const white = vinyl('#fff8ea', { roughness: 0.8, clearcoat: 0 }), gold = new THREE.MeshPhysicalMaterial({ color: '#ffc53d', metalness: 1, roughness: 0.22 });
    // Pieds et savate restante
    this.feet = [-1, 1].map((k) => {
      const f = new THREE.Group(); f.position.set(k * 0.27, 0, 0.22); f.rotation.y = k * 0.22; g.add(f);
      const leg = mesh(new THREE.CapsuleGeometry(0.12, 0.3, 6, 16), S, f, [0, 0.32, -0.1]); leg.castShadow = true;
      mesh(ball(), S, f, [0, 0.13, 0.03], [0.14, 0.1, 0.24]);
      const s = makeSavate(); s.rotation.x = -Math.PI / 2; s.position.set(0, 0.03, 0.05); s.scale.set(k, 1, 1).multiplyScalar(0.92); s.scale.x = Math.abs(s.scale.x); if (k > 0) f.add(s);
      return f;
    });
    // Robe madras, corsage blanc, volants
    mesh(lathe([[0.02, 0.36], [0.74, 0.38], [0.82, 0.46], [0.77, 0.75], [0.68, 1.05], [0.58, 1.32], [0.5, 1.42]]), cloth([5, 1.6]), body);
    for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; mesh(ball(), white, body, [Math.sin(a) * 0.79, 0.41, Math.cos(a) * 0.79], [0.105, 0.075, 0.06]).rotation.y = a; }
    mesh(lathe([[0.5, 1.34], [0.58, 1.46], [0.6, 1.66], [0.52, 1.88], [0.36, 2.04], [0.17, 2.12]]), white, body);
    mesh(new THREE.TorusGeometry(0.535, 0.06, 14, 56), cloth([8, 1], '#d7263d'), body, [0, 1.4, 0], [1, 1, 1.4]).rotation.x = Math.PI / 2;
    // Tablier et poche
    const apron = new THREE.CylinderGeometry(0.585, 0.835, 0.78, 40, 1, true, -0.62, 1.24);
    mesh(apron, vinyl('#1fb7a6', { roughness: 0.9, clearcoat: 0, side: THREE.DoubleSide }), body, [0, 0.93, 0.012]);
    mesh(box(0.36, 0.24, 0.05, 0.02), vinyl('#ffd23f', { roughness: 0.9, clearcoat: 0 }), body, [0, 0.94, 0.75]).rotation.x = -0.3;
    // Foulard d'épaules et collier grains d'or
    mesh(lathe([[0.2, 2.16], [0.42, 2.02], [0.6, 1.82], [0.64, 1.72], [0.6, 1.73], [0.4, 1.94]]), cloth([5, 0.8]), body);
    for (let i = 0; i < 19; i++) { const a = (i / 18 - 0.5) * 2.7; mesh(ball(), gold, body, [Math.sin(a) * 0.35, 2.05 - Math.cos(a) * 0.15, Math.cos(a) * 0.35 + 0.1], 0.05); }
    // Tête
    const h = this.head = new THREE.Group(); h.position.set(0, 2.56, 0.05); body.add(h);
    mesh(new THREE.CapsuleGeometry(0.17, 0.2, 6, 20), S, body, [0, 2.14, 0.02]);
    const r = [0.56, 0.55, 0.52]; mesh(ball(), S, h, null, r);
    for (const k of [-1, 1]) {
      mesh(ball(), S, h, [k * 0.32, -0.2, 0.28], [0.21, 0.18, 0.18]);
      const blush = mesh(ball(), vinyl('#c2603f', { transparent: true, opacity: 0.55 }), h, [k * 0.36, -0.15, 0.405], [0.1, 0.07, 0.06]); blush.castShadow = false;
      mesh(ball(), S, h, [k * 0.55, -0.04, 0], [0.08, 0.13, 0.1]);
      const hoop = mesh(new THREE.TorusGeometry(0.115, 0.024, 12, 36), gold, h, [k * 0.6, -0.27, 0.03]); hoop.rotation.y = 0.5 * k;
      for (let i = 0; i < 4; i++) mesh(ball(), vinyl('#d9d3d6', { roughness: 0.95, clearcoat: 0 }), h, [k * (0.52 - i * 0.012), 0.2 - i * 0.075, 0.14 - i * 0.05], 0.085);
    }
    mesh(ball(), S, h, [0, -0.09, 0.55], [0.13, 0.105, 0.12]);
    for (const k of [-1, 1]) mesh(ball(), S, h, [k * 0.09, -0.12, 0.52], [0.075, 0.06, 0.07]);
    this.face = new Face(h, { r, skin, brow: '#e6e0e2', eye: 0.165, gap: 0.2, eyeY: 0.09, mouthY: -0.31, mouthW: 0.2, lip: '#b03a48', browR: 0.042, lash: true });
    // Maré tèt : coiffe madras à trois pointes
    const wrap = cloth([3, 2]), cap = mesh(new THREE.SphereGeometry(1, 48, 24, 0, Math.PI * 2, 0, Math.PI * 0.5), wrap, h, [0, 0.2, -0.05], [0.6, 0.5, 0.58]); cap.rotation.x = -0.2;
    mesh(new THREE.TorusGeometry(0.565, 0.085, 16, 56), cloth([9, 1]), h, [0, 0.27, -0.03], [1, 0.97, 1]).rotation.x = Math.PI / 2 - 0.2;
    this.peaks = [[-0.2, 0.42, 0.34], [0.02, 0, 0.44], [0.24, -0.42, 0.34]].map(([x, z, hgt]) => {
      const p = new THREE.Group(); p.position.set(x, 0.62, 0.1); p.rotation.set(0.12, 0, z); h.add(p);
      mesh(lathe([[0.02, 0], [0.15, 0.06], [0.17, 0.18], [0.09, hgt * 0.85], [0.01, hgt + 0.08]], 28), wrap, p, null, [1, 1, 0.55]); return p;
    });
    mesh(ball(), wrap, h, [0.02, 0.6, 0.32], [0.17, 0.12, 0.12]);
    // Bras
    this.arms = [-1, 1].map((k) => {
      mesh(ball(), white, body, [k * 0.55, 1.84, 0], [0.24, 0.23, 0.23]);
      return new Limb({ mat: S, parent: body, length: 1.42, r0: 0.145, r1: 0.105, tip: hand(S, 0.125) });
    });
    this.savate = makeSavate(); this.savate.position.set(0, 0.36, 0.06); this.arms[0].tip.add(this.savate); this.savate.scale.setScalar(1.25);
    this.sp = {}; for (const k of ['rx', 'ry', 'rz', 'lx', 'ly', 'lz', 'lean', 'twist', 'hx', 'hy', 'hz', 'rw']) this.sp[k] = new Spring(0, 130, 14);
    this.sq = new Spring(1, 260, 14); this.t = 0; this.rage = 0; this.dance = 0; this.pose('idle', true);
  }
  pose(name, now) {
    this.poseName = name; const p = M[name];
    [['rx', p.r[0]], ['ry', p.r[1]], ['rz', p.r[2]], ['lx', p.l[0]], ['ly', p.l[1]], ['lz', p.l[2]], ['lean', p.lean], ['twist', p.twist],
      ['hx', p.head[0]], ['hy', p.head[1]], ['hz', p.head[2]], ['rw', p.rw]].forEach(([k, v]) => { this.sp[k].to = v; if (now) this.sp[k].v = v; });
  }
  mood(name) { this.face.set(name); }
  bump(v = 3) { this.sq.s += v; }
  update(dt) {
    this.t += dt; const t = this.t, s = this.sp; for (const k in s) s[k].step(dt);
    const br = Math.sin(t * 2.1) * 0.012, talk = this.face.talk, trem = this.rage * Math.sin(t * 47) * 0.014, d = this.dance;
    const q = this.sq.step(dt) + br + d * Math.abs(Math.sin(t * 6)) * 0.04;
    this.body.scale.set(1 / Math.sqrt(q), q, 1 / Math.sqrt(q));
    this.body.rotation.set(s.lean.v + talk * 0.05, s.twist.v + d * Math.sin(t * 6) * 0.3, Math.sin(t * 1.3) * 0.012 + d * Math.sin(t * 6) * 0.09);
    this.body.position.x = trem;
    this.head.rotation.set(s.hx.v - talk * 0.12 + Math.sin(t * 1.7) * 0.02, s.hy.v + Math.sin(t * 0.8) * 0.05 + talk * Math.sin(t * 9) * 0.06, s.hz.v + d * Math.sin(t * 6 + 1) * 0.16 + talk * Math.sin(t * 7) * 0.05);
    const idle = this.poseName === 'idle' ? 1 : 0, tap = idle * Math.max(0, Math.sin(t * 5)) * 0.09, em = talk * Math.sin(t * 8) * 0.12;
    const R = V(s.rx.v, s.ry.v + tap + em, s.rz.v + trem * 3), L = V(s.lx.v, s.ly.v + em * 0.4, s.lz.v);
    const dr = this.arms[0].solve(V(-0.56, 1.84, 0.02), R, V(-1, -0.7, -0.5));
    this.arms[1].solve(V(0.56, 1.84, 0.02), L, V(1, -0.6, -0.45));
    this.arms[0].tip.rotation.set(s.rw.v, 0.15, Math.atan2(-dr.x, Math.max(0.35, Math.abs(dr.y))) * 0.5 - tap * 2);
    this.arms[1].tip.rotation.set(0.1, Math.PI, 0.25);
    this.peaks.forEach((p, i) => { p.rotation.x = 0.12 - s.hx.s * 0.03 + Math.sin(t * 2 + i) * 0.03 + this.sq.s * 0.02; });
    this.feet[0].rotation.x = idle ? -Math.max(0, Math.sin(t * 5)) * 0.22 : 0;
    this.face.white.color.lerp(new THREE.Color(this.rage > 0.3 ? '#ff6a4a' : '#fffdf6'), 0.12);
    this.face.update(dt);
  }
}

/* ───────────── Les visiteurs ───────────── */

export const COSTUMES = ['crabe', 'ananas', 'coq', 'requin', 'coco', 'colibri'];
const SKINS = ['#6b3d26', '#8a5333', '#a86a44', '#c98d63', '#e3b08a', '#f0c8a6'];
const LOOK = {
  crabe: ['#e8402f', '#ff8a5c'], ananas: ['#f5a81c', '#ffd766'], coq: ['#fff4e0', '#ffcf5a'],
  requin: ['#4f7fae', '#e9f3fb'], coco: ['#6e4429', '#fff6e6'], colibri: ['#0fae7c', '#8a3ffc'],
};
const quills = () => canvasTexture(128, 128, (g, w) => {
  g.fillStyle = '#fff'; g.fillRect(0, 0, w, w); g.strokeStyle = '#b8690a'; g.lineWidth = 9;
  for (let i = -w; i <= w * 2; i += 64) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + w, w); g.moveTo(i, 0); g.lineTo(i - w, w); g.stroke(); }
}, [5, 4]);

export class Visitor {
  constructor(name, costume) {
    const rnd = seeded(name), pick = (a) => a[Math.floor(rnd() * a.length)];
    this.name = name; this.costume = costume ?? pick(COSTUMES);
    const [c1, c2] = LOOK[this.costume], skin = pick(SKINS), A = vinyl(c1, this.costume === 'ananas' ? { map: quills() } : {}), B = vinyl(c2), S = vinyl(skin);
    const plain = this.costume === 'ananas' ? vinyl(c1) : A;
    this.group = new THREE.Group(); const spin = this.spin = new THREE.Group(); spin.position.y = 0.9; this.group.add(spin);
    const b = this.body = new THREE.Group(); b.position.y = -0.9; spin.add(b);
    mesh(lathe([[0.02, 0.36], [0.27, 0.4], [0.37, 0.56], [0.36, 0.78], [0.27, 1.02], [0.13, 1.12]], 40), A, b);
    mesh(ball(), B, b, [0, 0.68, 0.17], [0.25, 0.27, 0.215]);
    const h = this.head = new THREE.Group(); h.position.set(0, 1.46, 0); b.add(h);
    const r = [0.43, 0.42, 0.4]; mesh(ball(), S, h, null, r);
    // Capuche ouverte vers l'avant, avec un bourrelet
    const hood = mesh(new THREE.SphereGeometry(1, 48, 32, 0, Math.PI * 2, 0.92, Math.PI), A, h, [0, 0.03, -0.04], [0.52, 0.51, 0.53]); hood.rotation.x = Math.PI / 2;
    hood.scale.set(0.52, 0.53, 0.51); A.side = THREE.DoubleSide;
    mesh(new THREE.TorusGeometry(0.413, 0.052, 16, 56), this.costume === 'coq' ? B : plain, h, [0, 0.03, 0.28], [1, 0.985, 1]);
    mesh(ball(), S, h, [0, -0.06, 0.4], [0.055, 0.05, 0.055]);
    const hair = pick(['#1c110d', '#2e1a10', '#5a2f16', '#1c110d', '#f0b03c']);
    for (let i = 0; i < 5; i++) mesh(ball(), vinyl(hair, { roughness: 0.95, clearcoat: 0 }), h, [(i - 2) * 0.105, 0.32 - Math.abs(i - 2) * 0.035, 0.245], 0.085);
    this.face = new Face(h, { r, skin, brow: hair, eye: 0.115, gap: 0.145, eyeY: 0.035, mouthY: -0.2, mouthW: 0.115, browR: 0.022 });
    this.wag = []; this.dress(h, b, plain, B);
    this.arms = [-1, 1].map((k) => { const tip = this.costume === 'crabe' ? this.claw(plain, k) : hand(this.costume === 'coq' || this.costume === 'colibri' ? B : S, 0.085);
      return new Limb({ mat: plain, parent: b, length: 0.82, r0: 0.095, r1: 0.08, tip }); });
    this.legs = [-1, 1].map(() => { const f = new THREE.Group(); mesh(ball(), this.costume === 'coq' ? vinyl('#ff9a2e') : plain, f, [0, -0.01, 0.05], [0.115, 0.085, 0.175]);
      return new Limb({ mat: plain, parent: b, length: 0.52, r0: 0.12, r1: 0.1, tip: f }); });
    this.t = rnd() * 9; this.act = 'idle'; this.walk = 0; this.sq = new Spring(1, 280, 13); this.vel = null; this.hands = { l: V(0.42, 0.7, 0.2), r: V(-0.42, 0.7, 0.2) };
  }
  claw(mat, k) {
    const g = new THREE.Group(); mesh(ball(), mat, g, [0, 0.06, 0], [0.14, 0.17, 0.1]);
    for (const [x, z, s] of [[0.07, -0.25, 1], [-0.08, 0.3, 0.75]]) { const c = mesh(cone(0.075, 0.24), mat, g, [x * k, 0.23, 0], [s, s, s * 0.8]); c.rotation.z = z * k; }
    return g;
  }
  dress(h, b, A, B) {
    const ink = vinyl('#17100f', { roughness: 0.15, clearcoat: 1 }), W = vinyl('#fffdf6', { roughness: 0.2, clearcoat: 1 }), red = vinyl('#ea2f45');
    const add = (geo, m, p, s, rot, par = h) => { const o = mesh(geo, m, par, p, s); if (rot) o.rotation.set(...rot); return o; };
    switch (this.costume) {
      case 'crabe':
        for (const k of [-1, 1]) {
          add(new THREE.CapsuleGeometry(0.04, 0.16, 6, 12), A, [k * 0.2, 0.58, 0.05], 1, [0, 0, -k * 0.2]);
          add(ball(), W, [k * 0.24, 0.74, 0.07], 0.12); add(ball(), ink, [k * 0.24, 0.75, 0.155], 0.06);
          for (let i = 0; i < 3; i++) this.wag.push(add(new THREE.CapsuleGeometry(0.035, 0.2, 6, 10), A, [k * 0.4, 0.55 + i * 0.13, -0.1], 1, [0, 0, k * (1.1 + i * 0.2)], b));
        } break;
      case 'ananas':
        for (let i = 0; i < 15; i++) { const ring = i < 7 ? 0 : i < 12 ? 1 : 2, a = i * 2.4, tilt = [0.85, 0.5, 0.15][ring];
          const p = new THREE.Group(); p.position.set(0, 0.47, -0.04); p.rotation.set(0, a, 0); h.add(p);
          add(cone(0.085, 0.42 + ring * 0.08, 10), vinyl(['#1f8a4c', '#2fa95b', '#54c46b'][ring]), [0, 0.17 * Math.cos(tilt) + ring * 0.05, 0.17 * Math.sin(tilt)], [1, 1, 0.35], [tilt, 0, 0], p); } break;
      case 'coq':
        for (let i = 0; i < 4; i++) add(ball(), red, [0, 0.56 + Math.sin(i / 3 * Math.PI) * 0.06, 0.2 - i * 0.14], [0.055, 0.14, 0.1]);
        add(cone(0.1, 0.2), B, [0, 0.5, 0.41], [1, 1, 0.8], [1.75, 0, 0]);
        for (const k of [-1, 1]) add(ball(), ink, [k * 0.2, 0.5, 0.25], 0.05);
        ['#0d7d6c', '#e8402f', '#2b4fa8', '#f5a81c'].forEach((c, i) => this.wag.push(add(new THREE.TorusGeometry(0.28, 0.05, 10, 20, 1.9), vinyl(c), [(i - 1.5) * 0.07, 0.62, -0.34], 1, [0, Math.PI / 2, 0.2 + i * 0.1], b))); break;
      case 'requin':
        add(cone(0.2, 0.42), A, [0, 0.66, -0.12], [0.35, 1, 1], [-0.35, 0, 0]);
        for (let i = 0; i < 9; i++) { const a = (i / 8 - 0.5) * 1.9; add(cone(0.045, 0.1, 4), W, [Math.sin(a) * 0.37, 0.03 + Math.cos(a) * 0.37, 0.335], 1, [Math.PI, 0, -a]); }
        for (const k of [-1, 1]) add(ball(), ink, [k * 0.36, 0.34, 0.12], 0.055);
        this.wag.push(add(cone(0.2, 0.42), A, [0, 0.56, -0.42], [0.3, 1, 1], [-1.1, 0, 0], b)); break;
      case 'coco':
        for (const [x, y] of [[-0.09, 0.5], [0.09, 0.5], [0, 0.44]]) add(ball(), ink, [x, y, 0.22 + (0.5 - y) * 1.2], 0.045);
        for (let i = 0; i < 5; i++) { const a = (i - 2) * 0.5; add(ball(), vinyl('#2fa95b'), [Math.sin(a) * 0.22, 0.6 + Math.cos(a) * 0.06, -0.1], [0.07, 0.25, 0.03], [0.2, 0, -a * 1.5]); } break;
      case 'colibri':
        add(cone(0.035, 0.5), ink, [0, 0.42, 0.62], 1, [1.65, 0, 0]);
        for (const k of [-1, 1]) { add(ball(), ink, [k * 0.17, 0.46, 0.27], 0.055);
          const w = new THREE.Group(); w.position.set(k * 0.22, 0.9, -0.22); b.add(w); this.wag.push(w); w.userData.flap = k;
          add(ball(), B, [k * 0.3, 0.1, 0], [0.34, 0.13, 0.04], [0, 0, k * 0.4], w); add(ball(), A, [k * 0.24, -0.05, 0.01], [0.26, 0.1, 0.04], [0, 0, k * 0.1], w); } break;
    }
  }
  bump(v = 4) { this.sq.s += v; }
  /** Projection : vitesse balistique + vrille. */
  launch(v) { this.vel = v; this.act = 'fly'; this.face.set('shock'); }
  update(dt) {
    this.t += dt; const t = this.t, w = this.walk, a = this.act, talk = this.face.talk, H = this.hands, g = this.group;
    if (this.vel) {
      this.vel.y -= 13 * dt; g.position.addScaledVector(this.vel, dt); this.spin.rotation.z += 9 * dt; this.spin.rotation.x += 4 * dt;
    }
    const hop = a === 'party' ? Math.abs(Math.sin(t * 9)) * 0.22 : w * Math.abs(Math.sin(t * 11)) * 0.09;
    const q = this.sq.step(dt) + Math.sin(t * 2.6) * 0.012; this.body.scale.set(1 / Math.sqrt(q), q, 1 / Math.sqrt(q));
    this.body.position.y = -0.9 + hop; const shake = a === 'scared' ? Math.sin(t * 40) * 0.01 : 0; this.body.position.x = shake;
    this.body.rotation.z = w * Math.sin(t * 11) * 0.07 + (a === 'party' ? Math.sin(t * 9) * 0.14 : 0);
    this.head.rotation.set((a === 'scared' ? -0.12 : -0.05) - talk * 0.1, Math.sin(t * 0.9) * 0.06, Math.sin(t * 1.4) * 0.03 + talk * Math.sin(t * 8) * 0.07);
    const T = { idle: [[0.42, 0.68, 0.18], [-0.42, 0.68, 0.18]], talk: [[0.42, 0.98 + Math.sin(t * 7) * 0.14, 0.42], [-0.42, 0.98 - Math.sin(t * 6) * 0.14, 0.42]],
      scared: [[0.16, 1.0, 0.42], [-0.16, 1.0, 0.42]], party: [[0.48, 1.6, 0.1], [-0.48, 1.6, 0.1]], fly: [[0.75, 1.3 + Math.sin(t * 30) * 0.2, 0], [-0.75, 1.3 - Math.sin(t * 27) * 0.2, 0]] }[a] ?? [[0.42, 0.68, 0.18], [-0.42, 0.68, 0.18]];
    const sw = w * Math.sin(t * 11) * 0.26;
    H.l.lerp(V(...T[0]).add(V(0, 0, sw)), 1 - Math.exp(-14 * dt)); H.r.lerp(V(...T[1]).add(V(0, 0, -sw)), 1 - Math.exp(-14 * dt));
    this.arms[0].solve(V(-0.26, 0.98, 0), H.r, V(-1, -0.6, -0.4)); this.arms[1].solve(V(0.26, 0.98, 0), H.l, V(1, -0.6, -0.4));
    for (const [i, k] of [[0, -1], [1, 1]]) {
      const ph = Math.sin(t * 11 + (i ? 0 : Math.PI)), lift = w * Math.max(0, Math.cos(t * 11 + (i ? 0 : Math.PI))) * 0.13;
      const f = a === 'fly' ? V(k * 0.3, 0.1 + Math.sin(t * 25 + i * 3) * 0.12, 0.1) : V(k * 0.16, 0.09 + lift - hop, 0.02 + w * ph * 0.2);
      this.legs[i].solve(V(k * 0.15, 0.46, 0), f, V(0, 0, 1));
    }
    for (const o of this.wag) if (o.userData.flap) o.rotation.y = o.userData.flap * Math.sin(t * 34) * 0.7; else o.rotation.x += Math.sin(t * 6) * 0.004;
    this.face.update(dt);
  }
  dispose() { this.group.traverse((o) => { if (o.isMesh) { o.material.dispose(); if (o.geometry !== ball() ) o.geometry.dispose(); } }); }
}
export { clamp, lerp, damp };
