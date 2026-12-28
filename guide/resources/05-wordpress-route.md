# WordPress route: Rino's method

For when a client needs WordPress (toggle 13). HTML built with Claude → Pencilino theme, no page builder. "L16" = lesson 16 of Rino's course; "(ours)" = our advice; "idea" = the course's ideas section. **We have not tested any of it.** His skills, as he wrote them: [original skills](../../docs/rino/original-skills/). Before launch, also run [toggle 18](../workflow/18-security-privacy-accessibility.md).

## Setup order

1. **Fresh install on a temporary domain** (your hosting, InstaWP, or local Studio / LocalWP). Delete the plugins the host added (L12).
2. **Permalinks** → Settings → Permalinks → "Post name", **before** connecting Novamira. "Plain" gives a `/index.php?rest_route=…` address that doesn't always work (L13). Done when the connector address starts with `/wp-json/`.
3. **Novamira** (the AI's connection) and **Pencilino** (L13, L14).
4. **Build:** Pencilino → How to use → the path for an existing HTML design → paste its prompt into Claude with the folder connected. He used Opus, and picked standard WordPress post types, Fluent Forms, Rank Math and editable menus (L16). Theme build: about 20 minutes, 34 this time (Rino's figure).
5. **Check** every page against the HTML: front end, fields, images in the media library, phone width, the Edit button, form, archive pages (L16, L18).
6. Feedback → back end → form and mail → security → SEO → speed → code cleanup → launch check → handover (L17–L37).

## Novamira

- Free; Pro is not needed (L13). It can do nearly anything, including editing PHP. The official WordPress MCP Adapter is safer but much more limited (L13).
- The connection drops after two weeks without use. Connect again (L13). "Connection lost" error: use an application password (idea).
- AI tries to log in through the browser? Tell it "use the MCP" (L13), or put that line in the project instructions (idea).
- **Client wants to use AI:** give them the ordinary WordPress MCP, not Novamira (idea).
- **Approvals:** during the big build he **switches them off** (skip approvals), because he trusts the plugin after long use. He first chose "Ask Less", and the build still stopped to ask (L16). The setting is under AI Activity (ideas section).
- **When it breaks the site:** he lets the AI repair it. In L23 the AI's own fix to a new snippet took the admin down for a short while on the course's development site. He sent a screenshot, moved to Opus, and about a minute later it was back. Other ways back: the host's AI fixer, or a backup (L28).
- (However, both were on a development site, and he doesn't say to do this on a live client site. There the risk is a broken or changed site, or lost data: keep approvals on, try it on a copy, back up first, give the AI its own user and remove it at handover. See "AI access to a live client site" in toggle 18, and Novamira in [AI tools](02-ai-tools.md).) (ours)

## Plugins

| Plugin | For | Lesson |
|---|---|---|
| Novamira | AI connection | L13 |
| Pencilino | Theme rules for the AI; client edits text and images, leaves comments | L14 |
| Fluent Snippets | Code kept outside the theme: post types, fields, lead list | L16 |
| Fluent Forms | Forms and stored entries | L16 |
| FluentSMTP + a mail service | Mail that arrives | L22, L23 |
| FluentAuth | Login limits, two-step login | L29 |
| Rank Math | SEO (optional) | L16, L31 |
| Classic Editor, or a snippet | Simple editor instead of Gutenberg | L16, L18 |
| Secure Custom Fields / ACF | Only if you don't want AI-built fields | L15, L24 |
| Independent Analytics | Statistics stored on the site | L32 |
| Adminino (his) | Cleaner admin, client's logo and colours, hide menu items | L25 |
| Folderino (his) | Media folders | L26 |
| Compressino (his) | Compresses new uploads | L33 |

Keep the list short: more plugins and more makers mean more risk (L28). Adminino and Folderino were on GitHub, not yet in the WordPress plugin directory, when recorded (L25, L26).

## Content types and fields (L15, L18, L19)

- **Post type** = a list with its own URLs (properties). **Category** = grouping (neighbourhoods). **Repeater** = a list the client extends (FAQ). **Options page** = values used in many places (phone, address). FAQ on several pages: repeater on an options page.
- He lets Claude register them in a snippet. Not comfortable with that? Secure Custom Fields (L15).
- Then check: names and URLs (changing on a live site needs redirects), Gutenberg on or off, fields side by side, archive and single pages open, relationships picked from a list (not typed), repeaters can be reordered, options used everywhere (L18). The field cleanup prompt is in L19; he says newer Pencilino does it by default.
- **Client adds sections:** ask for flexible content, plan first; with ACF Pro or Secure Custom Fields, or built by the AI without a plugin (L24). Example: `Add an optional photo + text section below the team. Show me the plan and wait.`
- **Big features** (filter, map): ask for an HTML preview first (L20).
- Done when you have added, saved and viewed one item of each type.

## Forms and mail (L16, L22, L23)

- A proper form plugin, not an AI-written form: the entries are the client's leads and spam protection gets forgotten (L16).
- Web-host mail often lands in spam or vanishes. Use a mail service with FluentSMTP: he uses toSend; also Lettermint (EU), Postmark, Resend, Brevo. Verify the sender domain (DNS records), and change it when the site moves to the real domain (L22).
- Two notifications: owner and visitor. Done when a test from a second address gives both mails **and** a stored entry (L22).
- **Lead list:** a small snippet that reads Fluent Forms entries, with statuses, notes and who has access. Ask Claude to build it, then test as an Editor user (L23).

## Security and backups (L28, L29)

- Never username `admin`. Clients get **Editor**, not Administrator, unless they ask (L25, L29).
- One security plugin: FluentAuth. Login limit (FluentAuth's recommended preset is 5 tries in 30 minutes, Rino's figure; he chose Strict), two-step login for admins, XML-RPC off, usernames hidden. **Keep application passwords on**, or the AI connection stops (L28, L29).
- Update everything, delete unused themes, no pirated plugins, comments and the file editor off if unused (L28, L29).
- Run [the security check skill](../../docs/rino/original-skills/skill-lwpr-security-check.md): it asks first, reports, and changes only what you pick. Ask "are you sure?" about its findings; it was wrong once (L29).
- **Backups:** pick a host that has them (L28); his skill wants automatic ones stored outside your server, and host backups count. (ours) Done when you have restored one to a copy.

## Client dashboard and handover (L25–L27, L37)

- Simple case: Editor role + Adminino (hide what they don't use, their logo and colours) (L25).
- Own area per staff member: a custom role that sees only their own items, plan first (L27). Test it logged in as that user: saving failed at first. Try another person's edit address too (L27).
- Handover: [the handover skill](../../docs/rino/original-skills/skill-lwpr-handover-document.md) makes a **private** page on the site (pages, theme, code, fields, plugins, roles, forms, unknowns), with no passwords or keys. Run it again after changes (L37). It does not cover hosting, DNS or backups: write those down yourself (ours).

## Before launch (L21, L30–L36)

- Invisible pages (404, thank-you, privacy): ask what's missing before building (L21).
- [SEO skill](../../docs/rino/original-skills/skill-lwpr-seo.md): you approve one search term per page (L31). Statistics: L32; consent rules in toggle 13.
- Images: Compressino, keep originals. He sets quality to 50% (Rino's figure); compare on your own photos (L33). Settings and our test: [toggle 8](../workflow/08-testing-verification.md).
- [Speed skill](../../docs/rino/original-skills/skill-lwpr-speed.md) (L34). No caching plugin while developing (L18). Then Pencilino's cleanup prompt (L35).
- [Launch checklist](../../docs/rino/original-skills/skill-lwpr-launch-checklist.md): real domain, "Discourage search engines" **off**, forms go to the client, favicon, Search Console (L36). Done when nothing is left under "still open".
