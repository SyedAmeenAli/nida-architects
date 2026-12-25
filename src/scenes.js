import * as THREE from 'three'; import { makePlace, lens } from './place.js';
const NEEL = 'vec3(.075, .135, .80)'; const mix = (a, b, t) => a + (b - a) * t, sm = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
export { sm, mix };
/** Show as much of the photo as the window allows. */
export function frame(c, A, zoom = 1) { const T = A > 1.5 ? c.T * 1.5 / A : c.T; return { T: T * zoom, sy: (c.sy || 0) * c.T / (T * zoom) }; }
export function canvasTex(w, h, draw, mips = true) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; draw(g, w, h); const t = new THREE.CanvasTexture(cv); t.generateMipmaps = mips; t.minFilter = mips ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.anisotropy = 8; return t; }
/** Lines of type, each stretched on the width axis until it fills the measure, like stones cut for a wall. */
export function setWall(g, lines, { cx, y, w, size, gap = .16, weight = 860 }) {
  let yy = y; for (const l of lines) { let s = 150; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.font = `${weight} ${size}px Anybody`; const m = (k) => { g.fontStretch = 'normal'; g.canvas.style.fontStretch = k + '%'; g.letterSpacing = '0px'; g.font = `${weight} ${size}px Any${k}`; return g.measureText(l).width; };
    let k = 150; for (const c of [150, 125, 100, 75, 50]) { k = c; if (m(c) <= w) break; } const mw = m(k); g.save(); g.translate(cx, yy + size * .72); g.scale(w / mw, 1); g.fillText(l, 0, 0); g.restore(); yy += size * (.74 + gap); } return yy;
}

/* ---------- Stand: a clinic with no signs ---------- */
export async function clinic(r) {
  const u = { paintA: { value: null }, paintB: { value: null }, on: { value: new THREE.Vector2(1, 0) } };
  const pl = await makePlace(r, 'clinic', ['a0', 'a1', 'am', 'a2'], { uniforms: u, veto: { 2: 'if (abs(mt - 4.) < .5 && u.x > .7) g = 0.;' }, patch: { 0: [.70, .64, .06, 3, 1.4], 1: [.677, .086, .03, 3, .6], 2: [.47, .91, .035, 3, .8], 3: [.615, .187, .02, 2, .4], 4: [.11, .16, .05, 3, 1] }, glsl: `uniform sampler2D paintA, paintB; uniform vec2 on;
    float coat(sampler2D t, int k){ vec4 c = M[k] * vec4(w, 1.); if (c.w < .1) return 0.; vec2 q = c.xy / c.w * .5 + .5; if (q.x < 0. || q.y < 0. || q.x > 1. || q.y > 1.) return 0.; float m = textureLod(t, q, .6).r; if (m < .02) return 0.; float f = clamp(px, .06, .4); return smoothstep(.5 - f, .5 + f, m) * seen(k, q, c.w); }`,
    body: `vec4 ph = photos(n); vec3 c = mix(plain(n), ph.rgb, ph.a); float yard = smoothstep(-10.3, -10.6, w.z), a = coat(paintA, 1) * mix(1., on.x, yard); if (on.y > 0.) a = max(a, coat(paintB, 3) * on.y); if (a > .003) { float l = dot(c, vec3(.3, .59, .11)); vec3 b = base[int(mt + .5)]; float k = clamp(l / max(dot(b, vec3(.3, .59, .11)) * .98, .05), .22, 1.25); k = mix(k, 1., .12); vec3 p = ${NEEL} * (.18 + .98 * k) + vec3(.05, .06, .09) * max(k - .75, 0.); c = mix(c, p, a * .97); } gl_FragColor = vec4(c, 1.);` });
  const C = pl.meta.cams, cam = new THREE.PerspectiveCamera(); let lastA = 0;
  pl.words = (A) => { const nar = A < 1.05; if (lastA === nar + 1) return; lastA = nar + 1; const V = 1365; u.paintA.value?.dispose(); u.paintB.value?.dispose();
    u.paintA.value = canvasTex(2048, V, (g) => { if (nar) setWall(g, ['Come', 'in out', 'of the', 'sun'], { cx: 1024, y: 250, w: 560, size: 236, gap: .1 }); else setWall(g, ['Come in', 'out of', 'the sun'], { cx: 1024, y: 262, w: 1560, size: 352, gap: .08 }); });
    u.paintB.value = canvasTex(2048, V, (g) => { if (nar) setWall(g, ['eyes', 'left', 'hearts', 'right'], { cx: 1024, y: 330, w: 540, size: 200, gap: .12 }); else setWall(g, ['eyes left', 'hearts right'], { cx: 1024, y: 480, w: 1500, size: 300, gap: .14 }); }); };
  /** p: 0..1 through the building; off: how far you have stepped off the spot */
  pl.pose = (p, A, off) => { const e = (a, b) => sm(a, b, p), t1 = e(0, .34), t2 = e(.50, .90), a = C.a0, b = C.a1, c = C.a2, L = (i) => mix(mix(a.p[i], b.p[i], t1), c.p[i], t2); const yaw = mix(mix(a.yaw, b.yaw, t1), c.yaw, t2); const f = frame({ T: b.T, sy: mix(b.sy, c.sy, t2) }, A, .945);
    lens(cam, { x: L(0) + off.x, y: L(1) + off.y, z: L(2) + (off.z || 0), yaw: yaw, T: f.T, sy: f.sy }, A); pl.u.eye.value.copy(cam.position); const d = (i, z) => Math.max(0, 1 - Math.hypot(cam.position.x - pl.cams[i].p[0], cam.position.z - pl.cams[i].p[2]) / z); [6.5, 6, 4.4, 6].forEach((z, i) => { pl.u.P.value[i].w = pl.have[i] * (.08 + .92 * sm(0, 1, d(i, z))); }); return cam; };
  return pl;
}

