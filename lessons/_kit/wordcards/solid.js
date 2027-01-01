// Word cards: the moving 3D models for the solid words (Tim, 25 Dec). One WebGL renderer draws every card's canvas.
// Source of lessons/player/wordcards/solid.min.js. After a change: sh lessons/_kit/wordcards/build.sh
import * as T from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
const { FLAT, ez, lerp, C, text, arrow, poly, W, H } = window.AwsajWordPics;   // flat.js is loaded first
const D = Math.PI / 180, YAW = -32, UP = new T.Vector3(0, 1, 0);
let R, env;
export function ready() {
  if (R !== undefined) return !!R;
  try { R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); } catch (e) { R = null; return false; }
  R.setPixelRatio(1); R.shadowMap.enabled = true; R.shadowMap.type = T.VSMShadowMap; R.toneMapping = T.NoToneMapping;
  const p = new T.PMREMGenerator(R); env = p.fromScene(new RoomEnvironment(), .04).texture; return true;
}
const mat = (c, o = {}) => new T.MeshPhysicalMaterial({ color: c, roughness: .42, metalness: 0, clearcoat: .25, clearcoatRoughness: .45, envMapIntensity: .22, side: T.DoubleSide, ...o });
const INK = new T.MeshBasicMaterial({ color: C.ink });
const HULL = new T.MeshBasicMaterial({ color: C.ink, side: T.BackSide });
const RED = () => new T.MeshPhysicalMaterial({ color: '#d8142a', roughness: .35, envMapIntensity: .5, emissive: '#7a0010', emissiveIntensity: .5, clearcoat: .5 });
const cast = m => { m.castShadow = true; m.receiveShadow = false; return m; };
function rod(a, b, r, m) { const d = new T.Vector3().subVectors(b, a), g = new T.CapsuleGeometry(r, d.length(), 6, 16), k = new T.Mesh(g, m); k.position.copy(a).addScaledVector(d, .5); k.quaternion.setFromUnitVectors(UP, d.normalize()); return k; }
const ring = (r, y, m = INK, t = .016) => { const k = new T.Mesh(new T.TorusGeometry(r, t, 10, 96), m); k.rotation.x = Math.PI / 2; k.position.y = y; return k; };
const V = (x, y, z) => new T.Vector3(x, y, z);
const FN = [['front', 0, 0, 1], ['back', 0, 0, -1], ['right', 1, 0, 0], ['left', -1, 0, 0], ['top', 0, 1, 0], ['bottom', 0, -1, 0]];
function cube(s, col, o = {}) {
  const g = new T.Group(), h = s / 2, faces = {};
  FN.forEach(([n, x, y, z]) => { const m = cast(new T.Mesh(new T.PlaneGeometry(s, s), mat(col, o))); m.position.set(x * h, y * h, z * h); m.lookAt(x * s, y * s, z * s); faces[n] = m; g.add(m); });
  const c = [-h, h], E = [];
  for (const a of c) for (const b of c) { E.push([V(-h, a, b), V(h, a, b)], [V(a, -h, b), V(a, h, b)], [V(a, b, -h), V(a, b, h)]); }
  E.forEach(e => g.add(rod(e[0], e[1], s * .0125, INK)));
  return Object.assign(g, { faces, h });
}
function cylinder(r, h, side, top) {
  const g = new T.Group(), body = cast(new T.Mesh(new T.CylinderGeometry(r, r, h, 96, 1, true), mat(side))); g.add(body);
  const caps = [1, -1].map(k => { const m = cast(new T.Mesh(new T.CircleGeometry(r, 96), mat(top))); m.position.y = k * h / 2; m.rotation.x = -k * Math.PI / 2; g.add(m); return m; });
  const hull = new T.Mesh(new T.CylinderGeometry(r + .017, r + .017, h, 96, 1, true), HULL); g.add(ring(r, h / 2), ring(r, -h / 2), hull); return Object.assign(g, { body, caps });
}
const col = (m, a, b, u) => m.material.color.set(a).lerp(new T.Color(b), u);
const PALE = '#a9d2f5', GOLD = '#ffc53d';

