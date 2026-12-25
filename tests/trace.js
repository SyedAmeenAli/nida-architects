// show one moment with each photo alone
const [sec, k, only, box] = env.TR.split(':'); const n = +only; await g.goto('http://localhost:4180/?debug'); await g.waitForFunction(() => window.__all, { timeout: 50000 }); await s(300);
for (let i = -1; i < n; i++) { await ev(([sec, k, i]) => { const S = __n.S()[sec]; const pl = __n.P[sec]; pl.have = pl.have.map((_, j) => i < 0 || i === j ? 1 : 0); scrollTo(0, S.a + (S.b - S.a - innerHeight) * k + (i + 1) * 2); }, [sec, +k, i]); await s(900); await g.screenshot({ path: `shots/t${i + 1}.jpg`, type: 'jpeg', quality: 88 }); }
