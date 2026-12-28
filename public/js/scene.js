// Décor : une case créole, quatre heures du matin.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { V, vinyl, mesh, ball, box, canvasTexture, bake, seeded, damp, lerp } from './kit.js';

const FONT = '"Titan One", "Arial Black", sans-serif';

export class Stage {
  constructor(canvas, { mobile = false } = {}) {
    this.mobile = mobile; this.t = 0; this.shake = 0; this.zoom = 0; this.focus = 0; this.rage = 0; this.party = 0; this.doorTo = 0; this.door = 0; this.parts = [];
    const r = this.renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 0.92;
    const s = this.scene = new THREE.Scene(); s.fog = new THREE.Fog('#2b2a5e', 13, 34);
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
    const s = this.scene; s.add(this.hemi = new THREE.HemisphereLight('#8fa4ff', '#2f5b6a', 0.75));
    const key = this.key = new THREE.DirectionalLight('#ffe0b3', 2.35); key.position.set(-3.6, 7, 7.5); key.target.position.set(0, 1.2, 0); key.castShadow = true;
    Object.assign(key.shadow.camera, { left: -5, right: 5, top: 6, bottom: -4, near: 1, far: 22 }); key.shadow.mapSize.setScalar(this.mobile ? 1024 : 2048); key.shadow.radius = 6; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.03; s.add(key, key.target);
    const rim = new THREE.DirectionalLight('#6fa0ff', 2.6); rim.position.set(4.5, 5, -3.5); s.add(rim);
    const rim2 = new THREE.DirectionalLight('#ff7ac0', 1.1); rim2.position.set(-5, 3, -2.5); s.add(rim2);
    this.porch = new THREE.PointLight('#ffb35c', 9, 9, 1.7); this.porch.position.set(0.1, 3.45, -1.5); s.add(this.porch);
    this.inside = new THREE.PointLight('#ffcf7a', 0, 8, 1.6); this.inside.position.set(-0.42, 1.6, -2.9); s.add(this.inside);
  }
  sky() {
    const s = this.scene, tex = canvasTexture(16, 512, (g, w, h) => { const l = g.createLinearGradient(0, 0, 0, h);
      [[0, '#0d1240'], [0.32, '#2a2370'], [0.46, '#6b3a93'], [0.52, '#d8608f'], [0.56, '#ffab7a']].forEach((c) => l.addColorStop(...c)); g.fillStyle = l; g.fillRect(0, 0, w, h); });
    mesh(new THREE.SphereGeometry(45, 32, 24), new THREE.MeshBasicMaterial({ map: tex, side: THREE.BackSide, fog: false }), s).castShadow = false;
    const rnd = seeded('étoiles'), p = [], n = 420; for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (rnd() - 0.5) * 1.5, e = 0.16 + rnd() * 0.7; p.push(Math.cos(a) * Math.cos(e) * 42, Math.sin(e) * 42, Math.sin(a) * Math.cos(e) * 42); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); s.add(new THREE.Points(g, new THREE.PointsMaterial({ color: '#fff3d0', size: 2.2, sizeAttenuation: false, fog: false, transparent: true, opacity: 0.85 })));
    const moon = mesh(ball(), new THREE.MeshBasicMaterial({ color: new THREE.Color('#fff0c4').multiplyScalar(1.5), fog: false }), s, [4.7, 15.2, -30], 1.7); moon.castShadow = false;
  }
  house() {
    const s = this.scene, H = new THREE.Group(); s.add(H); const rnd = seeded('case'), Z = -2.6;
    const paint = (c, o) => vinyl(c, { roughness: 0.75, clearcoat: 0.05, ...o }), white = paint('#fff4e2'), turq = paint('#12a79d'), turqD = paint('#0c7f7b');
    // Façade en planches (clins)
    const plank = new THREE.InstancedMesh(box(7.2, 0.235, 0.1, 0.03), paint('#ffffff'), 18), m = new THREE.Matrix4(), c = new THREE.Color();
    for (let i = 0; i < 18; i++) { m.makeRotationX(-0.1); m.setPosition(0, 0.42 + i * 0.225, Z); plank.setMatrixAt(i, m); plank.setColorAt(i, c.set('#ffb52e').offsetHSL((rnd() - 0.5) * 0.012, 0, (rnd() - 0.5) * 0.045)); }
    plank.receiveShadow = plank.castShadow = true; H.add(plank);
    // Plancher de la véranda et marches
    for (let i = 0; i < 9; i++) mesh(box(7.2, 0.09, 0.165, 0.02), paint(i % 2 ? '#a8623a' : '#9a5733'), H, [0, 0.31, Z + 0.12 + i * 0.172]);
    mesh(box(7.2, 0.26, 1.5, 0.03), paint('#e9dcc6'), H, [0, 0.13, Z + 0.75]); mesh(box(1.7, 0.16, 0.42, 0.05), paint('#efe3cf'), H, [-0.42, 0.08, -0.93]);
    // Porte
    const dx = -0.42, dw = 1.02, dh = 2.12;
    mesh(box(dw + 0.28, dh + 0.2, 0.16, 0.04), white, H, [dx, 0.36 + dh / 2 + 0.04, Z + 0.05]);
    this.glow = mesh(new THREE.PlaneGeometry(dw, dh), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd98a').multiplyScalar(0.7), map: canvasTexture(128, 256, (g, w, h) => { const l = g.createRadialGradient(64, 140, 10, 64, 140, 170); l.addColorStop(0, '#fff'); l.addColorStop(1, '#d97a2b'); g.fillStyle = l; g.fillRect(0, 0, w, h); }) }), H, [dx, 0.36 + dh / 2, Z + 0.137]); this.glow.castShadow = false;
    const hinge = this.hinge = new THREE.Group(); hinge.position.set(dx - dw / 2, 0.36, Z + 0.17); H.add(hinge);
    mesh(box(dw, dh, 0.08, 0.02), turq, hinge, [dw / 2, dh / 2, 0]);
    for (const y of [0.52, 1.5]) { mesh(box(dw - 0.26, 0.82, 0.04, 0.02), turqD, hinge, [dw / 2, y, 0.035]); for (let i = 0; i < 8; i++) mesh(box(dw - 0.32, 0.06, 0.03, 0.01), turq, hinge, [dw / 2, y - 0.33 + i * 0.095, 0.062]).rotation.x = 0.5; }
    mesh(ball(), new THREE.MeshPhysicalMaterial({ color: '#ffc53d', metalness: 1, roughness: 0.2 }), hinge, [dw - 0.1, 1.02, 0.09], 0.05);
    mesh(box(0.9, 0.05, 0.42, 0.02), paint('#c23b4a'), H, [dx, 0.37, -1.9]);
    // Fenêtres à persiennes
    for (const x of [-2.02, 1.35]) {
      mesh(box(1.0, 1.24, 0.14, 0.04), white, H, [x, 1.86, Z + 0.05]);
      const w = mesh(new THREE.PlaneGeometry(0.82, 1.06), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffc15e').multiplyScalar(1.05) }), H, [x, 1.86, Z + 0.126]); w.castShadow = false;
      mesh(box(0.05, 1.06, 0.05, 0.01), white, H, [x, 1.86, Z + 0.15]); mesh(box(0.82, 0.05, 0.05, 0.01), white, H, [x, 1.86, Z + 0.15]);
      for (const k of [-1, 1]) { const sh = new THREE.Group(); sh.position.set(x + k * 0.5, 1.86, Z + 0.14); sh.rotation.y = -k * 0.35; H.add(sh);
        mesh(box(0.44, 1.16, 0.06, 0.02), turq, sh, [k * 0.22, 0, 0]); for (let i = 0; i < 10; i++) mesh(box(0.34, 0.06, 0.03, 0.01), turqD, sh, [k * 0.22, -0.47 + i * 0.105, 0.04]).rotation.x = 0.5; }
      mesh(box(0.98, 0.18, 0.24, 0.04), paint('#b5532f'), H, [x, 1.17, Z + 0.24]); for (let i = 0; i < 7; i++) { mesh(ball(), paint('#1f8a4c'), H, [x - 0.4 + i * 0.133, 1.29, Z + 0.24 + (i % 2) * 0.06], 0.085); mesh(ball(), paint(['#ff3d6e', '#ffd23f', '#ff7a3d'][i % 3]), H, [x - 0.4 + i * 0.133, 1.37, Z + 0.28], 0.055); }
    }
    // Poteaux, garde-corps, frise de lambrequins
    const F = -1.15; for (const x of [-2.35, 2.35]) mesh(box(0.15, 3.5, 0.15, 0.03), white, H, [x, 2, F]);
    mesh(box(7.2, 0.14, 0.12, 0.03), white, H, [0, 3.78, F]);
    const sh = new THREE.Shape(); sh.moveTo(-0.14, 0.02); sh.lineTo(-0.14, -0.1); sh.quadraticCurveTo(-0.13, -0.2, -0.05, -0.21); sh.quadraticCurveTo(0, -0.33, 0.05, -0.21); sh.quadraticCurveTo(0.13, -0.2, 0.14, -0.1); sh.lineTo(0.14, 0.02);
    const hole = new THREE.Path(); hole.absarc(0, -0.11, 0.045, 0, 7, true); sh.holes.push(hole);
    const lam = new THREE.InstancedMesh(new THREE.ExtrudeGeometry(sh, { depth: 0.03, bevelSize: 0.008, bevelThickness: 0.008, bevelSegments: 2, curveSegments: 10 }), white, 25); for (let i = 0; i < 25; i++) lam.setMatrixAt(i, m.makeTranslation(-3.48 + i * 0.29, 3.73, F + 0.03)); lam.castShadow = true; H.add(lam);
    // Toit en tôle ondulée
    const roof = new THREE.PlaneGeometry(7.6, 2.4, 260, 1), rp = roof.attributes.position; for (let i = 0; i < rp.count; i++) rp.setZ(i, Math.sin(rp.getX(i) * 26) * 0.045); roof.computeVertexNormals();
    mesh(roof, vinyl('#d8382f', { roughness: 0.42, metalness: 0.25, side: THREE.DoubleSide }), H, [0, 4.42, -2.02]).rotation.x = -0.98; mesh(box(7.7, 0.1, 0.1, 0.04), paint('#a3231f'), H, [0, 3.82, F + 0.14]);
    // Pancarte des soutiens
    this.names = []; this.signTex = canvasTexture(1024, 300, (g, w, h) => { g.fillStyle = '#7b4325'; g.fillRect(0, 0, w, h); g.globalAlpha = 0.25; for (let i = 0; i < 26; i++) { g.fillStyle = i % 2 ? '#4b2512' : '#a86a3c'; g.fillRect(0, i * 12 + (i % 3) * 2, w, 3); } g.globalAlpha = 1;
      g.textAlign = 'center'; g.fillStyle = '#ffd23f'; g.font = `62px ${FONT}`; g.fillText('LA CASE À', w / 2, 88); const n = this.names?.[0] ?? 'MANMAN'; g.fillStyle = '#fff6e0'; let z = 150; do { g.font = `${z -= 6}px ${FONT}`; } while (g.measureText(n).width > w - 90 && z > 40); g.fillText(n, w / 2, 232); });
    const sign = this.sign = new THREE.Group(); sign.position.set(dx, 3.12, Z + 0.24); H.add(sign); mesh(box(1.72, 0.54, 0.09, 0.05), paint('#5d3018'), sign); const f = mesh(new THREE.PlaneGeometry(1.62, 0.475), new THREE.MeshStandardMaterial({ map: this.signTex, color: '#b5b5b5', roughness: 1 }), sign, [0, 0, 0.05]); f.castShadow = false;
    // Guirlande et lampe
    const cv = new THREE.QuadraticBezierCurve3(V(-2.3, 3.62, F + 0.2), V(0, 2.98, F + 0.35), V(2.3, 3.62, F + 0.2)); mesh(new THREE.TubeGeometry(cv, 40, 0.012, 6), paint('#2a1a2e'), H);
    this.bulbs = []; const cols = ['#ffd23f', '#ff5d7a', '#3fe0d0', '#ff9a3d']; for (let i = 0; i < 13; i++) { const p = cv.getPoint((i + 0.5) / 13), b = mesh(ball(), new THREE.MeshBasicMaterial({ color: new THREE.Color(cols[i % 4]).multiplyScalar(1.6) }), H, [p.x, p.y - 0.07, p.z], [0.045, 0.06, 0.045]); b.castShadow = false; b.userData.c = b.material.color.clone(); this.bulbs.push(b); }
    bake(hinge); bake(H, [hinge, sign, ...this.bulbs]);
  }
  garden() {
    const s = this.scene, rnd = seeded('jardin'), m = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color(), O = new THREE.Object3D();
    const gt = canvasTexture(512, 512, (g, w) => { g.fillStyle = '#4aa85a'; g.fillRect(0, 0, w, w); for (let i = 0; i < 2600; i++) { g.globalAlpha = 0.12; g.fillStyle = rnd() > 0.5 ? '#1c6b3d' : '#5cc065'; g.beginPath(); g.arc(rnd() * w, rnd() * w, 3 + rnd() * 16, 0, 7); g.fill(); } }, [5, 5]);
    const ground = mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshStandardMaterial({ map: gt, roughness: 1 }), s); ground.rotation.x = -Math.PI / 2; ground.castShadow = false;
    const path = [[-0.42, -0.35], [-0.12, 0.45], [-0.5, 1.2], [-0.05, 1.98], [-0.42, 2.8], [0.08, 3.6], [-0.3, 4.4]];
    for (const [x, z] of path) { const st = mesh(new THREE.CylinderGeometry(0.5, 0.53, 0.09, 40), vinyl(c.set('#d9c8b0').offsetHSL(0, 0, (rnd() - 0.5) * 0.06).getHex(), { roughness: 0.95, clearcoat: 0 }), s, [x, 0.02, z], [1.05 + rnd() * 0.2, 1, 0.68]); st.rotation.y = rnd() * 0.5; }
    // Herbe : brins instanciés, balancés par le vent dans le vertex shader
    const n = this.mobile ? 5200 : 15000, blade = new THREE.PlaneGeometry(0.035, 0.2, 1, 3); blade.translate(0, 0.1, 0); const bp = blade.attributes.position; for (let i = 0; i < bp.count; i++) { const y = bp.getY(i) / 0.2; bp.setX(i, bp.getX(i) * (1 - y * 0.85)); bp.setZ(i, y * y * 0.05); } blade.computeVertexNormals(); const bn = blade.attributes.normal; for (let i = 0; i < bn.count; i++) bn.setXYZ(i, 0, 1, 0.25);
    const gm = new THREE.MeshStandardMaterial({ roughness: 0.85, side: THREE.DoubleSide }); this.wind = { value: 0 };
    gm.onBeforeCompile = (sh) => { sh.uniforms.uT = this.wind; sh.vertexShader = 'uniform float uT;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      float hh = position.y * 5.0; vec3 ip = vec3(instanceMatrix[3]); transformed.x += sin(uT*1.6 + ip.x*1.7 + ip.z*1.1) * 0.045 * hh * hh; transformed.z += cos(uT*1.2 + ip.x) * 0.02 * hh;`); };
    const grass = new THREE.InstancedMesh(blade, gm, n); for (let i = 0; i < n; i++) { let x, z; do { x = (rnd() - 0.5) * 7; z = -1 + rnd() * 7; } while (path.some(([a, b]) => ((x - a) / 0.6) ** 2 + ((z - b) / 0.4) ** 2 < 1) || (Math.abs(x + 0.42) < 0.9 && z < -0.7));
      O.position.set(x, 0, z); O.rotation.set((rnd() - 0.5) * 0.5, rnd() * 6.3, (rnd() - 0.5) * 0.4); O.scale.set(1.1, 0.55 + rnd() * 0.75, 1); O.updateMatrix(); grass.setMatrixAt(i, O.matrix); grass.setColorAt(i, c.set('#6fd06a').offsetHSL((rnd() - 0.5) * 0.06, 0, (rnd() - 0.55) * 0.2)); }
    grass.receiveShadow = true; grass.frustumCulled = false; s.add(grass);
    // Hibiscus
    const bush = (x, z, k, col) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(k); s.add(g); const lm = [vinyl('#1b7a45', { roughness: 0.8 }), vinyl('#2a9a57', { roughness: 0.8 })];
      const leaf = new THREE.SphereGeometry(1, 10, 8); const inst = lm.map((mt) => { const im = new THREE.InstancedMesh(leaf, mt, 45); im.castShadow = im.receiveShadow = true; g.add(im); return im; }); for (let i = 0; i < 90; i++) { const a = rnd() * 6.3, e = Math.acos(1 - rnd() * 1.1), d = 0.5; O.position.set(Math.sin(e) * Math.cos(a) * d * 1.2, 0.35 + Math.cos(e) * d, Math.sin(e) * Math.sin(a) * d); O.scale.set(0.13, 0.17, 0.03); O.lookAt(O.position.clone().multiplyScalar(3)); O.rotateX(0.5); O.updateMatrix(); inst[i % 2].setMatrixAt(i >> 1, O.matrix); }
      mesh(ball(), vinyl('#14582f'), g, [0, 0.35, 0], [0.55, 0.46, 0.45]);
      for (let i = 0; i < 6; i++) { const a = 0.25 + i / 5 * 2.6, y = 0.42 + (i % 3) * 0.2, f = new THREE.Group(); f.position.set(Math.cos(a) * 0.6 * (1.1 - y * 0.35), y, Math.sin(a) * 0.52 * (1.1 - y * 0.3)); f.lookAt(f.position.x * 4, y + 0.6, f.position.z * 4); g.add(f);
        for (let j = 0; j < 5; j++) { const p = new THREE.Group(); p.rotation.z = j / 5 * 6.283; f.add(p); mesh(ball(), vinyl(col), p, [0, 0.085, 0.03], [0.062, 0.085, 0.02]).rotation.x = 0.4; } const st = mesh(new THREE.CapsuleGeometry(0.012, 0.13, 4, 8), vinyl('#ffd23f'), f, [0, 0, 0.09]); st.rotation.x = Math.PI / 2; } };
    bush(1.95, -0.55, 0.95, '#ff2e63'); bush(-2.0, 2.7, 0.62, '#ff8a3d'); bush(1.62, 2.5, 0.55, '#ff4f8b'); bake(s, s.children.filter((o) => !o.isGroup || !o.children.some((c) => c.isInstancedMesh)));
    // Bananier et cocotiers
    const frond = (par, len, wid, col, droop) => { const g = new THREE.PlaneGeometry(wid, len, 6, 16); g.translate(0, len / 2, 0); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) / len, x = p.getX(i) / wid * 2; p.setX(i, p.getX(i) * Math.pow(Math.sin(Math.PI * Math.min(1, 0.08 + y * 0.92)), 0.6)); p.setY(i, Math.sin(y * droop) / droop * len); p.setZ(i, (1 - Math.cos(y * droop)) / droop * len - Math.abs(x) * wid * 0.22); } g.computeVertexNormals(); return mesh(g, vinyl(col, { side: THREE.DoubleSide, roughness: 0.6 }), par); };
    this.sway = []; const ban = new THREE.Group(); ban.position.set(2.5, 0, 0.2); s.add(ban); mesh(new THREE.CylinderGeometry(0.11, 0.17, 1.5, 16), vinyl('#7aa845'), ban, [0, 0.75, 0]);
    for (let i = 0; i < 7; i++) { const p = new THREE.Group(); p.position.y = 1.45; p.rotation.set(0, i * 0.9, 0); ban.add(p); const f = frond(p, 1.7, 0.5, i % 2 ? '#2f9a4a' : '#46b45a', 1.7); f.rotation.x = 0.25; this.sway.push(p); }
    for (const [x, z, h, l] of [[-3.1, -6, 6.6, 0.1], [2.7, -7.5, 7.4, -0.12]]) { const t = new THREE.Group(); t.position.set(x, 0, z); s.add(t); const cu = new THREE.QuadraticBezierCurve3(V(), V(l * 6, h * 0.5, 0), V(l * 2, h, 0)); mesh(new THREE.TubeGeometry(cu, 24, 0.14, 12), vinyl('#7d5a45'), t);
      const top = new THREE.Group(); top.position.copy(cu.getPoint(1)); t.add(top); for (let i = 0; i < 10; i++) { const p = new THREE.Group(); p.rotation.y = i * 0.63; top.add(p); frond(p, 2.5, 0.5, i % 2 ? '#1d7a4f' : '#278f5a', 2.1).rotation.x = 0.7; } this.sway.push(top); for (let i = 0; i < 4; i++) mesh(ball(), vinyl('#6e4429'), top, [Math.sin(i * 1.6) * 0.2, -0.18, Math.cos(i * 1.6) * 0.2], 0.15); }
    // Le coq du voisin
    const k = this.coq = new THREE.Group(); s.add(k); k.scale.setScalar(0.62); const w = vinyl('#c8502a'), red = vinyl('#ea2f45'), y = vinyl('#ffb52e'); mesh(ball(), w, k, [0, 0.42, 0], [0.2, 0.22, 0.3]); this.coqH = new THREE.Group(); this.coqH.position.set(0, 0.6, 0.2); k.add(this.coqH);
    mesh(new THREE.CapsuleGeometry(0.1, 0.18, 6, 14), vinyl('#f0a03a'), this.coqH, [0, 0.1, 0]); mesh(new THREE.ConeGeometry(0.045, 0.13, 12), y, this.coqH, [0, 0.2, 0.14]).rotation.x = 1.6; for (let i = 0; i < 3; i++) mesh(ball(), red, this.coqH, [0, 0.33 - i * 0.015, 0.06 - i * 0.07], [0.025, 0.065, 0.05]); mesh(ball(), red, this.coqH, [0, 0.1, 0.12], [0.03, 0.06, 0.03]);
    for (const a of [-1, 1]) { mesh(ball(), vinyl('#fff'), this.coqH, [a * 0.075, 0.23, 0.06], 0.035); mesh(ball(), vinyl('#111'), this.coqH, [a * 0.1, 0.23, 0.075], 0.018); mesh(ball(), vinyl('#a63c1c'), k, [a * 0.19, 0.44, -0.03], [0.05, 0.13, 0.2]); mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.24, 8), y, k, [a * 0.08, 0.12, 0]); mesh(ball(), y, k, [a * 0.08, 0.02, 0.04], [0.045, 0.02, 0.08]); }
    ['#0d7d6c', '#1c4f9c', '#0d7d6c', '#7a2fa0'].forEach((col, i) => { const t = mesh(new THREE.TorusGeometry(0.24, 0.035, 8, 18, 2), vinyl(col), k, [(i - 1.5) * 0.05, 0.46, -0.42]); t.rotation.set(0, Math.PI / 2, 0.5 + i * 0.12); });
    this.coq.position.set(1.15, 0, 1.75); this.coqGo = V(1.15, 0, 1.75);
  }
  effects() {
    const N = 180, g = new THREE.PlaneGeometry(0.07, 0.11); this.conf = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.5 }), N); this.conf.frustumCulled = false; this.conf.castShadow = false;
    const c = new THREE.Color(); this.cp = Array.from({ length: N }, (_, i) => { this.conf.setColorAt(i, c.set(['#ff3d5a', '#ffd23f', '#12c2b2', '#ff8a3d', '#fff6e0'][i % 5])); return { p: V(0, -9, 0), v: V(), r: V(), life: 0 }; }); this.scene.add(this.conf); this.ci = 0;
    const F = 26, fp = this.ff = Array.from({ length: F }, () => ({ a: Math.random() * 9, x: (Math.random() - 0.5) * 5, y: 0.4 + Math.random() * 2.6, z: -0.8 + Math.random() * 4 })); this.fg = new THREE.BufferGeometry(); this.fg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(F * 3), 3));
    const dot = canvasTexture(64, 64, (x) => { const l = x.createRadialGradient(32, 32, 0, 32, 32, 32); l.addColorStop(0, '#fff'); l.addColorStop(0.25, '#ffef9a'); l.addColorStop(1, 'rgba(255,220,80,0)'); x.fillStyle = l; x.fillRect(0, 0, 64, 64); });
    const pts = new THREE.Points(this.fg, new THREE.PointsMaterial({ map: dot, size: 0.13, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: '#e8ff8a' })); pts.frustumCulled = false; this.scene.add(pts);
    this.puffM = new THREE.MeshStandardMaterial({ color: '#fff3dc', roughness: 1, transparent: true, opacity: 0.9 }); const st = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283, r = i % 2 ? 0.07 : 0.16; st[i ? 'lineTo' : 'moveTo'](Math.sin(a) * r, Math.cos(a) * r); } this.starG = new THREE.ExtrudeGeometry(st, { depth: 0.04, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2 }); this.starM = vinyl('#ffd23f', { emissive: '#ffb000', emissiveIntensity: 0.7 });
  }
  confetti(at, n = 90) { for (let i = 0; i < n; i++) { const o = this.cp[this.ci++ % this.cp.length]; o.p.copy(at); o.v.set((Math.random() - 0.5) * 5, 3.5 + Math.random() * 4, (Math.random() - 0.2) * 3.4); o.r.set(Math.random() * 6, Math.random() * 6, Math.random() * 6); o.life = 3.2; } }
  burst(at, kind = 'star', n = 8) { for (let i = 0; i < n; i++) { const a = i / n * 6.283, o = mesh(kind === 'star' ? this.starG : ball(), kind === 'star' ? this.starM : this.puffM, this.scene, at.toArray()); o.castShadow = false; this.parts.push({ o, kind, v: kind === 'star' ? V(Math.cos(a) * 3, Math.sin(a) * 3, 1.5) : V(Math.cos(a) * 1.3, 0.5, Math.sin(a) * 0.9), t: 0, d: kind === 'star' ? 0.65 : 0.55 }); } }
  addName(n) { this.names.unshift(n); this.names.length = Math.min(this.names.length, 5); this.signTex.redraw(); this.signPop = 1; }
  kick(v) { this.shake = Math.max(this.shake, v); }
  project(p) { const v = p.clone().project(this.cam); return { x: (v.x + 1) * 50, y: (1 - v.y) * 50 }; }
  update(dt) {
    const t = this.t += dt; this.wind.value = t; this.adapt(dt);
    this.door = damp(this.door, this.doorTo, 7, dt); this.hinge.rotation.y = -this.door * 1.75; this.inside.intensity = this.door * 22;
    this.sway.forEach((o, i) => { o.rotation.z = Math.sin(t * 0.9 + i) * 0.035; });
    this.bulbs.forEach((b, i) => b.material.color.copy(b.userData.c).multiplyScalar(this.party > 0.1 ? 0.5 + 0.9 * (Math.sin(t * 12 + i * 2) > 0) : 0.8 + 0.2 * Math.sin(t * 2 + i)));
    this.party = Math.max(0, this.party - dt * 0.4); this.signPop = Math.max(0, (this.signPop ?? 0) - dt * 0.6); this.sign.scale.setScalar(1 + Math.sin(this.signPop * 14) * this.signPop * 0.16); this.sign.rotation.z = Math.sin(t * 1.1) * 0.012;
    this.key.color.set('#ffe0b3').lerp(new THREE.Color('#ff5a3c'), this.rage * 0.75); this.hemi.color.set('#8fa4ff').lerp(new THREE.Color('#ff4a6a'), this.rage * 0.7); this.porch.intensity = 9 + Math.sin(t * 17) * 0.4;
    // Coq
    const k = this.coq, d = V().subVectors(this.coqGo, k.position); if (d.length() > 0.06) { k.position.addScaledVector(d.normalize(), dt * 0.42); k.rotation.y = damp(k.rotation.y, Math.atan2(d.x, d.z), 6, dt); k.position.y = Math.abs(Math.sin(t * 9)) * 0.035; this.coqH.position.z = 0.2 + Math.sin(t * 18) * 0.035; this.coqH.rotation.x = 0; } else { this.coqH.rotation.x = Math.max(0, Math.sin(t * 3.1)) ** 6 * 1.25; if (Math.random() < dt * 0.2) this.coqGo.set(0.75 + Math.random() * 0.75, 0, 1.25 + Math.random() * 1.1); }
    // Particules
    const O = this._o ??= new THREE.Object3D(); this.cp.forEach((o, i) => { if (o.life > 0) { o.life -= dt; o.v.y -= 6 * dt; o.v.multiplyScalar(1 - 1.5 * dt); o.p.addScaledVector(o.v, dt); if (o.p.y < 0.03) { o.p.y = 0.03; o.v.set(0, 0, 0); } else { o.r.x += 8 * dt; o.r.y += 6 * dt; } if (o.life <= 0) o.p.y = -9; } O.position.copy(o.p); O.rotation.set(o.r.x, o.r.y, o.r.z); O.updateMatrix(); this.conf.setMatrixAt(i, O.matrix); }); this.conf.instanceMatrix.needsUpdate = true;
    this.parts = this.parts.filter((p) => { p.t += dt; const u = p.t / p.d; if (u >= 1) { this.scene.remove(p.o); return false; } p.o.position.addScaledVector(p.v, dt); p.v.multiplyScalar(1 - 3 * dt); p.o.scale.setScalar(p.kind === 'star' ? Math.sin(Math.PI * Math.min(1, u * 0.9 + 0.1)) * 1.1 : 0.17 * (1 - u) * (0.5 + u * 2)); p.o.rotation.z += 7 * dt; return true; });
    const f = this.fg.attributes.position; this.ff.forEach((o, i) => f.setXYZ(i, o.x + Math.sin(t * 0.5 + o.a) * 0.5, o.y + Math.sin(t * 0.8 + o.a * 2) * 0.3, o.z + Math.cos(t * 0.4 + o.a) * 0.4)); f.needsUpdate = true;
    // Caméra : léger flottement, avancée sur les moments forts
    this.shake = Math.max(0, this.shake - dt * 1.6); this._z = damp(this._z ?? 0, this.zoom, 3, dt); this._f = damp(this._f ?? 0, this.focus, 3, dt); const h = this.shake * 0.13;
    this.cam.position.set(Math.sin(t * 0.23) * 0.2 + this._f * 0.35 + Math.sin(t * 71) * h, 2.75 + Math.sin(t * 0.31) * 0.05 + Math.sin(t * 83) * h, 11.5 - this._z * 1.1); this.cam.lookAt(this._f * 0.35, 2.36 - this._z * 0.05, 0);
  }
  render(dt) { this.comp.render(dt); }
}
