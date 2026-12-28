// Visage expressif posé sur une tête ellipsoïdale.
import * as THREE from 'three';
import { V, vinyl, mesh, ball, Tube, damp, clamp, lerp } from './kit.js';

const N = 15;
const flat = (color, roughness = 0.6) => new THREE.MeshStandardMaterial({ color, roughness, side: THREE.DoubleSide });

export const MOODS = {
  //          sourcils: hauteur, angle | paupière haute | sourire | bouche au repos
  neutral: { by: 0, ba: 0, lid: 0.16, smile: 0.05, rest: 0 },
  listen: { by: 0.05, ba: -0.12, lid: 0.2, smile: -0.1, rest: 0 },
  think: { by: 0.03, ba: 0.22, lid: 0.42, smile: -0.35, rest: 0 },
  angry: { by: -0.05, ba: 0.5, lid: 0.3, smile: -0.75, rest: 0.12 },
  furious: { by: -0.07, ba: 0.68, lid: 0.12, smile: -0.9, rest: 0.6 },
  soft: { by: 0.05, ba: -0.22, lid: 0.3, smile: 0.8, rest: 0.1 },
  love: { by: 0.1, ba: -0.3, lid: 0.62, smile: 1, rest: 0.5 },
  scared: { by: 0.12, ba: -0.5, lid: 0, smile: -0.6, rest: 0.25 },
  happy: { by: 0.1, ba: -0.2, lid: 0.12, smile: 1, rest: 0.7 },
  shock: { by: 0.17, ba: -0.25, lid: -0.1, smile: -0.2, rest: 1 },
};

