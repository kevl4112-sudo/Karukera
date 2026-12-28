import * as THREE from 'three';
import { V, vinyl, mesh, ball, quilt, bake, Limb, Tube, Spring, seeded, clamp, lerp } from './kit.js';
import { ell, cap, mix, cut, sculpt, relief, grain } from './sculpt.js';
import { Face, jawW, JAW } from './face.js';

const { sin, cos, abs, exp, hypot, atan2, PI } = Math, col = (h) => new THREE.Color(h);
const spot = (x, y, z, cx, cy, cz, r) => exp(-((x - cx) ** 2 + (y - cy) ** 2 + (z - cz) ** 2) / (r * r));
const memo = new Map(), get = (k, f) => memo.get(k) ?? memo.set(k, f()).get(k);
const paint = (o = {}) => vinyl('#ffffff', { vertexColors: true, ...o });
const plush = (o = {}, tube) => grain(vinyl('#ffffff', { roughness: 0.95, clearcoat: 0, sheen: 1, sheenRoughness: 0.45, sheenColor: col('#fff'), ...o }), 105, 0.0048, tube);
const skinMat = (o = {}) => grain(vinyl('#ffffff', { roughness: 0.5, clearcoat: 0.12, clearcoatRoughness: 0.55, sheen: 0.55, sheenRoughness: 0.5, sheenColor: col('#ff9f80'), ...o }), 120, 0.0013);

/* ───────────── Mains, pantoufle ───────────── */
const relaxed = (x, y, z) => { let d = ell(x, y, z, 0, 0.09, 0, 0.082, 0.1, 0.045); d = mix(d, cap(x, y, z, 0, -0.08, 0, 0, 0.04, 0, 0.052, 0.056), 0.05);
  for (let i = 0; i < 4; i++) { const a = 0.06 - i * 0.04, l = [0.075, 0.088, 0.08, 0.06][i], sp = (1.5 - i) * 0.012; d = mix(d, Math.min(cap(x, y, z, a, 0.15, 0, a + sp, 0.15 + l, 0.02, 0.024, 0.021), cap(x, y, z, a + sp, 0.15 + l, 0.02, a + sp * 1.4, 0.15 + l * 1.7, 0.065, 0.021, 0.018)), 0.016); }
  return mix(d, Math.min(cap(x, y, z, 0.05, 0.05, 0.015, 0.115, 0.11, 0.04, 0.033, 0.027), cap(x, y, z, 0.115, 0.11, 0.04, 0.128, 0.17, 0.055, 0.026, 0.02)), 0.03); };
const grip = (x, y, z) => { let d = ell(x, y, z, 0, 0.08, -0.01, 0.085, 0.095, 0.048); d = mix(d, cap(x, y, z, 0, -0.08, 0, 0, 0.04, 0, 0.052, 0.056), 0.05);
  for (let i = 0; i < 4; i++) { const a = 0.066 - i * 0.044; d = mix(d, Math.min(cap(x, y, z, a, 0.14, -0.01, a, 0.185, 0.055, 0.027, 0.026), cap(x, y, z, a, 0.185, 0.055, a, 0.14, 0.12, 0.026, 0.024), cap(x, y, z, a, 0.14, 0.12, a, 0.08, 0.115, 0.024, 0.021)), 0.012); }
  return mix(d, Math.min(cap(x, y, z, 0.05, 0.04, 0.02, 0.105, 0.075, 0.075, 0.034, 0.029), cap(x, y, z, 0.105, 0.075, 0.075, 0.085, 0.13, 0.13, 0.028, 0.022)), 0.03); };
const handGeo = (kind) => get('hand' + kind, () => sculpt(kind === 'grip' ? grip : relaxed, { lo: [-0.13, -0.12, -0.08], hi: [0.17, 0.35, 0.17], step: 0.0075, color: (c, x, y, z, nx, ny) => { c.set('#eab296').lerp(col('#dd8069'), 0.45 * spot(0, y, 0, 0, 0.15, 0, 0.035) + (y > 0.2 ? 0.25 : 0)); const nail = kind === 'grip' ? (z > 0.112 && y < 0.098 && x < 0.095) || (z > 0.13 && y > 0.125) : (y > 0.262 && z < 0.085 && ny > 0.1 && z > 0.042) || (x > 0.105 && y > 0.165 && ny > 0.2); if (nail) c.set('#c8102e'); } }));

const slipperSdf = (x, y, z) => { let d = mix(ell(x, y, z, 0, 0.11, 0.045, 0.125, 0.21, 0.115), cap(x, y, z, 0, -0.16, 0.06, 0, 0.02, 0.05, 0.112, 0.11), 0.09); d = cut(d, z + 0.0, 0.03); d = cut(d, ell(x, y, z, 0, -0.115, 0.17, 0.083, 0.155, 0.125), 0.025);
  const s = Math.max(cap(x, y, 0, 0, -0.17, 0, 0, 0.15, 0, 0.118, 0.138), abs(z + 0.018) - 0.02); return mix(d, s - 0.006, 0.012); };
const tartan = (c, x, y) => { const w = (v, p, s) => { const q = ((v / p) % 1 + 1) % 1; return q < s; }; c.set('#b3202c'); if (w(x + 0.02, 0.09, 0.42)) c.lerp(col('#17233f'), 0.6); if (w(y, 0.09, 0.42)) c.lerp(col('#17233f'), 0.6); if (w(x + 0.062, 0.09, 0.13) || w(y + 0.042, 0.09, 0.13)) c.lerp(col('#f3d06a'), 0.75); };
/** La charentaise : écossais, col en polaire, semelle feutre. */
export function makeSlipper() {
  const geo = get('slipper', () => sculpt(slipperSdf, { lo: [-0.17, -0.34, -0.07], hi: [0.17, 0.36, 0.2], step: 0.0078, color: (c, x, y, z) => { const o = ell(x, y, z, 0, -0.115, 0.17, 0.083, 0.155, 0.125); if (z < 0.006) c.set('#5b3d2b'); else if (o < 0.026) c.set('#f6ead2'); else tartan(c, x, y); } }));
  const g = new THREE.Group(); mesh(geo, plush({ vertexColors: true, sheen: 0.5 }), g); const p = new THREE.Group(); p.position.set(0, 0.1, 0.165); g.add(p); mesh(ball(), plush({ color: '#f6ead2' }), p, null, 0.045); return g;
}

