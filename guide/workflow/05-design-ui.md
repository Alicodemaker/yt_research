# 🎨 **5 · Design & UI**

> 🎯 **Goal:** apps and sites that don't look AI-generated. Building is cheap now, so polish and taste are the moat.
**Top 20 design rules** (the short version; the details are below)
1. Design system before pages. Freeze it before coding; nothing outside it (no invented colours, fonts or spacing).
2. Judge and iterate on a real page, not the abstract system. Ask for 3–4 variants, never one.
3. Every new screen starts as a throwaway HTML mockup showing its empty, loading, full and error states.
4. The hero answers who you are, what you do and how you help, with one CTA. Promise the outcome; at most 80–90% of the screen high.
5. Show the real thing: real photos, logos and results. No abstract blobs, generic stock or image-free pages.
6. Two font families: one for headings, one for body text. Hierarchy from size, weight and opacity; never a display font for body text.
7. One icon set, never emojis as icons. Icons stay neutral; colour marks status.
8. A restrained palette: neutrals plus one accent, used only on what people should click. Destructive actions are red.
9. Everything on a 4/8 px grid. Spacing shows grouping: related things sit closer.
10. Emphasis comes from contrast with the neighbours: one primary button per view, everything default stays quiet.
11. Fewer boxes: no cards inside cards; space or a single line instead of another container.
12. Every action gives feedback, and long waits name each step.
13. Every state is designed: empty states offer the next action, errors say how to fix it, slow and offline are handled.
14. Undo instead of "Are you sure?". Confirm only what can't be undone.
15. Reveal complexity step by step, and reuse patterns the product already has.
16. Motion with a job: one thing moves per screen, the first screen is readable at once, reduced motion is respected, and anything moving over 5 s can be paused.
17. No AI tells in the copy or the visuals (lists in the checklist).
18. Design for real content and real phones: long names truncate, tap targets of at least 44 px, checked on a phone.
19. Have an opinion before you prompt. One change per prompt, numbers instead of adjectives, references instead of descriptions.
20. A separate judge reviews the page, then you use the site for 30–60 minutes like a visitor and fix every spot that feels like a different product.
**The design-system loop** (Ras Mic, Omar, Leon all do a version of this)
1. **Collect inspiration:** Mobbin (real shipped apps), [godly.website](http://godly.website/), designers on X, 60fps and Spotted in Prod (animations). For a complete style to borrow: [styles.refero.design](http://styles.refero.design/). Per section: [navbar.gallery](http://navbar.gallery/), [footer.design](http://footer.design/), [cta.gallery](http://cta.gallery/), [404s.design](http://404s.design/); fonts: [fontsinuse.com](http://fontsinuse.com/), Typewolf (screenshot a font you like and ask for the closest free one, then check the licence). A borrowed `DESIGN.md` ([getdesign.md](http://getdesign.md/)) or a mood from Mobbin → Sites → Styles (screenshot the parts you like from several live sites) is a starting point only: swap the fonts, add your own primary colour and restyle the buttons so it's yours.
2. **Create a design system from a screenshot** you like, in Claude Design (now built into normal Claude chats; the separate [claude.ai/design](http://claude.ai/design) site is closing) or Paper: tokens (colors, type scale, spacing, radius, shadows) + components (buttons, inputs, cards, dialogs). No inspiration? Start from [vercel.com/design.md](http://vercel.com/design.md). Already have a site or coded demo? Point Claude Design at the code or URL (homepage only) and upload the fonts and logos yourself, since crawling them often fails. **Two ways in** (Chip, yt #20): **Path A**, the client has a site or a reference you like: capture it with Paper (desktop app or Chrome extension), then ask Claude Code, through the Paper MCP, to turn it into a design system. Paper Snapshot captures about 80% of a live page: embedded video, logo carousels and scroll animations don't come across, so add them back by hand. A Figma artboard imported into Paper can lose its logo, icons and font weights: export logos and icons as SVGs locally with clear names, and check the weights ([Chip](https://madebychip.com/one-artboard-zero-code.html)). **Path B**, nothing to start from: `npx getdesign add <slug>` puts a borrowed `DESIGN.md` in the project root; make it yours as in step 1. **Fonts:** try the heading + body pair on the real headline and a real paragraph in the [font pairing playground](https://fontpair.co/playground), write both into the design system, then self-host them (toggle 18). Chip's free workbook has the set-up steps, prompts and checklists for this loop: [madebychip.com/ai-ui](https://madebychip.com/ai-ui).
3. **Build a landing page** with it. Move to Claude Code early with Share → **Handoff to Claude Code**: Claude Design's limits and context run out fast. From Paper: run `/paper-desktop:design-to-code` with the frame link, and the Paper MCP gives Claude the real spacing, type and tokens instead of a screenshot (it asks whether you want a React app or standalone HTML). Paper's canvas is real HTML and CSS, so the frame you pick moves into the codebase fast and accurately. Without any design, Claude's first page is valid but generic: the design work comes first.
4. **Iterate on the real page, then sync the changes back into the design system.** Non-designers can't judge a design system in the abstract, but you can judge a page. In Paper, keep separate pages: **UI locked** (the source of truth), **design system**, and **early concepts** (thrown away). When one design decision changes (e.g. what a colour means), tell Claude to find and update every mockup that shows it. Fix from the outside in: global container width and section padding first (e.g. 1360px, `clamp()` 80px desktop / 20px mobile), then section by section from the top, saving each fix to `docs/design-system.md`.
5. **Ask for variants, never one version:** *"Do an exploration of the pricing page"* gives you 3–4 layouts to pick from. For a hard piece of UI, ask for 3–4 switchable variants (A/B/C picker) on the real page, keep the winner.
6. **Freeze the design system before coding.** Put it in `docs/design-system.md` and add to `CLAUDE.md`: *"Always use the design system. Never invent colors, fonts or spacing."* Put a design folder in `brand_assets/` that `CLAUDE.md` points to: logos, licensed font files, brand guidelines, image-direction screenshots (shot types, colour grade), layout-inspiration screenshots and any interaction components you picked (e.g. Osmo, [21st.dev](http://21st.dev/)). Claude can't guess these, and install Anthropic's frontend-design skill with the rule *"use the frontend-design skill before writing any front-end code."*
7. **Every new screen: a throwaway HTML mockup first**, using the real styles, showing every state: empty, loading, full, error. Judge it visually, then build.
8. **Fancy effects** (animated hero, glowing orb…): prototype in a Claude chat artifact first, then give the HTML to Claude Code. Cheaper and fewer hallucinations than iterating inside the codebase. Ask for sliders for its settings (speed, glow, density; for a marquee: row duration, card gap, edge fade), tune by eye, then paste the final numbers or CSS back. A static frame can't show speed or easing; a slider can.
- **Apps: pick one genre before designing:** quiet (neutral + one accent, type does the work), character (a mascot that reacts), atmosphere (full-screen imagery, slow motion), data (one hero number per screen, a plain-English line saying what it means) or loud (expressive type, user content as the design). Then add one signature moment nobody else has.
- **Mine your category's winners:** collect 5–10 top apps' real screens, have Claude extract their rules (colour, type, spacing, corners, motion, tone), find what they all do the same, decide where you differ, and save it to one design file Claude reads before every screen.
- **One parent with variants, a fixed count:** decide which buttons, inputs and cards exist (sizes in px), write it into `docs/design-system.md`, and tell the agent to build each as one base plus variants and reuse them. Otherwise AI tools invent a new one per screen (one founder found 72 button versions). Ask the agent to map every combination of states too.
- **Borrow a layout, then rebrand it:** first prompt: rebuild the reference screen one-to-one; second prompt: "remove their branding, use our logo, tokens and button classes".
- **Check states in real components, not mockups:** shadcn inputs add a focus ring and buttons hover states by themselves; a static design misses them. Check hover, focus and disabled on the running page.
**Wow-factor effects: shaders and WebGL** (works on any stack: Astro, WordPress, Framer, Webflow)
- **What they are:** animated graphics drawn by the visitor's graphics card (GPU), so they stay smooth and sharp. Seen on Stripe, Raycast and many award sites. Good spots: a hero background, one call-to-action block, a login page.
- **Design them visually, then hand the code to Claude:** [shaders.com](http://shaders.com/) (presets, brand colours, exports plain JS; $20/month or $249 lifetime) or Unicorn Studio (layers, effects, scroll/hover/appear events; an embed of a few KB; the free plan shows a badge). Set your brand colours in the tool, export the JS and give it to Claude Code with the exact page and section ID.
- **Paper shaders: how to use and tune them** ([Chip](https://madebychip.com/five-shaders-zero-code.html); his showcases stack layers for the look, we keep one shader per view, toggle 16). Sliders instead of hand-written WebGL, no code.
  - **Workflow:** open Paper, press S (or Shaders in the left panel) → pick an effect → paste your logo SVG or drop in a photo → tune the sliders until it feels right → export as React or plain JS → wire it into your own component.
  - **Liquid Metal** (logos, glows): tune Repetition, Contour, Distortion, Softness, Angle, Red and Blue Shift, Speed and Scale. Tuned values transfer: the logo settings worked almost unchanged as a button's glow, so save good values for reuse.
  - **Gem Smoke** (logo or wordmark): set three colours from the brand palette (his example: white, light green, dark green). On a wordmark: outer distortion 100%, inner distortion 67%, inner glow 61.
  - **Smoke Ring** (haze or glow behind content): black fill with a brand-colour foreground, enlarged along the bottom edge; anything on top must stay readable.
  - **Fluted Glass** (hero photo): start from a cinematic silhouette photo. **Size** matters most: wider gaps between the lines feel dynamic instead of dense. Then Highlight and Shadow, a slight Angle, light Distortion, a small Shift and some Blur. Add a left-to-right gradient so the headline stays readable.
  - **Halftone CMYK** (background photo, e.g. sign-up page): Dots, Ink and Sharpness do the most work, Grid Noise adds texture; pull back the red and green gain so the colour doesn't overwhelm the UI; a bottom gradient keeps the form readable.
  - **Shader in a shape:** a shader can be constrained to one shape (an icon, a circle). For a glowing AI button: Liquid Metal on a circle as the glow, with the frosted panel (grey rounded rectangle, backdrop blur), the icon and a circling white border done in CSS.
  - **ASCII Art** (community preview tool by Paidax, in AI tools): a grittier version of a photo; tune size, density, exposure, uniformity (numbers or classic character sets), scatter and fuzziness.
  - **Always your call:** colours from your existing palette, layer order, framing and clipping, and a gradient overlay where text sits on top. "The shader generates texture. It doesn't decide composition."
  - **The export is the shader logic only:** sizing, state, the static fallback and the pause control are still yours. Same engine as the open-source Paper Shaders library (AI tools).
- **Use a plain-JS export:** many free shader libraries are React-only. Plain JS works in Astro, WordPress or anything else.
- **Same setup every time:** a shared host class + a unique ID on the section, with a canvas inside it. Once the first shader works, save the setup as a skill so the next one takes minutes.
- **Keep text readable:** put a gradient overlay over the shader.
- **Always add a static fallback image** for older or weak devices. Unicorn Studio can export a static image or video to use on mobile.
- **Less is more:** every shader loads the visitor's GPU. One per view, not several.
- **Accessibility:** a shader that keeps moving for more than 5 s needs a pause control (WCAG 2.2.2, toggle 13) and should stop under prefers-reduced-motion.
- **Templates that come with their prompt:** three UI (free, 160+ Three.js landing pages, backgrounds and buttons) gives each one a copy-prompt, the code and a `SKILL.md`. Give the prompt to Claude as a *reference* and change the brief (your business instead of "Singapore sketchbook") to get the same style with your content. The text stays real HTML, so it can be indexed. The backgrounds suit a SaaS hero; the full 3D pages are showpieces.
- **HTML in Canvas** (watch, don't adopt yet): Canvas UI (by the React Bits creator) has effects like droplets, glass, clouds and a dithered 3D object where the text stays real HTML, still selectable and clickable. It's built on a new Chrome API, so check browser support and add a static fallback before using it on a client site. Same rules as shaders: one per view, pause control.
- **3D objects** (e.g. the logo): build them from the SVG in Spline (video export only on paid plans) or Blender (free, steeper), render a short loop, and treat it like a shader: static fallback, one per view, pause control.
- **Lottie animations** (logo reveals, title cards, small loops; Lottie is a light JSON format): the open-source text-to-lottie skill (`npx skills add diffusionstudio/lottie`, Claude Code or Codex) writes the file from a plain-English prompt and opens a preview player. Give it real SVG paths, not a screenshot (export the logo from Figma or Paper with the letter shapes unioned), use motion words (ease-out, spring overshoot, write-on stroke, camera push), give FPS and duration, and ask for side-panel controls for every text and colour so the next variant is a field edit, not a rebuild. Lottie can't re-measure text, so a much longer replacement word keeps the old word's position. On a web page, lottie-web doesn't embed fonts: self-host them with `@font-face` (toggle 18), serve the page from a local server (a file opened directly gives a CORS error), and self-host lottie-web or give its CDN script SRI (toggle 18). Same motion rules as shaders: readable first screen, reduced motion, pause after 5 s. Good for templated motion, not original creative direction ([Chip](https://madebychip.com/five-motion-graphics-zero-after-effects.html)).
- **WordPress builders** (Bricks, Elementor): close the builder while Claude edits the page, or saving the builder wipes the change.
**Page anatomy** (web design basics, any stack)
- **Home hero answers three questions:** who are you (logo), what do you do (H1), how can you help me (1–3 sentences), plus one CTA. Write these yourself before asking Claude for a design. Promise the outcome, not the feature ("fill your calendar without answering DMs", not "AI-powered scheduling"), in the words visitors search for.
- **"So what?" test on homepage claims:** for each claim ask "so what?" until you reach a result the visitor feels. "Automates invoices" -> "saves five hours a week" -> "you get your Friday afternoons back". Use real numbers instead of hype ("a 45-minute task in five minutes", not "saves tons of time"). (Master These Five Copywriting Principles)
- **Hero height:** at most 80–90% of the screen, so the next section peeks in. A full-screen hero looks like the end of the page. (NN/g 2018, as cited: 57% of viewing time above the fold, 74% in the first two screenfuls.)
- **Hero copy, image and background:** keep the copy short (one creator's model: a 7-word headline, a 14-word subline) and step secondary lines back with lower opacity rather than a smaller size. Background: solid colour when the text should lead, a photo to show the real service, video only without sound, calm, with text on top. Keep the image's focal point clear of text; text contrast always wins over a brighter image.
- **Hero photo:** pick one whose lines (roads, shorelines, water edges) lead the eye to the headline and that leaves clear space for text. A busy image ruins a hero; if it's too narrow, have ChatGPT extend it to a full-height ratio, then add an overlay.
- **Every section has a heading** (write one if the client copy has none). The home page shows short excerpts that link to the full pages.
- **Sub pages:** a simple title bar that looks the same on every page, an intro line, breadcrumbs, and a CTA at the end (about page too).
- **Layout by item count:** 2 → two columns, 3 → three columns, 4 → 2×2 (four columns gets cramped), 6 → 2×3, longer text per item → rows. Alternate image sides for several items and alternate section backgrounds so sections read as separate. Steps that need detail (3–5): cards that stack up as you scroll. 3–10 cards: a horizontal slider; more needs another format. A bento grid only when there's enough content to fill it. Vary the rhythm: don't repeat image-left/text-right all the way down; mix in a full-width section, cards or three columns, and let one element break the box.
- **A wall of text is fine** if it's readable: extra headings, bullets, a pull quote, short paragraphs, or a 70/30 content layout.
- **Typical service-site home:** hero → why us → how it works → services → testimonials → short FAQ (on the home page if there are only a few questions) → CTA band in a standout colour → footer.
- **Footer:** clearly looks like a footer; links to every page; first column is one line about the business with a CTA button; then contact details and socials.
- **Pricing:** packages nobody compares → stacked rows, no tabs or accordions; packages people compare → side by side. Name each plan, tick what's included, show what isn't, and say how it's billed.
- **SaaS home:** a strip of real customer logos, centred big text with a big product image, a tabbed feature section (design every tab, not only the first), a simple bento grid, nav dropdowns with small images.
- **Contact page:** the form is the main element (70/30, form big). Booking button first if there is one, plus a form for people not ready to book.
- **Free sample:** a short quiz, price estimator or small tool that answers the question every customer asks before buying. Keep it short so people finish.
- **Colour 60-30-10** (marketing pages; app colour is under App screens): 60% background, 30% structure (text, menu, cards), 10% one accent used only on what people should click.
- **Depth:** something real in the back (a photo of the work), one card or image overlapping into the next section, a soft shadow only on the main button or card.
- **Motion with a job:** one thing moves per screen; the headline, text and button are readable at once (no word-by-word fade-in on the first screen); one or two motion themes repeated across the site; reduced motion respected and auto-motion over 5 s pausable (toggle 13). A preloader only if it's very short; looped motion slow and minimal; mouse-follow effects need a touch fallback. Motion earns its place when it shows the product (the hero image turning into the dashboard as you scroll), not for show; headline text animations only below the first screen.
- **Show the visitor's world:** a site with no images reads as vibe-coded. Show their workplace, tools and results.
- **5-second test:** scroll the whole page in 5 seconds; the idea should still come across.
- **Personality without clutter:** decorative pieces give context (what the product is about), keep space around the text and pull the eye towards the centre; don't fill every gap. The 404 page is a good place for fun.
- **Identity and layout are separate:** start the identity from one mood photo, pull the palette from it, add texture (noise, paper) and the fonts (a heading + text pair, see the checklist). Build the wireframe by borrowing each section's structure from different sites, then apply your identity on top.
**Craft checklist** (use this when reviewing any page)
- [ ] Two font families: one for headings, one for body text (house rule, e.g. Manrope + Inter on Connectric). Never a display or handwritten font for body text. Hierarchy from size, at most two weights a step apart, and two text colours (full and about 45–70% opacity). Type scale in steps of about 1.27 from a 16 px base, fluid with `clamp()`; line height about 150% for body text, 110–130% for headings.
- [ ] One icon set (Heroicons, Lucide). Never mix outline and filled; active tab = filled.
- [ ] Restrained palette; soft dividers; a dark gray instead of pure black. Shadows soft or none (y offset at least the x offset, blur 1.3–2× the y offset, 15–20% opacity).
- [ ] Every action gives feedback: nothing → toast → animation → refined animation. Long waits name each step ("Uploading… Analyzing… Done").
- [ ] Every state designed as carefully as the happy path: empty states offer a next action; error messages say exactly how to fix it ("phone number needs 8 digits"), never "something went wrong"; form failures, offline and slow network handled.
- **Copy is design too:** empty, error and win screens sound like a person; notifications are specific and well-timed, never "don't forget to log today".
- [ ] Hero visual shows the real service or outcome and backs up the headline. No abstract blobs or generic stock.
- [ ] Copy has no AI tells ("not just X but Y", groups of three, "industry-leading"). Concrete beats vague.
- [ ] No visual AI tells: lines before eyebrows, all-caps eyebrows, random numbers, marquee tickers nobody asked for, mismatched grids, widows, emojis as icons, the stock sparkle/rocket/shield/lightning-bolt feature icons, an italic serif headline with one or two words in another colour, sections numbered like slides, no images at all, the default "artisan" look (cream, serif, terracotta) for craft businesses. Chip's list adds: decorative gradients, monospace used as decoration, a row of selling points, walls of links, pill badges, generic mascots and the same layout repeated section after section. Stephen Zhang ("AI acts like an insecure designer") adds: an eyebrow on every section, five or six near-identical font sizes in a section where two or three would do, and icons boxed and coloured so they outshout the copy (strip them back to grayscale). A solo founder's QA adds: a coloured bar on the left edge of hovered rows and callouts.
- **Cover-the-logo test:** hide the logo; if you can't tell whose site it is, the design has no brand yet. Layout and components tell brands apart, even with similar colours.
- [ ] Menus and pickers open focused on a filter box and work with the arrow keys; a submenu stays open when the pointer cuts the corner towards it; an item you just ticked stays where it is until the menu reopens; a menu animates out from the button that opened it.
- [ ] Every icon-only button has a tooltip: the first after a short delay, the next ones instantly as you move along.
- [ ] Defaults and input sizes match how it should be used: rarely-needed fields sit behind a menu, and a small box invites a short update while a big one invites an essay.
- [ ] Every element earns its place: ask what the user expects there instead of copying another app (an account menu shows status and workspace switching, not the email you already know).
- [ ] The system carries the complexity, not the user (Tesler's law): a calendar date picker you can also type into, not three dropdowns.
- [ ] Pages link to each other: every project, person or item name is a link, with a hover preview for the quick answer, so nobody detours through the sidebar. Each prompt builds one page; you have to ask for the links between them.
- [ ] Undo beats "Are you sure?": a reversible delete happens at once with an Undo toast (or goes to a Recently deleted list); a confirm dialog only for what can't be undone (an email to every customer, a payment). Settings save on change, and version history is the way back.
- [ ] Complexity is revealed step by step: screens read from overview to detail (left to right), and a new feature reuses a pattern the product already has instead of inventing one (Figma styled its AI box like its comments). Rare actions sit in a popover or appear on hover with a tooltip.
- [ ] Elements sit on shared edges; dense content is told apart with avatars, icons, chips and groups instead of extra whitespace; emphasis is the difference from the neighbours (defaults grey, only changed or urgent values in colour); a line can replace a card, and no cards inside cards.
- [ ] Everything on one 4 or 8 px grid with consistent margins; no 1–2 px misalignments. Spacing shows grouping: heading and subtext closest, then the eyebrow, buttons furthest (e.g. 8 / 12 / 32 px). Mobile needs more vertical space than you think.
- [ ] Every choice screen has a way out (search for "other", Skip). Real content is messy: long names truncate, icons on photos get a backing circle. "Load more" instead of infinite scroll, so the footer stays reachable.
- [ ] Large headings (about 70 px and up) get slightly tighter letter-spacing; a corner inside a corner gets a smaller radius (outer radius minus the gap).
- [ ] Expand and collapse use different curves: ease-out to open (e.g. `cubic-bezier(0, 0, 0.2, 1)`) so the eye glides into the new content, ease-in to close (e.g. `cubic-bezier(0.4, 0, 1, 1)`) so dismissing feels decisive. One curve both ways reads as mechanical ([Chip](https://madebychip.com/one-artboard-zero-code.html)).
- [ ] Forms: labels sit above the fields, never only as placeholder text; a sign-up form links to log-in. A repeated card is one link (arrow on hover), not a card plus a button. Don't animate critical inputs like payment fields.
- [ ] Checked on mobile.
- [ ] **Defaults have a point of view:** pick one real user and situation and decide what happens with no settings touched (e.g. save first, organise later); a new setting doesn't avoid the decision. Character goes into helpful details (Undo, no duplicates), never into payment or error messages ([Flavio Copes](https://flaviocopes.com/software-with-a-point-of-view/)).
- [ ] **Consistency pass:** after several pages, use the site for 30–60 minutes like a real visitor and list every spot that doesn't feel like the same product (same situation → same pattern, icon style and button wording).
**App screens** (dashboards, web apps, mobile)
- **State in the URL:** filters, search, sort and tabs live in the URL query (nuqs in React/Next.js), so a copied link opens the same view and Back works.
- **Data drives the form:** fixed categories as chips, numbers right-aligned, long text truncated, inactive rows greyed out; time-ordered data as a timeline, not a table; colour only where it means something (red = urgent); avatars for who did what.
- **Dashboard layout:** the sidebar holds navigation (grouped, settings and help at the bottom, a clear active state); the most important card goes top-left; delete duplicate controls and cards that don't help a decision. Type is smaller and the grid stricter than on a landing page.
- **Popover, modal or page:** a popover for simple, non-blocking settings; a modal for complex, blocking tasks (confirm with a toast); a new page with a back link or breadcrumbs for big or lasting things. Tables get search, filter and sort; selecting rows reveals bulk actions.
- **Charts:** a value axis, gridlines, a summary and a date range; straight lines (not curved or fading); one bar per unit.
- **Flows, not screens:** after each action, offer the obvious next step with a Skip (a new team space → invite people); every step gets its states (checklist).
- **Make one thing unique, keep the rest familiar:** name the one thing your app does that nobody else does and design only that from scratch; use standard patterns for navigation, settings, back buttons and tab bars, because people arrive with habits from other apps (Apple's Journal is about 90% native components). Build the core and check people use the plain version before polishing screens; ask of each custom animation or illustration what it does for the user. (Brutally Honest Advice About App Design in 18 Minutes)
- **Mobile:** a bottom bar of 3–4 items (5 at most), tap targets of at least 44 px, type no smaller than on desktop; each section scrolls one way; one screen does one thing; bottom sheets keep context; every swipe also has a visible button; slide-to-confirm for irreversible actions; two empty states (first run, and no results with a suggestion and a way out).
- **Colour:** a product UI is mostly neutrals (about 4 background shades, 1–2 border shades, 3 text greys) plus one accent as a scale (500/600 main, 700 hover). The more important a button, the darker it is. Icons stay neutral; colour marks status. Destructive is red even when it's off-brand. A brand colour that fails contrast gets darkened, or a neighbouring colour carries the text. States: hover a touch lighter, pressed a touch darker, disabled desaturated.
- **Dark mode isn't the inverse:** double the gaps between greys, raised surfaces get lighter, take the accent from the 300–400 range and dim the text slightly. Chart colours: the same OKLCH lightness and chroma, hue steps of about 25–30.
**Conversion psychology** (SaaS, pricing, onboarding)
- Smart defaults (70–90% of users never change them).
- Visible progress (profile completion, how much of a course is left) pulls people forward. Points, streaks and badges only when they tie to the user's real goal; meaningless rewards get ignored.
- **Badge the whole path:** if a badge should lead somewhere, badge every step (tab, screen, item); never badge what you don't want done now.
- **Shareable achievements are the share loop:** people share their own milestone, not your app.
- Progress bars never start at 0%.
- Give value before sign-up (show a partial result, then "Save your report").
- Put the total in the button ("Reserve 445 € total") and answer the top objection right under it ("Free cancellation").
- Show one price, not a range. Trial paywalls show a timeline with a reminder before the charge: safe, not sold.
- **Onboarding builds, it doesn't explain:** ask 2–3 questions (what they'll use it for, their team), then walk them through setting up their first real item, editable later. A slide-deck modal is the vibe-coded default and, in an NN/g test as cited, didn't help. In an app, first-run help comes one hint at a time or as a short checklist.
- **Onboarding order: the payoff before the big ask.** No pricing wall behind "Get started free"; one question with cards ("how will you use this?") routes everyone to the right path; do the thing that proves the value (e.g. import their data) before asking for an install or payment; question every gate, like email verification up front. Check each screen against five questions: does it give something, do we know who we're talking to, is this step necessary, does the user feel the value, does coming back feel automatic? A screen that answers none probably doesn't belong. AI can pitch strategic directions and catch constraints you stopped questioning, but you make the call: in Chip's Bitwarden test it missed that a breach-check opener clashes with a privacy brand, and it left out a whole segment (the one-person business) ([Chip](https://madebychip.com/one-brief-two-designers.html)). Small touches from his video: when a step sends people to another tab (e.g. an export page), the screen has already moved on when they return (a drop zone waiting for the file); a cramped radio button becomes plain cards that say the real difference (data stored in the US or the EU, both GDPR compliant); and if you can tell what they already use (Chrome's password manager), say so and shape the next step around it.
- **Explain every permission ask** at the moment it's needed, and show how if an OS setting must change. One reward moment at a time, not banners plus confetti.
- **Remove three doubts at the moment of decision** (Tim, Ship Up): *Can I get out?* Before a big commitment let people check the answer themselves instead of a return policy (Apple's Vision Pro page has you scan your face for the right fit first, and says the data stays on the device). *Is this worth my effort?* Say why you ask each question ("Why these questions? Your answers shape the advice"), hand their own answers back before the next ask, and word a slow start as work in progress ("still calibrating to your patterns"). *What do I do now?* After they act, show where they stand and what happens next; a stuck payment says why in plain words ("on hold while we complete routine checks") with a one-tap support button, never silence. Start with the biggest doubt.
- **IKEA effect:** people value what they helped build, so let onboarding end with the user creating their first item.
- **Every screen is a decision point:** show only what this step needs, make the main action the one thing that looks different, and keep naming the goal until the user reaches it. Borrow one real-world cue (a colour, a sound, a swipe), not the whole object.
**Prompting tips**
- Break complex animations into steps: *"Rotate the arrow into a check mark. Expand the background from the mic icon. Fade the text with a spring."*
- Opus is the strongest design model; other models need reference images.
- Expect AI's first output to be the starting line, not the finish. Premium details take many rounds.
- **One change per prompt:** say "surgical change to this section only". Five asks in one prompt get two done and drift elsewhere.
- **Hand over the real assets:** logos, photos and hex codes. Claude tends to swap a logo strip for typed names and real photos for stock.
- **References beat descriptions, but focused:** a short prompt with screenshots of one direction beats a long description (toggle 16). One design system + one organizing idea per product; pasting every reference at once gives a "Frankenstein" that's worse than no direction. For motion, attach a video of the reference. Use clean screenshots of real products: Claude drops the small details of busy Dribbble shots.
- **Static first, motion second:** get the layout right without animation, then add the motion.
- **Describe the behaviour, not only the look:** anything that scrolls, rotates or changes on mobile needs its function spelled out, plus "check your work in the browser at phone and desktop size".
- **Can't name what's wrong?** Ask Claude to describe what it built (layout, fonts, colours), then point at the exact part.
- **A separate judge:** a fresh session, ideally another model, scores the page against the references (e.g. at least 9/10). The builder rates its own work too high, so correct its score.
- **Write the critique yourself first:** before running a design skill on a part ("distill card 2"), list what's wrong (too much text, graph in the way, wrong order) and give it that list.
- **Have an opinion before you prompt:** why would someone open this, how do they use it, what do they want next, what are you leaving out? Without one, AI gives you the average of everything it was trained on.
- **Use numbers, not adjectives:** *"36px buttons on a 4px grid, 20px icons with 1.5px stroke, 150ms ease-out, one accent colour"*.
- **Point, don't describe:** in the Claude desktop preview, select or annotate the exact element that's wrong. For a reference, give Claude the actual HTML/CSS (like the Connectric demo), not a screenshot of it.
- **First ask whether the section should exist** and what problem it solves for the visitor; then look at how other products solve it (Mobbin) before inventing a pattern ([Stephen Zhang, via Chip](https://madebychip.com/can-ai-agents-and-paper-replace-figma.html)).
- **Ask what it guessed:** after converting a design, ask Claude to list every interaction state, dark-mode and mobile detail it inferred that isn't in the design, and check each by eye. Name the exact icon (set + name) for every state, e.g. Heroicons `chevron-right` when collapsed, `chevron-down` when expanded.
- **Fix the system, not the spot:** one card's spacing is off → ask for a page-wide pass ("align all the spacing on the page to an 8-point grid").
- **Find the value yourself, then prompt it:** try padding live in the browser's DevTools and give Claude the exact value; for misalignment, send a screenshot with lines drawn on it plus your guess at the cause. Layout details took Chip two to three rounds each.
- **Claude Design editing tools:** comment on a specific element, edit font/colour/margins directly, ask for "tweaks" (custom sliders for one design), or draw and circle on the canvas and send the sketch.
- **Named section library:** with a component library such as Relume (MCP, paid) you ask for "testimonial 6" instead of letting Claude invent layouts, so swaps are predictable and grids stay consistent. **For React apps (Next.js), the same with shadcn:** make a preset on shadcn's new-project page (style, base colour, theme, icons, font, radius) and create the project from it; then add ready blocks by name from a registry (e.g. shadcn blocks) like Lego. Blocks follow the preset in `components.json`, and running `npx shadcn init` with a new preset restyles every component at once. Don't ask AI to invent a dashboard from scratch: assemble from a library that already handles themes, mobile and accessibility, then fix the few components that ignore the theme (OrcDev; shadcn blocks sponsors his videos, and its premium blocks need an API key in `.env`).
- **Design skills by phase:** skills that invent design (frontend-design, UI UX Pro Max) only on new projects or brand-new components. Once the design system is frozen, use audit-only tools (web-design-guidelines, `npx impeccable detect`) so nothing quietly restyles the site.
- **Design skills worth knowing** (creators' picks, not tested here): Impeccable (critique first, then one pass at a time; reads [product.md](http://product.md/) + [design.md](http://design.md/)), Taste (landing pages and portfolios, not dashboards; bans three feature cards, fake 99.99% numbers, John Doe, em dashes), Stage Show (animated options for a hero visual or card), Emil Kowalski's animate, Apple-design and pick-ui-library (React apps), [transitions.dev](http://transitions.dev/) (CSS transitions per UI moment, respects reduced motion), Ras Mic's unslop (dashboards; Demir's unslop is a different skill, see AI Skills). Order for a new project in one test: UI UX Pro Max → frontend-design → Impeccable → web-design-guidelines → webapp-testing.
- **Hallmark in full** (Together AI, MIT, free; creator's test, not ours): asks for your real hours, prices and photos first and builds only from them (in the test, plain Claude made up 60+ numbers; Hallmark invented none and showed no reviews when none were given). Then it deals 3 of 50 themes (a theme is paper, type, colours and surfaces, not a layout) or `custom`, builds and checks the top of the page, tests 8 screen widths and has a fresh-context reviewer check it cold. Photos come from Wikimedia Commons with credits. Name it in the first request (`/hallmark`): on a small model one user saw it fire 0 of 12 times unprompted. Costs: heavier than plain Claude in tokens and time, strongest on landing and booking pages, weak on app screens (those checks are still on its roadmap), and its own themes can drift into AI looks (cream paper, pill buttons). Audit mode only reports; redesign keeps every link, form field and heading. Impeccable (free) is the "more control, more to learn" alternative (62 fixed rules, no AI in the detector). On Connectric we still use only `/hallmark audit` (Open Source Repositories).
- **One-run test of four design skills** (one plain landing page, same model, one run each; transcript names no creator): the start page had a logo wall of invented companies and "3,200 teams". Hallmark: about 8 min, $3.18, zero fails on its own linter. Impeccable: boldest redesign, about 20 min, $7.69. unslop (Demir's): kept the page, tidied spacing and colours, about 4 min (transcript garbled), $1.36. Taste: polished SaaS look, kept the invented "3,200 teams", 87 min, $11.22, and scored worse than no skill on Impeccable's detector. Pick by job: Hallmark to pass checks fast, Impeccable for a bold direction you wouldn't prompt, unslop (Demir's) when the page is fine and only the tells need to go, Taste for a polished SaaS look if you can wait. Scores come from two linters written by the contestants, and a linter measures a house style, it doesn't see the page: look at it yourself, and remove invented numbers and logos by hand.
- ▸ 💡 Inspiration library (ideas to keep in mind, not rules)
  **Micro-interactions worth borrowing**
  - Button hover: the label slides up and an identical copy slides in from below (masked); the button shrinks slightly while pressed. Or change text and background colour together.
  - Keyboard-shortcut hint: the key caps press down in a small animation, so the shortcut sticks.
  - Toasts: slide up from the bottom; can hold a loading state, then a success state with a small celebration (particles) for big moments.
  - Name tag on hover: hovering a team member's photo pops a small pill with their name, slightly tilted, with a springy ease (about 500 ms).
  - Shimmer border: a gradient that slowly travels around a card or button border. Add a pause control.
  - Text that pops out: hovering a word in a sentence shows a small image of it, so the text explains itself without extra copy.
  - Step progress: in a multi-step form, the line between step circles draws itself as you advance.
  - Card stack: notification cards stacked; the top one swipes away (rotates and fades) and the ones behind scale up and move forward to fill the gap.
  - Search expand: a magnifying-glass icon grows into the full search field when clicked.
  - Plan limits on hover: hovering a limit (e.g. "20 links") slides in what Pro gives you, instead of a crossed-out number.
  - **Modern CSS that replaces JavaScript** (check support on [caniuse.com](http://caniuse.com/) first): anchor positioning + the `popover` attribute for tooltips and dropdowns that flip by themselves; `contrast-color()` for readable text on user-picked colours; `corner-shape` for squircles and notches; `sibling-index()` for staggered animation delays; gap rules for grid dividers. Ask Claude to use them instead of a library.
  - **Stop AI writing old-style CSS/JS:** install Google Chrome's modern-web-guidance skill (`npx modern-web-guidance@latest`, free). Models write old web code (ask for a tooltip and you get a positioning library where the browser can do it itself); the skill holds hand-written guides for modern HTML/CSS/JS, and on a web task the agent searches a local index (no API key) and loads one short guide with the pattern, the gotchas and a light fallback, so you don't have to name the feature. In one test of the same prompt (user table, edit modal, auto-growing textarea, popover that follows its row), plain Claude Code hand-rolled everything (JS height maths, no anchor positioning, background page still scrolled behind the modal); with the skill it used `field-sizing: content`, anchor positioning with a polyfill fallback, and locked the page scroll under the dialog. It still needed one manual fix (`flip-block`). The CLI also has `search`, `retrieve`, `list` and `legacy scan` (finds old patterns in an existing codebase; a one-line "make this modern" prompt then fixed them). Features must be Baseline "widely available" (in all browsers for 30 months) by default; change it in `AGENTS.md`. It sends anonymous usage data by default (one flag turns it off). Another video quotes the project's own evals at 52% to 86% of checks passing with the guide (not checked). Read the diff and test in the browsers you support (Kyle, Web Dev Simplified; Top 10 GitHub repos video).
  **A sidebar done well** (from a Figma tutorial; the details carry over to code)
  - Text, a few soft dividers and good icons; the icons do most of the work.
  - A compact palette of white and near-white with a very faint outline on every surface; pop-overs get a soft shadow in light grey, not transparent black.
  - Hover: a highlight rectangle fades in behind the item. Sub-menus and option cards fade in while sliding up a few pixels.
  - One element turns into the next: a clicked button grows into the search bar (same element in both states, so it morphs instead of fading).
  - Icon-only rows get a small label pop-over on hover; the selected item gets a coloured outline and a soft blurred glow.
  - An action hint slides in on hover (a link icon appears next to "Connect").
  - Loading: the icon turns in half-turn steps every 300 ms with a spring (stiffness about 550, damping about 40); success: the check mark slides in from the side (masked) rather than fading, 300 ms ease-out.
  **Desktop-app patterns** (from designing a macOS app)
  - The app comes to you: a quick-capture panel on a keyboard shortcut, shortcut hints next to its buttons, and on submit it collapses into a toast and slides away (optimistic: it saves in the background).
  - Layout: global actions at the top, navigation in a sidebar, the user's content in the middle. The UI is a frame for their content, so keep the chrome minimal.
  - Show only what's useful now: an empty state with one invitation to add content, filters hidden until there's content, details only on click.
  - Search is always visible; every shortcut shows a visible change; things can be dragged in and out; a floating action bar on the preview.
  - Onboarding teaches the key shortcut by having people press it; a shortcut cheat sheet in settings.
  - Follow the system's light or dark setting.
  **Trends to use as inspiration** (2024–25, use with taste)
  - Text swapping: one word in a headline swaps as you scroll.
  - Hand-drawn scribbles, circles, underlines and arrows against clean bold type.
  - A display font used big as the main visual, once or twice per page.
  - Line grids and line dividers (rounded corners are fine) as a deliberate style.
  - An image or video that morphs on scroll into the next section.
  - A scroll-driven diagram that explains a process step by step.
  - Photos in menus and next to product names, so visitors know what each name is.
  - Doodles, stickers (star shapes with rounded points, a quirky display font, an offset shadow at full opacity), slow parallax in wide margins.
  **Effect styles** (decorative; for cards, stickers, illustrations)
  - Clay: a desaturated colour with two inner shadows (light top-right, dark bottom-left) and a drop shadow; good for isometric illustrations.
  - Metallic card: a grey to dark-blue linear gradient with a clear change in the middle, a white radial highlight on top, inner shadows; a 20% colour layer turns it rose gold, bronze or titanium.
  - Kaleidoscope: a rainbow radial gradient under an angular black-and-white gradient (blend modes); striking on cards, stickers and buttons but poor for reading text.
  - Mesh gradient: blurred, semi-transparent circles stacked with an overlay blend; 8–10 layers for vivid colour. Add noise for texture.
  **Designer habits**
  - Stuck on a design: move on and come back later.
  - Look for muted colours in nature and art, not just the saturated corner of the colour picker; take one or two colours from a palette generator.
  - Heavy scroll effects fit awareness sites (brand stories); sites that must convert stay simple.
  - Mood board first, then design.
  **Resource list** (names as given in the videos, not tested; only ones AI doesn't replace)
  - Design Spells: curated micro-interactions from real products.
  - Unsectioned: websites cut into searchable sections.
  - UX of AI: interface patterns for AI products.
  - [uiverse.io](http://uiverse.io/): small UI elements (buttons, loaders) as copyable CSS.
  - Fontjoy: font pairing ideas (for when a second family is allowed). Font Trio does the same with a preview on a real page and a shadcn install command.
  - [interior.dev](http://interior.dev/): small, polished micro-interactions to copy: copy button, hold to confirm, floating label, inline validation, password strength, skeleton swap.
  - icons0: one search across 223 icon sets, with an MCP for agents. Search within the one set the site uses (one icon style per site).
  - Shoogle: one search across the trusted shadcn registries, with live previews of each block.
  - TypeUI: 77 style skills and 449 UI prompts ("paper style", "fantasy style"); not tested.
  - Shopify Burst: free stock photos, well organised.
  - Endless Tools: customisable 3D objects.
  - Logoipsum: placeholder logos, for mockups only (never on a live site).
  - Excalidraw: quick architecture and flow sketches.
  - Remotion: product and ad videos made with code (React). remocn adds shadcn-style animation components plus an agent skill: Claude made a 10-second promo from one prompt (26 min), but ignored the brand until told, so give it the design system. Downloads as MP4.
  - shadcn Typeset: one CSS file you own that styles rendered Markdown and HTML (blog posts, docs, AI chat answers) inside one container. Its builder sets the line width (about 70 characters), fonts, size and spacing, and gives a setup prompt per framework.
  - Shark: a tour component for step-by-step onboarding inside an app.
  - UI SDK (Vercel, new; watch): behaviours (popup, drag, reorder) instead of finished components, plus an agent bridge so a coding agent operates the UI through component actions instead of screenshots. Vercel's benchmark (17 → 7 tool calls, about 300k → 70k tokens) not checked.
  - Obsidian: browse a folder of Markdown notes as a linked graph (fits the cross-project wiki in toggle 2).
- ▸ ⚠️ Pitfalls
  - Tweaking the design system in the abstract instead of on a real page.
  - Changing the design system after coding started. Changes then ripple everywhere.
  - Default icons and default fonts. They're the #1 sign of a vibe-coded app.
  - Open-ended "make it better" loops. In a 100-round test the site ended up bloated and broken. Give a direction and stop when you like it.
  - AI-made illustrations with no direction. Commission a base style (a few hundred dollars) and generate variants from it. Or lock a style in a skill with your own reference images: Chip's Illustration Skills for a ChatGPT Project keep the brand hex codes in the instructions, memory set to Project only, the references in Sources and **the logo attached to every message** (ChatGPT often ignores images in Sources when it renders and invents a logo; rules written as text hold). The repo's example images aren't MIT-licensed, so make your own set ([Chip](https://madebychip.com/chatgpt-can-actually-stay-on-brand-now.html)).
  - **The character changes between images:** attach the hero reference image to every message, even if it's in Sources. For one-off colours, put the primary and accent hex codes in the request; the style stays.
  - **Logos: don't ask for "a logo".** Use a logo-design skill that writes a brief, researches the category, builds 3 SVG concepts and tests each at 16 px, in one colour and beside competitors, then waits for your pick before building the kit. Its score checks construction, not taste; run a trademark search yourself. ([logo-design-skill](https://github.com/kaankiziltug/logo-design-skill), details in *AI tools → AI Skills*.)
- ▸ 🎥 Learn more from these videos
  - [How I Build Beautiful UIs with AI (My design workflow)](https://www.youtube.com/watch?v=H1l66NhU-_8) — Ras Mic, Paper — the main one
  - [Why All AI-Generated Websites Look the Same (And How to Fix It)](https://www.youtube.com/watch?v=7ZUD9H431FE) — Chip, nine signs of AI slop, Path A (capture with Paper) and Path B ([getdesign.md](http://getdesign.md/) + font pairing). cover-the-logo test
  - Made by Chip articles (each has a video; videos read 2026-12-04, nothing beyond the articles except the Bitwarden touches in the onboarding bullet): [One Artboard, Zero Code](https://madebychip.com/one-artboard-zero-code.html) — Figma → Paper → Claude Code, prompts for icons, easing and spacing · [Can AI Agents and Paper Replace Figma?](https://madebychip.com/can-ai-agents-and-paper-replace-figma.html) — Stephen Zhang, AI tells, tuner · [Five Shaders, Zero Code](https://madebychip.com/five-shaders-zero-code.html) — Paper shaders · [Five Motion Graphics, Zero After Effects](https://madebychip.com/five-motion-graphics-zero-after-effects.html) — text-to-lottie · [One Brief, Two Designers](https://madebychip.com/one-brief-two-designers.html) — onboarding · [ChatGPT Can Actually Stay On-Brand Now](https://madebychip.com/chatgpt-can-actually-stay-on-brand-now.html) — illustration skill
  - [Building beautiful UI using AI (My design workflow)](https://www.youtube.com/watch?v=vpU9lZY69O4) — Ras Mic, design tokens + Claude Design
  - [I Moved My Entire Design System from Figma to Claude](https://www.youtube.com/watch?v=rYbqXNSIYcM) — Omar, coded component library
  - [Stop reading your agent's plans. Make it show you instead](https://www.youtube.com/watch?v=zE7Wh5hMkBQ) — HTML mockup trick, short
  - [I Vibe Coded a Beautiful AI Orb With Claude Code](https://www.youtube.com/watch?v=vT8lwtlcE8k) — artifact → codebase
  - [The Only Formula Behind Truly Great Apps](https://www.youtube.com/watch?v=YS7uOXjmJTA) — taste and focused direction
  - [How I Make Apps FEEL Premium (5 examples)](https://www.youtube.com/watch?v=MXLF8b15GhQ)
  - [How I Make Apps FEEL 10x Better (5 Design Secrets)](https://www.youtube.com/watch?v=8mMH6Pq8qnE)
  - [This UI/UX Redesign Will Teach You More Than 100 Tutorials Combined](https://www.youtube.com/watch?v=GGg61sdEjeI) — 15-point checklist
  - [The UX Psychology Behind Apps People Can't Stop Using](https://www.youtube.com/watch?v=2TlIg3VokY8)
  - [Top 3 UX/UI Redesigns That Make You Design Like a Pro](https://www.youtube.com/watch?v=zr37ibqXl1U) — paywalls, pricing
  - [How I designed my new app with Claude & Paper](https://www.youtube.com/watch?v=pGhRBJZRMvk) — locked-UI page, updating every mockup
  - [Claude Design Pt2: Building a Carousel Post](https://www.youtube.com/watch?v=eXR0F5vUOXk) — comment, edit, tweak and draw tools
  - [Building Beautiful Websites with Claude Code Is Too Easy](https://www.youtube.com/watch?v=86HM0RUWhCk) — frontend-design skill, brand folder
  - [Design trends that kill sales](https://www.youtube.com/watch?v=lpqTva43Bxo) — hero visual must match the headline
  - [Don't waste time on specs: /prototype instead](https://www.youtube.com/watch?v=n0VhIVtviC0) — switchable variants on the real page
  - [Claude Code Course For Product Designers](https://www.youtube.com/watch?v=oXCcevo9Vj0) — preview pane, select + annotate
  - [How to NOT design AI SLOP](https://www.youtube.com/watch?v=uJ3KtEEM66I) — spotting slop, typography
  - [These 12 Mistakes Make Your App Feel CHEAP](https://www.youtube.com/watch?v=q4TdOOkCDbw) — quick polish checklist
  - [The Claude Design Workflow Nobody Is Showing Yet](https://www.youtube.com/watch?v=NXo02yw_1Ac) — design system from an existing site, handoff to Claude Code
  - [Design, Build & Launch Live Websites with Claude Code](https://www.youtube.com/watch?v=aFPKFPoQhf0) — design brief, outside-in fixes, rules as you go
  - [Claude Fable 5 Web Design One-Shots](https://www.youtube.com/watch?v=-NgS2vzOeUQ) — visual AI tells
  - [Relume MCP Gives Claude Super Powers](https://www.youtube.com/watch?v=Ne20A_kwwFE) — named section library
  - [I Tested Claude Skills for Web Design](https://www.youtube.com/watch?v=jT5YdajTg6I) — which design skills invent and which only audit
  - [These Mobile mistakes drop conversion](https://www.youtube.com/watch?v=P2_8dTsno1s) — mobile hero checks, stock icons that read as AI
  - [Easily Add Shaders to WordPress In Minutes (Claude Code)](https://www.youtube.com/watch?v=zLUwrhWNOIg) — [shaders.com](http://shaders.com/) → plain JS → Claude Code; the technique works outside WordPress too
  - [WebGL effects with no code](https://www.youtube.com/watch?v=e45q6FbAbDw) — Unicorn Studio effects, events and embeds
  - [Everything About Above The Folds](https://www.youtube.com/watch?v=b8pS6p5GScw) — hero three questions, 80–90% height, sub-page title bars
  - [A Practical Guide To Website Page Layouts (3/3)](https://www.youtube.com/watch?v=vLOhb8cifI8) — client copy into layouts
  - [Breaking Down a Real Client Website Design](https://www.youtube.com/watch?v=m3ICYGr-H60) — home order, footer, pricing, contact
  - [I Studied 10,000 AI Websites](https://www.youtube.com/watch?v=mImbbszCjCI) — mirror test, 60-30-10, depth, motion with a job, free sample
  - [The one thing vibe coding CAN'T fix](https://www.youtube.com/watch?v=RCneB_MQ7qs) — identity from a mood photo, wireframe from many sites
  - [Claude Just Changed Web Design Forever](https://www.youtube.com/watch?v=iVRsoSG3WuI) — real assets, surgical changes, pitch mockups
  - [Creator Of The Best Design Skill Unveiled His AI Design Workflow](https://www.youtube.com/watch?v=-bv2xKQzZio) — references, numeric bar, separate judge
  - [Claude Skills for Designers](https://www.youtube.com/watch?v=ia8xgSqqQ_0) — Taste, Impeccable, Mobbin, [transitions.dev](http://transitions.dev/)
  - [This Claude Skill Changed UI Design Forever](https://www.youtube.com/watch?v=_ZSrFN_ayZs) — six design skills tested, stacking order
  - [Give Claude a Senior Designer's Taste](https://www.youtube.com/watch?v=Bhc3CL-cQm0) — Stage Show, Emil's motion skills, unslop
  - [Fable 5 VS Web Designer](https://www.youtube.com/watch?v=inRonh4mTYQ) — designer process vs Impeccable
  - [New way to prompt Fable 5 to design amazing websites](https://www.youtube.com/watch?v=eiz7FwVSBNk) — the design folder Claude Code reads
  - [Using Claude Design 2.0 to NOT Produce SLOP](https://www.youtube.com/watch?v=YSYqFBq68Wk) — mood screenshots, editing the system and its voice
  - [Copying other website's Design.MD File](https://www.youtube.com/watch?v=nl6zw_L1j_U) — borrowed design systems, make them yours
  - [Making Vibe Designed Layouts Better](https://www.youtube.com/watch?v=k472CaM72Jk) — hand-built composition + AI, A/B test the fancy hero
  - [Claude Fable 5 UI/UX One-Shots](https://www.youtube.com/watch?v=tSg3FAdWvzI) — video references, browser self-check
  - [Behind The Scenes Of Linear's INSANE Design (w. Linear Team)](https://www.youtube.com/watch?v=icRjQePEa_A) — menu and tooltip details, opinionated defaults, animate only with a purpose
  - [Why everyone can tell you're a vibe coder](https://www.youtube.com/watch?v=NHOCPS1G1xw) — copied components, Tesler's law, onboarding that builds, linked pages
  - [Why the best software must LIE to you](https://www.youtube.com/watch?v=S8DcTJm8pYM) — undo instead of confirm, click vs double-click, safe triangles, press-and-release
  - [The Ridiculous Engineering Of Figma (ft. Figma Team)](https://www.youtube.com/watch?v=5t8dh3DSdBk) — small rules that make it feel simple, progressive disclosure, new patterns
  - [The secret behind weirdly perfect UI designs](https://www.youtube.com/watch?v=neE6wOuBIP8) — edges, telling dense content apart, emphasis by contrast
  - [The stupid simple way to learn UI/UX design in exactly 10 minutes](https://www.youtube.com/watch?v=9WVt1CelBfg) — spacing groups, short hero copy, learn by copying a design exactly
  - [The 3 dashboard UI flaws that give away you've NEVER built one](https://www.youtube.com/watch?v=Ksx9C2-3yMo) — data drives the form, progressive disclosure, hidden UI
  - [EVERYTHING you need to know to build a Dashboard UI in 8 minutes](https://www.youtube.com/watch?v=B7k5rOgmOGY) — sidebar, popover vs modal vs page, charts
  - [Redesigning a Finance Dashboard UI from SCRATCH](https://www.youtube.com/watch?v=Yr2uIcFZDDQ) — rank cards by importance, cut what doesn't help a decision
  - [Everything you need to know about Mobile App UI's in 8 minutes](https://www.youtube.com/watch?v=Gfsd8NNuD9g) — bottom bar, one direction per section, bottom sheets, empty states
  - [Master the 3 Types of CRAZY Mobile UI Swipe Interactions](https://www.youtube.com/watch?v=14h1VnkQvIc) — swipes with a button fallback, slide-to-confirm
  - [Why the 60-30-10 Rule is RUINING Your UI Designs](https://www.youtube.com/watch?v=66oOi9OLMCw) — neutral layers, accent scales, dark mode, OKLCH chart colours
  - [The 7 Color Mistakes that RUIN your UI Designs](https://www.youtube.com/watch?v=EOcY3hPMQkk) — neutral icons, adapting brand colours, element states
  - [The 8 UI/UX Cheat Codes for INSTANTLY Better Designs](https://www.youtube.com/watch?v=c1TvOcKdBVE) — letter-spacing on big text, nested radii, fewer lines
  - [Upgrading 9 CRUCIAL UI Elements](https://www.youtube.com/watch?v=gKM6b2EnW1k) — tab bar, charts, cards, pricing, forms, footer
  - [7 UI/UX mistakes that SCREAM you're a beginner](https://www.youtube.com/watch?v=AH_ugxmLeUM) — flow gaps, effects, spacing, consistency
  - [How to think like a GENIUS UI/UX designer](https://www.youtube.com/watch?v=HE4rLEQpiXY) — user intent first, messy content, load more
  - [The Formula Behind Truly Captivating UI Sections](https://www.youtube.com/watch?v=tNMAFjzapOk) — 5-second test, motion that shows the product
  - [4 UI Design Hacks to KILL boring designs](https://www.youtube.com/watch?v=SfX43uIubj4) — playful context without clutter, a fun 404
  - [7 Modern UI Layouts from 50 Top Software Companies](https://www.youtube.com/watch?v=VPeTgU7la34) — the SaaS home-page sections
  - [Mathematically Perfect Typography for Web Design](https://www.youtube.com/watch?v=7sUUzOCv47U) — font count, type scale, clamp(), line height
  - [8 Web Design Hacks To ACTUALLY Make Your Designs Better](https://www.youtube.com/watch?v=Lp6ey4AyDzA) — two weights and two text colours, shadow settings
  - [Website Layouts To Make A Professional Website Design in 2024](https://www.youtube.com/watch?v=P2ksReDwWkE) — stacking cards, sliders, bento, interludes
  - [Awful To AMAZING Web Designs Easily](https://www.youtube.com/watch?v=ulSOdTgoGeY) — vary the rhythm, break the box
  - [5 Trendy Animations to Steal for Your Next Web Design](https://www.youtube.com/watch?v=ZsP20PN14O0) — five kinds of motion, short preloaders, touch fallbacks
  - [Stop Making Pretty UIs. Think Like a Product Designer](https://www.youtube.com/watch?v=ADaQuZS04Rc) — states, flows and the next step
  - [I spent a week gamifying apps](https://www.youtube.com/watch?v=jSxxAFxjxbU) — progress, currency and rewards tied to real goals
  - [Vibe Coding a Pro UI in SECONDS With AI](https://www.youtube.com/watch?v=xHD01_Onac0) — clean real-product references, icon library in the prompt
  - [How hard is it to REALLY make a no-code 3D animated website?](https://www.youtube.com/watch?v=A_Ozpb0XDuw) — a 3D logo from its SVG in Spline or Blender
  - [You're Using AI for UI Completely Wrong](https://www.youtube.com/watch?v=7Nkx_Yh8FEY) — OrcDev: assemble UI from a library, don't generate it
  - [Stop Burning Tokens - Use Shadcn Blocks Instead](https://www.youtube.com/watch?v=BU1UYqAZW4Y) — shadcn preset → blocks → restyle with one command
  - [UI SDK Might Change How We Build UI Forever](https://www.youtube.com/watch?v=zQPZ2982i78) — behaviours + agent bridge
  - [The Biggest Web UI Breakthrough in Years](https://www.youtube.com/watch?v=aVgR5YHk4QA) — Canvas UI, HTML in Canvas
  - [Shadcn Just Fixed Markdown](https://www.youtube.com/watch?v=oD5l1dIyZxA) — Typeset for rendered Markdown
  - [You Can Build Videos with Shadcn UI Now](https://www.youtube.com/watch?v=gb2LJv992Sw) — remocn promo videos
  - [4 UI Libraries You've Never Heard Of](https://www.youtube.com/watch?v=DTD3OoEwoLU) — Shark tour component, dot-matrix loaders
  - [This Open Source 3D Library Is INSANE](https://www.youtube.com/watch?v=1xwi0hKMsGc) — three UI templates with their prompts
  - [4 Open Source Tools That Feel Illegal To Be Free](https://www.youtube.com/watch?v=ZeXz1CHnCFg) — [interior.dev](http://interior.dev/), Social SDK, Ponytail, Ghostex
  - [These 5 Open Source Tools Shouldn't Be Free](https://www.youtube.com/watch?v=XK1-c3fK7Y8) — TypeUI, nuqs, Font Trio, Better-T-Stack
  - [5 Open Source Tools That Feel Illegal To Be Free (July)](https://www.youtube.com/watch?v=ng8Mar6zIvc) — icons0, DitherKit
  - [5 Open Source Tools That Feel Illegal To Be Free (May)](https://www.youtube.com/watch?v=ZF3XcIyUsAM) — Handy, Shoogle
  - [The Psychology Behind Beautiful Web Design](https://www.youtube.com/watch?v=HAoSwjz9F7g) — choosing a hero photo
  - [Why Your Vibe-Coded App Looks Cheap (And How to Make It Premium)](https://www.youtube.com/watch?v=w7k7Z-6Cg44) — app genres, mining category winners
  - [The design of a fun Quit-Drinking App | App Breakdown #95](https://www.youtube.com/watch?v=HrmQXXI7kzE) — badges, share loop, permission asks
  - [CSS Is Killing JavaScript - 16 New CSS Features](https://www.youtube.com/watch?v=mUdAoSwJ8Uw) — modern CSS replacing JavaScript
  - [ChatGPT presents you something Otterly Cute…](https://www.youtube.com/watch?v=Y475WvXxbPg) — keeping illustrated characters consistent
  - [Stop Getting Ugly AI Logos — Use This Claude Code Skill](https://www.youtube.com/watch?v=FtC38UkSVkA) — logo-design skill workflow
  - [Designing With AI Agents: The New Design-to-Code Workflow](https://www.youtube.com/watch?v=-7eDA1WQ7p8) — borrow a layout, then rebrand
  - [Can AI Finally Fix Design-to-Code Handoff? | Elyx.design in Practice](https://www.youtube.com/watch?v=CGvIXHglTfg) — one parent component with variants
  - [She Designs Real Apps With AI (No Coding Required)](https://www.youtube.com/watch?v=3iFwjyyVNCA) — checking states in real components
  - [How a Solo Founder Ships Her Entire Product and Catches AI Slop](https://www.youtube.com/watch?v=yGnszpz8NAY) — component count, AI tells
  - [The Weird Way Tech Steals From The Real World](https://www.youtube.com/watch?v=gdP8OBDBnLM) — IKEA effect, decision points
  - [I Redesigned Bitwarden's Onboarding. Then AI Did It Too.](https://www.youtube.com/watch?v=DSTfLZmpkb4) — Chip: onboarding order, picking up where they left off, plain choice cards
  - [Google Just Fixed AI Slop - At Least For Web Devs](https://www.youtube.com/watch?v=ty277pJL9ec) — modern-web-guidance skill, legacy scan
  - [Top 10 GitHub Repos This Week | Nov 23 – Nov 29 | The Agent Skills That Stuck](https://www.youtube.com/watch?v=H9pzfhjH7Ak) — Google's web-guidance and Stitch skills
  - [Why Every AI Website Looks the Same (and the Free Fix)](https://www.youtube.com/watch?v=4kaKydsZW1U) — Hallmark vs Impeccable, real facts only
  - [Hallmark vs Impeccable vs unslop vs Taste Skill: Who Actually Fixes AI Slop?](https://www.youtube.com/watch?v=BHkjn2rrkJ8) — one-page test: time, cost, when to use
  - [Brutally Honest Advice About App Design in 18 Minutes](https://www.youtube.com/watch?v=x68ZPO8lJ4E) — useful over pretty, watch five users
  - [Master These Five Copywriting Principles](https://www.youtube.com/watch?v=CoEOXJTeAHM) — "so what?" test, specific numbers
  - [The Secret Behind Apps People Trust Instantly](https://www.youtube.com/watch?v=O42ZeNeon1A) — three doubts: exit, effort, next step
