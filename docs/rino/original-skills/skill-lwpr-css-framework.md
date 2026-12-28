---
name: lwpr-css-framework
description: LWPR CSS framework by Rino de Boer, with variables and classes for consistent websites. Use when building an HTML prototype or website in code, or setting up colors, a type scale, spacing or buttons.
---

# LWPR CSS framework

Some parts are fixed (the spacing scale, body sizes, the class set). Other parts are decided per project (colors, fonts, the type scale). Where a part is decided per project, this file gives the method, not the answer. Treat it as a starting point: extend it when a project needs more, but don't invent a parallel system next to it.

If a design principles skill is loaded too, that one decides what the page should say and how it's laid out. This one decides how it's built.

### Names

Use the names in this file exactly as written: classes like `title-2`, `heading-on-light`, `btn-solid`, `boxed-m`, `pad-tb-80`, `flex-column`, `gap-20` and `card`, and variables like `--primary-brand-1`, `--size-24`, `--title-size-1`, `--body-size-m`, `--heading-font`, `--button-radius` and `--radius-m`. The framework works on any platform: plain HTML, a WordPress theme, Bricks, Elementor or anything else.

### The three rules

**1. One property, one owner.** No two classes set the same CSS property. Typography is split into a size class and a color class: `title-2` sets font size, weight and line-height, `heading-on-light` sets the color. Layout is split the same way: `flex-row` sets direction, `flex-align-center` sets alignment, `gap-20` sets the gap. So classes stack freely in any order and never fight. There are no override classes.

**2. Component classes are complete.** A button, card or badge sets its own background, text color, border and radius in one class. Never stack a color role, `bg-*` or `rounded-*` class on top of a component.

**3. Starting point, not a fixed set.** Most projects need more than the defaults. Need a second badge, duplicate `badge-1` into `badge-2` and change only the colors. Need a sidebar layout or an animated link, make it a project class. Follow rules 1 and 2 and the existing naming when you extend.

**Never use local values.** Every color, size and radius in a class comes from a variable. No hex codes or pixel values sprinkled throughout any of the files.

### How to build the prototype

1. Decide the per-project values: colors, fonts, type scale (see below).
2. Write one `<style>` block (or one CSS file) in this order: the `:root` variables, the base tag styles, then all framework classes, then any project classes.
3. Build the page with the classes. Every section follows the same shape (see "How a section is built").

---

## Variables

### Colors: decided per project

The starting point is eight colors, which is the minimum a real website needs: two accent tones, three light tones and three dark tones, all from the same hue.

| Variable | Role |
| --- | --- |
| `primary-brand-1` | Brightest, most saturated brand color. Button fills, accents on dark backgrounds |
| `primary-brand-2` | Same hue, slightly darker. Button hover, accent text and links on light backgrounds |
| `primary-light-1` | Lightest. Page background, headings on dark |
| `primary-light-2` | Light surface. Alternating sections, body text on dark |
| `primary-light-3` | Light tint. Borders, dividers, detail text on dark |
| `primary-dark-1` | Darkest. Headings, dark section backgrounds |
| `primary-dark-2` | Body text |
| `primary-dark-3` | Detail text: captions, dates, meta |
| `primary-transparent-1` | `primary-brand-1` at low opacity (about 12%, written as 8-digit hex `#RRGGBBAA`). Tinted surfaces like badges |

How to build them:

- **Brand 1 and 2:** pick the brand color from the prompt (or choose one that fits the brand). Brand 2 is the same hue, noticeably darker, so it stays readable as text on light backgrounds.
- **Lights and darks:** tint the lights and shade the darks with a little of the brand hue instead of pure grey. Light 1 is near white, light 3 is a visible tint. Dark 1 is near black, dark 3 is still dark enough to read as text on light 1.
- **Contrast:** body text (`dark-2` on `light-1`, `light-2` on `dark-1`) must be comfortably readable. Check it.