/* ───────────── Mamie Ginette ───────────── */
const MY = -0.3;
const mamieHead = (x, y, z) => { const X = abs(x); let d = ell(X, y, z, 0, 0.09, -0.03, 0.49, 0.5, 0.49);
  d = mix(d, ell(X, y, z, 0, -0.2, 0.05, 0.4, 0.33, 0.37), 0.2); d = mix(d, ell(X, y, z, 0.245, -0.135, 0.275, 0.19, 0.155, 0.17), 0.12); d = mix(d, ell(X, y, z, 0.23, -0.35, 0.17, 0.14, 0.12, 0.15), 0.12);
  d = mix(d, ell(X, y, z, 0, MY, 0.35, 0.19, 0.125, 0.125), 0.1); d = mix(d, ell(X, y, z, 0, -0.45, 0.31, 0.115, 0.08, 0.1), 0.1); d = cut(d, ell(X, y, z, 0.205, 0.075, 0.53, 0.15, 0.125, 0.15), 0.12); d = mix(d, cap(X, y, z, 0.07, 0.235, 0.435, 0.34, 0.235, 0.32, 0.035, 0.03), 0.09);
  d = mix(d, cap(X, y, z, 0, 0.1, 0.455, 0, -0.07, 0.58, 0.042, 0.07), 0.07); d = mix(d, ell(X, y, z, 0, -0.1, 0.59, 0.088, 0.075, 0.08), 0.04); d = mix(d, ell(X, y, z, 0.08, -0.125, 0.525, 0.045, 0.042, 0.055), 0.035); d = cut(d, ell(X, y, z, 0.038, -0.178, 0.585, 0.022, 0.02, 0.03), 0.02);
  d = mix(d, ell(X, y, z, 0.5, -0.02, -0.03, 0.055, 0.125, 0.085), 0.05); d = cut(d, ell(X, y, z, 0.555, -0.01, 0.015, 0.035, 0.075, 0.045), 0.03);
  d = cut(d, cap(X, y, z, 0.13, -0.13, 0.53, 0.235, -0.32, 0.435, 0.008), 0.05); d = cut(d, cap(X, y, z, 0, 0.37, 0.45, 0.17, 0.355, 0.41, 0.004), 0.03); d = cut(d, cap(X, y, z, 0.385, 0.06, 0.33, 0.45, 0.02, 0.24, 0.004), 0.025); d = cut(d, cap(X, y, z, 0.385, 0.1, 0.33, 0.45, 0.13, 0.23, 0.004), 0.025);
  return mix(d, cap(X, y, z, 0, -0.35, -0.03, 0, -0.75, -0.06, 0.18, 0.2), 0.12); };
const hairSdf = (x, y, z) => { let d = ell(x, y, z, 0, 0.13, -0.075, 0.53, 0.53, 0.52) + 0.006 * sin(atan2(x, y + 0.1) * 44) * Math.min(1, abs(z) * 3 + 0.4); d = cut(d, ell(x, y, z, 0, -0.14, 0.42, 0.56, 0.56, 0.5), 0.05); return cut(d, -(y + 0.26), 0.06); };
const kidHead = (x, y, z) => { const X = abs(x); let d = ell(X, y, z, 0, 0.03, -0.02, 0.41, 0.4, 0.38); d = mix(d, ell(X, y, z, 0.19, -0.135, 0.19, 0.155, 0.13, 0.145), 0.12); d = mix(d, ell(X, y, z, 0, -0.29, 0.2, 0.09, 0.07, 0.09), 0.1); d = cut(d, ell(X, y, z, 0.15, 0.03, 0.43, 0.115, 0.1, 0.11), 0.09); return mix(d, ell(X, y, z, 0, -0.075, 0.375, 0.048, 0.042, 0.05), 0.045); };
const headGeo = (f, step, my, color) => sculpt(f, { lo: [-0.62, -0.78, -0.62], hi: [0.62, 0.66, 0.74], step, color, morphs: [
  (x, y, z) => { const w = jawW(y, my) * clamp((z + 0.05) / 0.3) * clamp((y + 0.72) / 0.12); return [0, JAW[0] * w, JAW[1] * w]; },
  (x, y, z) => { const a = spot(abs(x), y, z, 0.24, my + 0.13, 0.32, 0.14); return [Math.sign(x) * 0.012 * a, 0.04 * a, 0.02 * a]; }] });

const PROF = [[0.3, 0.84], [0.5, 0.79], [0.85, 0.7], [1.2, 0.6], [1.38, 0.555], [1.55, 0.585], [1.75, 0.555], [1.92, 0.43], [2.06, 0.25], [2.14, 0.17]];
const prof = (y) => { let i = 0; while (i < PROF.length - 2 && y > PROF[i + 1][0]) i++; const p = (k) => PROF[clamp(k, 0, PROF.length - 1)][1], t = clamp((y - PROF[i][0]) / (PROF[i + 1][0] - PROF[i][0])), a = p(i - 1), b = p(i), c = p(i + 1), e = p(i + 2); return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3); };
/** Surface du peignoir : a = angle (0 = devant), y = hauteur, e = épaisseur ajoutée. */
const robe = (a, y, e = 0) => { const low = clamp((1.3 - y) / 1), r = prof(y) + e + low ** 1.4 * (0.036 * sin(a * 11 + 0.6) + 0.02 * sin(a * 17 + 2)) * (0.55 + 0.45 * abs(sin(a / 2 + 0.3))); const f = 0.07 * exp(-(((y - 1.6) / 0.17) ** 2)) * (exp(-(((a - 0.42) / 0.36) ** 2)) + exp(-(((a + 0.42) / 0.36) ** 2))) + 0.055 * exp(-(((y - 1.12) / 0.24) ** 2)) * exp(-((a / 0.8) ** 2)); return V(sin(a) * (r + f), y, cos(a) * (r + f) * 0.93); };
function patch(a0, a1, y0, y1, e, nu, nv, wrap = 1) { const g = new THREE.PlaneGeometry(1, 1, nu, nv), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { const u = uv.getX(i), v = uv.getY(i), q = robe(lerp(a0, a1, u), lerp(y0, y1, v), typeof e === 'function' ? e(u, v) : e); p.setXYZ(i, q.x, q.y, q.z); uv.setXY(i, u * wrap, v); } g.computeVertexNormals();
  if (abs(a1 - a0) > 6) { const n = g.attributes.normal; for (let j = 0; j <= nv; j++) { const A = j * (nu + 1), B = A + nu, m = V(n.getX(A) + n.getX(B), n.getY(A) + n.getY(B), n.getZ(A) + n.getZ(B)).normalize(); n.setXYZ(A, m.x, m.y, m.z); n.setXYZ(B, m.x, m.y, m.z); } } return g; }
