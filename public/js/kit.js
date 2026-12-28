// Outils 3D communs : matières, tubes souples, ressorts.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const damp = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-k * dt));
export const ease = (t) => t * t * (3 - 2 * t);

/** Hasard reproductible : le même pseudo donne toujours le même personnage. */
export function seeded(str) {
  let h = 2166136261;
  for (const c of String(str)) h = Math.imul(h ^ c.codePointAt(0), 16777619);
  return () => {
    h = Math.imul(h ^ (h >>> 15), 2246822507) ^ Math.imul(h ^ (h >>> 13), 3266489909);
    return ((h ^= h >>> 16) >>> 0) / 4294967296;
  };
}

/** Matière « jouet en vinyle » : douce, légèrement satinée. */
export function vinyl(color, o = {}) {
  return new THREE.MeshPhysicalMaterial({ color, roughness: 0.52, clearcoat: 0.28, clearcoatRoughness: 0.5,
    sheen: 0.35, sheenRoughness: 0.6, sheenColor: new THREE.Color(color).lerp(new THREE.Color('#fff'), 0.5), ...o });
}

export function mesh(geo, mat, parent, pos, scale) {
  if (geo === cache.get('ball') && Math.max(...[scale ?? 1].flat()) < 0.13) geo = once('dot', () => new THREE.SphereGeometry(1, 18, 12));
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = m.receiveShadow = true;
  if (pos) m.position.set(...pos);
  if (scale) Array.isArray(scale) ? m.scale.set(...scale) : m.scale.setScalar(scale);
  parent?.add(m);
  return m;
}

const cache = new Map();
const once = (key, make) => { if (!cache.has(key)) { const g = make(); g.userData.shared = true; cache.set(key, g); } return cache.get(key); };
export const ball = () => once('ball', () => new THREE.SphereGeometry(1, 40, 28));
export const box = (w, h, d, r = 0.05) => once(`b${w},${h},${d},${r}`, () => new RoundedBoxGeometry(w, h, d, 3, r));

/** Fusionne les objets immobiles de même matière : beaucoup moins d'appels de dessin. */
export function bake(root, moving = []) {
  root.updateMatrixWorld(true); const skip = new Set(moving), sets = new Map(), inv = root.matrixWorld.clone().invert();
  const walk = (o) => {
    if (skip.has(o)) return; [...o.children].forEach(walk); const m = o.material;
    if (!o.isMesh || o.isInstancedMesh || !m.isMeshPhysicalMaterial || m.map || m.vertexColors || m.transparent) return;
    const key = [m.color.getHex(), m.customProgramCacheKey(), m.roughness, m.metalness, m.clearcoat, m.side].join(), g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
    for (const a of Object.keys(g.attributes)) if (a !== 'position' && a !== 'normal') g.deleteAttribute(a);
    g.clearGroups(); g.applyMatrix4(inv.clone().multiply(o.matrixWorld)); if (!sets.has(key)) sets.set(key, { m, list: [] }); sets.get(key).list.push(g); o.removeFromParent();
  };
  walk(root); for (const { m, list } of sets.values()) mesh(mergeGeometries(list), m, root);
}

export function canvasTexture(w, h, draw, repeat) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  t.redraw = (...a) => { draw(c.getContext('2d'), w, h, ...a); t.needsUpdate = true; };
  t.redraw();
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
  return t;
}

/** Peignoir matelassé : imprimé à petites fleurs et relief en losanges. */
export function quilt(repeat, base = '#d9628f') {
  const map = canvasTexture(512, 512, (g, w) => {
    g.fillStyle = base; g.fillRect(0, 0, w, w); const rnd = seeded('fleurs');
    for (let i = 0; i < 34; i++) { const x = rnd() * w, y = rnd() * w, r = 8 + rnd() * 9, a = rnd() * 6; for (const [ox, oy] of [[0, 0], [w, 0], [-w, 0], [0, w], [0, -w]]) {
      g.fillStyle = '#5f9f78'; g.beginPath(); g.ellipse(x + ox + r * 1.5, y + oy + r, r * 0.9, r * 0.35, a, 0, 7); g.fill(); g.fillStyle = ['#fff3ea', '#ffd1dc', '#ffe08a'][i % 3];
      for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + ox + Math.cos(a + k * 1.257) * r * 0.62, y + oy + Math.sin(a + k * 1.257) * r * 0.62, r * 0.5, 0, 7); g.fill(); } g.fillStyle = '#c9364f'; g.beginPath(); g.arc(x + ox, y + oy, r * 0.32, 0, 7); g.fill(); } }
  }, repeat);
  const bumpMap = canvasTexture(256, 256, (g, w) => { const im = g.createImageData(w, w); for (let j = 0; j < w; j++) for (let i = 0; i < w; i++) { const u = (i + j) / w * 4 % 1, v = (i - j + w * 2) / w * 4 % 1, h = Math.pow(Math.sin(Math.PI * u) * Math.sin(Math.PI * v), 0.42) * 255, k = (i + j * w) * 4; im.data[k] = im.data[k + 1] = im.data[k + 2] = h; im.data[k + 3] = 255; } g.putImageData(im, 0, 0); }, repeat);
  return { map, bumpMap, bumpScale: 5 };
}

