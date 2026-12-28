---
name: "lwpr-seo"
description: "Set up or check the SEO basics and AI search visibility on a WordPress site, for one page or the whole site. Asks whether to use an SEO plugin or one SEO file in the theme. Use when asked to do SEO, titles and meta descriptions, headings, schema, sitemap or AI search optimisation. Not for site speed or for migrating an existing site."
---

# SEO

Use this when setting up or checking the SEO basics and AI search visibility on a WordPress site. It works with any AI that has a connection to the site. Do a proper job on the basics, the same things a good SEO plugin covers, and nothing more.

Not for site speed or image optimisation (that is the speed skill). Not for moving or rebuilding an existing site (that is the Migration Playbook, which uses this skill afterwards). Launch day is covered by the Launch checklist, and the follow-up after launch by the After-publish check skill.

## Before you start

- Ask: "Do you want me to work on one page, or on the whole site?"
- One page: ask what it should rank for (one search intent per page).
- Whole site: list the pages, post types and category pages, propose one search term for each, and let the user confirm or change them. The user decides this, not you.
- Check which SEO plugins are installed and whether one is active (for example Yoast SEO, Rank Math, SEOPress, All in One SEO or The SEO Framework). An installed but inactive plugin counts as found: ask whether to activate it. Then ask, before doing anything:
  - Plugin found: "This site uses [plugin name]. Shall I use it, or do you want the SEO written straight into the theme, without a plugin?"
  - No plugin: "There is no SEO plugin on this site. Shall I write the SEO straight into the theme, or do you want to install a plugin first?"
- Never do both. Two sources create duplicate tags and conflicting schema.

## With a plugin or in the theme

### Path A: the user chose a plugin

- Use the plugin for everything it covers: titles, meta descriptions, canonical, Open Graph, schema and sitemap.
- What the plugin doesn't cover (headings, alt text, internal links, content) is done on the site itself.
- Redirects go in the plugin's own redirect tool.

### Path B: the user chose the theme

- Put everything in one file in the theme (inc/seo.php, loaded from functions.php): title, meta description, canonical, Open Graph tags, JSON-LD schema and the sitemap. One file stays easy to maintain and can be removed in one go.
- Do it properly: use add_theme_support('title-tag') for the title, print the rest on wp_head, and never print the same tag twice.
- Make the file switch itself off when an SEO plugin is active, so installing a plugin later doesn't create duplicates.
- Redirects go in a snippet, not in the theme.
- Add a small "meta description" field to the editor of pages and posts, so the user can change a description later.
- On a Pencilino theme: Pencilino leaves SEO to a plugin by default. Running this skill and choosing the theme is the explicit request that overrides that default.

## Settings for the whole site (do these once)

- Settings > Reading: "Discourage search engines from indexing this site" must be off on a live site. If it is on, tell the user and ask before changing it. On a staging site it is on for a reason. While it is on, the plugin may leave out canonical tags: say so in the report and check them again at launch.
- Sitemap: it exists, it opens, and it contains the pages, posts and categories. Let WordPress or the plugin build it automatically. Don't hardcode a list of URLs.
- robots.txt: only check it. Open it and see that nothing important is blocked and that the AI search bots are allowed (OAI-SearchBot for ChatGPT, Claude-SearchBot for Claude). WordPress allows them by default, so only change it if something blocks them.
- Title pattern per content type, so new content gets a good title automatically: pages, posts and category pages (for example "Post title | Site name").
- Basic schema: the business or organisation and the website. Keep it matching the visible text on the site.
- Schema per post type: list every public post type and set the fitting schema for each (for example Product, Event, LocalBusiness or Article). Use the plugin's schema options first. Add JSON-LD from the theme only for what the plugin doesn't print.
- Breadcrumbs: if the theme already has breadcrumbs, keep them, also when an SEO plugin is active. If there are none and the site has more than one level (for example a blog or service subpages), build them in the theme with the existing design system, and show the user where they appear. A header can float over the hero, so place the trail inside the templates (for example where a "back to" link sits), not just after the header. Either way, check that BreadcrumbList schema is printed once: by the theme or by the plugin, not both.
- One share image for the whole site (1200x630). Don't generate one. Look in the media library for an image that fits, show the user which one you suggest, and set it after they say yes. If nothing fits, ask the user to upload one. Posts use their featured image automatically. Don't set a share image per page. The user can do that by hand later.
- Skip llms.txt. Google doesn't use it, and it's not proven that other AI search tools do. Only add one if the user asks, and keep it small.

## Every page and every post

- Title of 50 to 60 characters with the search term, and a meta description of 150 to 160 characters with a reason to click.
- One H1 that contains the search term. If the big title in the design is a slogan, make the small line above it (the eyebrow) the H1, and keep the slogan as a styled paragraph. It looks the same, but Google reads the right heading.
- Headings in a logical order (H1, then H2, then H3). Change only the tag, never the classes. The classes decide the size and the design, the tag is for Google.
- Alt text on images that show something: specific, never the same text twice. Decorative images get empty alt text.
- Internal links in the body text, not only in the menu. Use link text that says where it goes, never "click here".
- Canonical tag in place, and no accidental noindex.
- Don't chase the plugin's score. No padding or keyword stuffing for green lights.
- Open Graph tags in place. The share image comes from the site-wide setting, or from the featured image on posts.
- Posts also get Article schema from the post fields (title, author, dates, image). If a post has no custom meta description, use the excerpt, otherwise the first sentences.

## Leftovers and redirects

- Look for empty or duplicate pages (for example a second Home), placeholder text and pages with almost no content. Report them and ask before removing. Move to the trash, never delete forever.
- When a page is removed, renamed or replaced, add a 301 redirect to its replacement.

## Multilingual (only with a plugin like Polylang or WPML that has translated copies)

- Each language gets its own title, meta description and search term.
- The plugin prints hreflang. Check that it appears once per page and that each language has its own homepage.
- A single-language site skips this section.

## Category and archive pages

- Every category page that matters gets its own title and meta description.
- Suggest a short intro text for the important categories. Only add it if the user says yes.
- Archives with no value of their own (date archives, author archives on a site with one author, tags with one or two posts) get noindex.

## AI search

Good SEO is most of the work. Only these few things come on top:

- Keep important content as real text, not baked into images.
- Put clear answers and concrete facts in the text (prices, delivery times, numbers). Never make facts up. If they are missing, ask the user.
- Suggest an FAQ with the real questions customers ask, each with a short answer that can stand on its own. Only write it if the user says yes.

## When you are done

- View the page source of each changed page: one title, one meta description, no duplicate Open Graph tags and no schema type printed twice.
- Report what was set, what was skipped and why, and what the user still needs to do or decide. Remind the user that sitemap submission and the other launch-day checks are in the Launch checklist.
