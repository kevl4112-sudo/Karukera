// Sculpture numérique : des formes fondues entre elles (champs de distance), converties en maillage lisse.
import * as THREE from 'three';

const { sqrt, min, max, hypot, abs } = Math;
export const ell = (x, y, z, cx, cy, cz, rx, ry, rz) => {
  x -= cx; y -= cy; z -= cz; const a = hypot(x / rx, y / ry, z / rz), b = hypot(x / (rx * rx), y / (ry * ry), z / (rz * rz));
  return b < 1e-6 ? -min(rx, ry, rz) : a * (a - 1) / b;
};
export const cap = (x, y, z, ax, ay, az, bx, by, bz, ra, rb = ra) => {
  const dx = bx - ax, dy = by - ay, dz = bz - az, px = x - ax, py = y - ay, pz = z - az;
  const h = max(0, min(1, (px * dx + py * dy + pz * dz) / (dx * dx + dy * dy + dz * dz)));
  return sqrt((px - dx * h) ** 2 + (py - dy * h) ** 2 + (pz - dz * h) ** 2) - (ra + (rb - ra) * h);
};
/** Union fondue, puis soustraction fondue. */
export const mix = (a, b, k) => { const h = max(k - abs(a - b), 0) / k; return min(a, b) - h * h * k * 0.25; };
export const cut = (a, b, k) => -mix(-a, b, k);

export function sculpt(f, { lo, hi, step, color, morphs = [] }) {
  const n = [0, 1, 2].map((i) => Math.ceil((hi[i] - lo[i]) / step) + 1), [nx, ny, nz] = n, nxy = nx * ny, val = new Float32Array(nxy * nz), B = 4;
  const X = (i) => lo[0] + i * step, Y = (j) => lo[1] + j * step, Z = (k) => lo[2] + k * step, reach = B * step * 0.87 * 1.9;
  for (let k = 0; k < nz; k += B) for (let j = 0; j < ny; j += B) for (let i = 0; i < nx; i += B) {
    const c = f(X(i + B / 2), Y(j + B / 2), Z(k + B / 2)), far = abs(c) > reach;
    for (let c3 = k; c3 < min(nz, k + B); c3++) for (let b = j; b < min(ny, j + B); b++) for (let a = i; a < min(nx, i + B); a++) val[a + b * nx + c3 * nxy] = far ? c : f(X(a), Y(b), Z(c3));
  }
  const id = new Int32Array(val.length).fill(-1), pos = [], idx = [], O = [0, 1, nx, nx + 1, nxy, nxy + 1, nxy + nx, nxy + nx + 1];
  const E = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
  for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    const p = i + j * nx + k * nxy; let m = 0; for (let c = 0; c < 8; c++) if (val[p + O[c]] < 0) m++; if (!m || m === 8) continue;
    let x = 0, y = 0, z = 0, q = 0;
    for (const [a, b] of E) { const u = val[p + O[a]], v = val[p + O[b]]; if (u < 0 === v < 0) continue; const t = u / (u - v); x += (a & 1) + ((b & 1) - (a & 1)) * t; y += (a >> 1 & 1) + ((b >> 1 & 1) - (a >> 1 & 1)) * t; z += (a >> 2) + ((b >> 2) - (a >> 2)) * t; q++; }
    id[p] = pos.length / 3; pos.push(X(i + x / q), Y(j + y / q), Z(k + z / q));
  }
  const quad = (a, b, c, d, flip) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; flip ? idx.push(a, c, b, a, d, c) : idx.push(a, b, c, a, c, d); };
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const p = i + j * nx + k * nxy, s = val[p] < 0;
    if (s !== val[p + 1] < 0) quad(id[p - nx - nxy], id[p - nxy], id[p], id[p - nx], !s);
    if (s !== val[p + nx] < 0) quad(id[p - 1 - nxy], id[p - 1], id[p], id[p - nxy], !s);
    if (s !== val[p + nxy] < 0) quad(id[p - 1 - nx], id[p - nx], id[p], id[p - 1], !s);
  }
  const nor = new Float32Array(pos.length), e = step * 0.6, col = color && new Float32Array(pos.length), C = new THREE.Color();
  for (let i = 0; i < pos.length; i += 3) {
    const x = pos[i], y = pos[i + 1], z = pos[i + 2]; const a = f(x + e, y, z) - f(x - e, y, z), b = f(x, y + e, z) - f(x, y - e, z), c = f(x, y, z + e) - f(x, y, z - e), l = hypot(a, b, c) || 1;
    nor[i] = a / l; nor[i + 1] = b / l; nor[i + 2] = c / l; if (col) { color(C, x, y, z, nor[i], nor[i + 1], nor[i + 2]); col.set([C.r, C.g, C.b], i); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); if (col) g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.setIndex(idx);
  if (morphs.length) { g.morphTargetsRelative = true; g.morphAttributes.position = morphs.map((m) => { const d = new Float32Array(pos.length); for (let i = 0; i < pos.length; i += 3) d.set(m(pos[i], pos[i + 1], pos[i + 2]), i); return new THREE.BufferAttribute(d, 3); }); }
  g.userData.shared = true; return g;
}

