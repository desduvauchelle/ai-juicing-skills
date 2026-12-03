# Keyboard recipe

This recipe uses Node and Playwright and launches the Google Chrome already installed on the machine, so no browser download is needed. Any browser driver that can press keys and evaluate script in the page works equally well. Install locally in a scratch folder, not in the project under test.

```sh
npm init -y && npm i playwright
```

Save the walk as `keys.mjs` and run `node keys.mjs <url>`. It presses Tab up to 40 times and prints each stop with its role, a name approximation, and flags for hidden, off-screen, unnamed and unindicated focus. A focus indicator counts as visible when the computed outline, shadow, border, background, color or underline differs between the focused and unfocused element. It stops on a trap (focus stuck) or a cycle, then walks back with Shift+Tab and checks the order is the reverse.

```js
import { chromium } from 'playwright';
const url = process.argv[2], MAX = 40;
const browser = await chromium.launch({ channel: 'chrome' }); // the installed Chrome
const page = await (await browser.newContext({ viewport: { width: 1000, height: 700 } })).newPage();
await page.goto(url, { waitUntil: 'networkidle' });

const describeFocus = () => page.evaluate(() => {
  const el = document.activeElement;
  if (!el || el === document.body || el === document.documentElement) return { gone: true };
  window.__kb = window.__kb || 0;
  if (!el.dataset.kbId) el.dataset.kbId = String(++window.__kb);
  const look = () => { const c = getComputedStyle(el); return [c.outlineStyle + c.outlineWidth + c.outlineColor, c.boxShadow, c.borderColor + c.borderWidth, c.backgroundColor, c.color, c.textDecorationLine].join('|'); };
  const focused = look(), focusVisible = el.matches(':focus-visible');
  el.blur(); const unfocused = look(); el.focus({ focusVisible: true }); // compare looks, then restore focus
  const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
  const name = el.getAttribute('aria-label') || el.labels?.[0]?.textContent || el.textContent || el.getAttribute('alt') || el.getAttribute('title') || '';
  return { id: el.dataset.kbId, role: el.getAttribute('role') || el.tagName.toLowerCase(), name: name.trim().replace(/\s+/g, ' ').slice(0, 40),
    visible: cs.visibility !== 'hidden' && cs.display !== 'none' && r.width > 0 && r.height > 0,
    inViewport: r.bottom > 0 && r.right > 0 && r.top < innerHeight && r.left < innerWidth, focusVisible, indicated: focused !== unfocused };
});

const stops = []; let prev = null, ended = 'max reached';
for (let i = 1; i <= MAX; i++) {
  await page.keyboard.press('Tab');
  const s = await describeFocus();
  if (s.gone) { ended = 'focus left the page (browser UI)'; break; }
  if (prev && s.id === prev.id) { ended = `TRAP: focus stuck on ${s.role} "${s.name}"`; break; }
  if (stops.some((x) => x.id === s.id)) { ended = 'cycled back to the first stop'; break; }
  stops.push(s); prev = s;
  const flags = [!s.visible && 'HIDDEN', s.visible && !s.inViewport && 'OFFSCREEN', !s.indicated && 'NO VISIBLE FOCUS INDICATOR', !s.name && 'NO NAME'].filter(Boolean);
  console.log(`${String(i).padStart(2)}  ${s.role.padEnd(8)} "${s.name}"  focus-visible=${s.focusVisible}  ${flags.join(' ')}`);
}
console.log(`end: ${ended}; ${stops.length} stops`);
const n = ended.startsWith('focus left') ? stops.length : stops.length - 1, back = [];
for (let i = 0; i < n; i++) { await page.keyboard.press('Shift+Tab'); back.push((await describeFocus()).id); }
const want = stops.slice(0, n).map((s) => s.id).reverse();
console.log(`Shift+Tab reverse order: ${back.join() === want.join() ? 'ok' : 'MISMATCH ' + back + ' vs ' + want}`);
```

Append the dialog test to the same script and call it once per dialog, menu or drawer with the selector of its opener and of its root. A modal that lets focus reach the browser's own address bar is normal. Focus reaching the page behind is the failure.

```js
async function testDialog(label, opener, dialog) {
  await page.reload({ waitUntil: 'networkidle' });
  const problems = [];
  const where = () => page.evaluate((d) => { const a = document.activeElement; return document.querySelector(d)?.contains(a) ? 'in' : a === document.body ? 'browser' : 'page'; }, dialog);
  await page.focus(opener); await page.keyboard.press('Enter'); // open it as a keyboard user would
  if ((await where()) !== 'in') problems.push('focus did not move inside on open');
  for (let i = 0; i < 8; i++) { // mix Tab and Shift+Tab; focus must never reach the page behind
    await page.keyboard.press(i % 4 === 3 ? 'Shift+Tab' : 'Tab');
    if ((await where()) === 'page') { problems.push(`focus LEAKED to the page behind after key press ${i + 1}`); break; }
  }
  await page.keyboard.press('Escape');
  if (!(await page.evaluate((o) => document.activeElement === document.querySelector(o), opener))) problems.push('after Escape focus did not return to the opener');
  if (await page.evaluate((d) => { const e = document.querySelector(d); return e.open ?? getComputedStyle(e).display !== 'none'; }, dialog)) problems.push('Escape did not close it');
  console.log(`dialog "${label}": ${problems.length ? 'FAIL - ' + problems.join('; ') : 'PASS'}`);
}
await testDialog('settings', '#open-settings', '#settings-dialog');
await browser.close();
```
