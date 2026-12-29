// ҚиялLab 3D жиынтығы: кейіпкерлер (2D дизайндағы түс, пропорция, бет-әлпет), заттар, мәтін, субтитр. 1 бірлік = 2D жиынтықтың 100 бірлігі.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import { TTFLoader } from 'three/addons/loaders/TTFLoader.js';
import { Font } from 'three/addons/loaders/FontLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { T };
export const W = 1080, H = 1920, FONT = 'QL';
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k;
export const ease = k => { k = clamp(k); return k * k * (3 - 2 * k); }, seg = (t, a, b) => ease((t - a) / (b - a));
export const out = k => 1 - (1 - clamp(k)) ** 3;
export const pop = (t, t0, d = .4) => { const x = clamp((t - t0) / d); return x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; };
export const v3 = a => new T.Vector3(...a), mixA = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
export const rnd = s => { const x = Math.sin(s * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const mc = {};
export const M = (c, o = {}) => { const k = c + JSON.stringify(o); return mc[k] ??= new T.MeshStandardMaterial({ color: c, roughness: .62, ...o }); };
export function mesh(g, m, p = [0, 0, 0], r = [0, 0, 0], sh = true) { const o = new T.Mesh(g, typeof m == 'object' && m.isMaterial ? m : M(m)); o.position.set(...p); o.rotation.set(...r); o.castShadow = sh; o.receiveShadow = true; return o; }
export const box = (w, h, d, m, p, r = .06, rot) => mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), m, p, rot);
export const cyl = (r0, r1, h, m, p, rot, n = 28) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, p, rot);
export const ball = (r, m, p, s) => { const o = mesh(new T.SphereGeometry(r, 40, 28), m, p); if (s) o.scale.set(...s); return o; };
export const plane = (w, h, m, p, r) => mesh(new T.PlaneGeometry(w, h), m, p, r, false);
export const grp = (...c) => { const g = new T.Group(); c.flat(9).forEach(o => o && g.add(o)); return g; };
export function canvasTex(w, h, draw, o = {}) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; if (o.rep) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...o.rep); } return t; }
export const texM = (t, o = {}) => new T.MeshStandardMaterial({ map: t, roughness: .75, ...o });
let font; export async function loadFont() { font = new Font(await new TTFLoader().loadAsync('/Montserrat-Black.ttf')); const f = new FontFace(FONT, 'url(/Montserrat-Black.ttf)'); await f.load(); document.fonts.add(f); }
export function text3(s, size, col, depth = .3, side) { const g = new TextGeometry(s, { font, size, depth, curveSegments: 8, bevelEnabled: true, bevelThickness: size * .05, bevelSize: size * .035, bevelSegments: 3 }); g.computeBoundingBox(); const b = g.boundingBox; g.translate(-(b.min.x + b.max.x) / 2, -(b.min.y + b.max.y) / 2, -depth / 2); const o = mesh(g, M(col, { roughness: .35 })); o.material = [M(col, { roughness: .35 }), M(side ?? 0x2b2b2b, { roughness: .5 })]; return o; }
// ---------------------------------------------------------------- бет
const OUT = '#2B2B2B', fc = {};
export function faceTex(face, lv, look = [0, 0], blink = false, bold = false) {
  lv = Math.round(clamp(lv) * 4); look = look.map(v => Math.round(v * 4) / 4); const key = [face, lv, look, blink, bold].join('|'); if (fc[key]) return fc[key];
  return fc[key] = canvasTex(768, 768, c => {
    const U = 768 / 2.5; c.translate(384, 384); c.scale(U, U); c.lineCap = c.lineJoin = 'round';   // y төмен қарай
    const ell = (x, y, a, b, f, w, s = OUT) => { c.beginPath(); c.ellipse(x, y, a, b, 0, 0, 7); if (f) { c.fillStyle = f; c.fill(); } if (w) { c.lineWidth = w; c.strokeStyle = s; c.stroke(); } };
    const ln = (p, w = .06, s = OUT) => { c.beginPath(); p.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.lineWidth = w; c.strokeStyle = s; c.stroke(); };
    const arc = (x, y, a, b, q, e, w = .06) => { c.beginPath(); c.ellipse(x, y, a, b, 0, q, e); c.lineWidth = w; c.strokeStyle = OUT; c.stroke(); };
    const happy = face == 'happy', big = ['surprised', 'scared', 'shock'].includes(face), P = Math.PI;
    if (!bold) for (const s of [-1, 1]) ell(s * .72, .36, happy ? .2 : .17, happy ? .12 : .085, happy ? '#F29C9C' : '#F6B49E');
    const eye = (x, lid) => {
      const a = big ? .25 : .215, b = big ? .235 : .175; ell(x, -.03, a, b, '#fff', .05);
      c.save(); c.beginPath(); c.ellipse(x, -.03, a - .02, b - .02, 0, 0, 7); c.clip(); const r = big ? (face == 'shock' ? .07 : .1) : .125, ix = x + look[0] * .1, iy = -.02 + look[1] * .08; ell(ix, iy, r, r, '#6B3D1E'); ell(ix, iy, r * .55, r * .55, '#1c1210'); ell(ix + r * .35, iy - r * .4, r * .28, r * .28, '#fff');
      if (lid) { c.fillStyle = bold ? '#fff' : '#EDB88B'; c.fillRect(x - .4, -.4, .8, .4 + lid - .06); } c.restore(); if (lid) ln([[x - a, lid - .06], [x + a, lid - .06]], .075);
    };
    for (const x of [-.4, .4]) { const s = Math.sign(x);
      if (happy) arc(x, .02, .16, .15, P * 1.1, P * 1.9, .07); else if (face == 'sleep' || blink) arc(x, -.08, .17, .12, P * .12, P * .88, .065); else eye(x, face == 'cool' ? .012 : face == 'angry' ? -.03 : 0);
      const br = { cool: [[-.21, -.27], [.21, -.33 + (s < 0 ? .02 : -.02)]], sad: [[-.2, -.32 + s * .09], [.2, -.32 - s * -.0 + (s > 0 ? .09 : -.12)]], scared: [[-.2, -.43 - s * .06], [.2, -.43 + s * .06]], angry: [[-.21, -.3 + s * .09], [.21, -.3 - s * .09]], think: [[-.2, -.31], [.2, s < 0 ? -.35 : -.45]] }[face] ?? [[-.2, big ? -.45 : -.33], [.2, big ? -.45 : -.34]];
      if (!bold || !['smile'].includes(face)) ln(br.map(([a, b]) => [x + a, b]), .085, '#3B241A');
    }
    if (!bold) { ln([[.05, .1], [.1, .24], [.0, .27]], .035, '#C98E63'); }
    const my = .56;
    if (lv > 0 && face != 'sleep') { const o = .05 + lv * .055, w = big ? .17 : .25; c.save(); c.beginPath(); c.ellipse(.0, my, w, o + .05, 0, 0, 7); c.fillStyle = '#8E2430'; c.fill(); c.clip(); c.fillStyle = '#fff'; c.fillRect(-.3, my - o - .1, .6, .1); ell(0, my + o + .06, .17, .09, '#E8707A'); c.restore(); ell(0, my, w, o + .05, null, .05); }
    else if (happy) { c.beginPath(); c.ellipse(0, .4, .36, .34, 0, 0, P); c.closePath(); c.fillStyle = '#B3303C'; c.fill(); c.save(); c.clip(); c.fillStyle = '#fff'; c.fillRect(-.4, .4, .8, .08); ell(0, .76, .2, .12, '#F07F86'); c.restore(); c.beginPath(); c.ellipse(0, .4, .36, .34, 0, 0, P); c.closePath(); c.lineWidth = .055; c.strokeStyle = OUT; c.stroke(); }
    else if (face == 'cool') { c.beginPath(); c.moveTo(-.25, my - .02); c.quadraticCurveTo(.08, my + .13, .3, my - .1); c.lineWidth = .06; c.strokeStyle = OUT; c.stroke(); }
    else if (big) ell(0, my + .02, .1, face == 'surprised' ? .13 : .17, '#8E2430', .055);
    else if (face == 'sad') arc(0, my + .16, .2, .17, P * 1.15, P * 1.85); else if (face == 'think') ln([[-.12, my + .02], [.18, my - .03]]); else if (face == 'angry') ln([[-.2, my + .04], [.2, my + .04]], .065); else arc(0, my - .14, .27, .19, P * .12, P * .88);
  });
}
// алдынан проекцияланатын жапсырма: беті қисық денеге жатады
export function decal(geo, half, cx = 0, cy = 0, k = 1.012) { const g = geo.clone(), p = g.attributes.position, n = g.attributes.normal, u = g.attributes.uv; for (let i = 0; i < p.count; i++) { const f = n.getZ(i) > -.02; u.setXY(i, f ? (p.getX(i) - cx) / half / 2 + .5 : 0, f ? (p.getY(i) - cy) / half / 2 + .5 : 0); } const m = new T.Mesh(g, new T.MeshStandardMaterial({ transparent: true, alphaTest: .02, roughness: .6, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 })); m.scale.setScalar(k); m.receiveShadow = true; return m; }
// ---------------------------------------------------------------- адам
const UP = new T.Vector3(0, 1, 0), L1 = 1.36, L2 = 1.36;
const POSE = { down: [1.16, 2.62, .12], hips: [.86, 3.5, .3], up: [1.7, 7.55, .3], think: [.3, 5.55, 1.25], scared: [.3, 5.35, 1.15], point: [.9, 5.3, 2.75], side: [3.5, 5.6, .5], shrug: [1.95, 4.5, 1.0], desk: [.62, 4.05, 1.7], write: [.35, 4.05, 1.75], raise: [1.75, 7.4, .9], arm: [.95, 4.15, 1.75], hold: [.7, 4.6, 1.8], flop: [1.9, 6.6, -.5], run1: [.95, 4.3, 1.5], run2: [1.2, 3.6, -1.5] };
export class Person {
  constructor(o = {}) {
    this.o = o = { shirt: 0x098E95, pants: 0x2A3B57, skin: 0xF6C59A, shoes: 0xffffff, hair: 0x46322a, cap: false, ...o }; const g = this.g = new T.Group(), sk = M(o.skin, { roughness: .55 }), sh = M(o.shirt), pa = M(o.pants);
    this.body = new T.Group(); g.add(this.body); this.up = new T.Group(); this.up.position.y = 3.2; this.body.add(this.up); const U = grp(); U.position.y = -3.2; this.up.add(U); this.U = U;
    const prof = o.dress ? [[0, 1.3], [1.08, 1.3], [1.1, 1.38], [.74, 4.5], [.8, 5.0], [.78, 5.3], [.6, 5.6], [.3, 5.8], [0, 5.84]] : [[0, 3.12], [.66, 3.12], [.71, 3.2], [.69, 4.4], [.75, 4.95], [.76, 5.25], [.6, 5.58], [.3, 5.8], [0, 5.84]];
    const pr = new T.SplineCurve(prof.slice(1).map(p => new T.Vector2(...p))).getPoints(40); const tg = new T.LatheGeometry([new T.Vector2(...prof[0]), ...pr], 48); tg.scale(1, 1, .74); tg.computeVertexNormals(); U.add(mesh(tg, sh));
    U.add(mesh(new T.TorusGeometry(.31, .045, 10, 32), M(new T.Color(o.shirt).multiplyScalar(.7).getHex()), [0, 5.78, .02], [Math.PI / 2, 0, 0]));
    if (o.orn || o.cross) { const d = decal(tg, .5, 0, o.cross ? 4.9 : 4.85, 1.0); d.scale.set(1.012, 1, 1.02); d.material.map = canvasTex(256, 256, c => { c.lineCap = 'round'; if (o.cross) { c.fillStyle = '#D93A3A'; c.fillRect(108, 60, 40, 130); c.fillRect(63, 105, 130, 40); return; } c.strokeStyle = '#FEBE14'; c.lineWidth = 19; for (const s of [-1, 1]) { c.beginPath(); c.arc(128 + s * 38, 118, 38, Math.PI * (s < 0 ? .85 : 1), Math.PI * (s < 0 ? 2 : 2.15)); c.stroke(); } c.beginPath(); c.moveTo(128, 118); c.lineTo(128, 200); c.stroke(); }); U.add(d); }
    if (o.tie) { const s = new T.Shape(); [[0, 0], [.12, -.14], [.17, -1.5], [0, -1.75], [-.17, -1.5], [-.12, -.14]].forEach((p, i) => i ? s.lineTo(...p) : s.moveTo(...p)); U.add(mesh(new T.ExtrudeGeometry(s, { depth: .05, bevelSize: .02, bevelThickness: .02 }), 0x28283c, [0, 5.6, .575], [.0, 0, 0])); }
    if (!o.dress) { const p = mesh(new T.SphereGeometry(.67, 32, 20), pa, [0, 3.12, 0]); p.scale.set(1, .5, .74); this.body.add(p); }
    // қол
    const cap = (r, l) => { const c = new T.CapsuleGeometry(r, l, 8, 20); return c; };
    this.arm = {}; for (const s of [-1, 1]) { const a = { u: mesh(cap(.155, L1), o.long ? sh : sk), f: mesh(cap(.145, L2), o.long ? sh : sk), h: grp(ball(.225, sk, [0, 0, 0], [1, 1.1, .85]), ball(.085, sk, [-s * .15, .02, .13])), s: mesh(new T.CylinderGeometry(.27, .315, .85, 28), sh), b: ball(.285, sh) }; Object.values(a).forEach(m => U.add(m)); this.arm[s] = a; }
    // аяқ
    this.leg = {}; for (const s of [-1, 1]) { const m = o.dress ? sk : pa, r = o.dress ? .16 : .285, h = grp(), k = grp(); h.position.set(s * .33, 3.05, 0); h.add(mesh(cap(r, 1.3), m, [0, -.7, 0])); k.position.y = -1.4; k.add(mesh(cap(r * .95, 1.15), m, [0, -.6, 0])); const f = grp(box(.58, .34, .98, o.shoes, [0, 0, .16], .15), box(.6, .1, 1.0, o.dress ? 0x2a2222 : 0xd9dde2, [0, -.14, .16], .05)); f.position.y = -1.46; k.add(f); h.add(k); this.body.add(h); this.leg[s] = { h, k, f }; }
    // бас
    const h = this.head = grp(); h.position.y = 5.72; U.add(h); const HG = new T.SphereGeometry(1.12, 56, 40); const hh = this.hh = grp(); hh.position.y = 1.16; h.add(hh); hh.add(mesh(HG, sk)); this.face = decal(HG, 1.25); hh.add(this.face); for (const s of [-1, 1]) hh.add(ball(.23, sk, [s * 1.12, -.12, -.02], [.55, 1, .85]), ball(.13, 0xE3A277, [s * 1.2, -.12, .05], [.5, 1, .7]));
    const ha = M(o.hair, { roughness: .8 }), part = (r, a, b, c, d, m = ha) => mesh(new T.SphereGeometry(r, 48, 24, a, b, c, d), new T.MeshStandardMaterial({ color: m.color, roughness: m.roughness, side: T.DoubleSide }));
    if (o.cap) { const Y = M(0xFEBE14, { roughness: .5 }); hh.add(part(1.165, Math.PI * .98, Math.PI * 1.04, .9, 1.35)); const fr = part(1.15, .15, 1.0, .9, .42); hh.add(fr);
      const c = grp(); const dome = mesh(new T.SphereGeometry(1.2, 56, 28, 0, Math.PI * 2, 0, Math.PI * .5), new T.MeshStandardMaterial({ color: 0xFEBE14, roughness: .5, side: T.DoubleSide })); dome.scale.set(1.0, .98, 1.02); c.add(dome, mesh(new T.TorusGeometry(1.2, .035, 8, 56), 0xEC9E00, [0, 0, 0], [Math.PI / 2, 0, 0]), ball(.1, Y, [0, 1.2, 0], [1, .7, 1])); for (const r of [0, Math.PI / 3, -Math.PI / 3]) c.add(mesh(new T.TorusGeometry(1.2, .014, 6, 40, Math.PI), 0xEC9E00, [0, 0, 0], [0, r, 0]));
      const bs = new T.Shape(); bs.absellipse(0, 0, .98, 1.02, 0, Math.PI, false); const bg = new T.ExtrudeGeometry(bs, { depth: .05, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, curveSegments: 32 }); { const p = bg.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) + .2 * p.getX(i) ** 2 + .06 * p.getY(i)); bg.computeVertexNormals(); } const br = grp(mesh(bg, 0xF5AE0A, [0, .02, .92], [Math.PI / 2, 0, 0])); br.rotation.y = .72; c.add(br); c.position.y = .42; c.rotation.x = -.06; hh.add(c); this.cap = c; }
    else if (!o.bald) { hh.add(part(1.2, 0, Math.PI * 2, 0, 1.12), part(1.19, Math.PI * .97, Math.PI * 1.06, .9, 1.35)); if (o.long2) { const b = mesh(cap(.95, .7), ha, [0, -.5, -.42]); b.scale.set(1.28, 1, .72); hh.add(b); for (const s of [-1, 1]) hh.add(mesh(cap(.24, .9), ha, [s * 1.12, -.55, .12])); } }
    if (o.glasses) { for (const s of [-1, 1]) hh.add(mesh(new T.TorusGeometry(.3, .04, 10, 36), 0x22222a, [s * .4, .02, 1.1], [0, s * .22, 0])); hh.add(box(.24, .06, .06, 0x22222a, [0, .04, 1.17], .02)); }
    this.look = [0, 0];
  }
  tgt(a, s) { if (Array.isArray(a) && typeof a[0] == 'string') return mixA(this.tgt(a[0], s), this.tgt(a[1], s), a[2]); if (Array.isArray(a)) return a; const p = POSE[a]; return [p[0] * s, p[1], p[2]]; }
  // p: x,y,z,ry,face,talk,L,R (қол қалпы), sit, walk(фаза), amp, lean, roll, tilt, yaw, pitch, squash, blink, look, knee
  set(p = {}, t = 0) {
    const { x = 0, y = 0, z = 0, ry = 0, face = this.o.face ?? 'smile', talk = 0, sit = 0, walk = null, amp = .7, lean = 0, roll = 0, tilt = 0, yaw = 0, pitch = 0, squash = 0, look = [0, 0], breathe = 1, fall = 0 } = p, g = this.g, sd = this.o.seed ?? 0;
    g.visible = true; g.position.set(x, y, z); g.rotation.set(-fall * Math.PI / 2, ry, 0, 'YXZ'); g.scale.set(1 + squash * .5, 1 - squash, 1 + squash * .5); g.scale.multiplyScalar(p.s ?? this.o.s ?? 1);
    const br = Math.sin(t * 2.6 + sd) * .02 * breathe, w = walk; this.body.position.y = -1.42 * sit + (w != null ? Math.abs(Math.sin(w)) * .16 * amp : 0) + (p.crouch ? -p.crouch : 0); this.up.rotation.set(lean, 0, roll); this.up.scale.set(1, 1 + br, 1);
    for (const s of [-1, 1]) { const l = this.leg[s], q = w != null ? Math.sin(w) * s : 0, c = w != null ? Math.max(0, Math.cos(w) * s) : 0; const cr = p.crouch ? Math.acos(clamp(1 - p.crouch / 2.8)) : 0; let th = -q * amp, kn = c * amp * 1.4; th -= cr; kn += 2 * cr; if (p.kick != null && s == 1) { th = lerp(.9, -1.25, p.kick); kn = lerp(1.5, .05, p.kick); } l.h.rotation.set(lerp(th, -Math.PI / 2, sit), 0, (p.spread ?? .02) * s); l.k.rotation.x = lerp(kn, Math.PI / 2, sit); l.f.rotation.x = -(l.h.rotation.x + l.k.rotation.x) * (p.kick != null && s == 1 ? .2 : w != null ? .5 : 1); }
    for (const s of [-1, 1]) { let a = p[s < 0 ? 'L' : 'R'] ?? 'down'; if (w != null && a == 'down') a = [s * 1.12, 3.0, Math.sin(w) * s * 1.1 * amp + .15]; const S = new T.Vector3(s * .7, 5.2, 0), E = v3(this.tgt(a, s)), d0 = E.clone().sub(S); let d = clamp(d0.length(), .5, L1 + L2 - .02); const dir = d0.normalize(); E.copy(S).addScaledVector(dir, d); const pole = new T.Vector3(s * .8, -.75, -.55); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); const ca = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), K = S.clone().addScaledVector(dir, L1 * ca).addScaledVector(pole, L1 * Math.sqrt(Math.max(0, 1 - ca * ca))); const m = this.arm[s], put = (o, A, B, k = .5) => { const D = B.clone().sub(A); o.position.copy(A).addScaledVector(D, k); o.quaternion.setFromUnitVectors(UP, D.normalize()); }; put(m.u, S, K); put(m.f, K, E); put(m.s, K, S, 1 - .3); m.b.position.copy(S); m.h.position.copy(E); m.h.quaternion.copy(m.f.quaternion); m.hand = E; }
    this.head.rotation.set(pitch + Math.sin(t * 1.7 + sd) * .012, yaw, tilt + Math.sin(t * 1.3 + sd) * .012 - roll * .5, 'YXZ');
    const bl = p.blink ?? ((t + sd * 1.7) % 3.4 < .12); this.face.material.map = faceTex(face, talk > .22 ? talk : 0, look, bl); return this;
  }
}
export const CAST = {
  aibek: { cap: true, orn: true, face: 'cool', seed: 0 }, dauren: { shirt: 0xF08228, hair: 0x5a3c28, seed: 1 }, erlanR: { shirt: 0xC8282E, pants: 0x25252b, hair: 0x1c1a1e, seed: 2, face: 'cool' },
  erlanF: { shirt: 0xF08228, hair: 0x5a3c28, seed: 2 }, kom: { shirt: 0xF5F5F5, tie: true, glasses: true, hair: 0x19191e, seed: 3, face: 'think', s: 1.12 }, kom2: { shirt: 0xF5F5F5, tie: true, glasses: true, hair: 0x5b5b60, seed: 4, face: 'think', s: 1.08 },
  boy: { shirt: 0x7850B4, hair: 0x28211f, seed: 5 }, girl: { shirt: 0x4682DC, dress: true, long2: true, hair: 0x3c2319, shoes: 0x3a3030, seed: 6 }, gulnar: { shirt: 0xFAFAFA, dress: true, cross: true, long: true, long2: true, hair: 0x2a1c18, shoes: 0x3a3030, seed: 7, s: 1.06 },
  boyY: { shirt: 0xF0C832, hair: 0x28211f, seed: 8 }, boyP: { shirt: 0xEB6EA0, hair: 0x3a2a20, seed: 9 }, keeper: { shirt: 0x3FBF5A, hair: 0x4a3526, seed: 10 }, foe: { shirt: 0xE04848, hair: 0x221d1d, seed: 11 },
};
export const who = (n, scene) => { const p = new Person(CAST[n]); scene?.add(p.g); return p; };
// ---------------------------------------------------------------- заттар
export function soccer(r = 1) {   // Айбек-доп: көзі мен аузы ғана, кепкасыз
  const ph = (1 + 5 ** .5) / 2, pen = [], hex = []; for (const a of [-1, 1]) for (const b of [-ph, ph]) pen.push([0, a, b], [a, b, 0], [b, 0, a]); for (const a of [-1, 1]) for (const b of [-1, 1]) { for (const c of [-1, 1]) hex.push([a, b, c]); hex.push([a / ph, 0, b * ph], [b * ph, a / ph, 0], [0, b * ph, a / ph]); }
  const nn = a => { const l = Math.hypot(...a); return a.map(v => v / l); }, F = [...pen.map(p => [...nn(p), 1]), ...hex.map(p => [...nn(p), 0])];
  const tx = canvasTex(1024, 512, (c, w, h) => { const im = c.createImageData(w, h); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const f = i / w * Math.PI * 2, q = j / h * Math.PI, x = -Math.cos(f) * Math.sin(q), y = Math.cos(q), z = Math.sin(f) * Math.sin(q); let a = -9, b = -9, pp = 0; for (const [u, v, k, p] of F) { const d = u * x + v * y + k * z - (p ? .03 : 0); if (d > a) { b = a; a = d; pp = p; } else if (d > b) b = d; } const s = clamp((a - b) / .016), v = pp ? 38 : 246, o = (j * w + i) * 4; im.data[o] = im.data[o + 1] = lerp(90, v, s); im.data[o + 2] = lerp(96, v + 3, s); im.data[o + 3] = 255; } c.putImageData(im, 0, 0); });
  const G = new T.SphereGeometry(r, 56, 40), skin = mesh(G, texM(tx, { roughness: .4 })), spin = grp(skin), g = grp(spin), fg = decal(G, r * 1.12, 0, 0, 1.015); { const q = new T.Quaternion().setFromUnitVectors(new T.Vector3(1, 1, 1).normalize(), new T.Vector3(0, 0, 1)), p = new T.Vector3(0, 1, ph).normalize().applyQuaternion(q); skin.quaternion.setFromAxisAngle(new T.Vector3(0, 0, 1), Math.PI / 2 - Math.atan2(p.y, p.x)).multiply(q); } const hold = grp(fg); g.add(hold); return { g, spin, hold, set(face, talk = 0, look = [0, 0], t = 0) { fg.material.map = faceTex(face, talk > .22 ? talk : 0, look, t % 3 < .1, true); } };
}
export function syringe(s = 1) { const g = grp(cyl(.16, .16, 1.1, new T.MeshStandardMaterial({ color: 0xd6eefc, transparent: true, opacity: .55, roughness: .15 }), [0, .85, 0]), cyl(.13, .13, .6, 0x53B7F0, [0, .62, 0]), cyl(.025, .012, .5, M(0xcfd6dd, { metalness: .8, roughness: .3 }), [0, .06, 0]), cyl(.27, .27, .06, 0xffffff, [0, 1.42, 0]), cyl(.05, .05, .7, 0xffffff, [0, 1.75, 0]), cyl(.2, .2, .07, 0xffffff, [0, 2.1, 0])); g.scale.setScalar(s); return grp(g); }
export function camera3() { const g = grp(box(1.3, .8, .8, 0x2b2d36, [0, 0, 0], .1), cyl(.32, .36, .55, 0x17181d, [0, 0, .62], [Math.PI / 2, 0, 0]), mesh(new T.SphereGeometry(.26, 24, 16), M(0x4aa3e0, { roughness: .1, metalness: .3 }), [0, 0, .82]), ball(.08, new T.MeshStandardMaterial({ color: 0xff2020, emissive: 0xff2020, emissiveIntensity: 1.5 }), [.45, .3, .42])); return g; }
export function confetti(n, scene) { const cols = [0xFEBE14, 0xE04848, 0x3B8EEA, 0x3FBF5A, 0xEB6EA0], im = new T.InstancedMesh(new T.PlaneGeometry(.2, .3), new T.MeshStandardMaterial({ side: T.DoubleSide, roughness: .7 }), n), d = new T.Object3D(); for (let i = 0; i < n; i++) im.setColorAt(i, new T.Color(cols[i % 5])); im.frustumCulled = false; scene.add(im); return { im, set(u, p, w = 8, up = 9) { im.visible = u > 0 && u < 6; if (!im.visible) return; for (let i = 0; i < n; i++) { const a = rnd(i) * 6.28, q = rnd(i + 99), k = 1 - Math.exp(-u * 2.2); d.position.set(p[0] + Math.cos(a) * w * q * k, p[1] + (up * (.4 + rnd(i + 7))) * k - 1.7 * u * (1 + rnd(i + 3)), p[2] + Math.sin(a) * w * q * k); d.rotation.set(u * 5 * rnd(i + 1) + i, u * 6 * rnd(i + 2), i); d.updateMatrix(); im.setMatrixAt(i, d.matrix); } im.instanceMatrix.needsUpdate = true; } }; }
export function puff(n, scene, col = 0xffffff) { const m = new T.MeshStandardMaterial({ color: col, transparent: true, roughness: 1 }), o = [...Array(n)].map((_, i) => { const b = ball(1, m); b.castShadow = false; scene.add(b); return b; }); return (u, p, s = 1) => o.forEach((b, i) => { b.visible = u > 0 && u < .8; const a = i / n * 6.28, k = out(u / .8); b.position.set(p[0] + Math.cos(a) * 2.2 * s * k, p[1] + (rnd(i) - .3) * 3 * s * k, p[2] + Math.sin(a) * 1.4 * s * k); b.scale.setScalar(Math.max(.01, s * (.95 + rnd(i + 5) * .4) * (1 - k))); m.opacity = 1; }); }
// ---------------------------------------------------------------- жарық
let env; export function world(ren, { bg = 0xdfeaf2, key = [6, 14, 10], keyI = 1.65, hemi = [0xffffff, 0xb9a58c, .95], size = 13, fog, at = [0, 3, 0], envI = .32 } = {}) {
  const s = new T.Scene(); s.background = bg?.isTexture ? bg : new T.Color(bg); env ??= new T.PMREMGenerator(ren).fromScene(new RoomEnvironment(), .04).texture; s.environment = env; s.environmentIntensity = envI; if (fog) s.fog = new T.Fog(...fog);
  const k = new T.DirectionalLight(0xfff8ee, keyI); k.position.set(...key).add(v3(at)); k.target.position.set(...at); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); Object.assign(k.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: .5, far: 70 }); k.shadow.bias = -.0004; k.shadow.normalBias = .03; k.shadow.radius = 5; s.add(k, k.target, new T.HemisphereLight(...hemi)); const r = new T.DirectionalLight(0xcfe4ff, .7); r.position.set(-7, 9, -10); const fl = new T.DirectionalLight(0xffffff, .62); fl.position.set(-5, 3, 16); s.add(r, fl); s.key = k; return s;
}
// ---------------------------------------------------------------- 2D қабат
export const PILL = (c, s, x, y, size, fill, col = '#fff', al = 'left') => { c.font = `${size}px ${FONT}`; const w = c.measureText(s).width + size * 1.1, h = size * 1.6, x0 = al == 'center' ? x - w / 2 : x; c.fillStyle = fill; c.beginPath(); c.roundRect(x0, y - h / 2, w, h, size * .55); c.fill(); c.lineWidth = 5; c.strokeStyle = OUT; c.stroke(); c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, x0 + w / 2, y + size * .06); };
export function big(c, s, y, size, k = 1, fill = '#FEBE14', rot = 0) { if (k < .03) return; c.save(); c.font = `${size}px ${FONT}`; size *= Math.min(1, 900 / c.measureText(s).width); c.translate(540, y); c.rotate(rot); c.scale(k, k); c.font = `${size}px ${FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = size * .24; c.strokeStyle = '#1d1d22'; c.strokeText(s, 0, 0); c.fillStyle = fill; c.fillText(s, 0, 0); c.restore(); }
export function subs(c, D, t) { const l = D.lines.find(l => t >= l.start - .05 && t < l.end + .12); if (!l) return; const w = l.text.split(' '), S = 58; c.font = `${S}px ${FONT}`; c.textBaseline = 'middle'; c.textAlign = 'left'; c.lineJoin = 'round'; const chunks = []; let cur = [], len = 0; w.forEach((x, i) => { cur.push(i); len += x.length + 1; if (/[.?!]$/.test(x) && len > 9 || len > 25 || i == w.length - 1) { chunks.push(cur); cur = []; len = 0; } }); let k = chunks.findIndex((q, i) => i == chunks.length - 1 || t < l.words[chunks[i + 1][0]][0] - .04); const ids = chunks[k], sp = c.measureText(' ').width; const rows = [[]]; let rw = 0; for (const i of ids) { const q = c.measureText(w[i]).width; if (rw + q > 860 && rows.at(-1).length) { rows.push([]); rw = 0; } rows.at(-1).push([i, q]); rw += q + sp; }
  rows.forEach((r, j) => { let x = 540 - (r.reduce((a, b) => a + b[1], 0) + sp * (r.length - 1)) / 2; const y = 1392 + (j - (rows.length - 1) / 2) * S * 1.28; for (const [i, q] of r) { const on = t >= l.words[i][0] - .03 && t < (l.words[i + 1]?.[0] ?? 1e9) - .03; c.lineWidth = 17; c.strokeStyle = '#17171b'; c.strokeText(w[i], x, y); c.fillStyle = on ? '#FFCB1F' : '#fff'; c.fillText(w[i], x, y); x += q + sp; } }); }