const rope = (pts, r, mat, parent, closed) => { const t = new Tube(pts.length, 12, mat, parent, closed); pts.forEach((p, i) => t.pts[i].copy(p)); t.commit(r); return t.mesh; };
const row = (n, f) => Array.from({ length: n }, (_, i) => f(i / (n - 1)));

// Pose : mains dans le repère du corps (x>0 = sa gauche), penché, torsion, tête (x,y,z), poignet.
const M = {
  idle: { r: [-0.92, 1.32, 0.52], l: [0.72, 1.16, 0.34], lean: 0, twist: 0, head: [0, 0, 0.04], rw: 0.15 },
  listen: { r: [-0.86, 1.16, 0.5], l: [0.72, 2.3, 0.22], lean: 0.12, twist: 0.12, head: [0.05, -0.05, 0.2], rw: 0.3 },
  think: { r: [-0.74, 1.34, 0.62], l: [0.3, 1.84, 0.74], lean: -0.05, twist: 0.05, head: [-0.08, 0.12, -0.14], rw: 0.2 },
  angry: { r: [-1.05, 2.32, 0.42], l: [0.72, 1.16, 0.34], lean: 0.14, twist: 0.1, head: [0.1, 0, 0], rw: 0.1 },
  furious: { r: [-1.08, 2.5, 0.3], l: [1.08, 2.4, 0.35], lean: 0.18, twist: 0, head: [0.12, 0, 0], rw: 0 },
  windup: { r: [-0.92, 2.5, -0.5], l: [0.7, 1.85, 0.75], lean: -0.2, twist: -0.6, head: [0, 0.35, 0], rw: 0.5 },
  release: { r: [-0.42, 1.7, 1.12], l: [0.78, 1.3, -0.2], lean: 0.32, twist: 0.6, head: [0, -0.35, 0], rw: -1.1 },
  soft: { r: [-0.6, 1.38, 0.74], l: [0.3, 1.62, 0.8], lean: 0.05, twist: 0, head: [0.06, 0, 0.16], rw: 0.1 },
  welcome: { r: [-1.14, 1.72, 0.15], l: [0.42, 1.6, 0.74], lean: -0.03, twist: -0.35, head: [0, 0, 0.12], rw: -0.5 },
};