// build() -> {root, floor, draw(t), svg?(t), cam?}; root is what a finger turns
const SCENES = {
  vertex: { dur: 4.4, svg: t => FLAT.vertex.draw(t), build() {
    const c = cube(1.02, PALE), root = new T.Group(), h = .51; root.add(c); root.position.x = .98;
    const P = [V(h, h, h), V(h, h, -h), V(-h, h, -h), V(-h, h, h)].map(p => { const m = cast(new T.Mesh(new T.SphereGeometry(.085, 40, 28), RED())); m.position.copy(p); c.add(m); return m; });
    return { root, floor: -h, draw(t) { const b = 1 - ez(t, 3.6, 4.2); P.forEach((m, i) => m.scale.setScalar(Math.max(.001, ez(t, .4 + i * .7, .9 + i * .7) * (i ? b : 1)))); } }; } },
  face: { dur: 4.6, build() {
    const c = cube(1.5, PALE), root = new T.Group(); root.add(c); root.scale.setScalar(.93);
    const s = new T.Group(), f = cast(new T.Mesh(new T.PlaneGeometry(1.5, 1.5), mat(GOLD))); s.add(f);
    const q = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(p => V(p[0] * .75, p[1] * .75, 0)); q.forEach((a, i) => s.add(rod(a, q[(i + 1) % 4], .017, INK))); root.add(s);
    return { root, floor: -.75 * .93, draw(t) { const o = ez(t, .5, 1.5) - ez(t, 2.4, 3.6); s.position.z = .752 + .4 * o; f.material.opacity = 1; col(f, PALE, GOLD, ez(t, .1, .7)); } }; } },
  edge: { dur: 4.4, build() {
    const c = cube(1.5, PALE), root = new T.Group(); root.add(c); const m = RED(), h = .75, e = rod(V(h, -h, h), V(h, h, h), .052, m); e.castShadow = true; root.add(e);
    return { root, floor: -h, draw(t) { const f = 1 - ez(t, 3.4, 4.2); col(c.faces.front, PALE, GOLD, ez(t, .3, .9) * f); col(c.faces.right, PALE, '#8fd19a', ez(t, 1.1, 1.7) * f); const u = ez(t, 2, 3); e.scale.y = Math.max(.001, u); e.position.y = -h * (1 - u); e.visible = u > .01; } }; } },
  flat: { dur: 4.2, build() {
    const c = cylinder(.78, 1.3, PALE, PALE), root = new T.Group(); root.add(c); const bx = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(q => V(q[0] * .975, .025, q[1] * .975)), hi = ring(.78, .65, RED(), .034); root.add(hi);
    const p = cast(new T.Mesh(new T.BoxGeometry(1.95, .05, 1.95), mat('#c99a62'))); bx.forEach((q, i) => p.add(rod(q, bx[(i + 1) % 4], .014, INK))); root.add(p);
    return { root, floor: -.65, draw(t) { const a = 1 - ez(t, .3, 1.4) + ez(t, 2.2, 3.2); p.position.y = .69 + 1.5 * a; p.visible = a < .98; const u = ez(t, 1.6, 2.2); col(c.caps[0], PALE, GOLD, u); hi.visible = u > .4; } }; } },
  curved: { dur: 4.2, build() {
    const c = cylinder(.6, 1.45, GOLD, '#ffffff'), root = new T.Group(), sp = new T.Group(), lay = new T.Group(); lay.add(c); lay.rotation.x = Math.PI / 2; sp.add(lay); root.add(sp);
    const st = rod(V(.602, -.72, 0), V(.602, .72, 0), .014, INK); c.add(st);
    return { root, floor: -.6, noTurn: 1, yaw: -38, draw(t) { const x = -1.25 * (1 - ez(t, .3, 2.1)) + 0; sp.position.x = x; sp.rotation.z = -x / .6 + 1.05; } }; } },
  shape3d: { dur: 4, each: 1, build() {
    const root = new T.Group(), a = cube(.92, PALE), b = cylinder(.42, .98, '#a5dba0', '#c9ecc5'), s = cast(new T.Mesh(new T.SphereGeometry(.52, 96, 64), mat(GOLD))), sg = new T.Group(); sg.add(s, new T.Mesh(new T.SphereGeometry(.537, 96, 64), HULL));
    a.position.set(-1.27, -.03, 0); b.position.set(0, 0, 0); sg.position.set(1.22, .03, 0); root.add(a, b, sg);
    return { root, floor: -.49, yaw: 0, each: [a, b, sg], base: [YAW, 0, 0], draw(t) { this.each.forEach((m, i) => { const u = ez(t, .2 + i * .9, 1.8 + i * .9); m.rotation.y = (this.base[i] + 360 * u + (this.drag || 0)) * D; }); } }; } },
  solid: { dur: 3.8, svg: t => poly([[62, 122], [218, 122], [218, 278], [62, 278]], '#fff', { s: '#8995a1' }) + arrow([250, 200], [330, 200], ez(t, .2, .9)) + text(140, 346, 'flat', 30, '#6b7682') + text(486, 346, 'solid', 32, C.red, { o: ez(t, 2.6, 3.2) }), build() {
    const root = new T.Group(), c = cube(1.1, GOLD); root.add(c); root.position.x = .93; root.position.y = .06;
    return { root, floor: -.49, draw(t) { const u = ez(t, 1, 2.8); c.scale.z = Math.max(.012, u); c.position.z = 0; this.yaw = lerp(0, YAW, ez(t, .7, 2.6)); } }; } },
};
export const has3d = id => !!SCENES[id];
const cache = {};
function get(id) {
  if (cache[id]) return cache[id];
  const S = SCENES[id], b = S.build(), sc = new T.Scene(); sc.environment = env; sc.environmentIntensity = .42; sc.add(b.root);
  sc.add(new T.AmbientLight('#fff', 1.0));
  const k = new T.DirectionalLight('#fff', 1.9); k.position.set(-2.4, 5, 4.2); k.castShadow = true; k.shadow.mapSize.set(1024, 1024); k.shadow.radius = 9; k.shadow.blurSamples = 20; k.shadow.bias = -.0004;
  Object.assign(k.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3, near: .5, far: 14 }); sc.add(k);
  const fl = new T.Mesh(new T.PlaneGeometry(12, 12), new T.ShadowMaterial({ opacity: .17 })); fl.rotation.x = -Math.PI / 2; fl.position.y = b.floor - .012; fl.receiveShadow = true; sc.add(fl);
  const cam = new T.PerspectiveCamera(20, W / H, .1, 60), p = 20 * D; cam.position.set(0, Math.sin(p) * 7.4, Math.cos(p) * 7.4); cam.lookAt(0, -.04, 0);
  return cache[id] = { S, b, sc, cam };
}
export const dur = id => SCENES[id].dur;
export const canTurn = id => id !== 'curved';
export const overlay = (id, t) => SCENES[id].svg ? SCENES[id].svg(t) : '';
export function draw(id, canvas, t, turn = 0) {
  const { b, sc, cam } = get(id), w = canvas.width, h = canvas.height;
  b.drag = turn; b.draw(t); b.root.rotation.y = b.each ? 0 : ((b.yaw == null ? YAW : b.yaw) + turn) * D;
  if (R.domElement.width !== w || R.domElement.height !== h) R.setSize(w, h, false);
  R.setClearColor(0, 0); R.render(sc, cam); const x = canvas.getContext('2d'); x.clearRect(0, 0, w, h); x.drawImage(R.domElement, 0, 0);
}