/* ---------- Wait: a house of hours ---------- */
export const HOURS = [{ w: 'cook', at: 7.8, x: -.6, z: 1.7 }, { w: 'learn', at: 10.3, x: .4, z: 1.9 }, { w: 'sleep', at: 13.1, x: .3, z: 1.7 }, { w: 'talk', at: 16.4, x: 0, z: 1.8 }];
const slope = (h) => { const a = (12.2 - h) / 6.6 * 1.32; return [Math.tan(Math.max(-1.3, Math.min(1.3, a))), .28]; }; // how far light slides sideways per metre it falls
export async function noon(r) {
  const u = { sun: { value: new THREE.Vector3() }, words: { value: null }, wr: { value: HOURS.map(() => new THREE.Vector4()) }, wk: { value: HOURS.map((h) => new THREE.Vector2(...slope(h.at))) }, tod: { value: new THREE.Vector4(1, 0, 0, 0) }, sunC: { value: new THREE.Vector3(1, .8, .5) }, haze: { value: 1 }, t: { value: 0 } };
  const pl = await makePlace(r, 'noon', ['b1', 'b2', 'b3', 'b4'], { uniforms: u, glsl: `uniform vec3 sun, sunC; uniform sampler2D words; uniform vec4 wr[4], tod; uniform vec2 wk[4]; uniform float haze, t;
    float hole(vec2 q, int i, float lod){ vec2 c = (q - wr[i].xy) / wr[i].zw; if (abs(c.x) > .49 || abs(c.y) > .485) return 0.; float k = lod > 2. ? smoothstep(.5, .3, abs(c.x)) * smoothstep(.5, .26, abs(c.y)) : 1.; return k * textureLod(words, vec2(c.x + .5, 1. - (float(i) + .5 + c.y) / 4.), lod).r; }
    float lit(vec3 p, float lod){ if (p.y > 5. || sun.z < .01) return 0.; vec2 q = p.xz + sun.xy * (5.6 - p.y); if (abs(q.x) > 14.8 || q.y > 12. || q.y < -12.) return 0.; float s = 0.;
      for (int i = 0; i < 4; i++) { vec2 d = sun.xy - wk[i]; d = (d - clamp(d, -.055, .055)) * .95; if (abs(d.x) > .5) continue; float a = hole(q - d, i, lod) , b = hole(q + d, i, lod); s = max(s, min(a, b)); } return s * sun.z; }`,
    body: `vec4 c4 = M[0] * vec4(w, 1.); vec2 uv = c4.xy / max(c4.w, .01) * .5 + .5; vec2 e = min(uv, 1. - uv); if (c4.w > 16.) { uv = fold(uv); e = vec2(1.); } float v = c4.w > .05 ? smoothstep(-.001, .012, min(e.x, e.y)) * smoothstep(.45, 1., seen(0, uv, c4.w, far(0, c4.w))) : 0.; vec3 ph = vec3(0.); uv = clamp(uv, .002, .998);
      if (tod.x > .002) ph += texture2D(t0, uv).rgb * tod.x; if (tod.y > .002) ph += texture2D(t1, uv).rgb * tod.y; if (tod.z > .002) ph += texture2D(t2, uv).rgb * tod.z; if (tod.w > .002) ph += texture2D(t3, uv).rgb * tod.w; vec3 c = ph;
      if (v < .99) { vec2 ub = clamp(uv, .03, .97); vec4 q = vec4(0.); vec3 soft = vec3(0.); if (tod.x > .002) { q += under(0, uv) * tod.x; soft += textureLod(t0, ub, 4.6).rgb * tod.x; } if (tod.y > .002) { q += under(1, uv) * tod.y; soft += textureLod(t1, ub, 4.6).rgb * tod.y; } if (tod.z > .002) { q += under(2, uv) * tod.z; soft += textureLod(t2, ub, 4.6).rgb * tod.z; } if (tod.w > .002) { q += under(3, uv) * tod.w; soft += textureLod(t3, ub, 4.6).rgb * tod.w; } c = mix(plain(n) * mix(1., .16, tod.w), soft, .88); c = mix(c, q.rgb, smoothstep(.02, .15, q.a)); } c = mix(c, ph, v);
      float l = lit(w, 1.), g = lit(w, 5.2); float s = smoothstep(.36, .62, l); c = c * (1. + g * .55 * sunC) + 0.; c = mix(c, c * (vec3(1.) + 3.4 * sunC) + sunC * vec3(.24, .13, .05), s);
      if (haze > 0. && sun.z > .01) { vec3 d = w - eye; float L = length(d), far = min(L, 26.); d /= L; float j = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), a = 0.; for (int i = 0; i < 7; i++) { a += lit(eye + d * far * (float(i) + j) / 7., 3.); } c += sunC * a / 7. * haze * min(1., far / 12.) * .42; }
      gl_FragColor = vec4(c, 1.);` });
  pl.u.tol.value = .07; const cam = new THREE.PerspectiveCamera(), C = pl.cams[0]; let lastN = -1; pl.slope = slope;
  pl.words = (A) => { const nar = A < 1.05; if (lastN === +nar) return; lastN = +nar; u.words.value?.dispose(); u.words.value = canvasTex(1024, 1024, (g) => { g.filter = 'blur(2px)'; HOURS.forEach((h, i) => setWall(g, [h.w], { cx: 512, y: i * 256 + (h.w === 'sleep' ? 26 : 34), w: 930, size: h.w === 'sleep' ? 222 : 262 })); }); const W = nar ? 2.85 : 8.6, D = nar ? 2.7 : 4.6; HOURS.forEach((h, i) => { const [a, b] = slope(h.at); u.wr.value[i].set((nar ? -.06 : h.x) + a * 5.6, h.z + (nar ? .6 : 0) + b * 5.6, W, D); }); };
  pl.pose = (h, A, off, p) => { const f = frame(C, A, .95), k = sm(0, 1, p); lens(cam, { x: C.p[0] + off.x * .8, y: C.p[1] + off.y * .7, z: C.p[2] - .4 * k, yaw: 0, T: f.T, sy: f.sy }, A); pl.u.eye.value.copy(cam.position);
    let [a, b] = slope(h); if (A < 1.05) for (const w of HOURS) { const s0 = slope(w.at)[0], da = a - s0; if (Math.abs(da) < .5) { a = s0 + da * mix(.2, 1, sm(.12, .5, Math.abs(da))); break; } } const up = sm(6.1, 7, h) * (1 - sm(18, 18.9, h)); u.sun.value.set(a, b, up); const low = Math.min(1, Math.abs(h - 12.2) / 6); u.sunC.value.set(1, mix(.93, .66, low * low), mix(.78, .30, low * low));
    let m = 1 - sm(8.2, 11.6, h), nt = sm(17.8, 19.2, h), ev = sm(13.6, 16.6, h) * (1 - nt), nn = Math.max(0, 1 - m - ev - nt); const S = m + nn + ev + nt; u.tod.value.set(m / S, nn / S, ev / S, nt / S); return cam; };
  return pl;
}

