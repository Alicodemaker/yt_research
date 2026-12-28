---
name: "rino-design-principles"
description: "Web design principles for planning, designing and writing websites. Use when designing a website or landing page, building an HTML prototype, planning a sitemap or writing website copy."
---

# Rino design principles

These principles are the default lens for planning, designing and writing a website. Most are defaults that can be broken for a good reason. The hard rules at the end are not.

## 1. Plan before designing

For a new website, don't start designing right away. First present a short plan and wait for approval:

1. **Design direction:** the style in a few sentences, based on the brief, the references and any notes.
2. **Sitemap:** every page the website needs, which of those are templates (one design repeated for many items, like a blog post or product), and why each page is needed.
3. **Structure:** for every page, the sections in order, with one line about the purpose of each section.

Ask questions only when information is missing that can't reasonably be decided. Facts about the business are never yours to decide: see "Never invent proof or facts" under Hard rules. After approval, save the plan as website-plan.md in the project folder as a reference.

## 2. The website confirms

Social media often makes the first impression, so the website often functions as the final confirmation. It doesn't need to educate from scratch, but it shouldn't lose first-time visitors either. This shapes three things:

- **One main call to action.** Ideally the hero has one button. A second CTA needs a good reason, because every extra button competes with the main one. Repeat the main CTA after proof and at the end instead of adding different actions.
- **As few pages as possible.** A single well-structured page often converts better than a site people have to click through because scrolling is easier than deciding what to click on. Try to include stuff like Contact, pricing and FAQ into sections, not separate pages. Services grow in stages: (a) start with them as sections on the home page; (b) then, maybe, one services page; (c) one page per main service only when the client buys the SEO/marketing service. (However, one page covers fewer search terms, so the risk is less local search traffic until stage c). Use common sense to decide when other pages or templates are needed, such as single post templates, archives, confirmation pages, etc.
- **Proof close to the action.** Reviews, numbers, results or client logos build the trust that confirms the choice. Use only real proof the client has supplied. Place them where doubt appears, ideally right before or next to the main call to action.

## 3. Write for scanners

Some visitors read, but many scan. A common mistake is a website that reads like a Word document: everything the business wants to say, stacked from top to bottom. Try to order the content the way the visitor needs it: what makes them stay, what builds trust, and what to do next.

- Let headlines carry most of the message, with subtext supporting them. If a paragraph is needed to make the point, the headline can probably be sharper.
- Use clear headings, short blocks of text and a visual hierarchy that guides the eye.
- Leave out filler text and elements that don't add to the message.
- Prefer specific copy (what the business does, for whom, and the result) over generic lines like "Elevate your business" or "Unlock your potential". Use the customer's words where possible.
- Name buttons by what they do: "Plan a free valuation" instead of "Submit" or "Learn more".

## 4. Avoid the generated look

Templates and AI tools tend to fall back on the same predictable patterns, which can make a site feel generic.

- **Two-column hero.** Text on the left with an image on the right is the safe default. Consider what suits the brand first: big type with the visual below, full-width media with the headline on top, text and image overlapping, or the product as the main visual. The default split is fine when it's genuinely the best fit.
- **Layout variety.** Try to vary the layout between neighbouring sections so each one feels like a new beat. For example: an FAQ with the title on the left, services as tabs instead of cards, or testimonials as a mosaic instead of a slider. Don't always do this, but think like this to avoid a repetition.
- **Highlighted words.** Color a word only when the color carries meaning, such as a status. Never as decoration, and never on a classy or business website. In every heading it starts to feel like a pattern.
- **Italic words.** Avoid using italic words in headings.
- **Left borders.** Avoid adding a border only to the left of containers.

## 5. Typography

- If the user has added a CSS framework or design system use it in combination with this skill.
- Visual size and HTML tag are separate. The tag is for structure and SEO, the size is a design choice, so the biggest title doesn't have to be the h1. Use classes for sizes.
- Three body sizes usually cover it: medium as the default, large for hero and intro text, small for captions.
- Choose fonts that fit the brand, and avoid ones that feel cheap, childish or too extreme.

