// menu, dial, letter, studio, keyboard
await g.goto('http://localhost:4180/?debug'); await g.waitForFunction(() => window.__all, { timeout: 50000 });
await g.click('#open'); await s(900); await snap('u-plan'); await g.mouse.move(1000, 300); await s(900); await snap('u-plan2');
console.log('focus in menu:', await ev(() => document.activeElement.textContent)); await g.keyboard.press('Tab'); await s(700); console.log('after Tab:', await ev(() => document.activeElement.textContent));
await g.keyboard.press('Escape'); await s(200); console.log('closed:', await ev(() => [document.querySelector('#plan').hidden, document.activeElement.id].join()));
await g.click('#open'); await s(300); await g.evaluate(() => document.querySelector('#rooms a[href="#wait"]').click()); await s(1200); await snap('u-wait');
console.log('went to wait, hour', await ev(() => __n.hour.toFixed(2)));
const box = await ev(() => { const r = document.querySelector('.arc').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }); await g.mouse.move(box[0] + box[2] * .15, box[1] + 45); await g.mouse.down(); await g.mouse.move(box[0] + box[2] * .5, box[1] + 45, { steps: 12 }); await s(700); console.log('dragged to noon, hour', await ev(() => __n.hour.toFixed(2))); await snap('u-dial'); await g.mouse.up();
await ev(() => __n.go('studio')); await s(700); await snap('u-studio'); await ev(() => scrollBy(0, innerHeight * .9)); await s(900); await snap('u-studio2'); await ev(() => scrollBy(0, innerHeight * .7)); await s(900); await snap('u-studio3');
await ev(() => __n.go('write')); await s(900); await snap('u-write'); await g.type('input[name=where]', 'Warangal'); await g.select('select[name=what]', 'a school'); await g.select('select[name=hard]', 'the neighbours'); await g.click('#copy'); await s(300); console.log('copy button:', await ev(() => document.querySelector('#copy').textContent)); await snap('u-write2');
console.log('sideways overflow:', await ev(() => document.documentElement.scrollWidth - innerWidth));