/** Relief avant z(x, y) d'une sculpture : sert à poser la bouche et les sourcils exactement sur la peau. */
export function relief(f, w = 0.55, N = 72) {
  const a = new Float32Array(N * N); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i / (N - 1) * 2 - 1) * w, y = (j / (N - 1) * 2 - 1) * w; let z = 0.9; for (let s = 0; s < 60; s++) { const d = f(x, y, z); if (d < 0.0008 || z < -0.1) break; z -= d * 0.7; } a[i + j * N] = max(z, -0.1); }
  return (x, y) => { const u = max(0, min(N - 1.001, (x / w + 1) / 2 * (N - 1))), v = max(0, min(N - 1.001, (y / w + 1) / 2 * (N - 1))), i = u | 0, j = v | 0, s = u - i, t = v - j, p = i + j * N; return (a[p] * (1 - s) + a[p + 1] * s) * (1 - t) + (a[p + N] * (1 - s) + a[p + N + 1] * s) * t; };
}

/** Grain de surface (peau, polaire, laine) calculé dans le shader : pas de couture visible. */
export function grain(mat, scale, height, tube) {
  const u = { gS: { value: scale }, gH: { value: height }, gT: { value: tube ? new THREE.Vector3(...tube) : new THREE.Vector3() } };
  mat.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = 'varying vec3 vGr; uniform vec3 gT;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vGr = gT.x > 0. ? vec3(uv.x*gT.x, sin(uv.y*6.2832)*gT.y, cos(uv.y*6.2832)*gT.y) : position;');
    s.fragmentShader = `varying vec3 vGr; uniform float gS, gH;
      float gh(vec3 p){ p = fract(p*.3183+.1); p *= 17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
      float gn(vec3 x){ vec3 i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(gh(i),gh(i+vec3(1,0,0)),f.x),mix(gh(i+vec3(0,1,0)),gh(i+vec3(1,1,0)),f.x),f.y),mix(mix(gh(i+vec3(0,0,1)),gh(i+vec3(1,0,1)),f.x),mix(gh(i+vec3(0,1,1)),gh(i+vec3(1,1,1)),f.x),f.y),f.z); }\n`
      + s.fragmentShader.replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      { vec3 q = vGr*gS; float w = length(fwidth(q)); float h = (gn(q)+.5*gn(q*2.1+3.))*gH*(1.-smoothstep(.4,1.4,w)); vec3 sx=dFdx(-vViewPosition), sy=dFdy(-vViewPosition), r1=cross(sy,normal), r2=cross(normal,sx); float dt=dot(sx,r1); normal=normalize(abs(dt)*normal-sign(dt)*(dFdx(h)*r1+dFdy(h)*r2)); }`);
  };
  mat.customProgramCacheKey = () => 'grain'; return mat;
}
