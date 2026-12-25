// NĪḌA. Four solid buildings, a roof slab and the sun. Units: cap height 100.
const arc = (cx, cy, r, a, b, n = 26) => Array.from({ length: n + 1 }, (_, i) => { const t = a + (b - a) * i / n; return [cx + Math.cos(t) * r, cy + Math.sin(t) * r]; });
const P = Math.PI / 2;
const at = (x, pts) => pts.map(([a, b]) => [a + x, b]);
export const N = at(0, [[0, 0], [31, 0], [65, 52], [65, 0], [96, 0], [96, 100], [65, 100], [31, 48], [31, 100], [0, 100]]);
export const I = at(113, [[0, 0], [31, 0], [31, 100], [0, 100]]);
export const ROOF = at(113, [[-17, -35], [48, -35], [48, -14], [-17, -14]]);
export const D = at(161, [[0, 0], [38, 0], ...arc(38, 50, 50, -P, P), [38, 100], [0, 100]]);
export const D_IN = at(161, [[31, 31], [38, 31], ...arc(38, 50, 19, -P, P), [38, 69], [31, 69]]);
export const A = at(262, [[0, 100], [33, 0], [69, 0], [102, 100], [66, 100], [66, 64], [36, 64], [36, 100]]);
export const SUN = { x: 205, y: 130, r: 13 }, W = 364, H = 177, TOP = -35;
export const SOLIDS = [N, I, ROOF, D, A];
const d = (p) => 'M' + p.map((q) => q.map((v) => +v.toFixed(2)).join(' ')).join('L') + 'Z';
export const WORD = [N, I, ROOF, D, D_IN, A].map(d).join('');
export const wordSvg = (cls = '') => `<svg class="${cls}" viewBox="0 ${TOP} ${W} ${H}" role="img" aria-label="Nīḍa"><path fill="currentColor" fill-rule="evenodd" d="${WORD}"/><circle class="sun" cx="${SUN.x}" cy="${SUN.y}" r="${SUN.r}"/></svg>`;
/** Everything the sun at (sx, sy) cannot see. Shapes are walls in plan, the sun is a lamp on the floor. */
export function shade(g, sx, sy, far = 9000, parts = SOLIDS) {
  g.beginPath();
  for (const s of parts) for (let i = 0; i < s.length; i++) { const a = s[i], b = s[(i + 1) % s.length]; const k = (p) => { const x = p[0] - sx, y = p[1] - sy, l = Math.hypot(x, y) || 1; return [p[0] + x / l * far, p[1] + y / l * far]; };
    const c = k(b), e = k(a), q = [a, b, c, e]; let ar = 0; q.forEach((p, j) => { const n = q[(j + 1) % 4]; ar += p[0] * n[1] - n[0] * p[1]; }); if (ar < 0) q.reverse(); q.forEach((p, j) => (j ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); }
  g.fill('nonzero');
}
export function word(g, parts = [N, I, ROOF, D, A], hole = D_IN) { g.beginPath(); for (const s of parts) { s.forEach((p, j) => (j ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); } if (hole) { hole.forEach((p, j) => (j ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); } g.fill('evenodd'); }