This is direction, not a cage. A site can be almost black and white with color only on the buttons if that’s what the brief requires. What stays the same is the logic: tone 1 for headings, tone 2 for body, tone 3 for detail, on both light and dark backgrounds.

**Secondary color: optional.** Add one only when the design needs a second accent. If you do, mirror the naming (`secondary-brand-1`, `secondary-brand-2`, and lights or darks only if needed). Backgrounds and buttons get project classes for the secondary color by duplicating and renaming: `bg-brand-1` into `bg-secondary-1`, `btn-solid` into `btn-solid-secondary`. Badges are numbered, not named after a color: a secondary badge is simply the next number (`badge-3` if `badge-2` is taken). One exception: the subtitle and link roles may point to `secondary-brand-1` or `secondary-brand-2` when a secondary color exists and the design calls for it, because choosing their color per project is the point of those roles. No other core class references secondary variables.

### Sizes: fixed

A 4pt spacing scale. Sizes from 32 up clamp down on smaller screens; small sizes stay fixed. Names are the desktop pixel value. 1rem = 16px. Use these exact values:

```css
--size-0: 0rem;
--size-4: 0.25rem;
--size-8: 0.5rem;
--size-12: 0.75rem;
--size-16: 1rem;
--size-20: 1.25rem;
--size-24: 1.5rem;
--size-32: clamp(1.75rem, 1.662rem + 0.376vw, 2rem);
--size-40: clamp(2.125rem, 1.993rem + 0.563vw, 2.5rem);
--size-48: clamp(2.5rem, 2.324rem + 0.751vw, 3rem);
--size-64: clamp(3.25rem, 2.986rem + 1.127vw, 4rem);
--size-80: clamp(3.875rem, 3.479rem + 1.69vw, 5rem);
--size-96: clamp(4.5rem, 3.972rem + 2.254vw, 6rem);
--size-128: clamp(5.8rem, 5.025rem + 3.305vw, 8rem);
--size-160: clamp(7rem, 5.944rem + 4.507vw, 10rem);
```

### Font sizes

**Fixed:**

```css
--title-subtitle: 0.875rem;
--body-size-l: 1.125rem;
--body-size-m: 1rem;
--body-size-s: 0.875rem;
```

Body sizes never shrink on mobile.

**Title sizes: calculated per project.** `title-size-1` to `title-size-6` come from a modular scale. Don't pick sizes by eye; run the calculation.

**Step 1: choose two ratios** that fit the design: one for mobile, one for desktop. Any ratio is fine, as long as every title size comes from the calculation below. Example ratios: 1.067, 1.125, 1.2, 1.225, 1.25, 1.3, 1.333, 1.375, 1.414, 1.5, 1.618. Values in between are fine too. A bigger ratio gives bigger headlines: 1.333 on desktop makes `title-1` about 90px, and going bigger is fine when the design calls for it. Keep the mobile ratio at or below the desktop ratio, so large titles don't overwhelm small screens.

**Step 2: calculate the pixel sizes.** Base is 16px. For each step n (title-6 is n = 1, title-1 is n = 6):

- mobile px = 16 × mobile ratio^n, rounded to a whole pixel
- desktop px = 16 × desktop ratio^n, rounded to a whole pixel

**Step 3: turn each pair into a clamp** that scales between a 360px and a 1120px viewport:

- slope = (desktop px − mobile px) / (1120 − 360)
- intercept px = mobile px − slope × 360
- value = `clamp(mobile/16 rem, intercept/16 rem + slope × 100 vw, desktop/16 rem)`
- Round rem values to 4 decimals.

**Step 4: map them to the variables.** step 6 becomes `title-size-1`, step 5 `title-size-2`, down to step 1 as `title-size-6`.

Worked example, balanced scale (1.2 / 1.25): title-1 is 48px on mobile and 61px on desktop. Slope = 13 / 760 = 0.017105, intercept = 48 − 6.158 = 41.842px. Result:

```css
--title-size-1: clamp(3rem, 2.6151rem + 1.7105vw, 3.8125rem);
--title-size-2: clamp(2.5rem, 2.2336rem + 1.1842vw, 3.0625rem);
--title-size-3: clamp(2.0625rem, 1.8849rem + 0.7895vw, 2.4375rem);
--title-size-4: clamp(1.75rem, 1.6612rem + 0.3947vw, 1.9375rem);
--title-size-5: clamp(1.4375rem, 1.3783rem + 0.2632vw, 1.5625rem);
--title-size-6: clamp(1.1875rem, 1.1579rem + 0.1316vw, 1.25rem);
```

If you can run code, calculate with a short script instead of by hand.

**More than six sizes.** A project can use seven or eight title sizes with the same formula. `title-1` is always the largest text on the site, so with eight sizes, `title-1` is step 8 and the rest step down from there. There is no separate set of display sizes.

### Fonts: decided per project

Two families, never three.

```css
--heading-font: "Font Name", serif;
--body-font: "Font Name", sans-serif;
```

Pick fonts that fit the brand; serif or sans depends on it. Avoid fonts that feel cheap, childish or too extreme. Load them from Google Fonts in the prototype. Pick the heading and body weights per project too (defaults: 700 heading, 400 body, 600 buttons and links).

### Radius: decided per project

```css
--button-radius: ...;  /* every button corner; a very large value gives pill buttons */
--radius-s: ...;
--radius-m: ...;
--radius-l: ...;
```

Defaults are 8px, 16px and 32px for s, m and l. Pick values that match the brand's feel: sharp and serious, or soft and friendly. Keep them consistent.

---

## Base tag styles

Write these first, so headings and text without a class already look right:

- `body`: `body-font`, `body-size-m`, body weight, line-height 160%, color `primary-dark-2`, background `primary-light-1`.
- `h1` to `h6`: `heading-font`, and the matching `title-*` size, weight and line-height (h1 = title-1 ... h6 = title-6). Margins reset to 0; spacing comes from gap and padding classes.
- `p`, `ul`, `ol`: margins reset to 0.
- Line breaks: `text-wrap: balance` on `h1` to `h6`, so heading lines come out roughly even instead of leaving one word alone on the last line. `text-wrap: pretty` on `p`, so paragraphs don't end with a single orphan word.

---

## Classes

### Typography: size

The title classes control visual size only, independent of the HTML tag. Pick the tag for document structure and the class for how big it should look. The biggest title on the page doesn't have to be the `h1`.

| Class | Font size | Weight | Line-height |
| --- | --- | --- | --- |
| `title-1` | `title-size-1` | heading weight | 110% |
| `title-2` | `title-size-2` | heading weight | 115% |
| `title-3` | `title-size-3` | heading weight | 120% |
| `title-4` | `title-size-4` | heading weight | 125% |
| `title-5` | `title-size-5` | heading weight | 130% |
| `title-6` | `title-size-6` | heading weight | 130% |
| `body-l` | `body-size-l` | body weight | 160% |
| `body-m` | `body-size-m` | body weight | 160% |
| `body-s` | `body-size-s` | body weight | 160% |

- No letter-spacing on titles; that's a per-project design choice.
- `body-l` is for hero and intro text, `body-m` for normal text, `body-s` for captions and small print.
- `sub-title`: the eyebrow label above a heading. Size `title-subtitle`, weight 700 (stays bold whatever the body weight), line-height 140%, uppercase, letter-spacing 0.12em. The tracking is functional: uppercase needs it. Drop the uppercase, drop the tracking.
- `text-link`: an inline link. Weight 600, underline. No color: pair it with a link color role.
- `use-heading-font` / `use-body-font`: set `font-family` to that font variable. Only for the rare override.

### Typography: color roles

Five roles, each for light and dark backgrounds. Look at the section, pick the role.