/** Tube souple recalculé à chaque image : bras, jambes, bouche. */
export class Tube {
  constructor(n, sides, mat, parent, closed = false) {
    Object.assign(this, { n, sides, closed });
    const g = this.geo = new THREE.BufferGeometry();
    this.pos = new Float32Array(n * (sides + 1) * 3); this.nor = new Float32Array(this.pos.length);
    const uv = new Float32Array(n * (sides + 1) * 2), idx = [];
    for (let i = 0; i < n; i++) for (let j = 0; j <= sides; j++) {
      uv.set([i / (n - 1), j / sides], (i * (sides + 1) + j) * 2);
      if (j < sides && (closed || i < n - 1)) {
        const a = i * (sides + 1) + j, b = ((i + 1) % n) * (sides + 1) + j;
        idx.push(a, a + 1, b, b, a + 1, b + 1);
      }
    }
    g.setAttribute('position', new THREE.BufferAttribute(this.pos, 3).setUsage(THREE.DynamicDrawUsage));
    g.setAttribute('normal', new THREE.BufferAttribute(this.nor, 3).setUsage(THREE.DynamicDrawUsage));
    g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
    this.mesh = mesh(g, mat, parent); this.mesh.frustumCulled = false;
    this.pts = Array.from({ length: n }, () => V());
  }
  commit(radius) {
    const { n, sides, pts, pos, nor, closed } = this;
    let N = null; const T = V(), B = V();
    for (let i = 0; i < n; i++) {
      const a = pts[closed ? (i + n - 1) % n : Math.max(0, i - 1)], b = pts[closed ? (i + 1) % n : Math.min(n - 1, i + 1)];
      T.subVectors(b, a); if (T.lengthSq() < 1e-10) T.set(1, 0, 0); T.normalize();
      if (!N) N = Math.abs(T.z) < 0.9 ? V(0, 0, 1) : V(1, 0, 0);
      N.addScaledVector(T, -N.dot(T)).normalize(); B.crossVectors(T, N);
      const r = typeof radius === 'function' ? radius(i / (n - 1)) : radius;
      for (let j = 0; j <= sides; j++) {
        const t = (j / sides) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), k = (i * (sides + 1) + j) * 3;
        for (let d = 0; d < 3; d++) {
          const v = N.getComponent(d) * c + B.getComponent(d) * s;
          nor[k + d] = v; pos[k + d] = pts[i].getComponent(d) + v * r;
        }
      }
    }
    this.geo.attributes.position.needsUpdate = this.geo.attributes.normal.needsUpdate = true;
  }
}

/** Membre souple : épaule → coude → poignet. La main suit l'avant-bras. */
export class Limb {
  constructor({ mat, parent, length, r0, r1, tip, side = 1, fold = 0 }) {
    this.tube = new Tube(20, 18, mat, parent); Object.assign(this, { len: length, r0, r1, side, fold });
    this.root = mesh(ball(), mat, parent, null, r0 * 1.02); this.tip = tip; parent.add(tip); this.m = new THREE.Matrix4();
  }
  /** up : direction du pouce ; swing : cassure du poignet. */
  solve(a, b, pole, up, swing = 0) {
    const d = V().subVectors(b, a), D = Math.min(d.length(), this.len * 0.99), h = Math.sqrt(Math.max(0, (this.len / 2) ** 2 - (D / 2) ** 2));
    const dir = d.normalize(), p = pole.clone().addScaledVector(dir, -pole.dot(dir)).normalize(), end = a.clone().addScaledVector(dir, D), c = a.clone().lerp(end, 0.5).addScaledVector(p, h * 1.5);
    for (let i = 0; i < 20; i++) { const t = i / 19, u = 1 - t; this.tube.pts[i].set(0, 0, 0).addScaledVector(a, u * u).addScaledVector(c, 2 * u * t).addScaledVector(end, t * t); }
    this.tube.commit((t) => lerp(this.r0, this.r1, t) * (1 + this.fold * Math.sin(t * 34) * Math.sin(Math.PI * t)));
    this.root.position.copy(a); this.tip.position.copy(end);
    if (up) { const y = V().subVectors(end, c).normalize(), x = up.clone().addScaledVector(y, -up.dot(y)).normalize(), z = V().crossVectors(x, y); this.tip.quaternion.setFromRotationMatrix(this.m.makeBasis(x, y, z)); this.tip.rotateZ(swing); }
  }
}

/** Ressort amorti : donne le rebond élastique des poses. */
export class Spring {
  constructor(v = 0, k = 120, c = 13) { this.v = v; this.to = v; this.s = 0; this.k = k; this.c = c; }
  step(dt) {
    for (let left = Math.min(dt, 0.1); left > 0; left -= 0.012) {
      const h = Math.min(0.012, left);
      this.s += ((this.to - this.v) * this.k - this.s * this.c) * h; this.v += this.s * h;
    }
    return this.v;
  }
}