/* ---------- Cut: the dug library ---------- */
export async function dug(r) {
  const ids = ['c0', 'c1', 'c2', 'c3'];
  const pl = await makePlace(r, 'dug', ids, { veto: { 2: 'if (mt < 5.5 && u.x > .085 && u.x < .18 && u.y > .53 && u.y < .595 && distance(eye, P[2].xyz) > 1.6) g = 0.;' }, patch: { 1: [.503, .547, .035, 3, 2.5], 2: [.477, .85, .03, 3, 2], 3: [.503, .547, .035, 3, 2.5], 4: [.72, .76, .03, 3, 2], 8: [.80, .437, .04, 3, 2.6] }, glsl: '', body: `vec4 ph = photos(n); vec3 c = mix(plain(n), ph.rgb, ph.a); gl_FragColor = vec4(c, 1.);` });
  const cam = new THREE.PerspectiveCamera(), D = pl.meta.D, Y = pl.cams[0].p[1]; pl.view = {};
  pl.pose = (Z, A, W) => { const hw = A >= 1.2 ? 17 : mix(11.2, 17, Math.max(0, (A - .46) / .74)), hh = hw / A, yc = Math.min(-6, mix(10.4, 4.9, sm(.5, 1.1, A)) - hh); lens(cam, { x: 0, y: Y, z: Z + D, T: hh / D, sy: (yc - Y) / hh }, A, 1, 900); pl.u.eye.value.copy(cam.position); pl.u.cut.value = Z; Object.assign(pl.view, { s: W / (2 * hw), hw, hh, yc });
    pl.cams.forEach((c, i) => { pl.u.P.value[i].w = pl.have[i] * (.06 + .94 * Math.max(0, 1 - Math.abs(Z - c.cut) / 5) ** 3); }); return cam; };
  return pl;
}