export class Mamie {
  constructor() {
    const g = this.group = new THREE.Group(), body = this.body = new THREE.Group(); g.add(body);
    const cloth = (r) => vinyl('#fff', { ...quilt(r), roughness: 0.6, clearcoat: 0.1, sheen: 0.9, sheenRoughness: 0.35, sheenColor: col('#ffc4d8'), side: THREE.DoubleSide });
    const fleece = plush({ color: '#fdf1e4' }), skin = skinMat({ vertexColors: true }), pearl = new THREE.MeshPhysicalMaterial({ color: '#fff4ea', roughness: 0.18, clearcoat: 1, sheen: 1, sheenColor: col('#ffc9dc'), iridescence: 0.6 });
    // Jambes : bas couleur chair qui tombent, un pied en pantoufle, l'autre en chaussette
    const sock = plush({ color: '#e9ded6' }), legM = vinyl('#d9a487', { roughness: 0.75, clearcoat: 0 });
    this.feet = [-1, 1].map((k) => { const f = new THREE.Group(); f.position.set(k * 0.26, 0, 0.2); f.rotation.y = k * 0.24; g.add(f); mesh(new THREE.CapsuleGeometry(0.105, 0.36, 8, 24), legM, f, [0, 0.36, -0.12]);
      for (let i = 0; i < 4; i++) mesh(new THREE.TorusGeometry(0.105 + i % 2 * 0.012, 0.03, 10, 28), sock, f, [0, 0.17 + i * 0.045, -0.115 + i * 0.002]).rotation.set(PI / 2 + (i % 2 ? 0.14 : -0.1), 0, 0);
      if (k > 0) { const s = makeSlipper(); s.rotation.x = -PI / 2; s.position.set(0, 0.045, 0.05); s.scale.setScalar(1.12); s.rotation.z = PI; f.add(s); } else { mesh(ball(), sock, f, [0, 0.085, 0.02], [0.115, 0.085, 0.24]); mesh(ball(), vinyl('#b3202c', { roughness: 0.9 }), f, [0, 0.08, 0.17], [0.098, 0.076, 0.1]); } return f; });
    // Peignoir matelassé
    mesh(patch(-PI, PI, 0.3, 2.14, 0, 220, 110, 1), cloth([5, 2.6]), body); mesh(patch(-PI, PI, 0.3, 0.42, (u, v) => -0.03 - v * 0.03, 120, 4), cloth([5, 0.2]), body);
    rope(row(121, (t) => robe(t * 2 * PI, 0.32, 0.012)).slice(0, 120), 0.05, fleece, body, true);
    rope(row(60, (t) => robe(lerp(0.13, 0.3, t ** 3), lerp(0.33, 1.98, t), 0.012)), (t) => 0.042 + t * 0.012, fleece, body);
    // Col châle
    for (const k of [-1, 1]) rope(row(30, (t) => { const a = k * lerp(0.07, PI * 0.98, t); return robe(a, lerp(1.62, 2.09, Math.min(1, t * 1.7) ** 0.75), 0.035); }), (t) => 0.05 + 0.05 * sin(PI * Math.min(1, 0.12 + t * 0.6)), fleece, body);
    // Ceinture nouée
    const sash = vinyl('#8f2f5b', { roughness: 0.55, sheen: 1, sheenColor: col('#ff9cc4') }); rope(row(97, (t) => robe(t * 2 * PI, 1.38 + 0.012 * sin(t * 25), 0.022)).slice(0, 96), 0.043, sash, body, true); const kn = robe(-0.14, 1.38, 0.07); mesh(ball(), sash, body, kn.toArray(), [0.07, 0.06, 0.055]);
    for (const k of [-1, 1]) { rope(row(14, (t) => V(kn.x + k * sin(PI * t) * 0.17, kn.y + sin(2 * PI * t) * 0.055 * k * k + 0.03 * sin(PI * t), kn.z + 0.03 * sin(PI * t))), 0.026, sash, body); rope(row(12, (t) => V(kn.x + k * (0.03 + t * 0.07), kn.y - t * 0.42, kn.z + 0.02 + t * 0.075 + sin(t * 5) * 0.012)), (t) => 0.026 + t * 0.012, sash, body); }
    // Poche et mouchoir
    mesh(patch(0.52, 0.98, 0.86, 1.13, (u, v) => 0.012 + 0.03 * sin(PI * u) * (0.4 + v), 20, 14), cloth([0.55, 0.4]), body); rope(row(16, (t) => robe(lerp(0.51, 0.99, t), 1.13, 0.016 + 0.034 * sin(PI * t))), 0.022, fleece, body);
    const hk = robe(0.72, 1.17, 0.03); for (const [x, r] of [[-0.05, 0.4], [0.03, -0.25], [0.08, -0.6]]) { const c = mesh(new THREE.ConeGeometry(0.055, 0.15, 5), vinyl('#ffffff', { roughness: 0.9 }), body, [hk.x + x * 0.8, hk.y + 0.01, hk.z - x * 0.5], [1, 1, 0.35]); c.rotation.set(PI, 0.6, r); }
    const neck = new THREE.Group(); body.add(neck); for (let i = 0; i < 25; i++) { const a = (i / 24 - 0.5) * 2.5; mesh(ball(), pearl, neck, [sin(a) * 0.27, 2.07 - cos(a) * 0.1, cos(a) * 0.27 + 0.045], 0.03); }
    bake(neck);
    // Tête sculptée
    const h = this.head = new THREE.Group(); h.position.set(0, 2.6, 0.06); body.add(h);
    const geo = headGeo(mamieHead, 0.0145, MY, (c, x, y, z) => { const X = abs(x); c.set('#eeb092').lerp(col('#e2574e'), 0.72 * spot(X, y, z, 0.27, -0.13, 0.4, 0.13) + 0.5 * spot(x, y, z, 0, -0.1, 0.66, 0.09) + 0.4 * spot(X, y, z, 0.54, -0.02, 0, 0.12)).lerp(col('#b9808a'), 0.4 * spot(X, y, z, 0.21, -0.02, 0.44, 0.09)).lerp(col('#c98d76'), 0.35 * clamp((-0.5 - y) * 6)); if (hypot(x - 0.155, y + 0.215, z - 0.47) < 0.02) c.set('#6b3b2a'); });
    const skull = mesh(geo, skin, h), field = relief(mamieHead);
    this.face = new Face(h, { field, skull, skin: '#efbda2', lidColor: '#c98aa0', brow: '#b9aebc', eye: 0.152, lidBias: 0.16, gap: 0.2, eyeY: 0.075, eyeZ: 0.36, mouthY: MY, mouthW: 0.165, lip: '#c21f3d', eyeColor: '#2f86c4', browR: 0.026, browUp: 1.62, lash: true });
    // Cheveux et bigoudis
    const hairM = grain(vinyl('#cfc4d6', { roughness: 0.55, sheen: 1, sheenColor: col('#f3e6ff') }), 40, 0.006); mesh(get('hair', () => sculpt(hairSdf, { lo: [-0.6, -0.4, -0.66], hi: [0.6, 0.72, 0.56], step: 0.016 })), hairM, h);
    const mint = vinyl('#35c7b0', { roughness: 0.35, clearcoat: 0.6 }), pin = vinyl('#ff5c8a', { roughness: 0.3, clearcoat: 0.8 }), rollG = new THREE.LatheGeometry(row(26, (t) => new THREE.Vector2(0.092 + 0.02 * sin(PI * t) + 0.004 * sin(t * 60), (t - 0.5) * 0.25)), 36), endG = new THREE.TorusGeometry(0.082, 0.02, 10, 28), dot = new THREE.CylinderGeometry(0.011, 0.011, 0.02, 8);
    this.curlers = [[0, 0.555, 0.3, 0, 0, 1.12], [-0.29, 0.49, 0.2, 0.55, 0.15, 1], [0.29, 0.49, 0.2, -0.55, -0.15, 1], [0, 0.68, 0.05, 0, 0, 1.12], [-0.3, 0.58, -0.08, 0.6, 0, 1], [0.3, 0.58, -0.08, -0.6, 0, 1], [-0.49, 0.26, 0.09, 1.25, 0.1, 0.95], [0.49, 0.26, 0.09, -1.25, -0.1, 0.95], [0, 0.6, -0.27, 0, 0, 1.1]].map(([x, y, z, rz, ry, k]) => {
      const c = new THREE.Group(); c.position.set(x, y, z); c.rotation.set(0, ry, rz + PI / 2); c.scale.setScalar(k); h.add(c); mesh(rollG, hairM, c);
      for (const s of [-1, 1]) { const e = mesh(endG, mint, c, [0, s * 0.137, 0]); e.rotation.x = PI / 2; mesh(new THREE.CylinderGeometry(0.066, 0.066, 0.02, 24), vinyl('#187a70'), c, [0, s * 0.13, 0]); for (let i = 0; i < 6; i++) mesh(dot, mint, c, [cos(i * 1.047) * 0.042, s * 0.142, sin(i * 1.047) * 0.042]); }
      const p = mesh(new THREE.CapsuleGeometry(0.012, 0.21, 6, 10), pin, c, [0.02, 0, 0.117]); p.rotation.z = 0.12; bake(c); return c; });
    // Lunettes papillon et chaînette
    const frame = vinyl('#7c1730', { roughness: 0.15, clearcoat: 1, clearcoatRoughness: 0.04 }), lens = new THREE.MeshPhysicalMaterial({ color: '#dff1ff', transparent: true, opacity: 0.1, roughness: 0.02, clearcoat: 1, depthWrite: false }), gold = new THREE.MeshPhysicalMaterial({ color: '#ffcb52', metalness: 1, roughness: 0.22 });
    const gl = new THREE.Group(); h.add(gl);
    for (const k of [-1, 1]) {
      const pts = row(49, (t) => { const a = t * 2 * PI, w = Math.max(0, cos(a - 0.75)) ** 6 * 0.055; return V(k * (0.203 + cos(a) * (0.172 + w)), 0.055 + sin(a) * (0.15 + w * 0.6), 0.555 - 0.1 * Math.max(0, cos(a)) ** 2); }).slice(0, 48); rope(pts, 0.0165, frame, gl, true); const l = mesh(new THREE.CircleGeometry(1, 40), lens, gl, [k * 0.205, 0.055, 0.545], [0.17, 0.148, 1]); l.rotation.y = k * 0.14; l.castShadow = false;
      rope(row(10, (t) => V(k * lerp(0.395, 0.52, t), lerp(0.13, 0.08, t), lerp(0.47, -0.02, t))), 0.013, frame, gl); rope(row(24, (t) => V(k * (0.52 + 0.05 * sin(PI * t)), 0.06 - 0.62 * sin(PI * t * 0.52), lerp(-0.02, -0.2, t))), 0.008, gold, gl);
      mesh(ball(), pearl, gl, [k * 0.525, -0.165, 0.0], 0.05); mesh(ball(), gold, gl, [k * 0.522, -0.115, 0], 0.018); }
    rope(row(12, (t) => V(lerp(-0.045, 0.045, t), 0.075 + 0.02 * sin(PI * t), 0.575)), 0.014, frame, gl);
    bake(gl);
    // Bras : manches du peignoir, revers en polaire, mains sculptées
    this.arms = [-1, 1].map((k) => { const tip = new THREE.Group(), c = mesh(new THREE.TorusGeometry(0.105, 0.05, 14, 36), fleece, tip, [0, 0.01, 0]); c.rotation.x = PI / 2; mesh(handGeo(k < 0 ? 'grip' : 'open'), skin, tip, [0, 0.1, 0], [1.2, 1.2, k < 0 ? 1.2 : -1.2]); return new Limb({ mat: cloth([1.5, 0.8]), parent: body, length: 1.36, r0: 0.2, r1: 0.13, tip, side: k, fold: 0.05 }); });
    this.savate = makeSlipper(); this.savate.rotation.set(0, 0, -PI / 2); this.savate.rotation.order = 'ZYX'; this.savate.position.set(0.44, 0.2, 0.05); this.savate.rotation.y = -PI / 2; this.savate.scale.setScalar(1.35); this.arms[0].tip.add(this.savate);
    this.sp = {}; for (const k of ['rx', 'ry', 'rz', 'lx', 'ly', 'lz', 'lean', 'twist', 'hx', 'hy', 'hz', 'rw']) this.sp[k] = new Spring(0, 130, 14);
    this.sq = new Spring(1, 260, 14); this.t = 0; this.rage = 0; this.dance = 0; this.pose('idle', true);
  }
  pose(name, now) { this.poseName = name; const p = M[name]; [['rx', p.r[0]], ['ry', p.r[1]], ['rz', p.r[2]], ['lx', p.l[0]], ['ly', p.l[1]], ['lz', p.l[2]], ['lean', p.lean], ['twist', p.twist], ['hx', p.head[0]], ['hy', p.head[1]], ['hz', p.head[2]], ['rw', p.rw]].forEach(([k, v]) => { this.sp[k].to = v; if (now) this.sp[k].v = v; }); }
  mood(name) { this.face.set(name); }
  bump(v = 3) { this.sq.s += v; }
  update(dt) {
    this.t += dt; const t = this.t, s = this.sp; for (const k in s) s[k].step(dt);
    const talk = this.face.talk, trem = this.rage * sin(t * 47) * 0.012, d = this.dance, q = this.sq.step(dt) + sin(t * 2.1) * 0.01 + d * abs(sin(t * 6)) * 0.035;
    this.body.scale.set(1 / Math.sqrt(q), q, 1 / Math.sqrt(q)); this.body.rotation.set(s.lean.v + talk * 0.05, s.twist.v + d * sin(t * 6) * 0.3, sin(t * 1.3) * 0.012 + d * sin(t * 6) * 0.09); this.body.position.x = trem;
    this.head.rotation.set(s.hx.v - talk * 0.08 + sin(t * 1.7) * 0.02, s.hy.v + sin(t * 0.8) * 0.05 + talk * sin(t * 9) * 0.05, s.hz.v + d * sin(t * 6 + 1) * 0.16 + talk * sin(t * 7) * 0.05);
    const idle = this.poseName === 'idle' ? 1 : 0, tap = idle * Math.max(0, sin(t * 5)) * 0.07, em = talk * sin(t * 8) * 0.12;
    this.arms[0].solve(V(-0.49, 1.76, 0), V(s.rx.v, s.ry.v + tap + em, s.rz.v + trem * 3), V(-1, -0.7, -0.5), V(-0.25, 1, -0.35), s.rw.v + tap * 3);
    this.arms[1].solve(V(0.49, 1.76, 0), V(s.lx.v, s.ly.v + em * 0.4, s.lz.v), V(1, -0.6, -0.45), V(-0.35, 1, 0.1), 0);
    this.curlers.forEach((c, i) => { c.rotation.x = sin(t * 23 + i * 2) * 0.05 * (this.rage + talk * 0.4) + this.sq.s * 0.03; });
    this.feet[0].rotation.x = idle ? -Math.max(0, sin(t * 5)) * 0.2 : 0; this.face.white.color.lerp(col(this.rage > 0.3 ? '#ff8a6a' : '#fbf6ee'), 0.12); this.face.update(dt);
  }
}

