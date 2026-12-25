await g.goto('http://localhost:4180/?debug'); await g.waitForFunction(() => window.__all, { timeout: 50000 });
for (const [sec, p, n] of [['stand', 0, 'p1'], ['stand', .42, 'p2'], ['wait', .21, 'p3'], ['cut', .4, 'p4'], ['cut', .75, 'p5'], ['write', 1, 'p6']]) { await ev((sec, p) => { const S = __n.S()[sec]; scrollTo(0, S.a + p * (S.b - S.a - innerHeight)); }, sec, p); await s(1500); await snap(n); }
await ev(() => __n.go('studio')); await s(700); await snap('p7'); await ev(() => scrollBy(0, innerHeight)); await s(900); await snap('p8');
await ev(() => document.querySelector('#open').click()); await s(1200); await snap('p9'); console.log('sideways overflow:', await ev(() => document.documentElement.scrollWidth - innerWidth));
