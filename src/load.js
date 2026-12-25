// While things load the sun walks once around the name. When it is done it takes its seat under the Ḍ and the shade closes.
import { shade, word, SUN, W, SOLIDS } from './logo.js';
export function loader(cv, calm) {
  const g = cv.getContext('2d'); let w, h, d, k, ox, oy, goal = 0, p = 0, end = 0, done, last = performance.now(), raf; const fin = new Promise((r) => { done = r; });
  const size = () => { w = innerWidth; h = innerHeight; d = Math.min(devicePixelRatio || 1, 2); cv.width = w * d; cv.height = h * d; k = Math.min(w * .62 / W, h * .30 / 135); ox = w / 2 - W * k / 2; oy = h / 2 - 34 * k; }; size(); addEventListener('resize', size);
  const E = (x) => x * x * (3 - 2 * x), R = (a) => { const x = W / 2 + Math.cos(a) * (w * .40 / k), y = 33 + Math.sin(a) * (h * .36 / k); return [x, y]; };
  const tick = (now) => { const dt = Math.min(.05, (now - last) / 1000); last = now; p += Math.min((goal - p) * (1 - Math.exp(-dt * 3.2)), dt * .85); if (goal >= 1 && p > .995) p = 1; if (p >= 1 || end) end = Math.min(1, end + dt / (calm ? .3 : 1.05));
    const a = -Math.PI * 1.25 + p * Math.PI * 1.73, e = E(Math.min(1, end / .62)), f = E(Math.max(0, (end - .55) / .45)); let [x, y] = R(a); x += (SUN.x - x) * e; y += (SUN.y - y) * e;
    g.setTransform(d, 0, 0, d, 0, 0); g.fillStyle = '#eef1ee'; g.fillRect(0, 0, w, h); g.setTransform(d * k, 0, 0, d * k, d * ox, d * oy); g.fillStyle = '#2438d6'; shade(g, x, y, 4000, SOLIDS);
    if (f > 0) { g.beginPath(); g.arc(SUN.x, SUN.y, 6000, 0, 7); g.arc(SUN.x, SUN.y, Math.max(0, (1 - f) * Math.hypot(w, h) / k), 0, 7, true); g.fill(); }
    g.fillStyle = f > .5 ? '#eef1ee' : '#0f1550'; word(g); g.fillStyle = '#ffc928'; g.beginPath(); g.arc(x, y, SUN.r, 0, 7); g.fill();
    if (end >= 1) return done(); raf = requestAnimationFrame(tick); };
  raf = requestAnimationFrame(tick); return { to: (v) => { goal = Math.max(goal, v); }, fin, rect: () => ({ k, ox, oy }) };
}
