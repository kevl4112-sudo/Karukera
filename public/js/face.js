// Visage expressif posé sur une tête ellipsoïdale.
import * as THREE from 'three';
import { V, vinyl, mesh, ball, Tube, damp, clamp, lerp, canvasTexture, seeded } from './kit.js';

export const jawW = (y, mouthY) => { const t = clamp((mouthY + 0.03 - y) / 0.12); return t * t * (3 - 2 * t); };
export const JAW = [-0.085, -0.02];
/** Iris peint : pupille, fibres, cercle sombre, blanc de l'œil légèrement rosé. */
const irises = new Map(), iris = (color) => irises.get(color) ?? irises.set(color, canvasTexture(512, 256, (g, w, h) => { const rnd = seeded(color); g.fillStyle = '#fbf6ee'; g.fillRect(0, 0, w, h); const R = h * 0.76; g.fillStyle = color; g.fillRect(0, 0, w, R); for (let i = 0; i < 420; i++) { g.globalAlpha = 0.28; g.strokeStyle = i % 3 ? '#fff2cf' : '#0b0f14'; g.lineWidth = 1 + rnd() * 2; const x = rnd() * w; g.beginPath(); g.moveTo(x, h * 0.36); g.lineTo(x + (rnd() - 0.5) * 9, R * (0.62 + rnd() * 0.36)); g.stroke(); } g.globalAlpha = 1; let l = g.createLinearGradient(0, R * 0.72, 0, h * 0.86); l.addColorStop(0, 'rgba(15,18,24,0)'); l.addColorStop(0.55, 'rgba(15,18,24,.85)'); l.addColorStop(1, 'rgba(251,246,238,1)'); g.fillStyle = l; g.fillRect(0, R * 0.72, w, h); l = g.createLinearGradient(0, h * 0.34, 0, h * 0.42); l.addColorStop(0, '#07080a'); l.addColorStop(1, 'rgba(7,8,10,0)'); g.fillStyle = '#07080a'; g.fillRect(0, 0, w, h * 0.34); g.fillStyle = l; g.fillRect(0, h * 0.34, w, h * 0.1); })).get(color);

const N = 19;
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
  constructor(head, { field, skin, lidColor, brow, eye = 0.17, gap = 0.21, eyeY = 0.08, eyeZ, mouthY = -0.27, mouthW = 0.2, lip, eyeColor = '#4a7ea8', browR = 0.035, browUp = 1.5, lash = false, irisSize = 0.66, skull, lidBias = 0 }) {
    Object.assign(this, { field, eye, mouthY, mouthW, eyeY, browR, browUp, skull, lidBias });
    this.mood = MOODS.neutral; this.talk = 0; this.gaze = V(); this.cur = { ...MOODS.neutral, open: 0 }; this.blinkAt = 1 + Math.random() * 3; this.t = 0;
    const white = this.white = vinyl('#fbf6ee', { roughness: 0.16, clearcoat: 1, clearcoatRoughness: 0.03, sheen: 0 }), ink = vinyl('#1d1412', { roughness: 0.4 });
    const lidM = vinyl(lidColor ?? new THREE.Color(skin).multiplyScalar(0.9), { roughness: 0.55, clearcoat: 0.12 }), rimM = vinyl(new THREE.Color(lidColor ?? skin).lerp(new THREE.Color('#b5524a'), 0.35));
    const half = new THREE.SphereGeometry(1.075, 36, 18, 0, Math.PI * 2, 0, Math.PI / 2), capG = new THREE.SphereGeometry(1.006, 48, 20, 0, Math.PI * 2, 0, irisSize); capG.rotateX(Math.PI / 2);
    const irisM = new THREE.MeshPhysicalMaterial({ map: iris(eyeColor), roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.02 }), edge = new THREE.TorusGeometry(1.075, 0.045, 10, 48);
    this.eyes = [-1, 1].map((s) => {
      const g = new THREE.Group(); g.position.set(s * gap, eyeY, eyeZ ?? field(gap, eyeY) - eye * 0.35); g.rotation.y = s * 0.12; head.add(g); g.scale.setScalar(eye); mesh(ball(), white, g);
      const look = new THREE.Group(); g.add(look); mesh(capG, irisM, look).castShadow = false;
      const glint = mesh(ball(), new THREE.MeshBasicMaterial({ color: '#fff' }), g, [-0.2, 0.34, 0.93], [0.1, 0.12, 0.03]); glint.castShadow = false; const g2 = mesh(ball(), glint.material, g, [0.24, -0.2, 0.96], 0.045); g2.castShadow = false;
      const mk = (flip) => { const L = new THREE.Group(); g.add(L); const m = mesh(half, lidM, L); if (flip) m.rotation.x = Math.PI; const e = mesh(edge, rimM, L); e.rotation.x = Math.PI / 2; if (lash && !flip) { const l = mesh(new THREE.TorusGeometry(1.12, 0.05, 8, 30, Math.PI), ink, L, [0, -0.01, 0]); l.rotation.x = Math.PI / 2; } return L; };
      return { g, look, lid: mk(false), low: mk(true), b: new Tube(12, 10, vinyl(brow, { roughness: 0.9, clearcoat: 0 }), head), s, gap };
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
  /** Point à la surface de la peau, mâchoire comprise, décalé de e vers l'avant. */
  at(x, y, e = 0) { const o = this.cur.open, w = jawW(y, this.mouthY) * o; return V(x, y, this.field(x, y - JAW[0] * w) + JAW[1] * w + e); }
  set(name) { this.mood = MOODS[name] ?? MOODS.neutral; }
  update(dt) {
    this.t += dt; const c = this.cur, m = this.mood;
    for (const k of ['by', 'ba', 'lid', 'smile']) c[k] = damp(c[k], m[k], 11, dt);
    c.open = damp(c.open, Math.max(m.rest * (this.talk > 0.02 ? 0.4 : 1), this.talk), 24, dt);
    this.blinkAt -= dt; if (this.blinkAt < -0.13) this.blinkAt = 1.4 + Math.random() * 3.6;
    const lid = this.blinkAt < 0 ? 1.05 : Math.min(0.9, c.lid + this.lidBias);
    for (const { look, lid: L, low, b, s, gap } of this.eyes) {
      look.rotation.set(-this.gaze.y, this.gaze.x, 0);
      L.rotation.set(lerp(-0.98, 0.5, clamp(lid, -0.1, 1.05)), 0, -s * c.ba * 0.4 * (c.ba > 0 ? 1 : 0.6)); low.rotation.x = 0.78 - Math.max(0, c.smile) * 0.3 - Math.max(0, c.ba) * 0.28 - (this.blinkAt < 0 ? 0.2 : 0);
      const half = this.eye * 1.02, top = this.eyeY + this.eye * this.browUp + c.by;
      for (let i = 0; i < 12; i++) {
        const u = i / 11 * 2 - 1; // de l'intérieur (-1) vers l'extérieur (1)
        const x = s * (gap + u * half), y = top + u * c.ba * half + (1 - u * u) * 0.04;
        b.pts[i].copy(this.at(x, y, 0.018));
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
    this.lips.commit((t) => { const k = Math.abs(Math.sin(t * Math.PI * 2)); return this.mouthW * (0.035 + 0.075 * k * (t > 0.5 ? 1.15 : 0.85)); });
    if (this.skull) { this.skull.morphTargetInfluences[0] = c.open; this.skull.morphTargetInfluences[1] = clamp(c.smile, -0.7, 1.1); }
  }
}