| Role | On light | On dark |
| --- | --- | --- |
| Headings | `heading-on-light` → `primary-dark-1` | `heading-on-dark` → `primary-light-1` |
| Body | `body-on-light` → `primary-dark-2` | `body-on-dark` → `primary-light-2` |
| Detail | `detail-on-light` → `primary-dark-3` | `detail-on-dark` → `primary-light-3` |
| Subtitle | `subtitle-on-light` → `primary-brand-2` | `subtitle-on-dark` → `primary-brand-1` |
| Link | `link-on-light` → `primary-brand-2`, hover `primary-dark-1` | `link-on-dark` → `primary-brand-1`, hover `primary-light-1` |

A heading is never lighter than the body text below it. Color inherits, so put `body-on-dark` on a dark section and only add `heading-on-dark` where you want brighter text. The subtitle and link roles are the ones that change most per project: on one site the subtitle is the brand color, on another a muted tone. Change it inside the class, once.

**Always use the role class for its role.** A subtitle on a dark section gets `subtitle-on-dark`, a heading gets `heading-on-*`, and so on. If a role needs a different color on this project, change the color inside that role class; don't create a new class (like `accent-on-dark`) that does the same job. Project color classes are only for things none of the five roles cover. Whatever color a role uses, it has to stay readable on the background it sits on: check the contrast, especially for subtitles and links on dark or colored sections.

### Backgrounds

`bg-light-1`, `bg-light-2`, `bg-light-3`, `bg-dark-1`, `bg-dark-2`, `bg-dark-3`, `bg-brand-1`, `bg-brand-2`: each sets `background-color` to the matching `primary-*` variable.

### Buttons

Four component classes: solid and outline, each for light and dark backgrounds.

The colors below are the default, not a rule. Almost every design uses the brand color for its buttons, but some don't: a black-and-white site might use dark buttons, another might use a light fill. Choose what fits the design. What stays the same: the solid button is the strongest element in its section, the outline is clearly quieter, the on-dark versions stay readable on dark backgrounds, every color comes from a variable, and hover is a visible change.

| Class | Text | Background | Border | Hover |
| --- | --- | --- | --- | --- |
| `btn-solid` | `primary-light-1` | `primary-brand-1` | `primary-brand-1` | background and border `primary-brand-2` |
| `btn-outline` | `primary-brand-2` | transparent | `primary-brand-1` | background `primary-brand-1`, text `primary-light-1` |
| `btn-solid-on-dark` | `primary-dark-1` | `primary-light-1` | `primary-light-1` | background and border `primary-light-2` |
| `btn-outline-on-dark` | `primary-light-1` | transparent | `primary-light-1` | background `primary-light-1`, text `primary-dark-1` |

Shared shape for all four: font size `body-size-m`, weight 600, line-height 1 (so the height comes purely from the padding), a 1px solid border written as longhands (`border-width`, `border-style`, `border-color`), radius `button-radius`, and a short transition on background, border and text color. Padding is your call, but always from the size scale: vertical and horizontal padding from `size-*` variables, the same on all four buttons.

The solid button is the main action; the outline is the secondary one next to it. One solid button per section.

### Layout

**Boxed containers** set only left and right padding, so a section's background runs edge to edge while its content is centered and capped. No inner wrapper needed.

| Class | Padding left and right | Use for |
| --- | --- | --- |
| `boxed-s` | `max(5%, calc((100% - 47.5rem) / 2))` | Blog posts, forms |
| `boxed-m` | `max(5%, calc((100% - 70rem) / 2))` | Most sections |
| `boxed-l` | `max(5%, calc((100% - 77.5rem) / 2))` | Heroes, galleries |
| `boxed-full` | `5%` | Full-bleed sections |

Never combine `boxed-*` with `pad-lr-*` or an all-sides `pad-*` class.

**Rounded corners:** `rounded-zero` (`size-0`), `rounded-s`, `rounded-m`, `rounded-l` (the `radius-*` variables), `rounded-full` (9999px, a proper pill on any shape). Not for buttons or components; they bring their own.

**Shadows:** `shadow-s` (subtle lift, form fields), `shadow-m` (cards, images), `shadow-l` (floating: modals, sticky header). Tint them with `primary-dark-1` at low opacity instead of grey, each step softer and further than the last (default: `0 2px 8px` at 8%, `0 8px 24px` at 12%, `0 16px 48px` at 20%). One shadow size per section.

