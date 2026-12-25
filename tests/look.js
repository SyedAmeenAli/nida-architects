// chosen moments only: MOM="stand:.42:n-a1,wait:.2:n-b1"
await g.goto(env.URL || 'http://localhost:4180/?debug'); await g.waitForFunction(() => window.__all, { timeout: 50000 });
for (const m of env.MOM.split(',')) { const [sec, p, n, mx, my] = m.split(':'); if (mx) await g.mouse.move(+mx, +my || 400); await ev((sec, p) => { const S = __n.S()[sec]; scrollTo(0, S.a + p * (S.b - S.a - innerHeight)); }, sec, +p); await s(1500); await snap(n); }
