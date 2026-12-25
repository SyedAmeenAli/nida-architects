// every main moment, one picture each
const T0 = Date.now(); await g.goto(env.URL || 'http://localhost:4180/?debug'); await s(700); await snap('n-load'); await g.waitForFunction(() => window.__up, { timeout: 45000 }); console.log('first building shown after', Date.now() - T0, 'ms'); await s(500); await snap('n-a0');
await g.waitForFunction(() => window.__all, { timeout: 45000 }); console.log('all four ready after', Date.now() - T0, 'ms');
const at = async (sec, p, n) => { await ev((sec, p) => { const S = __n.S()[sec]; scrollTo(0, S.a + p * (S.b - S.a - innerHeight)); }, sec, p); await s(1500); await snap(n); };
for (const [a, p, n] of [['stand', .42, 'n-a1'], ['stand', .97, 'n-a2'], ['g0', .55, 'n-g'], ['wait', .16, 'n-b1'], ['wait', .58, 'n-b2'], ['cut', .02, 'n-c0'], ['cut', .6, 'n-c2'], ['write', 1, 'n-d']]) await at(a, p, n);