**Divider:** a 1px top border in `primary-light-3`, margin top and bottom `size-40`. **Hidden:** `display: none`.

### Spacing

Every spacing class is named after its pixel value and reads the matching size variable. No t-shirt sizes.

- `pad-{n}`: padding on all sides
- `pad-tb-{n}`: padding top and bottom
- `pad-lr-{n}`: padding left and right

`{n}` is every step of the size scale: 0, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128, 160. Generate all 45.

Use the all-sides class or the axis classes on an element, never both. Section rhythm as a starting point: `pad-tb-48` tight, `pad-tb-80` standard, `pad-tb-128` spacious.

### Flex and gap

- `flex-row`: `display: flex; flex-direction: row`. `flex-column`: `display: flex; flex-direction: column`. `flex-wrap`: `flex-wrap: wrap`. Nothing else, no default gap.
- `flex-align-start`, `-center`, `-end`, `-stretch`: `align-items`.
- `flex-justify-start`, `-center`, `-end`, `-between`: `justify-content`.
- `gap-{n}`: `row-gap` and `column-gap` from `size-{n}`, for 0, 4, 8, 12, 16, 20, 24, 32, 40. Nothing above 40: section spacing is what padding is for. `gap-20` is the usual start, `gap-32` or `gap-40` between larger blocks, `gap-8` inside tight elements. Gap classes work on grid too.
- `text-start`, `text-center`, `text-end`: `text-align`. Apply on the container. If centered text doesn't move, add `flex-align-stretch` to the parent.

For grids, use CSS grid in a project class (for example `grid-3`), combined with a gap class.

### Components

- `card`: background `primary-light-1`, 1px solid border in `primary-light-3` (longhands), radius `radius-m`. No padding: pair it with a `pad-*` class.
- `badge-1`: font size `body-size-s`, weight 600, letter-spacing 0.03em, padding `size-4` top and bottom and `size-12` left and right, radius 9999px, `display: inline-block`, background `primary-transparent-1`, text `primary-brand-2`. Need another badge style (for dark sections, photo captions, or the secondary color): duplicate it into the next number (`badge-2`, `badge-3`) and change only the colors.

---

## How a section is built

One element carries the whole section, always the same four things:

1. `bg-*` for the background
2. `boxed-*` for left and right padding (which also caps and centers the content)
3. `pad-tb-*` for top and bottom padding
4. `flex-column` or `flex-row` plus a `gap-*`

Every text element gets a size class and a color role (or inherits the color from its section).

Examples of how classes combine. These are not layouts to copy; most sections on a page should look different from the one before.

- **Standard section:** `bg-light-2 boxed-m pad-tb-80 flex-column gap-32`. Inside: `sub-title subtitle-on-light`, `title-2 heading-on-light`, `body-m body-on-light`.
- **Dark hero:** `bg-dark-1 boxed-l pad-tb-128 flex-column gap-24 text-center body-on-dark`. Inside: `sub-title subtitle-on-dark`, `title-1 heading-on-dark`, `body-l`, `btn-solid-on-dark`.
- **Card:** `card pad-24 flex-column gap-12`. Inside: `badge-1`, `title-4 heading-on-light`, `body-m body-on-light`, `text-link link-on-light`.

### Before you finish

- Every value in a class comes from a variable. No stray hex codes or pixel values.
- No two classes you wrote set the same property. Project classes follow the same rules.
- Title sizes come from the calculation, and you can show the ratios you used.
- Class names match this file exactly, so the page can be rebuilt in a dev tool.
- The size variables follow the 4pt scale and the name matches the value (`--size-16` is 16px). The Dev mode of Pencilino checks this.
- No element has two classes that set the same property (for example `boxed-m` with `pad-lr-40`, or `card` with `bg-light-1`).
- In a WordPress theme, also keep a private brand guide page that shows these variables and classes under their exact names and lists what is still hard-coded.
