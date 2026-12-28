// Décor de La Coloc : un immeuble parisien ouvert comme une maison de poupée.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Stage, FONT } from './scene.js';
import { V, vinyl, mesh, ball, box, canvasTexture, bake, seeded, damp } from './kit.js';
import { grain } from './sculpt.js';
import { ROOMS } from './coloc-local.js';

const W = 2.36, H = 1.86, B = 0.24, BACK = -1.75, PI = Math.PI;
/** Centre du sol de chaque pièce. */
export const ROOM = Object.fromEntries(ROOMS.map((r, i) => [r, V((i % 2 ? 1 : -1) * W / 2, B + (2 - (i >> 1)) * H, 0)]));
const cyl = (a, b, h, n = 24) => new THREE.CylinderGeometry(a, b, h, n);
const tint = (k, v) => new THREE.MeshBasicMaterial({ color: new THREE.Color(k).multiplyScalar(v) });

const PAPER = {
  chambre: ['#5b6fc4', (g) => { g.fillStyle = '#ffe9a8'; for (const [x, y] of [[32, 32], [96, 96]]) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = i * PI / 5, r = i % 2 ? 5 : 12; g.lineTo(x + Math.sin(a) * r, y - Math.cos(a) * r); } g.fill(); } }],
  bain: ['#8fdcd6', (g) => { g.strokeStyle = '#ffffffb0'; g.lineWidth = 4; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) g.strokeRect(i * 32, j * 32, 32, 32); }],
  salon: ['#e8875c', (g) => { g.lineWidth = 9; for (const [r, k] of [[52, '#f6b27a'], [34, '#c95f45'], [16, '#ffd9a0']]) { g.strokeStyle = k; g.beginPath(); g.arc(64, 128, r, PI, 0); g.stroke(); g.beginPath(); g.arc(0, 64, r, PI, 0); g.stroke(); g.beginPath(); g.arc(128, 64, r, PI, 0); g.stroke(); } }],
  confessionnal: ['#7c1f45', (g) => { for (let i = 0; i < 4; i++) { const l = g.createLinearGradient(i * 32, 0, i * 32 + 32, 0); l.addColorStop(0, '#5c1232'); l.addColorStop(0.5, '#b3315f'); l.addColorStop(1, '#5c1232'); g.fillStyle = l; g.fillRect(i * 32, 0, 32, 128); } }],
  cuisine: ['#f6cf62', (g) => { g.fillStyle = '#fff3cf'; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) g.fillRect(i * 64, j * 64, 32, 128); }],
  entree: ['#5f9c7c', (g) => { g.fillStyle = '#4b8467'; for (let i = 0; i < 4; i++) g.fillRect(i * 32, 0, 14, 128); }],
};
const FLOOR = { chambre: 'wood', salon: 'wood', confessionnal: 'red', bain: 'tile', cuisine: 'check', entree: 'check' };

