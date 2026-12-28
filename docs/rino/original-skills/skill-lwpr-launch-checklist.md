---
name: "lwpr-launch-checklist"
description: "Check a WordPress site before it goes live. Goes through the domain, content, design, sharing, SEO, basic accessibility, forms, speed, tracking, security, legal and email, and reports what is done and what is still open. Never changes anything without asking. Not a replacement for the SEO, speed or security skills."
---

Use this before a WordPress site goes live. Use the MCP connection to go through the whole site, check what you can yourself, ask about the rest, and report what is done and what is still open.

## How to work

- Check the whole website: all pages, posts, archives, login areas, etc, not only the homepage.
- Never change anything without asking. This skill checks, asks and reports. Fix only what the user approves.
- If something is missing, don't just note it. Tell the user it is missing and ask if they want it set up.

## The domain

- If the site is on a subdomain or temporary domain, or the domain does not look like a live one, ask: "Is this the right domain for launch?"
- Check that every page loads over https.

## Content

- No placeholder or demo content: Hello world post, Sample page, lorem ipsum, test pages, AI generated images that should be replaced.
- No obvious typos or leftover notes.
- All links work, internal and external.
- No links pointing to the staging or temporary domain.

## Design

- Do a final responsive check on mobile and tablet in a browser. Look for overlap, cut off text, broken menus and buttons that are too small.
- Only report what is broken. Do not give opinions on the design.

## Sharing

- Favicon and social share image are set.
- Test a link preview of the homepage (image, title, description).
- Site title and tagline are right.
- Permalinks are set.

## SEO and GEO

- Ask: "Did you run the SEO skill?" If not, advise running it. It covers titles, descriptions, headings, schema, the sitemap, alt text and redirects, so do not check those here.
- Only check what’s relevant at launch, SEO doesn’t have to be perfect at launch.
- Make sure search engines can see the site. Settings > Reading is not set to discourage indexing, and there is no leftover noindex from staging.
- Pages like thank you pages are on noindex.
- Check that the sitemap is submitted in Google Search Console. If it is not, tell the user and ask if they want it done.

## Accessibility

- Run an automatic check (Lighthouse accessibility or WAVE) on the homepage and one key page, and report what it finds.
- Try the menu, forms and popups once with only the keyboard (Tab, Enter, Esc).

## Experience

- Thank you pages exist and are shown after submitting a form.
- Ask: "Did you test all of the forms? Do the submissions arrive in your client's inbox, and not only in your own testing email?"

## Speed

- Do not run the speed test again. Ask: "Did you test the page speed and improve it with the Speed skill?" If not, advise running it.

## Tracking

- Check if analytics is installed and counting visits. If you see no connection, tell the user and ask if they want it set up.
- Check if Google Search Console is connected. If you see no connection, tell the user and ask if they want it set up.

## Security

- Do not audit security here. Ask: "Did you set up a security plugin, and did you run the Security check skill?" If not, advise running it.

## Legal

- Ask: "Is the privacy policy up to date?" Only the user can confirm this.

## Email

- Check that the site sends from the right sender domain.
- Ask: "Did you send a test email, and did it arrive (not in spam)?"

## Report

- Show a short list per area, in three groups: done, still open, and for the user to confirm.
- Put the most important open items first. Say what each one is and why it matters, in plain words.
- Do not fix anything until the user says what to fix. Run the check again after the fixes.