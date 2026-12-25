// Hero: photos scattered over a phone get sorted while the hamster helps.
// The whole story is a pure function of time and ends where it starts, so it can loop, stop anywhere and export the still picture.
import { WebGLRenderer, Scene, PerspectiveCamera, PlaneGeometry, Mesh, ShaderMaterial, CanvasTexture, Texture, Group, Vector3, LinearFilter, LinearMipmapLinearFilter } from 'three';
import * as art from './art.js';

const PHONE = { x: -1.55, y: 0.15, w: 4.5, h: 7.9, r: 0.09 };
const SLOTS = [2.05, -0.15, -2.35].flatMap((y) => [-0.97, 0.97].map((x) => ({ x, y })));
const BOX = { x: 3.25, y: -2.75, w: 2.5, d: 1.9, h: 0.95 };
const DIST = 23.2, STILL = 2.55;
// Everything is sorted by TIDY and stays so until SPREAD; then the photos scatter again and LOOP is the same picture as 0.
const TIDY = 13.5, SPREAD = 15.6, LOOP = 19.4;
const THEMES = {
  light: { frame: '#3D2C29', side: '#2A1D1B', screen: '#FCEFE6', slot: '#D9C2B2', slotFill: '#FFF8F1', shade: 0.3, dim: [74, 44, 34], box: '#B9DBCF', inner: '#8FBFB0' },
  dark: { frame: '#6A5850', side: '#17100E', screen: '#3A2E29', slot: '#7D6862', slotFill: '#463833', shade: 0.55, dim: [8, 5, 4], box: '#8FBFB0', inner: '#6C9C8D' },
};
const slot = (i) => { const s = SLOTS[i], c = Math.cos(PHONE.r), n = Math.sin(PHONE.r); return { x: PHONE.x + s.x * c - s.y * n, y: PHONE.y + s.x * n + s.y * c, r: PHONE.r, s: 1, z: 0.03 }; };
const clamp = (t) => Math.min(1, Math.max(0, t));
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
const calm = (t) => t * t * (3 - 2 * t);
const mix = (a, b, t) => a + (b - a) * t;

// name, scene, variation, blurry, where it starts (x, y, turn), where it ends (slot number or box), row it is compared in
const CAST = [
  { id: 'hills', scene: 'hills', at: [-3.7, 2.95, 0.3], slot: 3, go: 10.9 },
  { id: 'cake2', scene: 'cake', v: -0.9, at: [0.55, 3.15, -0.24], row: [1, -1], heavy: true },
  { id: 'shot', art: 'screenshot', at: [-0.2, -3.3, 0.36], go: 10.1 },
  { id: 'noodles', scene: 'noodles', at: [-4.0, -2.5, -0.26], slot: 4, go: 11.15 },
  { id: 'sea1', scene: 'sea', v: -1, at: [-3.2, 1.1, -0.42], row: [0, -1] },
  { id: 'cat2', scene: 'cat', v: 1, blurry: true, at: [-2.9, -0.7, 0.2], row: [2, 1] },
  { id: 'flower', scene: 'flower', at: [0.5, -1.7, 0.18], slot: 5, go: 11.4 },
  { id: 'cake1', scene: 'cake', v: 0, at: [-1.75, 2.3, 0.12], slot: 1, row: [1, 0] },
  { id: 'paper', art: 'receipt', at: [-2.1, -3.5, -0.5], go: 10.35 },
  { id: 'sea3', scene: 'sea', v: 0.9, at: [0.6, 1.0, 0.34], row: [0, 1], heavy: true },
  { id: 'cat1', scene: 'cat', v: 0, at: [-1.1, -1.6, -0.3], slot: 2, row: [2, -1] },
  { id: 'cake3', scene: 'cake', v: 1, at: [-4.3, 0.3, -0.1], row: [1, 1] },
  { id: 'sea2', scene: 'sea', v: 0, at: [-1.2, 0.35, -0.08], slot: 0, row: [0, 0] },
];
const ROWS = [{ in: 0.5, out: 3.1, y: 0.35 }, { in: 4.5, out: 6.5, y: -0.1 }, { in: 7.6, out: 9.2, y: -0.5 }];

const start = (c) => ({ x: c.at[0], y: c.at[1], r: c.at[2], s: 1, z: 0.05 });