## 6. Mobile responsiveness

Mobile is often the first version people see, so check it carefully. Change a layout on mobile only where it clearly helps.

**Layout**

- Don't turn everything into one column by default.
- In two-column sections, put the image on top. The hero is the exception: headline and main button first, image below, so both are visible without scrolling.
- Some visitors have an urgent job (a leak, a lockout) and know nothing about the business yet. If that fits the client, put a tappable phone number high on the page on mobile.
- Sections that invite exploring can scroll horizontally. Let the next card stick halfway out of the screen as a hint, but don't rely on that hint alone: add visible previous and next buttons, and make sure every card can be reached with the keyboard. Only hide the scroll bar when those buttons are there.
- The page itself is never wider than the screen. Check every section for overflow issues and fix them.

**Buttons and menu**

- Keep buttons and links easy to tap: aim for 44 by 44px, never below 24 by 24px. That doesn't mean always full width. If two buttons fit on one row, keep them on one row.
- Keep buttons on the same row the same height.
- If the menu on desktop contains a button, put it inside the mobile menu, not next to the hamburger icon to avoid visual clutter.

**Typography**

- No new font sizes for mobile. Use the sizes from the framework.

**Before handing over**

- Check that all animations load properly on mobile.
- Resize the screen small and back again. The layout should snap back into place.

**Forms**

- Style all fields to have the same height and style, but use OS native features for drop-downs and date pickers.

## 7. Buttons and forms

- **Button hierarchy.** One filled brand-color button for the main action, outlined or neutral buttons for secondary actions, and text links for low emphasis. Don't let every button compete for attention.
- **Design every state.** Hover, pressed and keyboard focus for buttons and links. Keep the focus state clearly visible.
- **Icons support the label.** Use one consistent icon size and alignment. Add text to any icon people might not recognize.
- **Multi step.** Consider a multi step form when there are more than about 4 input fields, to make the experience less overwhelming. This is a rule of thumb: first remove fields nobody needs, and keep a short, simple form on one step.
- **Errors.** Prevent double submits and show clear error messages next to the field.
- **After sending.** Show a clear confirmation message or page with a next step, so people know it worked.

## 8. Images, motion and accessibility

- **Images.** Keep aspect ratios consistent within a section. Prefer real photos over stock when the client has them. Give every meaningful image alt text.
- **Animations.** Keep them subtle and purposeful, instead of fading in every element. Respect the reduced motion setting. Anything that moves by itself for more than 5 seconds (slider, ticker, background video) needs a visible pause button.
- **Accessibility basics.** Contrast of at least 4.5:1 for normal text and 3:1 for large text (from 24px, or 18.66px bold). Input borders, icons that carry meaning and the focus ring need 3:1. Calculate it, don't judge by eye, and include button text and hover colors. Visible focus states and headings in a logical order.

## Hard rules

- **Never invent proof or facts.** No made-up reviews, names, numbers, results, prices, certificates or client logos, and no stock or AI face shown as staff or a customer. Put a visible placeholder where something is missing (`[MISSING: review from a real customer]`), and list every placeholder when you hand over. The site can't launch while one is left.
- No long dashes in the copy or before headings.
- Maximum two font families: one for headings, one for body text.
- Avoid orphan words. Use balanced line wrapping (`text-wrap: balance` on headings, `pretty` on paragraphs), then check the hero and section headings at desktop and mobile widths. Not every width can be perfect; don't force line breaks that break elsewhere.

## Final check

Before handing over a design:

- Do the headings alone tell the story?
- Is there one clear main call to action per page?
- Did you check it on mobile, with headline and main button visible first?
- Is every review, number and claim from the client, and is everything missing listed?
- Does every text and button color pass the contrast numbers, hover included?
- Can you reach and use everything with only the keyboard?
