---
name: accessibility-scan
description: Scan a whole site or app for accessibility problems in a real browser, then fix and rescan. Use when asked to check accessibility, run axe, test against WCAG, or confirm a site has no accessibility regressions.
---

# Accessibility Scan

Scan the running app in a real browser, fix what the scan finds, and scan again. For the concrete commands, use [the scan recipe](references/scan-recipe.md).

## Cover the site, not one page

Build the page inventory from the router, sitemap, navigation, and links, including pages behind login. Group pages by the template or layout that renders them. Scan one representative of each template, so one blog post stands in for all blog posts and one product page for all product pages, and scan every page that is one of a kind. Pick the representative with the richest content. When you are unsure whether two pages share a template, scan both.

Within each template, also scan the states that change the DOM: an open dialog, menu, or drawer, a form showing validation errors, empty, loaded, and error states, expanded accordions, and each theme, since contrast differs between light and dark. A scan of the resting page says nothing about a dialog that was never opened.

State the inventory in the report: which templates exist, which page represented each, and which pages were left out and why. Coverage is then a stated fact and not an assumption.

## Scan, then read what the engine cannot judge

Run an automated rule engine such as axe against the rendered DOM of the running app, not the source, using WCAG 2.2 AA. A Lighthouse accessibility score is an optional extra and not a substitute. Never report a page as scanned if the scan errored or the page redirected to a login. Say so instead.

An engine confirms that a name exists, not that it is right. Read the accessibility tree of each scanned page. Every image, control, link, and form field needs an accessible name that makes sense out of context. Alt text should describe the image's purpose, decorative images should have an empty alt, and nothing should read like "click here", "image123.png", or an icon button with no name. Check that headings follow a sensible order and that the page has a title and a language.

## Fix and rescan

Fix in the shared component or template, since one fix there clears every page it renders. Order the work by impact, with blockers that stop someone completing a task first. Rescan the same pages and states after fixing and report the before and after counts.

Report honestly. A clean automated scan does not mean the site is accessible, because automated rules catch only part of the problems. Name what was not checked, including keyboard behavior and the screen-reader experience, and point to a keyboard pass as the companion check.
