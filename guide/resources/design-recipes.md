# 🎨 Design recipes (inspiration, not rules)

Ideas and recipes kept out of [toggle 5](../workflow/05-design-ui.md) so it stays short. Use them as inspiration when a page needs a wow factor; they are creators' tips, not tested here. Toggle 5 holds the rules.

## Paper shader presets (Chip)

Source: [Chip, five shaders zero code](https://madebychip.com/five-shaders-zero-code.html).

- **Liquid Metal** (logos, glows): tune Repetition, Contour, Distortion, Softness, Angle, Red and Blue Shift, Speed and Scale. Tuned values transfer: the logo settings worked almost unchanged as a button's glow, so save good values for reuse.
- **Gem Smoke** (logo or wordmark): set three colours from the brand palette (his example: white, light green, dark green). On a wordmark: outer distortion 100%, inner distortion 67%, inner glow 61.
- **Smoke Ring** (haze or glow behind content): black fill with a brand-colour foreground, enlarged along the bottom edge; anything on top must stay readable.
- **Fluted Glass** (hero photo): start from a cinematic silhouette photo. **Size** matters most: wider gaps between the lines feel dynamic instead of dense. Then Highlight and Shadow, a slight Angle, light Distortion, a small Shift and some Blur. Add a left-to-right gradient so the headline stays readable.
- **Halftone CMYK** (background photo, e.g. sign-up page): Dots, Ink and Sharpness do the most work, Grid Noise adds texture; pull back the red and green gain so the colour doesn't overwhelm the UI; a bottom gradient keeps the form readable.
- **Shader in a shape:** a shader can be constrained to one shape (an icon, a circle). For a glowing AI button: Liquid Metal on a circle as the glow, with the frosted panel (grey rounded rectangle, backdrop blur), the icon and a circling white border done in CSS.
- **ASCII Art** (community preview tool by Paidax, in AI tools): a grittier version of a photo; tune size, density, exposure, uniformity (numbers or classic character sets), scatter and fuzziness.

## Micro-interactions worth borrowing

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

## A sidebar done well (from a Figma tutorial; the details carry over to code)

- Text, a few soft dividers and good icons; the icons do most of the work.
- A compact palette of white and near-white with a very faint outline on every surface; pop-overs get a soft shadow in light grey, not transparent black.
- Hover: a highlight rectangle fades in behind the item. Sub-menus and option cards fade in while sliding up a few pixels.
- One element turns into the next: a clicked button grows into the search bar (same element in both states, so it morphs instead of fading).
- Icon-only rows get a small label pop-over on hover; the selected item gets a coloured outline and a soft blurred glow.
- An action hint slides in on hover (a link icon appears next to "Connect").
- Loading: the icon turns in half-turn steps every 300 ms with a spring (stiffness about 550, damping about 40); success: the check mark slides in from the side (masked) rather than fading, 300 ms ease-out.

## Desktop-app patterns (from designing a macOS app)

- The app comes to you: a quick-capture panel on a keyboard shortcut, shortcut hints next to its buttons, and on submit it collapses into a toast and slides away (optimistic: it saves in the background).
- Layout: global actions at the top, navigation in a sidebar, the user's content in the middle. The UI is a frame for their content, so keep the chrome minimal.
- Show only what's useful now: an empty state with one invitation to add content, filters hidden until there's content, details only on click.
- Search is always visible; every shortcut shows a visible change; things can be dragged in and out; a floating action bar on the preview.
- Onboarding teaches the key shortcut by having people press it; a shortcut cheat sheet in settings.
- Follow the system's light or dark setting.

## Trends to use as inspiration (2024–25, use with taste)

- Text swapping: one word in a headline swaps as you scroll.
- Hand-drawn scribbles, circles, underlines and arrows against clean bold type.
- A display font used big as the main visual, once or twice per page.
- Line grids and line dividers (rounded corners are fine) as a deliberate style.
- An image or video that morphs on scroll into the next section.
- A scroll-driven diagram that explains a process step by step.
- Photos in menus and next to product names, so visitors know what each name is.
- Doodles, stickers (star shapes with rounded points, a quirky display font, an offset shadow at full opacity), slow parallax in wide margins.

## Trends for 2027 (Self-Made Web Designer, Chris Misterek; his verdicts, not tested)

Inspiration only: toggle 5 and the house rules still win. "Green" = fine on client work, "yellow" = full strength on your own portfolio, toned down for a client.

- **Menu as a moment** (green): plan the navigation with the design: a fly-out, an unusual layout or a planned hover per link. It still has to work as a menu.
- **The page as a place** (yellow): a room you explore instead of stacked sections. For a client: give one section depth (blurred background, slightly different scroll speeds).
- **The owner on the page** (yellow): a 3D avatar. For a client: a few photos with the same position and light where only the pose or expression changes, swapped on hover or scroll.
- **Off-grid layout** (green): images orbit or shift around the headline. Keep plenty of white space so the eye still lands on the text.
- **Monospace as the main font** (green, best for technical brands): keep it large with generous line spacing and not for long articles. Free on Google Fonts: JetBrains Mono, Fragment Mono, Anonymous Pro. (Ours: it counts as one of your two families; as small decoration it is an AI tell, toggle 5.)
- **The whole colour wheel** (green): many colours paced evenly. For a client: keep the neutrals and let one section show them. (However, toggle 5 keeps one accent for what people click, so the risk is buttons drowning; style only.)
- **Trinkets** (yellow-green): a few small objects or characters that react on hover. For a client: icons in unusual places or one small 3D object to play with.
- **Impossible nature** (green, mostly health and nature brands): believable but unreal landscapes. (Ours: never in place of photos of the client's real work, toggle 5.)
- **Made by hand** (yellow): paper, riso and hand-drawn looks in 2 or 3 colours. The light version, grain on one card or element, fits most sites.
- **Old meets new** (yellow): classical art next to modern components; he says it is already overdone, above all the touching-hands picture.
- **Chrome** (yellow, music or streetwear brands): liquid-metal type or one shiny 3D object.
- **Old desktop helper** (yellow): a Windows-XP-style guide character. Visitors with a task find it in the way; keep it to a portfolio or the 404 page.

## Effect styles (decorative; for cards, stickers, illustrations)

- Clay: a desaturated colour with two inner shadows (light top-right, dark bottom-left) and a drop shadow; good for isometric illustrations.
- Metallic card: a grey to dark-blue linear gradient with a clear change in the middle, a white radial highlight on top, inner shadows; a 20% colour layer turns it rose gold, bronze or titanium.
- Kaleidoscope: a rainbow radial gradient under an angular black-and-white gradient (blend modes); striking on cards, stickers and buttons but poor for reading text.
- Mesh gradient: blurred, semi-transparent circles stacked with an overlay blend; 8–10 layers for vivid colour. Add noise for texture.

## Designer habits

- Stuck on a design: move on and come back later.
- Look for muted colours in nature and art, not just the saturated corner of the colour picker; take one or two colours from a palette generator.
- Heavy scroll effects fit awareness sites (brand stories); sites that must convert stay simple.
- Mood board first, then design.

## Tools and resources (names as given in the videos, not tested)

- Design Spells: curated micro-interactions from real products.
- Unsectioned: websites cut into searchable sections.
- UX of AI: interface patterns for AI products.
- [uiverse.io](http://uiverse.io/): small UI elements (buttons, loaders) as copyable CSS.
- Fontjoy: font pairing ideas (for when a second family is allowed). Font Trio does the same with a preview on a real page and a shadcn install command.
- Shopify Burst: free stock photos, well organised.
- Endless Tools: customisable 3D objects.
- Logoipsum: placeholder logos, for mockups only (never on a live site).
- Excalidraw: quick architecture and flow sketches.
- Shark: a tour component for step-by-step onboarding inside an app.
- Obsidian: browse a folder of Markdown notes as a linked graph (fits the cross-project wiki in toggle 2).