function plan(light) {
  let dropped = 0;
  const cast = CAST.filter((c) => !(light && c.heavy)).map((c, i) => ({ ...c, base: 10 + i * 2, moves: [] }));
  const drop = (c, t) => { const n = dropped++; c.moves.push({ t, d: 0.95, arc: 2.1, order: 60 + n * 2, box: true, to: { x: BOX.x + ((n * 7) % 5 - 2) * 0.09, y: BOX.y + 0.05 + ((n * 3) % 4 - 1.5) * 0.07, r: ((n * 5) % 7 - 3) * 0.05, s: 0.82, z: 0.12 + n * 0.08 } }); };
  const keep = (c, t) => c.moves.push({ t, d: 0.9, arc: 0.9, order: 4 + c.slot * 0.1, to: slot(c.slot) });
  ROWS.forEach((r, n) => {
    const group = cast.filter((c) => c.row?.[0] === n).sort((a, b) => a.row[1] - b.row[1]);
    group.forEach((c, i) => {
      const k = i - (group.length - 1) / 2;
      c.moves.push({ t: r.in + i * 0.14, d: 0.95, arc: 0.7, order: 90 + (c.slot === undefined ? i : 5) * 2, to: { x: -1.4 + k * 1.62, y: r.y - Math.abs(k) * 0.12, r: -k * 0.09, s: c.slot === undefined ? 1 : 1.12, z: c.slot === undefined ? 0.7 : 1 } });
      c.mark = c.slot === undefined ? null : [r.in + 1.35, r.out + 0.55];
    });
    let i = 0; for (const c of group) if (c.slot === undefined) drop(c, r.out + i++ * 0.2);
    for (const c of group) if (c.slot !== undefined) keep(c, r.out + 0.45);
  });
  for (const c of [...cast].sort((a, b) => a.go - b.go)) if (c.go) (c.slot === undefined ? drop : keep)(c, c.go);
  // Back to the start. The box empties from the top; photos land from the bottom of the heap up, so none slips under another.
  const home = (c, t, land) => c.moves.push({ t, d: land - t, arc: c.slot === undefined ? 2.1 : 1.2, order: c.base, calm: true, out: c.slot === undefined, to: start(c) });
  const land = (c) => SPREAD + 2 + 1.1 * cast.indexOf(c) / (cast.length - 1);
  const last = (c) => c.moves.at(-1).order;
  cast.filter((c) => c.slot === undefined).sort((a, b) => last(b) - last(a)).forEach((c, i) => home(c, SPREAD + i * 0.16, land(c)));
  cast.filter((c) => c.slot !== undefined).sort((a, b) => a.slot - b.slot).forEach((c, i) => home(c, SPREAD + 0.15 + i * 0.13, land(c)));
  return cast;
}

function pose(c, t, out) {
  let from = start(c), order = c.base, arc = 0, bend = 0;
  for (const m of c.moves) {
    const p = clamp((t - m.t) / m.d); if (p <= 0) break;
    const e = (m.calm ? calm : ease)(p); from = { x: mix(from.x, m.to.x, e), y: mix(from.y, m.to.y, e), r: mix(from.r, m.to.r, e), s: mix(from.s, m.to.s, e), z: mix(from.z, m.to.z, e) };
    arc = Math.sin(Math.PI * e) * m.arc; bend = Math.sin(Math.PI * p) * 0.16;
    if (!(m.out && p < 0.12)) order = p >= 1 || (m.box && p > 0.8) ? m.order : 120 + c.base;
  }
  return Object.assign(out, from, { z: from.z + arc, order, bend });
}

const VERT = 'uniform float bend;varying vec2 u;void main(){u=uv;vec3 p=position;float a=uv.x*2.-1.;p.z+=bend*a*a;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}';
const FRAG = 'uniform sampler2D map;uniform float alpha;varying vec2 u;void main(){gl_FragColor=texture2D(map,u)*alpha;}';

