---
name: "lwpr-handover-document"
description: "Create a private developer handover page on a WordPress site, using the connected MCP as the only source. Use when asked for a handover document, developer handover, or site documentation for the next developer."
---

# Handover document

**Build the page in a similar way as the brand guide page, using the design system from the website, and do not skip any of the parts.**

## Goal

Create a handover page that lets the next developer understand and safely work on this WordPress site, without having to ask the previous developer anything.

## Source of information

- Use the MCP connection that is currently connected to this site as the only source. Read the real data from the site.
- You can only document what the MCP connection can see. Do not write about hosting, server, DNS or backups.
- Never invent anything. If something cannot be found or is unclear, write "Unknown".
- Do not describe a plugin or setting from its name alone. Check what it is actually used for on this site.

## Output

- Create one **private** page on the website itself (WordPress page with status private), titled "Developer Handover".
- Write in clear, plain English for a developer who has never seen the site. Short sentences, no fluff. Not too technical.
- Use headings for each section below and use tables where a list of items has several attributes (for example plugins, roles, templates).
- Use a full width layout. Put the page content in a container with the design system class for full width (for example `pcl-boxed-full`, 5% side padding), not in the narrow text page layout. If the default page template is narrow, add a private page template for the handover page, built like the brand guide template, and assign it to the page.
- Tables must be easy to read, with no cramped columns:
  - Never break words in the middle. Do not use `overflow-wrap: anywhere` or `word-break: break-all` on table cells. Use `overflow-wrap: break-word` only on cells that hold long URLs or code.
  - Give short columns (Role, Name, Plugin, File, Members) `white-space: nowrap` or a `min-width`, so the whole word always fits. Let the long text column (what it does, purpose) take the rest of the width and wrap.
  - Keep tables to 2 to 4 columns. If a table needs more, split it or merge columns.
  - The table must stay inside the page width on desktop and mobile. Nothing may be cut off on the right or scroll sideways.
  - Table text stays at 14px or larger.
- Add a list of links at the top of the page for quick navigation to the different sections. Put the links next to each other in a row that wraps to a new line when it is full, so nothing scrolls sideways. Make the row sticky so it stays visible while scrolling, but keep it compact so it does not take up much space. Style them as plain text links, not as buttons, tabs or bubbles.
- If a private handover page already exists, update it instead of creating a second one.

## Security rule

Never include passwords, logins, API keys, license keys, tokens or SMTP credentials. If a section needs them, only say where the next developer can ask for them or that they exist, never the value itself.

## What the page must contain

**1. How the website was built**
General explanation of how the site was built, like theme, child theme, pagebuilder, Gutenberg, how content is structured, and the overall approach.

**2. Pages overview**
Table of all pages: title, URL, which template it uses, and its purpose. Mention the page hierarchy where relevant. Make sure URLs are clickable.

**3. Brand guide**
Do not repeat the brand guide. Only point the next developer to the brand guide page and mention that it also contains the global colors and the classes of the CSS framework. Link to the page.

**4. Theme overview**
What each template, template part and pattern does and where it is used. Mention the theme name.

**5. Custom code**
Where custom code lives: in the theme or child theme, in a custom plugin, in a snippet plugin, or in custom CSS/JS settings. For each piece of custom code give the location, a name, and a one line description of what it does. Group by PHP, CSS and JS.

**6. Dynamic fields**
Custom post types, taxonomies and custom fields (for example ACF): names, slugs, what they are for, and where they are displayed on the site.

**7. Plugins**
Table of all active plugins: name, what it does on this site, but exclude the version. Include caching and SEO settings here when a plugin handles them. If no SEO plugin is used, explain how titles, meta descriptions, sitemap and redirects are handled by the theme instead.

**8. User roles**
Table of the roles and which users or user types have them, what each role can do, and any custom roles or capabilities. If there are more than 10 members per user role then show that and link to the users page.

**9. Forms and email delivery**
Which form plugin is used, which forms exist, where they appear, and where submissions go (notifications, entries, integrations). Explain how SMTP/email delivery is set up: which plugin or service, sender name and address, and anything the next developer should test after changes. No credentials.

**10. Integrations and tracking**
All connected third party services: analytics, tracking pixels, tag managers, payment providers, newsletter or CRM tools, webhooks, and how each one is connected (plugin, snippet, or theme).

**11. Unknowns**
Everything that was unknown or unclear while writing this page.