export class ColocStage extends Stage {
  house() {
    this.scene.fog.near = 22; this.scene.fog.far = 60;
    this.view = { x: 0, y: 3.15, d: 13.9 }; this.eye = { ...this.view }; this.lamps = {}; this.disco = 0; this.live = null;
    const G = new THREE.Group(); this.scene.add(G); const stone = grain(vinyl('#d3c1a0', { roughness: 0.9, clearcoat: 0 }), 12, 0.01), pale = grain(vinyl('#e6d8bb', { roughness: 0.9, clearcoat: 0 }), 12, 0.008), D = -BACK + 0.12, zc = BACK / 2, top = B + 3 * H;
    // Coupe : planchers, murs, chaînes d'angle
    for (let i = 0; i <= 3; i++) { mesh(box(2 * W + 0.36, 0.12, D, 0.02), pale, G, [0, B + i * H - 0.06, zc]); mesh(box(2 * W + 0.46, 0.07, 0.07, 0.02), pale, G, [0, B + i * H - 0.035, 0.05]); }
    for (const x of [-W - 0.1, W + 0.1]) for (let i = 0; i < 3 * 6; i++) { if (x > 0 && i < 5) continue; mesh(new RoundedBoxGeometry(i % 2 ? 0.2 : 0.26, H / 6 - 0.012, D, 2, 0.02), stone, G, [x, B + (i + 0.5) * H / 6, zc]); }
    mesh(box(0.12, 3 * H, D - 0.02, 0.015), pale, G, [0, B + 1.5 * H, zc]);
    // Toit mansardé en zinc, lucarnes et cheminées
    const zinc = new THREE.MeshPhysicalMaterial({ color: '#6f84a6', roughness: 0.42, metalness: 0.35 }), sh = new THREE.Shape(); [[-W - 0.3, 0], [W + 0.3, 0], [W - 0.1, 0.92], [-W + 0.1, 0.92]].forEach((p, i) => sh[i ? 'lineTo' : 'moveTo'](...p));
    mesh(new THREE.ExtrudeGeometry(sh, { depth: D, bevelSize: 0.02, bevelThickness: 0.02 }), zinc, G, [0, top + 0.06, BACK - 0.1]); mesh(box(2 * W + 0.75, 0.13, D + 0.22, 0.03), pale, G, [0, top + 0.04, zc]);
    for (let i = -9; i <= 9; i++) mesh(box(0.025, 0.92, 0.03, 0.008), zinc, G, [i * 0.245, top + 0.52, 0.06]).rotation.z = i * 0.021;
    for (const x of [-1.2, 1.2]) { mesh(box(0.7, 0.7, 0.3, 0.03), pale, G, [x, top + 0.45, 0.1]); mesh(new THREE.PlaneGeometry(0.46, 0.5), tint('#ffc56a', 1), G, [x, top + 0.45, 0.255]).castShadow = false; for (const s of [[0.03, 0.5], [0.46, 0.03]]) mesh(box(...s, 0.03, 0.006), pale, G, [x, top + 0.45, 0.265]); const a = mesh(cyl(0.38, 0.38, 0.34, 32), zinc, G, [x, top + 0.78, 0.1], [1, 1, 0.45]); a.rotation.x = PI / 2; a.scale.set(1, 1, 0.42); }
    for (const x of [-1.95, 0, 1.95]) { mesh(box(0.5, 0.6, 0.4, 0.03), stone, G, [x, top + 1.2, -1]); for (let i = 0; i < 3; i++) mesh(cyl(0.05, 0.065, 0.24, 12), vinyl('#c4633f', { roughness: 0.8 }), G, [x - 0.15 + i * 0.15, top + 1.6, -1]); }
    for (const r of ROOMS) this.room(r);
    bake(G); this.bulbs = []; const cv = new THREE.QuadraticBezierCurve3(V(-W - 0.2, top + 0.02, 0.25), V(0, top - 0.42, 0.5), V(W + 0.2, top + 0.02, 0.25)); mesh(new THREE.TubeGeometry(cv, 40, 0.008, 6), vinyl('#20283a'), this.scene).castShadow = false;
    for (let i = 0; i < 15; i++) { const p = cv.getPoint((i + 0.5) / 15), b = mesh(ball(), tint(['#ffd27a', '#ff5d6a', '#fff3d0', '#5d8dff'][i % 4], 1.6), this.scene, [p.x, p.y - 0.045, p.z], 0.034); b.castShadow = false; b.userData.c = b.material.color.clone(); this.bulbs.push(b); }
  }
  room(r) {
    const g = new THREE.Group(), w = W - 0.12, h = H - 0.12, m = (k, o) => vinyl(k, { roughness: 0.55, ...o }), wood = (k = '#a8683a') => grain(vinyl(k, { roughness: 0.55, clearcoat: 0.3 }), 14, 0.004), add = (geo, mat, p, s, rot) => { const o = mesh(geo, mat, g, p, s); if (rot) o.rotation.set(...rot); return o; }, soft = (k) => grain(vinyl(k, { roughness: 0.95, clearcoat: 0, sheen: 1 }), 60, 0.006), white = m('#f7f5ef', { roughness: 0.25, clearcoat: 0.8 }), gold = new THREE.MeshPhysicalMaterial({ color: '#f0b445', metalness: 1, roughness: 0.25 });
    g.position.copy(ROOM[r]); this.scene.add(g);
    const [bg, draw] = PAPER[r], wall = (rx, ry) => vinyl('#ffffff', { roughness: 0.95, clearcoat: 0, map: canvasTexture(128, 128, (c) => { c.fillStyle = bg; c.fillRect(0, 0, 128, 128); draw(c); }, [rx, ry]) });
    add(new THREE.PlaneGeometry(w, h), wall(6, 4.7), [0, h / 2, BACK + 0.02]); for (const k of [-1, 1]) if (!(r === 'entree' && k > 0)) add(new THREE.PlaneGeometry(-BACK, h), wall(4.5, 4.7), [k * w / 2 * 0.999, h / 2, BACK / 2], null, [0, -k * PI / 2, 0]);
    const ft = FLOOR[r], fl = canvasTexture(256, 256, (c) => { if (ft === 'wood') { for (let y = 0; y < 8; y++) for (let x = 0; x < 3; x++) { c.fillStyle = ['#b9743f', '#a96735', '#c58149', '#b06c39'][(x * 3 + y * 5) % 4]; c.fillRect(x * 110 - (y % 2) * 55, y * 32, 108, 30.5); } } else if (ft === 'red') { c.fillStyle = '#a3263f'; c.fillRect(0, 0, 256, 256); } else for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { c.fillStyle = (x + y) % 2 ? (ft === 'tile' ? '#e8fbf8' : '#fbf3e0') : (ft === 'tile' ? '#a8e2dc' : '#34465e'); c.fillRect(x * 64, y * 64, 63, 63); } }, [2, 1.5]);
    add(new THREE.PlaneGeometry(w, -BACK + 0.05), vinyl('#ffffff', { map: fl, roughness: ft === 'red' ? 1 : 0.35, clearcoat: ft === 'red' ? 0 : 0.4 }), [0, 0.006, BACK / 2 + 0.025], null, [-PI / 2, 0, 0]);
    add(box(w, 0.12, 0.03, 0.008), white, [0, 0.06, BACK + 0.035]);
    // Porte du fond : les colocs passent d'une pièce à l'autre par là
    const dx = this.doorX(r); add(box(0.62, 1.3, 0.05, 0.02), white, [dx, 0.65, BACK + 0.04]); add(new THREE.PlaneGeometry(0.5, 1.22), tint('#3a2433', 0.5), [dx, 0.62, BACK + 0.07]);
    const mat = (k, x, z, a, b) => { const o = add(cyl(1, 1, 0.025, 48), soft(k), [x, 0.018, z], [a, 1, b]); return o; }, frame = (x, y, a, b, k) => { add(box(a, b, 0.035, 0.012), gold, [x, y, BACK + 0.04]); add(box(a - 0.07, b - 0.07, 0.03, 0.006), m(k), [x, y, BACK + 0.05]); };
    if (r === 'chambre') {
      for (const [y, k] of [[0.3, '#ff7a8a'], [0.98, '#4fc3a1']]) { add(box(1.12, 0.09, 0.62, 0.02), wood(), [-0.5, y, -1.35]); add(box(1.06, 0.15, 0.57, 0.06), soft('#fff6e6'), [-0.5, y + 0.11, -1.35]); add(box(0.74, 0.14, 0.61, 0.06), soft(k), [-0.33, y + 0.15, -1.34]); add(box(0.25, 0.13, 0.4, 0.06), soft('#ffffff'), [-0.88, y + 0.21, -1.35]); }
      for (const x of [-1.06, 0.06]) for (const z of [-1.64, -1.06]) add(box(0.07, 1.4, 0.07, 0.02), wood(), [x, 0.7, z]); for (let i = 0; i < 4; i++) add(box(0.3, 0.035, 0.035, 0.01), wood('#c98a50'), [-0.12, 0.3 + i * 0.22, -1.02]); mat('#ffd98a', 0.1, -0.5, 0.75, 0.42); frame(0.2, 1.42, 0.34, 0.3, '#ff9f6b');
    } else if (r === 'bain') {
      add(new THREE.CapsuleGeometry(0.3, 0.62, 12, 32), white, [-0.52, 0.34, -1.3], [1, 1, 1], [0, 0, PI / 2]); add(cyl(0.27, 0.27, 0.02, 32), m('#7fd4ee', { roughness: 0.1 }), [-0.52, 0.6, -1.3], [2, 1, 1]); const rnd = seeded('mousse'); for (let i = 0; i < 26; i++) add(ball(), white, [-0.98 + rnd() * 0.92, 0.62 + rnd() * 0.07, -1.45 + rnd() * 0.32], 0.045 + rnd() * 0.055);
      add(ball(), m('#ffd23f'), [-0.3, 0.76, -1.16], [0.07, 0.055, 0.08]); add(ball(), m('#ffd23f'), [-0.3, 0.84, -1.12], 0.042); add(new THREE.ConeGeometry(0.02, 0.05, 10), m('#ff8a2b'), [-0.3, 0.835, -1.06], 1, [PI / 2, 0, 0]);
      add(cyl(0.02, 0.02, 1.15), gold, [-1.02, 1.0, -1.45]); add(cyl(0.1, 0.03, 0.06), gold, [-0.92, 1.55, -1.4]); add(cyl(0.14, 0.1, 0.34), white, [0.16, 0.36, -1.45]); add(box(0.4, 0.13, 0.3, 0.06), white, [0.16, 0.6, -1.45]); add(cyl(0.2, 0.2, 0.03, 36), gold, [0.16, 1.2, BACK + 0.05], 1, [PI / 2, 0, 0]); add(cyl(0.175, 0.175, 0.035, 36), m('#d9f3ff', { roughness: 0.05, metalness: 0.4 }), [0.16, 1.2, BACK + 0.055], 1, [PI / 2, 0, 0]); mat('#ff9db6', 0, -0.45, 0.55, 0.32);
    } else if (r === 'salon') {
      const v = soft('#2f8f86'); add(box(1.3, 0.3, 0.52, 0.1), v, [-0.38, 0.24, -1.32]); add(box(1.3, 0.62, 0.22, 0.1), v, [-0.38, 0.5, -1.55]); for (const x of [-1.0, 0.24]) add(box(0.2, 0.46, 0.56, 0.09), v, [x, 0.31, -1.32]); for (const x of [-0.68, -0.08]) add(box(0.56, 0.16, 0.46, 0.07), v, [x, 0.42, -1.26]); add(box(0.3, 0.3, 0.12, 0.06), soft('#ffd23f'), [-0.78, 0.62, -1.3], 1, [-0.3, 0.2, 0.15]); add(box(0.28, 0.28, 0.12, 0.06), soft('#ff6f7d'), [0.0, 0.6, -1.3], 1, [-0.3, -0.2, -0.1]);
      mat('#fbe3c0', 0, -0.52, 0.95, 0.45); mat('#e2574e', 0, -0.52, 0.7, 0.32).position.y = 0.026; frame(-0.72, 1.3, 0.42, 0.34, '#5d8dff'); frame(-0.2, 1.36, 0.3, 0.4, '#ff9db6'); add(cyl(0.09, 0.07, 0.16), m('#c4633f'), [1.0, 0.09, -0.95]); for (let i = 0; i < 9; i++) add(ball(), m('#3d9a56'), [1.0 + Math.sin(i * 2.4) * 0.08, 0.32 + (i % 3) * 0.12, -0.95 + Math.cos(i * 2.4) * 0.08], [0.035, 0.15, 0.06], [Math.cos(i * 2.4) * 0.5, 0, -Math.sin(i * 2.4) * 0.5]);
    } else if (r === 'confessionnal') {
      const v = soft('#e8b23f'); add(box(0.8, 0.34, 0.56, 0.12), v, [0, 0.24, -1.22]); add(box(0.8, 1.1, 0.2, 0.1), v, [0, 0.66, -1.48]); for (const k of [-1, 1]) { add(box(0.18, 0.54, 0.6, 0.09), v, [k * 0.42, 0.34, -1.2]); add(cyl(0.02, 0.02, 1.3), gold, [k * 0.9, 0.65, -1.3]); for (let i = 0; i < 5; i++) add(ball(), tint('#ffe2a0', 1.5), [k * 0.9, 0.5 + i * 0.2, -1.24], 0.045).castShadow = false; }
      mesh(new THREE.PlaneGeometry(1.3, 0.24), new THREE.MeshBasicMaterial({ transparent: true, map: canvasTexture(640, 118, (c, a, b) => { c.clearRect(0, 0, a, b); c.fillStyle = '#ffe9b0'; c.font = `70px ${FONT}`; c.textAlign = 'center'; c.fillText('CONFESSIONS', a / 2, 84); }) }), g, [0, 1.5, BACK + 0.09]).castShadow = false; mat('#d8455f', 0, -0.6, 0.7, 0.42);
    } else if (r === 'cuisine') {
      const c = m('#3f8fae', { clearcoat: 0.6 }); add(box(1.16, 0.58, 0.46, 0.02), c, [-0.02, 0.3, -1.5]); add(box(1.22, 0.05, 0.52, 0.015), wood('#c98a50'), [-0.02, 0.61, -1.48]); for (const x of [-0.4, -0.02, 0.36]) { add(box(0.34, 0.46, 0.03, 0.015), m('#4fa5c6', { clearcoat: 0.6 }), [x, 0.3, -1.26]); add(ball(), gold, [x + 0.11, 0.42, -1.235], 0.02); }
      add(box(0.44, 1.26, 0.48, 0.09), m('#f2566b', { roughness: 0.2, clearcoat: 1 }), [-0.87, 0.65, -1.46]); add(box(0.42, 0.015, 0.02, 0.004), m('#a83248'), [-0.87, 0.92, -1.22]); for (const y of [0.72, 1.02]) add(cyl(0.014, 0.014, 0.16), gold, [-0.71, y, -1.2]); for (const [x, y, k] of [[-0.95, 1.12, '#ffd23f'], [-0.84, 0.6, '#7ff0df'], [-0.98, 0.5, '#fff']]) add(box(0.08, 0.09, 0.01, 0.003), m(k), [x, y, -1.212], 1, [0, 0, 0.15]);
      add(cyl(0.13, 0.11, 0.15), m('#ff8a3d'), [0.3, 0.71, -1.48]); for (let i = 0; i < 6; i++) { add(cyl(0.13, 0.1, 0.022, 28), white, [-0.18 + Math.sin(i * 2) * 0.02, 0.65 + i * 0.03, -1.46]); } add(cyl(0.03, 0.03, 0.42), m('#d99a52'), [0.04, 0.68, -1.35], 1, [0, 0.4, PI / 2]); add(box(0.9, 0.36, 0.26, 0.02), c, [-0.06, 1.35, -1.62]); for (const x of [-0.29, 0.17]) add(box(0.42, 0.3, 0.02, 0.012), m('#4fa5c6'), [x, 1.35, -1.48]);
    } else {
      for (let i = 0; i < 8; i++) { const x = -1.0 + i * 0.135, y = (i + 1) * 0.15; add(box(0.16, y, 0.55, 0.01), wood('#8c5a34'), [x, y / 2, -1.44]); add(box(0.15, 0.02, 0.36, 0.006), soft('#b3323a'), [x, y + 0.008, -1.44]); add(cyl(0.012, 0.012, 0.42, 8), gold, [x, y + 0.21, -1.18]); } add(cyl(0.022, 0.022, 1.5, 12), wood('#6b3f22'), [-0.52, 1.1, -1.18], 1, [0, 0, -0.84]);
      for (let i = 0; i < 6; i++) { const p = [0.17 + (i % 3) * 0.0, 0]; add(box(0.16, 0.12, 0.05, 0.01), gold, [0.3 + p[0] * 0, 0.62 + i * 0.135, BACK + 0.05]); add(box(0.09, 0.012, 0.01, 0.002), m('#3a2433'), [0.3, 0.64 + i * 0.135, BACK + 0.078]); }
      const lac = m('#14584d', { roughness: 0.3, clearcoat: 0.8 }); add(box(0.1, 0.12, -BACK + 0.12, 0.01), lac, [W / 2 + 0.04, 1.6, BACK / 2]); add(box(0.05, 1.5, 0.7, 0.015), lac, [W / 2 + 0.02, 0.77, -1.38]); add(box(0.62, 0.02, 0.5, 0.008), soft('#7b4a2c'), [0.72, 0.018, -0.5]);
    }
    bake(g); add(new THREE.ConeGeometry(0.17, 0.15, 28, 1, true), vinyl(r === 'confessionnal' ? '#ff9db6' : '#ffe2a0', { side: THREE.DoubleSide, emissive: '#ffb84d', emissiveIntensity: 0.5 }), [0, h - 0.2, -0.75]).castShadow = false;
    const l = new THREE.PointLight({ bain: '#e6fbff', confessionnal: '#ff9fb4' }[r] ?? '#ffd9a0', 1.5, 3.2, 1.5); l.position.set(0, h - 0.32, -0.55); g.add(l); this.lamps[r] = l; l.userData.c = l.color.clone();
  }
  doorX(r) { return r === 'confessionnal' ? -0.72 : 0.72; }
  door3(r) { return ROOM[r].clone().add(V(this.doorX(r), 0, -1.45)); }
  garden() {
    const s = this.scene, O = new THREE.Object3D(), c = new THREE.Color(), rnd = seeded('trottoir'); this.key.target.position.set(0, 2.9, 0); this.key.position.set(-3.2, 7.2, 10); this.key.intensity = 1.9; this.key.shadow.camera.far = 26; this.porch.position.set(3.1, 2.4, 1); s.children.filter((o) => o.isGroup && o.position.z < -30).forEach((o) => { o.scale.setScalar(2.05); o.position.x = -6; });
    const gr = mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({ color: '#1d2230' }), s, [0, -0.05, 0]); gr.rotation.x = -PI / 2; mesh(box(11, 0.17, 3, 0.03), grain(vinyl('#a9a7ab', { roughness: 0.75 }), 24, 0.006), s, [0, 0.04, -0.6]);
    const n = 24 * 14, P = new THREE.InstancedMesh(new RoundedBoxGeometry(0.29, 0.12, 0.2, 2, 0.045), new THREE.MeshPhysicalMaterial({ roughness: 0.34, clearcoat: 0.55, envMapIntensity: 1.6 }), n); for (let i = 0; i < n; i++) { const r = Math.floor(i / 24); O.position.set((i % 24 - 12 + (r % 2) * 0.5) * 0.305, -0.06 + rnd() * 0.013, 1.02 + r * 0.215); O.updateMatrix(); P.setMatrixAt(i, O.matrix); P.setColorAt(i, c.set(['#6d7486', '#7f8494', '#5d6579', '#8b8a93'][Math.floor(rnd() * 4)])); } P.receiveShadow = true; s.add(P);
  }
  shot(room, close) { if (!room) { this.view = { x: 0, y: 3.15, d: 13.9 }; this.live = null; return; } const p = ROOM[room]; this.live = room; this.view = { x: p.x * 0.97, y: p.y + (close ? 1.02 : 1.12), d: close ? 6 : 7 }; }
  update(dt) {
    const t = this.t += dt, e = this.eye, v = this.view; this.adapt(dt); this.particles(dt); this.disco = Math.max(0, this.disco - dt); this.shake = Math.max(0, this.shake - dt * 1.6);
    { const a = this.spk.attributes.color, n = a.count; for (let i = 0; i < n; i++) { const q = Math.max(0, Math.sin(t * (5 + i % 7) + i * 12.9)) ** 10 * 1.3; a.setXYZ(i, q, q * 0.95, q * 0.8); } a.needsUpdate = true; }
    this.bulbs.forEach((b, i) => b.material.color.copy(b.userData.c).multiplyScalar(0.8 + 0.25 * Math.sin(t * (this.disco ? 14 : 2) + i * 2)));
    let i = 0; for (const [r, l] of Object.entries(this.lamps)) { l.intensity = damp(l.intensity, this.disco ? 3.4 : !this.live ? 1.7 : this.live === r ? 2.3 : 0.5, 5, dt); if (this.disco) l.color.setHSL((t * 0.7 + i * 0.17) % 1, 0.95, 0.6); else l.color.lerp(l.userData.c, 0.1); i++; }
    this.key.color.set('#ffdcb0').lerp(new THREE.Color('#ff5a3c'), this.rage * 0.75);
    for (const k of ['x', 'y', 'd']) e[k] = damp(e[k], v[k], 3.4, dt); const h = this.shake * 0.1, z = 0.1;
    this.cam.position.set(e.x + Math.sin(t * 0.27) * 0.09 + Math.sin(t * 71) * h, e.y + 0.32 + Math.sin(t * 83) * h, z + e.d); this.cam.lookAt(e.x, e.y, z);
  }
}