export function create({ target, poses, scheme = 'light', light = false, maxRatio = 2, still = false }) {
  const theme = THEMES[scheme] ?? THEMES.light, px = light ? 208 : 320;
  const renderer = new WebGLRenderer({ canvas: target, alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power', preserveDrawingBuffer: still });
  renderer.setClearColor(0, 0); renderer.sortObjects = true;
  const scene = new Scene(), camera = new PerspectiveCamera(26, 1, 1, 60), quad = new PlaneGeometry(1, 1), sheet = new PlaneGeometry(1, 1, light ? 4 : 8, 1);
  const trash = [renderer, quad, sheet];
  const texture = (source, mip = true) => {
    const t = source instanceof HTMLCanvasElement ? new CanvasTexture(source) : new Texture(source);
    t.premultiplyAlpha = true; t.generateMipmaps = mip; t.minFilter = mip ? LinearMipmapLinearFilter : LinearFilter; t.anisotropy = light ? 2 : 4; t.needsUpdate = true; trash.push(t); return t;
  };
  const mesh = (map, w, h, order, geometry = quad) => {
    const m = new Mesh(geometry, new ShaderMaterial({ uniforms: { map: { value: map }, alpha: { value: 1 }, bend: { value: 0 } }, vertexShader: VERT, fragmentShader: FRAG, transparent: true, premultipliedAlpha: true, depthTest: false, depthWrite: false, side: 2 }));
    m.scale.set(w, h, 1); m.renderOrder = order; m.frustumCulled = false; trash.push(m.material); scene.add(m); return m;
  };
  const soft = texture(art.shadow(theme.dim), false);
  const shade = (w, h, order, a) => { const m = mesh(soft, w, h, order); m.material.uniforms.alpha.value = a * theme.shade; return m; };

  // Phone
  const flat = (color, w, h, order) => mesh(texture(art.phone(256, w, h, { frame: color, screen: color }, [])), w, h, order);
  const place = (m, x, y, z, r = 0) => { m.position.set(x, y, z); m.rotation.z = r; return m; };
  place(shade(PHONE.w * 1.35, PHONE.h * 1.2, 0, 1), PHONE.x + 0.25, PHONE.y - 0.45, -0.4, PHONE.r);
  place(flat(theme.side, PHONE.w, PHONE.h, 1), PHONE.x, PHONE.y, -0.32, PHONE.r);
  place(mesh(texture(art.phone(light ? 384 : 640, PHONE.w, PHONE.h, theme, SLOTS)), PHONE.w, PHONE.h, 2), PHONE.x, PHONE.y, 0, PHONE.r);

  // Box for the extras
  const { x: bx, y: by, w: bw, d: bd, h: bh } = BOX, inner = texture(art.panel(256, bw, bh, theme.inner));
  place(shade(bw * 1.22, bd * 1.45, 0, 1), bx + 0.1, by - 0.2, 0);
  place(mesh(texture(art.panel(256, bw, bd, theme.inner)), bw, bd, 52), bx, by, 0);
  const back = place(mesh(inner, bw, bh, 53), bx, by + bd / 2, bh / 2); back.rotation.x = Math.PI / 2;
  for (const s of [-1, 1]) { const m = place(mesh(inner, bd, bh, 54), bx + s * bw / 2, by, bh / 2); m.rotation.set(Math.PI / 2, Math.PI / 2, 0); }
  const front = place(mesh(texture(art.panel(384, bw, bh, theme.box, true)), bw, bh, 88), bx, by - bd / 2, bh / 2); front.rotation.x = Math.PI / 2;

  // Hamster: the App's own artwork, always facing the viewer
  const size = 4.1, hamsterAt = { x: 3.35, y: 0.55 }, hamster = new Group(), looks = {};
  const under = place(mesh(texture(art.shadow(theme.dim, true), false), 1, 1, 48), hamsterAt.x + 0.06, hamsterAt.y + 0.02, 0); scene.add(hamster);
  for (const k of ['search', 'cheer']) { const m = mesh(texture(poses[k]), size, size, 50); m.position.y = size * 0.375; hamster.add(m); looks[k] = m; }

  // Photos
  const cast = plan(light), tick = texture(art.check(96)), P = art.PRINT;
  for (const c of cast) {
    const image = c.art ? art[c.art](px) : art.print(c.scene, c.v ?? 0, c.blurry, px);
    c.w = P.w * image.width / px; c.h = c.w * image.height / image.width; c.p = {}; c.lift = 0;
    c.dark = shade(1, 1, 0, 1); c.m = mesh(texture(image), 1, 1, 0, sheet);
    if (c.mark) c.tick = mesh(tick, 0.62, 0.62, 118);
  }

  const point = { x: 0, y: 0, tx: 0, ty: 0, inside: false }, v = new Vector3();
  let width = 0, hover = null, hopAt = -9;
  function resize() {
    const w = target.clientWidth, h = target.clientHeight; if (!w || !h) return;
    width = w; renderer.setPixelRatio(Math.min(devicePixelRatio || 1, maxRatio)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.fov = 2 * Math.atan(5.72 * h / w / DIST) * 180 / Math.PI; camera.updateProjectionMatrix();
  }
  function setRatio(r) { maxRatio = r; resize(); }

  function draw(t, now = 0) {
    point.x += (point.tx - point.x) * 0.08; point.y += (point.ty - point.y) * 0.08;
    const tilt = 0.7 + point.y * 0.03, turn = point.x * 0.045, dist = DIST;
    camera.position.set(Math.sin(turn) * dist, -Math.sin(tilt) * dist, Math.cos(tilt) * dist); camera.up.set(0, 1, 0); camera.lookAt(0.05, -0.28, 0); camera.updateMatrixWorld();
    for (const c of cast) {
      const p = pose(c, t, c.p);
      c.lift += ((hover === c ? 1 : 0) - c.lift) * 0.16;
      const z = p.z + c.lift * 0.3, u = c.m.material.uniforms;
      c.m.position.set(p.x, p.y, z); c.m.rotation.z = p.r + c.lift * 0.05; c.m.scale.set(c.w * p.s, c.h * p.s, 1); u.bend.value = p.bend; c.m.renderOrder = p.order + 1;
      const low = p.order >= 60 && p.order < 90; c.dark.position.set(p.x + 0.05 + z * 0.16, p.y - 0.08 - z * 0.2, low ? p.z : 0); c.dark.rotation.z = p.r; c.dark.scale.set(c.w * p.s * (1.22 + z * 0.06), c.h * p.s * (1.2 + z * 0.06), 1);
      c.dark.renderOrder = p.order; c.dark.material.uniforms.alpha.value = theme.shade * (low ? 0.5 : 1.15 / (1 + z * 0.6));
      if (c.tick) { const [a, b] = c.mark, k = clamp((t - a) / 0.3) * clamp((b - t) / 0.2), pop = k * (1 + 0.35 * Math.sin(Math.PI * k)); c.tick.visible = k > 0; c.tick.scale.set(0.66 * pop, 0.66 * pop, 1); c.tick.position.set(p.x + c.w * p.s * 0.44, p.y + c.h * p.s * 0.42, z + 0.05); }
    }
    // The hamster hops when an extra lands in the box, twice when everything is done and once more to go back to work.
    const cheer = clamp((t - 12.35) / 0.16) * clamp((SPREAD + 0.31 - t) / 0.16);
    for (const [k, a] of [['search', 1 - cheer], ['cheer', cheer]]) { looks[k].visible = a > 0; looks[k].material.uniforms.alpha.value = Math.min(1, a * 2); }
    let hop = 0, squash = 0; const add = (s) => { const p = (s < 0 || s > 0.5) ? 0 : s / 0.5; hop = Math.max(hop, Math.sin(Math.PI * p)); if (s > 0.5 && s < 0.68) squash = Math.sin(Math.PI * (s - 0.5) / 0.18); };
    for (const c of cast) for (const m of c.moves) if (m.box) add(t - m.t - m.d * 0.62);
    for (const s of [12.3, 12.95, SPREAD]) add(t - s);
    const poke = (now - hopAt) / 1000; if (poke >= 0 && poke < 0.7) add(poke);
    hamster.position.set(hamsterAt.x, hamsterAt.y, 0); hamster.quaternion.copy(camera.quaternion);
    under.scale.set(3.2 - hop * 0.5, 1.15 - hop * 0.2, 1); under.material.uniforms.alpha.value = theme.shade * (1.25 - hop * 0.4);
    hamster.translateY(hop * 0.42); hamster.scale.set(1 + squash * 0.05 - hop * 0.015, 1 - squash * 0.06 + hop * 0.02, 1);
    renderer.render(scene, camera);
  }
  function pick(x, y) {
    const hits = (pos, w, h) => { v.copy(pos).project(camera); return Math.abs(v.x - x) < w && Math.abs(v.y - y) < h; };
    if (hits(hamster.getWorldPosition(new Vector3()).add({ x: 0, y: 1, z: 1 }), 0.2, 0.24)) return 'hamster';
    return cast.filter((c) => c.p.order < 60 && hits(c.m.position, 0.13, 0.13)).sort((a, b) => b.p.order - a.p.order)[0] ?? null;
  }
  function aim(x, y, tap, now) { point.tx = x; point.ty = y; const h = pick(x, y); hover = h === 'hamster' ? null : h; if (tap && h === 'hamster') hopAt = now; }
  function leave() { point.tx = point.ty = 0; hover = null; }
  function dispose() { for (const t of trash) t.dispose(); }
  resize();
  return { draw, resize, setRatio, aim, leave, dispose, STILL, TIDY, SPREAD, LOOP, get width() { return width; } };
}