/* ───────────── Les visiteurs en combinaison ───────────── */
export const COSTUMES = ['escargot', 'coq', 'requin', 'fromage', 'pigeon', 'fraise'];
const SKINS = ['#6f422b', '#935c3c', '#b67a52', '#d6a07a', '#efc3a4', '#f5d2bc'];
const LOOK = { escargot: ['#e3b877', '#fff0d2'], coq: ['#fff6e8', '#ffcf5a'], requin: ['#4d7ea8', '#eef6fb'], fromage: ['#ffc93c', '#ffe48f'], pigeon: ['#8593a8', '#dbe2ea'], fraise: ['#e0263c', '#ff7f86'] };
const golden = Array.from({ length: 46 }, (_, i) => { const y = 1 - (i + 0.5) / 46 * 2, r = Math.sqrt(1 - y * y); return [cos(i * 2.4) * r, y, sin(i * 2.4) * r]; });
const HOLES = [[-0.33, 0.36, 0.2, 0.1], [0.12, 0.55, 0.12, 0.09], [0.42, 0.22, 0.05, 0.11], [0.3, 0.47, -0.05, 0.06], [-0.47, 0.02, -0.02, 0.09], [-0.12, 0.5, 0.28, 0.05], [0.1, 0.2, -0.55, 0.13]];
const hoodSdf = { base: (x, y, z) => { let d = ell(x, y, z, 0, 0.035, -0.06, 0.525, 0.525, 0.5); d = cut(d, ell(x, y, z, 0, -0.005, 0.44, 0.375, 0.375, 0.42), 0.06); return cut(d, ell(x, y, z, 0, 0.02, -0.02, 0.43, 0.42, 0.4), 0.03); } };
Object.assign(hoodSdf, {
  escargot: (x, y, z) => { const X = abs(x); return mix(hoodSdf.base(x, y, z), cap(X, y, z, 0.17, 0.46, 0.05, 0.26, 0.76, 0.1, 0.055, 0.04), 0.08); },
  coq: (x, y, z) => { let d = hoodSdf.base(x, y, z); for (let i = 0; i < 4; i++) d = mix(d, ell(x, y, z, 0, 0.6 + sin((i + 0.6) / 4 * PI) * 0.075, 0.24 - i * 0.14, 0.05, 0.13, 0.095), 0.04); return mix(d, cap(x, y, z, 0, 0.47, 0.35, 0, 0.4, 0.58, 0.085, 0.015), 0.04); },
  requin: (x, y, z) => mix(hoodSdf.base(x, y, z), Math.max(ell(x, y, z, 0, 0.55, -0.14, 0.045, 0.3, 0.24), -(z + 0.4)), 0.1),
  fromage: (x, y, z) => { let d = hoodSdf.base(x, y, z); for (const [a, b, c, r] of HOLES) d = cut(d, hypot(x - a, y - b, z - c) - r, 0.025); return d; },
  pigeon: (x, y, z) => mix(mix(hoodSdf.base(x, y, z), cap(x, y, z, 0, 0.46, 0.34, 0, 0.36, 0.56, 0.05, 0.018), 0.03), ell(abs(x), y, z, 0.035, 0.49, 0.38, 0.045, 0.035, 0.05), 0.02),
  fraise: (x, y, z) => { let d = hoodSdf.base(x, y, z); for (const [a, b, c] of golden) d = cut(d, hypot(x - a * 0.53, y - 0.035 - b * 0.53, z + 0.06 - c * 0.505) - 0.028, 0.03); let l = cap(x, y, z, 0, 0.5, -0.06, 0.03, 0.75, -0.1, 0.05, 0.035); for (let i = 0; i < 7; i++) { const a = i * 0.898 + 0.3; l = mix(l, ell(x * cos(a) + (z + 0.06) * sin(a), y + 0.55 * 0 , (z + 0.06) * cos(a) - x * sin(a), 0, 0.53, 0.2, 0.075, 0.045, 0.2), 0.03); } return Math.min(d, l); },
});
const torso = (x, y, z) => { let d = mix(ell(x, y, z, 0, 0.68, 0.01, 0.33, 0.32, 0.29), ell(x, y, z, 0, 0.98, 0, 0.23, 0.2, 0.2), 0.18); return mix(d, ell(abs(x), y, z, 0.15, 0.46, 0.01, 0.15, 0.14, 0.15), 0.08); };
const bodySdf = { escargot: (x, y, z) => mix(torso(x, y, z), ell(x, y, z, 0, 0.95, -0.45, 0.26, 0.45, 0.45) - 0.012 * sin(hypot(y - 0.95, z + 0.45) * 42 + atan2(y - 0.95, z + 0.45)), 0.03), requin: (x, y, z) => mix(torso(x, y, z), Math.min(cap(x, y, z, 0, 0.5, -0.25, 0, 0.62, -0.55, 0.12, 0.04), ell(x, y, z, 0, 0.78, -0.6, 0.03, 0.24, 0.1)), 0.06), coq: torso };
function dye(kind) { const [A, B] = LOOK[kind].map(col); return {
  hood: (c, x, y, z) => { c.copy(A); const rim = ell(x, y, z, 0, -0.005, 0.44, 0.375, 0.375, 0.42) < 0.06 && z > 0.05; if (rim) c.copy(B); if (ell(x, y, z, 0, 0.02, -0.02, 0.43, 0.42, 0.4) < 0.02) c.multiplyScalar(0.7);
    if (kind === 'coq' && !rim) { if (y > 0.545 && abs(x) < 0.075) c.set('#e02338'); else if (z > 0.4 && y > 0.36 && abs(x) < 0.1) c.set('#ff9d2b'); } if (kind === 'pigeon') { if (z > 0.38 && y > 0.33 && abs(x) < 0.09) c.set(y > 0.455 ? '#ffffff' : '#3c4048'); else c.lerp(col(sin(x * 14) > 0 ? '#2f8f73' : '#7d4f9e'), clamp((-0.12 - y) * 3.4)); }
    if (kind === 'fraise') { if (y > 0.5 && ell(x, y, z, 0, 0.035, -0.06, 0.525, 0.525, 0.5) > 0.004) c.set('#3d9a4b'); else for (const [a, b, d] of golden) if (hypot(x - a * 0.52, y - 0.035 - b * 0.52, z + 0.06 - d * 0.495) < 0.03) c.set('#ffe08a'); } if (kind === 'fromage') for (const [a, b, d, r] of HOLES) if (hypot(x - a, y - b, z - d) < r + 0.004) c.set('#e79c1e'); },
  body: (c, x, y, z) => { c.copy(A); if (ell(x, y, z, 0, 0.7, 0.24, 0.21, 0.24, 0.16) < 0) c.copy(B); if (kind === 'escargot' && z < -0.16 && ell(x, y, z, 0, 0.95, -0.45, 0.26, 0.45, 0.45) < 0.03) c.set('#a65f36').lerp(col('#f2c48a'), 0.5 + 0.5 * sin(hypot(y - 0.95, z + 0.45) * 42 + atan2(y - 0.95, z + 0.45))); if (kind === 'pigeon') c.lerp(col(sin(x * 14) > 0 ? '#2f8f73' : '#7d4f9e'), clamp((y - 0.88) * 4) * 0.8); if (kind === 'fraise' && z < 0.22 && sin(y * 38) * sin(atan2(x, z) * 9 + Math.round(y * 6)) > 0.86) c.set('#ffe08a'); },
}; }
const mitt = (x, y, z) => mix(ell(x, y, z, 0, 0.09, 0, 0.082, 0.11, 0.065), cap(x, y, z, 0.05, 0.04, 0.01, 0.105, 0.1, 0.03, 0.035, 0.032), 0.03), boot = (x, y, z) => cut(mix(ell(x, y, z, 0, 0.0, 0.05, 0.12, 0.105, 0.185), ell(x, y, z, 0, 0.05, -0.04, 0.115, 0.1, 0.11), 0.06), y + 0.075, 0.03);
const fringe = (x, y, z) => { let d = 9; for (let i = -3; i <= 3; i++) d = mix(d, cap(x, y, z, i * 0.075, 0.42 - abs(i) * 0.02, 0.18, i * 0.1 + 0.04, 0.27 - abs(i) * 0.02 + (i % 2) * 0.02, 0.36 - abs(i) * 0.03, 0.062, 0.018), 0.03); return d; };
const part = { head: () => headGeo(kidHead, 0.017, -0.205, (c, x, y, z) => { c.set('#fff').lerp(col('#ff8878'), 0.5 * spot(abs(x), y, z, 0.23, -0.12, 0.32, 0.1) + 0.3 * spot(x, y, z, 0, -0.075, 0.42, 0.05)); }), mitt: () => sculpt(mitt, { lo: [-0.11, -0.05, -0.09], hi: [0.16, 0.23, 0.09], step: 0.011 }), boot: () => sculpt(boot, { lo: [-0.15, -0.12, -0.18], hi: [0.15, 0.18, 0.27], step: 0.012 }), fringe: () => sculpt(fringe, { lo: [-0.42, 0.14, 0.05], hi: [0.45, 0.54, 0.46], step: 0.015 }),
  ...Object.fromEntries(COSTUMES.flatMap((k) => [['hood_' + k, () => sculpt(hoodSdf[k], { lo: [-0.6, -0.56, -0.62], hi: [0.6, 0.9, 0.66], step: 0.0175, color: dye(k).hood })], ['body_' + k, () => sculpt(bodySdf[k] ?? torso, { lo: [-0.42, 0.26, -0.98], hi: [0.42, 1.48, 0.38], step: 0.0175, color: dye(k).body })]])) };
