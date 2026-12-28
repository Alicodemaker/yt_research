---
name: "lwpr-speed"
description: "Make a WordPress site faster. Tests mobile and desktop, finds the biggest problem, fixes it step by step and reports before and after scores. Use when asked about site speed, PageSpeed, Core Web Vitals or slow loading. Not for SEO or for migrating a site."
---

Use this when making a WordPress site faster. It works with any AI that has a connection to the site. Fix what is actually slow, one thing at a time, and prove it with a before and after test.

Not for SEO (that is the SEO skill). Not for moving or rebuilding a site. Not for changing hosting.

## Before you start

- Work on the whole website. Test the homepage and the most important pages (3 to 5 pages).
- Check which caching or optimisation plugin is active (for example WP Rocket, LiteSpeed Cache, W3 Total Cache, WP Super Cache or Autoptimize). Use it for what it covers. Never add a second one that does the same job.
- Run the test first (see below). Even a site that scores well can usually be improved, so always look for what is left to fix, until the scores are as close to 100 as sensible.
- A caching plugin is not always needed. If the site is already fast and the server responds quickly, leave it out. Add one only when the test shows the server is slow.
- Ask before installing anything.

## Run the test

- Test the same pages on mobile and desktop, as separate tests. Run each test 2 or 3 times and use the median, because scores vary between runs.
- Run the test yourself. The user should not need an API key or an account. Use the first option that works:
  1. The PageSpeed Insights API, called without a key.
  2. The PageSpeed Insights website (pagespeed.web.dev) in a browser. Keep the tab visible while it runs, otherwise the test can stall.
  3. If you can't do either, ask the user to open PageSpeed Insights, click "Copy Link" on the report and give you the link.
- The user may also check the page in PageSpeed Insights themselves. If the report looks bad, they copy the link to the report and give it to you. Use that report as the starting point.
- Also look at the field data (Core Web Vitals from real visitors) when it is shown. Lab tests never scroll or move a mouse, and they throttle the CPU, so lab scores can look worse than what visitors experience.
- Write down the before scores and the main problems.

## Find the biggest problem first

- LCP is slow: the main image, the main heading or the server.
- INP or Total Blocking Time is high: too much JavaScript.
- CLS is high: elements without reserved space.
- Speed Index is high: content that paints late or keeps changing.
- Then look at the live page: which scripts and styles load, how big they are, and whether the page needs them.

## Rules for changing things

- Back up before you change anything, and say where the backup is.
- Say what you are going to change and ask before changing a live site.
- Fix the biggest problem first, change one thing at a time, and test again after each fix.
- Put custom code where the site already keeps it (the child theme or an existing code snippets plugin). Don't install a new plugin without asking.
- Unused plugins: list them and ask. Deactivate only after a yes. Never delete.
- After each fix, purge the cache and check the page in a browser: no console errors, still works, looks the same. If you have no browser, ask the user to check.

## Images

- Compress and resize (about twice the displayed size) and use a modern format (WebP or AVIF).
- Give every image a width and height, or an aspect ratio.
- Lazy-load images below the fold. Never lazy-load the main (LCP) image. Load that one eagerly.

## JavaScript and CSS

- Load a script or style only on pages that use it, for example forms, carts or sliders.
- Defer what is not needed for the first paint, and minify.
- Load heavy libraries only when the section that needs them is about to come into view.
- Delay third-party scripts (analytics, chat, pixels) until interaction or idle.
- Remove unused CSS.

## Fonts

- Self-host fonts as woff2 with font-display: swap, and only the weights that are used.

## Animations and effects

- Keep only what earns its place. Stop or pause animations that are off screen or idle, and respect prefers-reduced-motion.
- Ask before changing how the design looks.

## Server and caching

- Only when the test shows it is needed: page caching, long browser cache for static files, compression (Brotli or gzip) and a current PHP version.
- Check the uncached server response time too.

## When you are done

- Test again the same way and report the before and after scores per page, for mobile and desktop.
- Report what you changed, what you skipped and why, and what the user still needs to decide.
- Aim for green scores, ideally 100, on mobile and desktop. Stop when a fix would break the site or change the design: a working site comes before a few extra points.