export class Face {
  constructor(head, { r, skin, brow, eye = 0.17, gap = 0.21, eyeY = 0.08, mouthY = -0.27, mouthW = 0.2, lip, iris = '#3b2114', browR = 0.035, lash = false }) {
    Object.assign(this, { r, eye, mouthY, mouthW, eyeY, browR });
    this.mood = MOODS.neutral; this.talk = 0; this.gaze = V(); this.cur = { ...MOODS.neutral, open: 0 };
    this.blinkAt = 1 + Math.random() * 3; this.t = 0;
    const white = vinyl('#fffdf6', { roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.05 });
    const dark = vinyl('#120a08', { roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.03 });
    const lidM = vinyl(new THREE.Color(skin).multiplyScalar(0.86));
    const lidG = new THREE.SphereGeometry(1.07, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2);
    this.white = white; this.eyes = [-1, 1].map((s) => {
      const g = new THREE.Group(); g.position.copy(this.at(s * gap, eyeY, -eye * 0.42)); head.add(g); g.scale.setScalar(eye);
      mesh(ball(), white, g, null, [1, 1.1, 1]);
      const look = new THREE.Group(); g.add(look);
      mesh(ball(), vinyl(iris, { roughness: 0.2, clearcoat: 1 }), look, [0, 0, 0.78], [0.5, 0.54, 0.3]);
      mesh(ball(), dark, look, [0, 0, 0.88], [0.34, 0.37, 0.25]);
      const glint = mesh(ball(), new THREE.MeshBasicMaterial({ color: '#fff' }), look, [-0.13, 0.17, 1.1], 0.09); glint.castShadow = false;
      const lid = mesh(lidG, lidM, g, null, [1, 1.1, 1]);
      if (lash) { const l = mesh(new THREE.TorusGeometry(1.08, 0.05, 8, 24, Math.PI), dark, lid); l.rotation.x = Math.PI / 2; }
      const b = new Tube(8, 8, vinyl(brow, { roughness: 0.8, clearcoat: 0 }), head);
      return { g, look, lid, b, s, gap };
    });
    // Bouche : fond, dents, langue, lèvres.
    const strip = (mat) => {
      const geo = new THREE.BufferGeometry(), idx = [];
      geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 6), 3));
      const nor = new Float32Array(N * 6); for (let i = 2; i < nor.length; i += 3) nor[i] = 1;
      geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
      for (let i = 0; i < N - 1; i++) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 2, i * 2 + 1, i * 2 + 3);
      geo.setIndex(idx); const m = mesh(geo, mat, head); m.castShadow = false; m.frustumCulled = false; return geo;
    };
    this.hole = strip(new THREE.MeshBasicMaterial({ color: '#3a0a14', side: THREE.DoubleSide }));
    this.tongue = strip(flat('#e8556a', 0.4)); this.teeth = strip(flat('#fffaf0', 0.3));
    this.lips = new Tube(N * 2 - 2, 8, vinyl(lip ?? new THREE.Color(skin).multiplyScalar(0.62)), head, true);
    this.update(0.001);
  }
  /** Point à la surface de la tête, décalé de e vers l'avant. */
  at(x, y, e = 0) {
    const { r } = this, k = 1 - (x / r[0]) ** 2 - (y / r[1]) ** 2;
    return V(x, y, r[2] * Math.sqrt(Math.max(0.02, k)) + e);
  }
  set(name) { this.mood = MOODS[name] ?? MOODS.neutral; }
  update(dt) {
    this.t += dt; const c = this.cur, m = this.mood;
    for (const k of ['by', 'ba', 'lid', 'smile']) c[k] = damp(c[k], m[k], 11, dt);
    c.open = damp(c.open, Math.max(m.rest * (this.talk > 0.02 ? 0.4 : 1), this.talk), 24, dt);
    this.blinkAt -= dt; if (this.blinkAt < -0.13) this.blinkAt = 1.4 + Math.random() * 3.6;
    const lid = this.blinkAt < 0 ? 1.05 : c.lid;
    for (const { look, lid: L, b, s, gap } of this.eyes) {
      look.rotation.set(-this.gaze.y, this.gaze.x, 0);
      L.rotation.set(lerp(-0.95, 0.62, clamp(lid, -0.1, 1.05)), 0, -s * c.ba * 0.35 * (c.ba > 0 ? 1 : 0.6));
      const half = this.eye * 1.02, top = this.eyeY + this.eye * 1.38 + c.by;
      for (let i = 0; i < 8; i++) {
        const u = i / 7 * 2 - 1; // de l'intérieur (-1) vers l'extérieur (1)
        const x = s * (gap + u * half), y = top + u * c.ba * half + (1 - u * u) * 0.035;
        b.pts[i].copy(this.at(x, y, 0.035));
      }
      b.commit((t) => this.browR * (0.45 + 0.75 * Math.sin(Math.PI * (0.12 + 0.76 * t))));
    }
    const w = this.mouthW * (1 + c.smile * 0.16 - c.open * 0.16), H = this.mouthW * 0.62, up = [], lo = [];
    for (let i = 0; i < N; i++) {
      const u = i / (N - 1) * 2 - 1, arc = 1 - u * u, bend = c.smile * this.mouthW * 0.42 * (u * u - 0.5);
      up.push([u * w, this.mouthY + bend + arc * c.open * H * 0.4]);
      lo.push([u * w, this.mouthY + bend - Math.sqrt(arc) * c.open * H]);
    }
    const fill = (geo, f, e) => {
      const p = geo.attributes.position;
      for (let i = 0; i < N; i++) { const [a, b] = f(up[i][1], lo[i][1], 1 - (i / (N - 1) * 2 - 1) ** 2);
        const A = this.at(up[i][0], a, e), B = this.at(up[i][0], b, e); p.setXYZ(i * 2, A.x, A.y, A.z); p.setXYZ(i * 2 + 1, B.x, B.y, B.z); }
      p.needsUpdate = true;
    };
    fill(this.hole, (a, b) => [a, b], 0.006);
    fill(this.tongue, (a, b, k) => [lerp(b, a, 0.42 * k), b], 0.011);
    fill(this.teeth, (a, b) => [a, Math.max(b, a - Math.min(0.05, (a - b) * 0.36))], 0.015);
    const P = this.lips.pts;
    for (let i = 0; i < N; i++) P[i].copy(this.at(...up[i], 0.012));
    for (let i = 1; i < N - 1; i++) P[N - 1 + i].copy(this.at(...lo[N - 1 - i], 0.012));
    this.lips.commit(0.019 * (this.mouthW / 0.2));
  }
}
