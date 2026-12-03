# Scan recipe

This recipe uses Node, Playwright and axe, and launches the Google Chrome already installed on the machine, so no browser download is needed. Any browser driver that can load a page and evaluate script in it works equally well. Install locally in a scratch folder, not in the project under test.

```sh
npm init -y && npm i playwright @axe-core/playwright
```

Save the script as `scan.mjs` and replace the targets with your page inventory. Each target is a URL plus an optional `setup` step that reaches a state (open a dialog, trigger validation errors, switch theme). For pages behind login, sign in inside a `setup` step or load a saved session with `browser.newContext({ storageState })`. Run it with `node scan.mjs`.

```js
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const targets = [
  { name: 'home, resting', url: 'http://localhost:3000/' },
  { name: 'home, menu open', url: 'http://localhost:3000/', setup: (p) => p.click('#menu-button') },
  { name: 'home, dark theme', url: 'http://localhost:3000/', setup: (p) => p.emulateMedia({ colorScheme: 'dark' }) },
];

const browser = await chromium.launch({ channel: 'chrome' }); // the installed Chrome
for (const t of targets) {
  const context = await browser.newContext(); // AxeBuilder needs a page made by newContext()
  const page = await context.newPage();
  try {
    await page.goto(t.url, { waitUntil: 'networkidle' });
    if (t.setup) await t.setup(page);
    const finalUrl = page.url(); // differs from t.url after a redirect, for example to a login page
    const r = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
    console.log(`\n## ${t.name}\nrequested ${t.url}\nfinal     ${finalUrl}${finalUrl !== t.url ? '   <-- REDIRECTED, not scanned as requested' : ''}`);
    console.log(`title: ${await page.title()}  lang: ${await page.getAttribute('html', 'lang')}  violations: ${r.violations.length}`);
    for (const impact of ['critical', 'serious', 'moderate', 'minor'])
      for (const v of r.violations.filter((x) => x.impact === impact))
        console.log(`  [${impact}] ${v.id} x${v.nodes.length}  first: ${v.nodes[0].target.join(' ')}`);
    // What the engine cannot judge: names that exist but may be wrong. Read these.
    const imgs = await page.evaluate(() => [...document.images].map((i) => `${i.getAttribute('src')} alt=${JSON.stringify(i.getAttribute('alt'))}`));
    console.log('  images:', imgs.join(' | '));
    // The accessibility tree as a screen reader gets it. An unnamed control shows as a bare role, such as `- button`.
    console.log((await page.locator('body').ariaSnapshot()).replace(/^/gm, '    '));
  } catch (e) {
    console.log(`\n## ${t.name}\nSCAN FAILED: ${e.message.split('\n')[0]}`); // never report an errored page as scanned
  } finally { await context.close(); }
}
await browser.close();
```

Read the tree for names that make no sense out of context, bare `img` or `button` entries, skipped heading levels, and a missing title or `lang`. For an optional second opinion, a Lighthouse score covers a smaller rule set than axe and does not replace it.

```sh
npx lighthouse http://localhost:3000/ --only-categories=accessibility --quiet --chrome-flags="--headless"
```
