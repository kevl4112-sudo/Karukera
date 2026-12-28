// Décor : une rue de Paris, quatre heures du matin.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { V, vinyl, mesh, ball, box, canvasTexture, bake, seeded, damp, lerp } from './kit.js';
import { grain } from './sculpt.js';

export const FONT = '"Titan One", "Arial Black", sans-serif';

export class Stage {
  constructor(canvas, { mobile = false } = {}) {
    this.mobile = mobile; this.t = 0; this.shake = 0; this.zoom = 0; this.focus = 0; this.rage = 0; this.party = 0; this.doorTo = 0; this.door = 0; this.parts = [];
    const r = this.renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 0.92;
    const s = this.scene = new THREE.Scene(); s.fog = new THREE.Fog('#3d3f7a', 15, 44);
    const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; s.environmentIntensity = 0.3;
    this.cam = new THREE.PerspectiveCamera(36, 9 / 16, 0.1, 90);
    this.lights(); this.sky(); this.house(); this.garden(); this.effects();
    this.comp = new EffectComposer(r, new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 4 }));
    this.comp.addPass(new RenderPass(s, this.cam));
    this.ao = new GTAOPass(s, this.cam, 4, 4); this.ao.updateGtaoMaterial({ radius: 0.38, distanceExponent: 1.4, thickness: 1.2, scale: 1.25 }); this.ao.blendIntensity = 0.85; this.ao.enabled = !mobile; this.comp.addPass(this.ao);
    this.bloom = new UnrealBloomPass(new THREE.Vector2(4, 4), 0.2, 0.45, 1.15); this.comp.addPass(this.bloom); this.comp.addPass(new OutputPass());
    this.ratio = Math.min(devicePixelRatio || 1, 2); this.slow = 0;
  }
  resize(w, h) {
    this.w = w; this.h = h; const c = this.cam; c.aspect = w / h;
    // Le cadrage horizontal reste constant : un écran plus haut montre plus de ciel et de jardin.
    c.fov = THREE.MathUtils.radToDeg(2 * Math.atan(Math.tan(THREE.MathUtils.degToRad(20)) * (9 / 16) / Math.min(c.aspect, 9 / 16))); c.updateProjectionMatrix();
    this.renderer.setPixelRatio(this.ratio); this.renderer.setSize(w, h, false); this.comp.setPixelRatio(this.ratio); this.comp.setSize(w, h);
  }
  /** Baisse la qualité par paliers si la machine ne suit pas. */
  adapt(dt) {
    if (document.hidden || dt > 0.5) return; this.slow = lerp(this.slow, dt > 0.03 ? 1 : 0, 0.02);
    if (this.t > 4 && this.slow > 0.7) { this.slow = 0; if (this.ao.enabled) this.ao.enabled = false; else if (this.ratio > 0.7) { this.ratio *= 0.8; this.resize(this.w, this.h); } }
  }
  lights() {
    const s = this.scene; s.add(this.hemi = new THREE.HemisphereLight('#7f97e8', '#4a3a52', 0.7));
    const key = this.key = new THREE.DirectionalLight('#ffdcb0', 2.5); key.position.set(-4.2, 6.2, 7); key.target.position.set(0, 1.2, 0); key.castShadow = true;
    Object.assign(key.shadow.camera, { left: -5, right: 5, top: 6, bottom: -4, near: 1, far: 22 }); key.shadow.mapSize.setScalar(this.mobile ? 1024 : 2048); key.shadow.radius = 5; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.025; s.add(key, key.target);
    const rim = new THREE.DirectionalLight('#7aa6ff', 3); rim.position.set(4.5, 5, -3.5); s.add(rim); const rim2 = new THREE.DirectionalLight('#ff9a5c', 1.5); rim2.position.set(-5, 3, -3); s.add(rim2);
    this.porch = new THREE.PointLight('#ffb35c', 6, 10, 1.6); this.porch.position.set(2.1, 3.6, -0.7); s.add(this.porch); const door = new THREE.PointLight('#ffb866', 1.3, 5, 1.6); door.position.set(-0.42, 3.1, -1.9); s.add(door);
    this.inside = new THREE.PointLight('#ffcf7a', 0, 8, 1.6); this.inside.position.set(-0.42, 1.6, -1.9); s.add(this.inside);
  }
  sky() {
    const s = this.scene, tex = canvasTexture(16, 512, (g, w, h) => { const l = g.createLinearGradient(0, 0, 0, h);
      [[0, '#070d26'], [0.3, '#132257'], [0.42, '#2f3a86'], [0.48, '#77529a'], [0.515, '#e08a6a'], [0.55, '#ffbf7d']].forEach((c) => l.addColorStop(...c)); g.fillStyle = l; g.fillRect(0, 0, w, h); });
    mesh(new THREE.SphereGeometry(60, 32, 24), new THREE.MeshBasicMaterial({ map: tex, side: THREE.BackSide, fog: false }), s).castShadow = false;
    const rnd = seeded('étoiles'), p = []; for (let i = 0; i < 260; i++) { const a = -Math.PI / 2 + (rnd() - 0.5) * 1.5, e = 0.2 + rnd() * 0.7; p.push(Math.cos(a) * Math.cos(e) * 55, Math.sin(e) * 55, Math.sin(a) * Math.cos(e) * 55); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); s.add(new THREE.Points(g, new THREE.PointsMaterial({ color: '#fff3d0', size: 2, sizeAttenuation: false, fog: false, transparent: true, opacity: 0.75 })));
    this.eiffel();
  }
  /** La tour Eiffel, treillis doré et scintillement. */
  eiffel() {
    const T = new THREE.Group(); T.position.set(-7.1, -0.6, -34); this.scene.add(T); const gold = new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffb14a').multiplyScalar(0.95), fog: false }), dim = new THREE.MeshBasicMaterial({ color: new THREE.Color('#c46f22').multiplyScalar(0.8), fog: false }), H = 13;
    const wide = (u) => 2.95 * Math.pow(1 - u, 2.6) + 0.13 * (1 - u) + 0.05, geos = [[], []], up = V(0, 1, 0), q = new THREE.Quaternion();
    const beam = (a, b, r, k = 0) => { const d = V().subVectors(b, a), g = new THREE.CylinderGeometry(r, r, d.length(), 5); g.applyQuaternion(q.setFromUnitVectors(up, d.normalize())); g.translate((a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2); geos[k].push(g); };
    const N = 34, at = (u, sx, sz, i) => { const o = wide(u), leg = u < 0.42 ? Math.max(0, o - 0.95 * (1 - u) + 0.05) : 0; return V(sx * (i ? leg : o), u * H, sz * (i ? leg : o)); };
    for (let i = 0; i < N; i++) { const u = (i / N) ** 1.1, v = ((i + 1) / N) ** 1.1; for (const [a, b] of [[1, 1], [1, -1], [-1, -1], [-1, 1]]) { beam(at(u, a, b), at(v, a, b), 0.05 * (1.25 - u)); if (u < 0.4) { const A = at(u, a, b), B = at(v, a, b), C = V(at(u, a, b, 1).x, A.y, A.z), D = V(at(v, a, b, 1).x, B.y, B.z); beam(C, D, 0.04); beam(A, D, 0.022, 1); beam(C, B, 0.022, 1); } else { const A = at(u, a, b), D = V(-at(v, a, b).x, v * H, at(v, a, b).z), D2 = V(at(v, a, b).x, v * H, -at(v, a, b).z); beam(A, D, 0.018, 1); beam(A, D2, 0.018, 1); } } }
    for (const [u, k, t] of [[0.2, 1.1, 0.26], [0.4, 1.18, 0.2], [0.93, 2.6, 0.13]]) { const w = wide(u) * k * 2; geos[0].push(new THREE.BoxGeometry(w, t, w).toNonIndexed().translate(0, u * H, 0)); } beam(V(0, H * 0.98, 0), V(0, H * 1.07, 0), 0.03);
    for (const z of [1, -1]) { let last; for (let i = 0; i <= 16; i++) { const a = Math.PI * i / 16, p = V(Math.cos(a) * 1.95, 0.75 + Math.sin(a) * 1.75, z * (wide(0.13) - 0.05)); if (last) beam(last, p, 0.06); last = p; } }
    for (const [i, m] of [[0, gold], [1, dim]]) { const o = mesh(mergeGeometries(geos[i].map((g) => g.index ? g.toNonIndexed() : g)), m, T); o.castShadow = false; }
    const n = 150, p = new Float32Array(n * 3); this.spk = new THREE.BufferGeometry(); for (let i = 0; i < n; i++) { const u = Math.random() ** 1.3 * 0.97, o = at(u, Math.random() > 0.5 ? 1 : -1, 1); p.set([o.x * (0.5 + Math.random() * 0.5), o.y, o.z + 0.1], i * 3); } this.spk.setAttribute('position', new THREE.BufferAttribute(p, 3)); this.spk.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); const pts = new THREE.Points(this.spk, new THREE.PointsMaterial({ size: 3.2, sizeAttenuation: false, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); T.add(pts);
  }
  /** Immeuble haussmannien. x0..x1 : façade ; portes et fenêtres traitées par l'appelant. */
  house() {
    const s = this.scene, H = new THREE.Group(); s.add(H); const rnd = seeded('immeuble'), Z = -2.6, m = new THREE.Matrix4(), c = new THREE.Color();
    const st = (k, o) => grain(vinyl(k, { roughness: 0.9, clearcoat: 0, sheen: 0, ...o }), 9, 0.012), lac = (k) => vinyl(k, { roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.15 }), stone = st('#bba98b'), stone2 = st('#d0bfa2'), iron = vinyl('#1b2430', { roughness: 0.4, metalness: 0.5 }), brass = new THREE.MeshPhysicalMaterial({ color: '#f0b445', metalness: 1, roughness: 0.22 });
    const X0 = -1.62, dx = -0.42, dw = 1.36, dh = 2.3, y0 = 0.2, spring = y0 + dh; // naissance de l'arc
    const inDoor = (x, y, w, h) => { const X = Math.max(0, Math.abs(x - dx) - w / 2), Y = y - h / 2; return Y < spring ? X < dw / 2 + 0.02 : Math.hypot(X, Y - spring) < dw / 2 + 0.02; }, wins = [1.62], inWin = (x, y, w, h) => wins.some((q) => Math.abs(x - q) < 0.5 + w / 2 && y + h / 2 > 1.05 && y - h / 2 < 3.0);
    mesh(new THREE.PlaneGeometry(5.6, 4.4), st('#8f7d63'), H, [X0 + 2.8, 2.1, Z - 0.16]);
    // Pierres de taille à joints creux, posées en quinconce et taillées autour des ouvertures
    const cells = []; for (let r = 0; r < 12; r++) { const y = 0.36 + r * 0.32; for (let i = -1; i < 26; i++) { const w = 0.205, x = X0 + 0.1 + i * w; if (x < X0 || inDoor(x, y, w, 0.3) || inWin(x, y, w, 0.3)) continue; const id = Math.floor((i + (r % 2) * 1.5) / 3), l = cells.at(-1); if (l && l.r === r && l.id === id && Math.abs(l.b - (x - w / 2)) < 0.01) l.b = x + w / 2; else cells.push({ r, id, y, a: x - w / 2, b: x + w / 2 }); } }
    const tones = ['#c4b294', '#bba888', '#cbba9d', '#bfad8e'].map((q) => st(q));
    for (const o of cells) { const w = o.b - o.a - 0.022; mesh(new RoundedBoxGeometry(w, 0.298, 0.24, 2, 0.022), tones[Math.floor(rnd() * 4)], H, [(o.a + o.b) / 2, o.y, Z - 0.06 + rnd() * 0.012]); }
    // Encadrement de porte : pilastres, archivolte, clé sculptée
    for (const k of [-1, 1]) { mesh(box(0.17, dh, 0.2, 0.03), stone2, H, [dx + k * (dw / 2 + 0.085), y0 + dh / 2, Z + 0.1]); mesh(box(0.23, 0.12, 0.25, 0.03), stone2, H, [dx + k * (dw / 2 + 0.085), spring, Z + 0.11]); mesh(box(0.23, 0.26, 0.25, 0.03), stone2, H, [dx + k * (dw / 2 + 0.085), y0 + 0.13, Z + 0.11]); }
    const arch = (r, t, z, mat) => { const o = mesh(new THREE.TorusGeometry(r, t, 14, 48, Math.PI), mat, H, [dx, spring, z]); return o; }; arch(dw / 2 + 0.085, 0.085, Z + 0.1, stone2); arch(dw / 2 + 0.17, 0.03, Z + 0.13, stone2);
    // Imposte vitrée et ferronnerie
    this.glow = mesh(new THREE.CircleGeometry(dw / 2, 48, 0, Math.PI), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffc873').multiplyScalar(0.85) }), H, [dx, spring + 0.05, Z + 0.02]); this.glow.castShadow = false; mesh(box(dw, 0.1, 0.16, 0.02), lac('#0f3f38'), H, [dx, spring, Z + 0.1]);
    for (let i = 1; i < 8; i++) { const a = i / 8 * Math.PI, b = mesh(new THREE.CylinderGeometry(0.012, 0.012, dw / 2 - 0.16, 8), iron, H, [dx + Math.cos(a) * (dw / 4 + 0.08), spring + 0.05 + Math.sin(a) * (dw / 4 + 0.08), Z + 0.07]); b.rotation.z = a - Math.PI / 2; } for (const r of [0.16, 0.42]) { const o = mesh(new THREE.TorusGeometry(r, 0.014, 8, 36, Math.PI), iron, H, [dx, spring + 0.05, Z + 0.07]); o.castShadow = false; }
    // Fond de couloir et double porte laquée
    const hall = mesh(new THREE.PlaneGeometry(dw, dh), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffdc9a').multiplyScalar(0.75), map: canvasTexture(256, 420, (g, w, h) => { const l = g.createLinearGradient(0, 0, 0, h); l.addColorStop(0, '#fff0c8'); l.addColorStop(1, '#c98540'); g.fillStyle = l; g.fillRect(0, 0, w, h); g.fillStyle = '#8c5524'; for (let i = 0; i < 8; i++) { g.globalAlpha = 0.75; g.fillRect(96 + i * 12, h - 60 - i * 26, 170, 7); } g.fillStyle = '#b3323a'; for (let i = 0; i < 8; i++) g.fillRect(140 + i * 12, h - 53 - i * 26, 74, 19); g.globalAlpha = 1; for (let y = 0; y < 60; y += 20) for (let x = 0; x < w; x += 20) { g.fillStyle = (x + y) / 20 % 2 ? '#3a2a22' : '#fff2da'; g.fillRect(x, h - 60 + y, 20, 20); } }) }), H, [dx, y0 + dh / 2, Z + 0.03]); hall.castShadow = false;
    const leaf = (k) => { const g = new THREE.Group(); g.position.set(dx + k * dw / 2, y0, Z + 0.12); H.add(g); const w = dw / 2 - 0.008, X = -k * w / 2, gr = lac('#14584d'), gd = lac('#0f443c'); mesh(box(w, dh - 0.06, 0.08, 0.015), gr, g, [X, dh / 2, 0]);
      for (const [y, h] of [[0.36, 0.5], [1.14, 0.84], [1.93, 0.52]]) { mesh(box(w - 0.13, h, 0.03, 0.012), gd, g, [X, y, 0.04]); mesh(box(w - 0.23, h - 0.1, 0.035, 0.016), gr, g, [X, y, 0.052]); } mesh(box(w - 0.02, 0.09, 0.03, 0.008), brass, g, [X, 0.055, 0.045]); mesh(ball(), brass, g, [-k * (w - 0.07), 1.14, 0.11], 0.042); mesh(new THREE.TorusGeometry(0.05, 0.012, 10, 28), brass, g, [X, 1.93, 0.09]); mesh(ball(), brass, g, [X, 1.985, 0.085], 0.024); return g; };
    this.leaves = [leaf(-1), leaf(1)]; mesh(box(1.7, 0.2, 0.7, 0.03), stone2, H, [dx, 0.1, Z + 0.35]); mesh(box(1.02, 0.03, 0.44, 0.012), grain(vinyl('#7b4a2c', { roughness: 1, clearcoat: 0 }), 60, 0.02), H, [dx, 0.215, Z + 0.46]);
    // Digicode
    mesh(box(0.13, 0.22, 0.05, 0.015), new THREE.MeshPhysicalMaterial({ color: '#b9bec6', metalness: 0.9, roughness: 0.35 }), H, [dx + 1.02, 1.42, Z + 0.09]); for (let i = 0; i < 12; i++) mesh(box(0.022, 0.018, 0.012, 0.004), iron, H, [dx + 0.988 + (i % 3) * 0.032, 1.46 - Math.floor(i / 3) * 0.03, Z + 0.118]); const led = mesh(ball(), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ff3b30').multiplyScalar(1.8) }), H, [dx + 1.02, 1.5, Z + 0.12], 0.009); this.led = led;
    // Fenêtre : lumière, croisée, volets persiennes, jardinière de géraniums
    for (const x of wins) { const w = 0.86, h = 1.72, y = 2.0; mesh(box(w + 0.2, h + 0.2, 0.18, 0.03), stone2, H, [x, y, Z + 0.02]); const g = mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: canvasTexture(200, 400, (q, a, b) => { const l = q.createLinearGradient(0, 0, 0, b); l.addColorStop(0, '#ffe3a1'); l.addColorStop(1, '#f0a24c'); q.fillStyle = l; q.fillRect(0, 0, a, b); q.fillStyle = 'rgba(255,248,230,.75)'; for (const [u, d] of [[0, 1], [a, -1]]) { q.beginPath(); q.moveTo(u, 0); q.lineTo(u + d * 96, 0); q.quadraticCurveTo(u + d * 84, b * 0.6, u + d * 18, b * 0.72); q.lineTo(u + d * 24, b); q.lineTo(u, b); q.fill(); } }) }), H, [x, y, Z + 0.115]); g.castShadow = false;
      for (const k of [-0.5, 0, 0.5]) mesh(box(k ? 0.05 : 0.07, h, 0.05, 0.01), stone2, H, [x + k * w, y, Z + 0.14]); for (const k of [-0.5, -0.12, 0.24, 0.5]) mesh(box(w, 0.04, 0.05, 0.01), stone2, H, [x, y + k * h, Z + 0.14]);
      for (const k of [-1, 1]) { const v = new THREE.Group(); v.position.set(x + k * (w / 2 + 0.04), y, Z + 0.15); v.rotation.y = -k * 0.25; H.add(v); const gy = lac('#8fa3b0'), gz = lac('#7a8f9d'); mesh(box(0.4, h, 0.05, 0.012), gz, v, [k * 0.2, 0, 0]); for (let i = 0; i < 17; i++) mesh(box(0.32, 0.055, 0.025, 0.006), gy, v, [k * 0.2, -h / 2 + 0.09 + i * 0.096, 0.035]).rotation.x = 0.5; }
      mesh(box(w + 0.16, 0.18, 0.26, 0.03), lac('#2a3440'), H, [x, 1.13, Z + 0.3]); for (let i = 0; i < 24; i++) mesh(ball(), vinyl(i % 2 ? '#3f8f4d' : '#2d7640', { roughness: 0.8 }), H, [x - 0.44 + rnd() * 0.88, 1.25 + rnd() * 0.07, Z + 0.22 + rnd() * 0.2], [0.075, 0.055, 0.07]); for (let i = 0; i < 13; i++) { const a = x - 0.42 + i * 0.07, b = 1.36 + rnd() * 0.09, d = Z + 0.26 + rnd() * 0.16; for (let j = 0; j < 5; j++) mesh(ball(), vinyl(i % 3 ? '#e8243f' : '#ff6f91'), H, [a + Math.cos(j * 1.26) * 0.026, b + Math.sin(j * 1.26) * 0.02, d + (j % 2) * 0.014], 0.027); } }
    // Balcon du premier : corniche, consoles, garde-corps en fer forgé
    mesh(box(5.6, 0.15, 0.72, 0.03), stone2, H, [X0 + 2.76, 4.02, Z + 0.3]); mesh(box(5.6, 0.1, 0.46, 0.03), stone, H, [X0 + 2.76, 3.91, Z + 0.2]); for (const x of [0.62, 2.55]) { mesh(box(0.18, 0.42, 0.34, 0.05), stone2, H, [x, 3.7, Z + 0.17]); mesh(ball(), stone2, H, [x, 3.52, Z + 0.26], [0.1, 0.1, 0.12]); }
    const F = Z + 0.6, rail = (y, r) => mesh(box(5.5, r, r, 0.01), iron, H, [X0 + 2.76, y, F]); rail(4.14, 0.03); rail(4.86, 0.045); rail(4.74, 0.02); const sc = new THREE.TorusGeometry(0.085, 0.012, 8, 24, 5), vb = new THREE.CylinderGeometry(0.012, 0.012, 0.72, 8); for (let i = 0; i < 22; i++) { const x = X0 + 0.06 + i * 0.25; mesh(vb, iron, H, [x, 4.5, F]); mesh(sc, iron, H, [x + 0.125, 4.6, F]).rotation.z = 0.6; mesh(sc, iron, H, [x + 0.125, 4.32, F]).rotation.z = 3.7; }
    mesh(new THREE.PlaneGeometry(5.6, 4), stone, H, [X0 + 2.8, 6, Z + 0.02]); for (const x of [-0.6, 0.95, 2.5]) { mesh(box(1.06, 2.5, 0.12, 0.03), stone2, H, [x, 5.35, Z + 0.06]); const g = mesh(new THREE.PlaneGeometry(0.8, 2.3), new THREE.MeshBasicMaterial({ color: x > 0.5 && x < 1.5 ? '#ffc36a' : '#34406a' }), H, [x, 5.35, Z + 0.13]); g.castShadow = false; mesh(box(0.05, 2.3, 0.04, 0.01), stone2, H, [x, 5.35, Z + 0.15]); for (const y of [4.9, 5.7]) mesh(box(0.8, 0.04, 0.04, 0.01), stone2, H, [x, y, Z + 0.15]); }
    // Plaque de rue émaillée : elle porte le nom des donateurs
    this.names = []; this.signTex = canvasTexture(1024, 420, (g, w, h) => { g.fillStyle = '#0f6b43'; g.fillRect(0, 0, w, h); g.fillStyle = '#f7f4ea'; g.fillRect(24, 24, w - 48, h - 48); g.fillStyle = '#0b3f8f'; g.fillRect(36, 36, w - 72, h - 72); g.textAlign = 'center'; g.fillStyle = '#fffdf5'; g.font = `74px ${FONT}`; g.fillText('RUE', w / 2, 140); const n = this.names?.[0] ?? 'GINETTE'; let z = 186; do { g.font = `${z -= 6}px ${FONT}`; } while (g.measureText(n).width > w - 130 && z > 40); g.fillText(n, w / 2, 312); });
    const sign = this.sign = new THREE.Group(); sign.position.set(-1.12, 3.6, Z + 0.14); sign.scale.setScalar(0.92); H.add(sign); mesh(box(0.98, 0.42, 0.04, 0.015), lac('#0f6b43'), sign); mesh(new THREE.PlaneGeometry(0.95, 0.39), new THREE.MeshPhysicalMaterial({ map: this.signTex, color: '#d8d8d8', roughness: 0.3, clearcoat: 0.7 }), sign, [0, 0, 0.022]).castShadow = false;
    // Guirlande de bal populaire
    const cv = new THREE.QuadraticBezierCurve3(V(-1.5, 3.86, Z + 0.7), V(0.3, 3.0, 0.1), V(2.35, 3.75, -0.9)); mesh(new THREE.TubeGeometry(cv, 40, 0.01, 6), iron, H);
    this.bulbs = []; const cols = ['#ffd27a', '#ff5d6a', '#fff3d0', '#5d8dff']; for (let i = 0; i < 13; i++) { const p = cv.getPoint((i + 0.5) / 13), b = mesh(ball(), new THREE.MeshBasicMaterial({ color: new THREE.Color(cols[i % 4]).multiplyScalar(1.6) }), H, [p.x, p.y - 0.06, p.z], [0.04, 0.052, 0.04]); b.castShadow = false; b.userData.c = b.material.color.clone(); this.bulbs.push(b); }
    this.leaves.forEach((l) => bake(l)); bake(H, [...this.leaves, sign, led, ...this.bulbs]);
  }
  garden() {
    const s = this.scene, rnd = seeded('pavés'), m = new THREE.Matrix4(), c = new THREE.Color(), O = new THREE.Object3D(), iron = vinyl('#16382f', { roughness: 0.35, metalness: 0.35, clearcoat: 0.6 });
    const ground = mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({ color: '#1d2230', roughness: 0.6 }), s, [0, -0.035, 0]); ground.rotation.x = -Math.PI / 2; ground.castShadow = false;
    // Pavés parisiens, humides, en rangs décalés
    const pave = grain(new THREE.MeshPhysicalMaterial({ color: '#fff', roughness: 0.34, clearcoat: 0.55, clearcoatRoughness: 0.22, envMapIntensity: 1.6 }), 16, 0.012), rows = 34, per = 26, P = new THREE.InstancedMesh(new RoundedBoxGeometry(0.29, 0.12, 0.2, 2, 0.045), pave, rows * per);
    for (let r = 0, k = 0; r < rows; r++) for (let i = 0; i < per; i++, k++) { O.position.set((i - per / 2 + (r % 2) * 0.5) * 0.305 + (rnd() - 0.5) * 0.014, -0.058 + rnd() * 0.013, -1.2 + r * 0.215); O.rotation.set((rnd() - 0.5) * 0.07, (rnd() - 0.5) * 0.07, (rnd() - 0.5) * 0.07); O.updateMatrix(); P.setMatrixAt(k, O.matrix); P.setColorAt(k, c.set(['#6d7486', '#7f8494', '#5d6579', '#8b8a93'][Math.floor(rnd() * 4)])); } P.receiveShadow = true; P.frustumCulled = false; s.add(P);
    // Trottoir de granit et bordure
    const gr = grain(vinyl('#a9a7ab', { roughness: 0.75, clearcoat: 0.2 }), 24, 0.008); const G = new THREE.Group(); s.add(G); mesh(box(9, 0.14, 1.05, 0.02), gr, G, [0, 0.0, -1.94]); for (let i = 0; i < 8; i++) mesh(box(1.08, 0.17, 0.16, 0.03), grain(vinyl('#c3bfbd', { roughness: 0.7 }), 24, 0.008), G, [-3.9 + i * 1.1, 0.005, -1.36]);
    // Réverbère
    const L = new THREE.Group(); L.position.set(2.32, 0, -0.95); s.add(L); mesh(new THREE.LatheGeometry([[0.22, 0], [0.22, 0.12], [0.17, 0.2], [0.18, 0.42], [0.1, 0.55], [0.075, 0.75], [0.055, 3.2], [0.09, 3.26], [0.05, 3.36], [0.11, 3.46]].map((p) => new THREE.Vector2(...p)), 28), iron, L); mesh(ball(), iron, L, [0, 1.4, 0], [0.085, 0.05, 0.085]);
    const lamp = mesh(new THREE.CylinderGeometry(0.2, 0.12, 0.42, 6), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd58a').multiplyScalar(1.5) }), L, [0, 3.7, 0]); lamp.castShadow = false; for (let i = 0; i < 6; i++) { const a = i * 1.047 + 0.52; const b = mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.44, 6), iron, L, [Math.sin(a) * 0.165, 3.7, Math.cos(a) * 0.165]); b.rotation.set(Math.cos(a) * 0.19, 0, -Math.sin(a) * 0.19); } mesh(new THREE.ConeGeometry(0.27, 0.2, 6), iron, L, [0, 4.01, 0]); mesh(ball(), iron, L, [0, 4.14, 0], 0.045);
    // Buis en pot de part et d'autre de l'entrée
    for (const [x, z, k] of [[-1.52, -1.72, 0.9], [2.0, 1.9, 0.62]]) { const g = new THREE.Group(); g.position.set(x, 0.05, z); g.scale.setScalar(k); s.add(g); mesh(box(0.46, 0.46, 0.46, 0.04), vinyl('#22423a', { roughness: 0.4, clearcoat: 0.6 }), g, [0, 0.23, 0]); const im = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), vinyl('#ffffff', { roughness: 0.75 }), 420); for (let i = 0; i < 420; i++) { const y = 1 - (i + 0.5) / 420 * 2, r = Math.sqrt(1 - y * y), a = i * 2.4; O.position.set(Math.cos(a) * r, y, Math.sin(a) * r).multiplyScalar(0.33 + rnd() * 0.03); O.lookAt(O.position.clone().multiplyScalar(4)); O.rotateX((rnd() - 0.5) * 1.4); O.position.y += 0.76; O.scale.set(0.034, 0.05, 0.014); O.updateMatrix(); im.setMatrixAt(i, O.matrix); im.setColorAt(i, c.set('#2f7d45').offsetHSL((rnd() - 0.5) * 0.04, 0, (rnd() - 0.5) * 0.14)); } im.castShadow = im.receiveShadow = true; g.add(im); mesh(ball(), vinyl('#174a29'), g, [0, 0.76, 0], 0.31); }
    // Chaise de bistrot
    const ch = new THREE.Group(); ch.position.set(-1.98, 0, 2.55); ch.rotation.y = 0.75; ch.scale.setScalar(0.8); s.add(ch); const cane = vinyl('#c98a4b', { roughness: 0.6 }), weave = vinyl('#fff', { roughness: 0.7, map: canvasTexture(128, 128, (g, w) => { for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { g.fillStyle = (i + j) % 2 ? '#c8303c' : '#fbf1df'; g.fillRect(i * 16, j * 16, 16, 16); } }, [3, 3]) }); mesh(new THREE.CylinderGeometry(0.27, 0.27, 0.05, 36), weave, ch, [0, 0.5, 0]); mesh(new THREE.TorusGeometry(0.27, 0.028, 10, 40), cane, ch, [0, 0.5, 0]).rotation.x = Math.PI / 2; for (const [x, z] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) { const l = mesh(new THREE.CylinderGeometry(0.022, 0.02, 0.52, 10), cane, ch, [x * 0.2, 0.25, z * 0.2]); l.rotation.set(-z * 0.08, 0, x * 0.08); } mesh(new THREE.TorusGeometry(0.25, 0.025, 10, 40, Math.PI), cane, ch, [0, 0.85, -0.24]); for (const x of [-0.25, 0.25]) mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.38, 10), cane, ch, [x, 0.68, -0.235]); const bk = mesh(new THREE.CircleGeometry(0.235, 32, 0, Math.PI), weave, ch, [0, 0.85, -0.24]); bk.material.side = THREE.DoubleSide; mesh(new THREE.PlaneGeometry(0.47, 0.2), weave, ch, [0, 0.75, -0.24]);
    // Colonne Morris
    const M = new THREE.Group(); M.position.set(-3.0, 0, -6.6); s.add(M); const post = canvasTexture(1024, 512, (g, w, h) => { [['#e8384f', 'BAL', 'MUSETTE'], ['#ffd23f', 'CIRQUE', 'DE NUIT'], ['#2f6fd6', 'LE GRAND', 'RETARD'], ['#1f9d7a', 'OPÉRA', 'PYJAMA']].forEach(([k, a, b], i) => { const x = i * 256; g.fillStyle = '#10362c'; g.fillRect(x, 0, 256, h); g.fillStyle = k; g.fillRect(x + 14, 20, 228, h - 40); g.fillStyle = i === 1 ? '#1b1338' : '#fff6e0'; g.textAlign = 'center'; g.font = `44px ${FONT}`; g.fillText(a, x + 128, 100); g.fillText(b, x + 128, 440); g.beginPath(); g.arc(x + 128, 265, 82, 0, 7); g.fill(); g.fillStyle = k; g.beginPath(); g.arc(x + 128 + 26, 245, 66, 0, 7); g.fill(); }); });
    mesh(new THREE.CylinderGeometry(0.62, 0.62, 2.1, 40, 1), vinyl('#fff', { map: post, roughness: 0.6 }), M, [0, 1.4, 0]).rotation.y = 0.5; mesh(new THREE.CylinderGeometry(0.7, 0.74, 0.4, 40), iron, M, [0, 0.2, 0]); mesh(new THREE.LatheGeometry([[0.62, 0], [0.82, 0.04], [0.82, 0.13], [0.7, 0.2], [0.66, 0.36], [0.45, 0.66], [0.16, 0.86], [0.06, 1], [0.04, 1.2], [0.001, 1.24]].map((p) => new THREE.Vector2(...p)), 40), iron, M, [0, 2.42, 0]);
    // Immeubles au loin, toits de zinc et cheminées
    const lit = (seed) => canvasTexture(256, 384, (g, w, h) => { const q = seeded(seed); g.fillStyle = '#a99a96'; g.fillRect(0, 0, w, h); for (let y = 0; y < 5; y++) { g.fillStyle = '#8b7e80'; g.fillRect(0, y * 76 + 70, w, 5); for (let x = 0; x < 5; x++) { g.fillStyle = q() > 0.62 ? '#ffc868' : '#2c3358'; g.fillRect(16 + x * 49, y * 76 + 14, 25, 48); g.fillStyle = '#c4b6ae'; g.fillRect(27 + x * 49, y * 76 + 14, 3, 48); } } });
    const zinc = new THREE.MeshStandardMaterial({ color: '#59698a', roughness: 0.5 }), pot = new THREE.MeshStandardMaterial({ color: '#a8583c', roughness: 0.9 }); [[-6.3, -10, 3.2, 3.6, 0.5], [-9.9, -17, 5, 4.4, 0.35], [-2.9, -19, 3.4, 4.2, 0], [-6.7, -25, 4.6, 2.6, 0], [-11, -26, 5, 4.6, 0]].forEach(([x, z, w, h, r], i) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; s.add(g); const t = lit('i' + i); const fm = new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: '#ffffff', emissiveIntensity: 0.38, roughness: 0.9 }); mesh(new THREE.BoxGeometry(w, h, 3), fm, g, [0, h / 2, 0]); const top = mesh(new THREE.CylinderGeometry(0.5, 0.72, 1, 4, 1), zinc, g, [0, h + 0.45, 0], [w * 0.98, 0.9, 2.95]); top.rotation.y = Math.PI / 4; top.scale.set(w, 0.9, w); for (let k = 0; k < 3; k++) { mesh(new THREE.BoxGeometry(0.5, 0.7, 0.4), pot, g, [(k - 1) * w * 0.3, h + 1.1, 0]); for (let j = 0; j < 3; j++) mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.25, 8), pot, g, [(k - 1) * w * 0.3 - 0.15 + j * 0.15, h + 1.55, 0]); } });
    // Pigeons
    this.birds = [[1.25, 1.55, 1], [-0.55, 1.95, 0.88], [0.35, 2.7, 1.05]].map(([x, z, k], i) => { const g = new THREE.Group(), gy = vinyl(['#8d99ad', '#a7adb8', '#77859c'][i], { roughness: 0.7 }), dk = vinyl('#4a546a', { roughness: 0.7 }), nk = vinyl('#3f8f78', { roughness: 0.25, iridescence: 1, sheenColor: new THREE.Color('#a060d0') }), or = vinyl('#ff8a4a'); g.position.set(x, 0, z); g.scale.setScalar(0.62 * k); g.rotation.y = i * 2; s.add(g); mesh(ball(), gy, g, [0, 0.27, -0.02], [0.14, 0.145, 0.23]).rotation.x = -0.25; mesh(ball(), dk, g, [0, 0.24, -0.27], [0.075, 0.028, 0.14]).rotation.x = 0.15; for (const a of [-1, 1]) { mesh(ball(), dk, g, [a * 0.125, 0.29, -0.06], [0.03, 0.09, 0.19]).rotation.x = -0.2; mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.14, 6), or, g, [a * 0.05, 0.07, 0]); mesh(ball(), or, g, [a * 0.05, 0.01, 0.02], [0.03, 0.01, 0.05]); }
      const h = new THREE.Group(); h.position.set(0, 0.38, 0.13); g.add(h); mesh(new THREE.CapsuleGeometry(0.068, 0.1, 6, 16), nk, h, [0, 0.02, 0]).rotation.x = 0.2; mesh(ball(), gy, h, [0, 0.14, 0.03], [0.075, 0.075, 0.085]); mesh(new THREE.ConeGeometry(0.018, 0.075, 10), dk, h, [0, 0.13, 0.135]).rotation.x = 1.7; for (const a of [-1, 1]) { mesh(ball(), or, h, [a * 0.062, 0.155, 0.055], 0.021); mesh(ball(), vinyl('#111'), h, [a * 0.075, 0.156, 0.06], 0.012); } return { g, h, to: V(x, 0, z), t: i * 2, box: [[0.75, 1.5, 1.3, 2.3], [-1, 0, 1.6, 2.4], [-0.3, 1, 2.3, 3.1]][i] }; });
    for (const o of [L, M, G, ch]) bake(o);
  }
  effects() {
    const N = 180, g = new THREE.PlaneGeometry(0.07, 0.11); this.conf = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.5 }), N); this.conf.frustumCulled = false; this.conf.castShadow = false;
    const c = new THREE.Color(); this.cp = Array.from({ length: N }, (_, i) => { this.conf.setColorAt(i, c.set(['#ff3d5a', '#ffd23f', '#12c2b2', '#ff8a3d', '#fff6e0'][i % 5])); return { p: V(0, -9, 0), v: V(), r: V(), life: 0 }; }); this.scene.add(this.conf); this.ci = 0;
    this.puffM = new THREE.MeshStandardMaterial({ color: '#fff3dc', roughness: 1, transparent: true, opacity: 0.9 }); const st = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283, r = i % 2 ? 0.07 : 0.16; st[i ? 'lineTo' : 'moveTo'](Math.sin(a) * r, Math.cos(a) * r); } this.starG = new THREE.ExtrudeGeometry(st, { depth: 0.04, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2 }); this.starM = vinyl('#ffd23f', { emissive: '#ffb000', emissiveIntensity: 0.7 });
  }
  confetti(at, n = 90) { for (let i = 0; i < n; i++) { const o = this.cp[this.ci++ % this.cp.length]; o.p.copy(at); o.v.set((Math.random() - 0.5) * 5, 3.5 + Math.random() * 4, (Math.random() - 0.2) * 3.4); o.r.set(Math.random() * 6, Math.random() * 6, Math.random() * 6); o.life = 3.2; } }
  burst(at, kind = 'star', n = 8) { for (let i = 0; i < n; i++) { const a = i / n * 6.283, o = mesh(kind === 'star' ? this.starG : ball(), kind === 'star' ? this.starM : this.puffM, this.scene, at.toArray()); o.castShadow = false; this.parts.push({ o, kind, v: kind === 'star' ? V(Math.cos(a) * 3, Math.sin(a) * 3, 1.5) : V(Math.cos(a) * 1.3, 0.5, Math.sin(a) * 0.9), t: 0, d: kind === 'star' ? 0.65 : 0.55 }); } }
  addName(n) { this.names.unshift(n); this.names.length = Math.min(this.names.length, 5); this.signTex.redraw(); this.signPop = 1; }
  kick(v) { this.shake = Math.max(this.shake, v); }
  project(p) { const v = p.clone().project(this.cam); return { x: (v.x + 1) * 50, y: (1 - v.y) * 50 }; }
  update(dt) {
    const t = this.t += dt; this.adapt(dt);
    this.door = damp(this.door, this.doorTo, 7, dt); this.leaves.forEach((l, i) => { l.rotation.y = (i ? 1 : -1) * this.door * 1.5; }); this.led.material.color.set(this.doorTo ? '#3dff7a' : '#ff3b30').multiplyScalar(1.8); this.inside.intensity = this.door * 22;
    { const c = this.spk.attributes.color, n = c.count; for (let i = 0; i < n; i++) { const v = Math.max(0, Math.sin(t * (5 + i % 7) + i * 12.9)) ** 10 * 1.3; c.setXYZ(i, v, v * 0.95, v * 0.8); } c.needsUpdate = true; }
    this.bulbs.forEach((b, i) => b.material.color.copy(b.userData.c).multiplyScalar(this.party > 0.1 ? 0.5 + 0.9 * (Math.sin(t * 12 + i * 2) > 0) : 0.8 + 0.2 * Math.sin(t * 2 + i)));
    this.party = Math.max(0, this.party - dt * 0.4); this.signPop = Math.max(0, (this.signPop ?? 0) - dt * 0.6); this.sign.scale.setScalar(0.92 + Math.sin(this.signPop * 14) * this.signPop * 0.16); 
    this.key.color.set('#ffdcb0').lerp(new THREE.Color('#ff5a3c'), this.rage * 0.75); this.hemi.color.set('#7f97e8').lerp(new THREE.Color('#ff4a6a'), this.rage * 0.7); this.porch.intensity = 6 + Math.sin(t * 17) * 0.4;
    // Pigeons : quelques pas, quelques miettes, et ils sautent quand ça cogne
    for (const b of this.birds) { b.t += dt; const { g, h } = b, d = V().subVectors(b.to, g.position).setY(0), jump = this.shake > 0.3 ? Math.abs(Math.sin(b.t * 14)) * 0.22 * this.shake : 0; if (d.length() > 0.06) { g.position.addScaledVector(d.normalize(), dt * 0.36); g.rotation.y = damp(g.rotation.y, Math.atan2(d.x, d.z), 6, dt); h.position.z = 0.13 + Math.sin(b.t * 17) * 0.035; h.rotation.x = 0; } else { h.position.z = 0.13; h.rotation.x = Math.max(0, Math.sin(b.t * 3.1)) ** 6 * 1.3; if (Math.random() < dt * 0.25) b.to.set(lerp(b.box[0], b.box[1], Math.random()), 0, lerp(b.box[2], b.box[3], Math.random())); } g.position.y = jump; }
    this.particles(dt);
    // Caméra : léger flottement, avancée sur les moments forts
    this.shake = Math.max(0, this.shake - dt * 1.6); this._z = damp(this._z ?? 0, this.zoom, 3, dt); this._f = damp(this._f ?? 0, this.focus, 3, dt); const h = this.shake * 0.13;
    this.cam.position.set(Math.sin(t * 0.23) * 0.2 + this._f * 0.35 + Math.sin(t * 71) * h, 2.75 + Math.sin(t * 0.31) * 0.05 + Math.sin(t * 83) * h, 11.5 - this._z * 1.1); this.cam.lookAt(this._f * 0.35, 2.36 - this._z * 0.05, 0);
  }
  /** Confettis, étoiles et nuages de poussière. */
  particles(dt) {
    const O = this._o ??= new THREE.Object3D(); this.cp.forEach((o, i) => { if (o.life > 0) { o.life -= dt; o.v.y -= 6 * dt; o.v.multiplyScalar(1 - 1.5 * dt); o.p.addScaledVector(o.v, dt); if (o.p.y < 0.03) { o.p.y = 0.03; o.v.set(0, 0, 0); } else { o.r.x += 8 * dt; o.r.y += 6 * dt; } if (o.life <= 0) o.p.y = -9; } O.position.copy(o.p); O.rotation.set(o.r.x, o.r.y, o.r.z); O.updateMatrix(); this.conf.setMatrixAt(i, O.matrix); }); this.conf.instanceMatrix.needsUpdate = true;
    this.parts = this.parts.filter((p) => { p.t += dt; const u = p.t / p.d; if (u >= 1) { this.scene.remove(p.o); return false; } p.o.position.addScaledVector(p.v, dt); p.v.multiplyScalar(1 - 3 * dt); p.o.scale.setScalar(p.kind === 'star' ? Math.sin(Math.PI * Math.min(1, u * 0.9 + 0.1)) * 1.1 : 0.17 * (1 - u) * (0.5 + u * 2)); p.o.rotation.z += 7 * dt; return true; });
  }
  render(dt) { this.comp.render(dt); }
}
