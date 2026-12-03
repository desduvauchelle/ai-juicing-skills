---
name: accessibility-keyboard
description: Prove a whole site works from the keyboard alone by driving a real browser with real key presses. Use when asked to check keyboard accessibility, focus order, focus visibility, focus traps, or dialog behavior.
---

# Accessibility Keyboard

Walk the running app in a real browser using only key presses, fix what breaks, and walk it again. For the concrete commands, use [the keyboard recipe](references/keyboard-recipe.md).

## Cover the site, then walk it with real keys

Build the page inventory from the router, sitemap, navigation, and links, including pages behind login. Group pages by the template that renders them and walk one representative of each, so one blog post stands in for all blog posts, plus every page that is one of a kind. When you are unsure whether two pages share a template, walk both. Also walk every distinct interactive component at least once wherever it lives, such as a dialog, menu, dropdown, tabs, date picker, carousel, or custom select. Report which templates and components were walked and which pages were left out and why.

From the top of each page, press Tab repeatedly until focus leaves the page or cycles, and record at each stop which element holds focus, by role and name, and whether a focus indicator is visible. Then press Shift+Tab back. Never infer keyboard behavior from source code or tabindex attributes. Press the keys and read what holds focus.

These must hold:

- **Operable.** Everything that works with a mouse is reachable and operable by keyboard. Enter and Space activate, and arrow keys move within menus, tabs, and radio groups.
- **Ordered.** Focus follows the visual reading order, and a skip link or equivalent gets past repeated navigation.
- **Visible.** Focus is always visible. A stop where nothing visibly changes is a failure, so compare computed outline, box-shadow, and border, or screenshots of the element focused and unfocused.
- **Sane.** Focus never lands on something hidden or off-screen, and Tab can always leave a widget.

## Dialogs and overlays

Opening a dialog moves focus inside it. Tab and Shift+Tab cycle within it and never reach the page behind. Escape closes it, and closing returns focus to the control that opened it. Check the same for menus, drawers, and popovers. Also check that content appearing on hover appears on focus.

## Fix and walk again

Fix in the shared component, then rerun the same walk and show the focus sequence before and after. Report per template what was walked, and name what was not checked, including screen reader announcements, touch, and voice control.