/* ---------- The mark, built ---------- */
export async function built(r) {
  const u = { L: { value: new THREE.Vector3(.4, .6, .4) }, dusk: { value: 0 } };
  const pl = await makePlace(r, 'built', ['d'], { patch: { 4: [.73, .126, .06, 0, 2.2] }, uniforms: u, glsl: `uniform vec3 L; uniform float dusk;
    float soft(vec3 ro, vec3 rd, vec3 c, vec3 h, float k){ ro -= c; vec3 m = 1. / (abs(rd) + 1e-4) * sign(rd + 1e-7), q = m * ro, a = abs(m) * h, t1 = -q - a, t2 = -q + a; float tN = max(max(t1.x, t1.y), t1.z), tF = min(min(t2.x, t2.y), t2.z); if (tF < 0.) return 1.; float sh = clamp((tF - tN) / max(.15, .03 * max(tN, 0.)) , 0., 1.); return 1. - sh * smoothstep(-.02, .1, tN); }`,
    body: `vec4 ph = photos(n); vec3 c = mix(plain(n), ph.rgb, ph.a); if (mt < 5. && mt > 3.5 && w.z > -34.) { float s = min(soft(w + vec3(0., .02, 0.), L, vec3(0., 6.55, 0.), vec3(4.6, .55, 4.6), 1.), soft(w + vec3(0., .02, 0.), L, vec3(0., 2.7, 0.), vec3(.85, 3.3, .85), 1.)); c *= mix(vec3(.33, .37, .56), vec3(1.), s); } gl_FragColor = vec4(c, 1.);` });
  const cam = new THREE.PerspectiveCamera(), C = pl.cams[0]; pl.pose = (A, off) => { const f = frame(C, A, .955), n = 1 - sm(.62, 1.15, A), T = mix(f.T, .37 / A, n), c = mix(C.sx * C.T * 1.5, -.095, n), sy = mix(f.sy, -.12, n); lens(cam, { x: C.p[0] + off.x * .8, y: C.p[1] + off.y * .7, z: C.p[2], yaw: 0, T, sx: c / (T * A), sy }, A); pl.u.eye.value.copy(cam.position); pl.u.P.value[0].w = 1; return cam; };
  return pl;
}