const geo = (k) => get(k, part[k]);
/** Sculpte tout au chargement, pour qu'aucun visiteur ne fasse saccader le live. */
export async function prepare(onStep = () => {}) { const all = Object.keys(part); for (let i = 0; i < all.length; i++) { geo(all[i]); onStep((i + 1) / all.length); await new Promise((r) => setTimeout(r)); } }

export class Visitor {
  constructor(name, costume) {
    const rnd = seeded(name), pick = (a) => a[Math.floor(rnd() * a.length)]; this.name = name; const k0 = this.costume = costume ?? pick(COSTUMES), [c1, c2] = LOOK[k0], skin = pick(SKINS), F = plush({ vertexColors: true, side: THREE.DoubleSide }), A = plush({ color: c1 }), T = plush({ color: c1 }, [0.8, 0.09]), B = plush({ color: c2 });
    this.group = new THREE.Group(); const spin = this.spin = new THREE.Group(); spin.position.y = 0.9; this.group.add(spin); const b = this.body = new THREE.Group(); b.position.y = -0.9; spin.add(b); mesh(geo('body_' + k0), F, b);
    for (let i = 0; i < 3; i++) mesh(ball(), vinyl('#2a2140', { roughness: 0.25, clearcoat: 1 }), b, [0, 0.97 - i * 0.13, [0.208, 0.29, 0.325][i]], [0.024, 0.024, 0.012]);
    const h = this.head = new THREE.Group(); h.position.set(0, 1.47, 0); b.add(h); const skull = mesh(geo('head'), skinMat({ vertexColors: true, color: skin }), h); mesh(geo('hood_' + k0), F, h);
    const hair = pick(['#1c110d', '#2e1a10', '#6b3a1c', '#1c110d', '#d99a3a', '#a8431f']); mesh(geo('fringe'), grain(vinyl(hair, { roughness: 0.6, clearcoat: 0.1 }), 45, 0.008), h);
    this.face = new Face(h, { field: get('kidfield', () => relief(kidHead, 0.45)), skull, skin, brow: hair, eye: 0.112, gap: 0.148, eyeY: 0.03, eyeZ: 0.268, mouthY: -0.205, mouthW: 0.105, browR: 0.017, browUp: 1.45, eyeColor: pick(['#5b3a1e', '#3c2414', '#4c7a4a', '#4d7fa6']), irisSize: 0.74 });
    this.wag = []; this.dress(h, b, A, B);
    this.arms = [-1, 1].map((k) => { const tip = new THREE.Group(); mesh(geo('mitt'), k0 === 'coq' || k0 === 'pigeon' ? B : A, tip, null, [1.1, 1.1, k * -1.1]); return new Limb({ mat: T, parent: b, length: 0.78, r0: 0.1, r1: 0.078, tip, fold: 0.04 }); });
    this.legs = [-1, 1].map(() => { const f = new THREE.Group(); mesh(geo('boot'), k0 === 'coq' || k0 === 'pigeon' ? plush({ color: '#ff9a3c' }) : A, f); return new Limb({ mat: T, parent: b, length: 0.52, r0: 0.125, r1: 0.1, tip: f }); });
    this.t = rnd() * 9; this.act = 'idle'; this.walk = 0; this.sq = new Spring(1, 280, 13); this.vel = null; this.hands = { l: V(0.42, 0.7, 0.2), r: V(-0.42, 0.7, 0.2) };
  }
  dress(h, b, A, B) {
    const ink = vinyl('#17100f', { roughness: 0.12, clearcoat: 1 }), W = vinyl('#fffdf6', { roughness: 0.2, clearcoat: 1 }), add = (g, m, p, s, rot, par = h) => { const o = mesh(g, m, par, p, s); if (rot) o.rotation.set(...rot); return o; };
    for (const k of [-1, 1]) switch (this.costume) {
      case 'escargot': add(ball(), W, [k * 0.27, 0.82, 0.12], 0.085); add(ball(), ink, [k * 0.275, 0.83, 0.185], 0.04); break;
      case 'coq': case 'pigeon': add(ball(), this.costume === 'coq' ? ink : vinyl('#ff8a2b', { roughness: 0.15, clearcoat: 1 }), [k * 0.21, 0.45, 0.27], 0.055); if (this.costume === 'pigeon') add(ball(), ink, [k * 0.222, 0.457, 0.31], 0.028);
        { const w = new THREE.Group(); w.position.set(k * 0.24, 0.92, -0.16); b.add(w); w.userData.flap = k; w.userData.slow = 1; this.wag.push(w); for (let i = 0; i < 4; i++) add(ball(), i % 2 ? A : B, [k * (0.1 + i * 0.035), -0.05 - i * 0.055, -0.05], [0.16 - i * 0.012, 0.055, 0.03], [0, 0, k * (-0.55 - i * 0.12)], w); } break;
      case 'requin': add(ball(), ink, [k * 0.37, 0.33, 0.14], 0.05); if (k > 0) for (let i = 0; i < 11; i++) { const a = (i / 10 - 0.5) * 2.2; add(new THREE.ConeGeometry(0.036, 0.095, 12), W, [sin(a) * 0.355, 0.0 + cos(a) * 0.36, 0.31 - 0.03 * abs(a)], 1, [PI + 0.15, 0, -a]); } break;
      case 'fromage': if (k > 0) { const g = new THREE.Group(); g.position.set(-0.2, 0.55, 0.02); g.rotation.y = 0.6; g.scale.setScalar(1.25); h.add(g); const m = plush({ color: '#9aa0ab' }), p = vinyl('#ff9fb0'); add(ball(), m, [0, 0.06, 0], [0.07, 0.065, 0.1], null, g); add(ball(), m, [0, 0.1, 0.1], [0.05, 0.048, 0.06], null, g); add(ball(), p, [0, 0.095, 0.16], 0.013, null, g); for (const s of [-1, 1]) { add(ball(), m, [s * 0.045, 0.15, 0.08], [0.036, 0.036, 0.012], null, g); add(ball(), p, [s * 0.045, 0.15, 0.088], [0.024, 0.024, 0.008], null, g); add(ball(), ink, [s * 0.028, 0.115, 0.146], 0.01, null, g); } } break;
    }
  }
  bump(v = 4) { this.sq.s += v; }
  /** Projection : vitesse balistique + vrille. */
  launch(v) { this.vel = v; this.act = 'fly'; this.face.set('shock'); }
  update(dt) {
    this.t += dt; const t = this.t, w = this.walk, a = this.act, talk = this.face.talk, H = this.hands, g = this.group;
    if (this.vel) { this.vel.y -= 13 * dt; g.position.addScaledVector(this.vel, dt); this.spin.rotation.z += 9 * dt; this.spin.rotation.x += 4 * dt; }
    const hop = a === 'party' ? abs(sin(t * 9)) * 0.22 : w * abs(sin(t * 11)) * 0.09, q = this.sq.step(dt) + sin(t * 2.6) * 0.012; this.body.scale.set(1 / Math.sqrt(q), q, 1 / Math.sqrt(q));
    this.body.position.y = -0.9 + hop; this.body.position.x = a === 'scared' ? sin(t * 40) * 0.008 : 0; this.body.rotation.z = w * sin(t * 11) * 0.07 + (a === 'party' ? sin(t * 9) * 0.14 : 0);
    this.head.rotation.set((a === 'scared' ? -0.12 : -0.05) - talk * 0.07, sin(t * 0.9) * 0.06, sin(t * 1.4) * 0.03 + talk * sin(t * 8) * 0.07);
    const rest = [[0.42, 0.66, 0.16], [-0.42, 0.66, 0.16]], T = { talk: [[0.42, 0.98 + sin(t * 7) * 0.14, 0.42], [-0.42, 0.98 - sin(t * 6) * 0.14, 0.42]], scared: [[0.13, 0.98, 0.43], [-0.13, 0.98, 0.43]], party: [[0.48, 1.55, 0.12], [-0.48, 1.55, 0.12]], fly: [[0.75, 1.3 + sin(t * 30) * 0.2, 0], [-0.75, 1.3 - sin(t * 27) * 0.2, 0]] }[a] ?? rest, sw = w * sin(t * 11) * 0.26, k = 1 - exp(-14 * dt);
    H.l.lerp(V(...T[0]).add(V(0, 0, sw)), k); H.r.lerp(V(...T[1]).add(V(0, 0, -sw)), k);
    this.arms[0].solve(V(-0.24, 0.99, 0), H.r, V(-1, -0.6, -0.4), V(0.3, 1, 0.3)); this.arms[1].solve(V(0.24, 0.99, 0), H.l, V(1, -0.6, -0.4), V(-0.3, 1, 0.3));
    for (const [i, s] of [[0, -1], [1, 1]]) { const ph = t * 11 + (i ? 0 : PI), lift = w * Math.max(0, cos(ph)) * 0.13; this.legs[i].solve(V(s * 0.15, 0.46, 0), a === 'fly' ? V(s * 0.3, 0.1 + sin(t * 25 + i * 3) * 0.12, 0.1) : V(s * 0.16, 0.085 + lift - hop, 0.02 + w * sin(ph) * 0.2), V(0, 0, 1)); }
    const fast = a === 'fly' || a === 'party'; for (const o of this.wag) o.rotation.z = o.userData.flap * (fast ? 0.6 + sin(t * 30) * 0.7 : sin(t * 2) * 0.05); this.face.update(dt);
  }
  dispose() { this.group.traverse((o) => { if (o.isMesh) { o.material.dispose(); if (!o.geometry.userData.shared) o.geometry.dispose(); } }); }
}
