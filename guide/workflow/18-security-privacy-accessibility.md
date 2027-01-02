# 🛡️ **18 · Security, privacy & accessibility** (run before every launch)

Checked against the official docs on 2026-11-26. Sources and details are in the [📚 Docs](../sources.md) database. ⚠️ = not verified yet.
**Top 10** (details below)
1. Secrets only in the platform's secret store; nothing secret in `PUBLIC_` variables; a secret scan before every push; a spend limit on every AI key.
2. Forms validated on the server (Astro Actions), Turnstile verified server-side, rate limits on form and login paths.
3. Security headers and CSP on; nothing untrusted in `set:html`; MDN Observatory grade A.
4. Every dependency real and correctly spelled; lockfile committed, `npm ci` and `npm audit` in CI.
5. GitHub Actions pinned to commit SHAs with read-only permissions.
6. The client is the registrant and pays; you get invited roles, never shared logins; 2FA everywhere.
7. Email DNS (SPF, DKIM, DMARC ending at `p=reject`); copy every record before moving DNS; DNSSEC and CAA on.
8. WCAG 2.2 AA: a pause control for auto-motion over 5 s, no hover-only menus, checked with axe.
9. Consent before non-essential cookies and embeds; fonts self-hosted; video and maps click-to-load; US services on the DPF list.
10. Core Web Vitals: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
**Build & deploy**
- [ ] Pages are static by default; render on demand only where needed (forms, login)
- [ ] Dev servers the agent started answer only on your own computer or your tailnet (0xSero says Codex often leaves them open to the internet). Ask it: "list every server you started, the port and address it listens on, and stop the ones we don't need"
- [ ] Let an agent look for holes in your own site (0xSero, on their own website): first "only explore, don't exploit, and report", read the report, then "fix all of these" and have it check that none is left. Only on a site you own or have written permission to test; ours: run the fixes on a preview, not the live client site
- [ ] Deploy on Cloudflare Workers with static assets, not Pages ([why](../sources.md#cloudflare-workers-headers--secrets))
**Secrets** ([Astro](../sources.md#astro-environment-variables--secrets) · [Cloudflare](../sources.md#cloudflare-workers-headers--secrets))
- [ ] Secrets set with `wrangler secret put`; local ones in `.dev.vars` / `.env`, both git-ignored
- [ ] Astro: `context: "server", access: "secret"`; nothing secret in `PUBLIC_` variables
- [ ] ⚠️ Secret scan before every push (gitleaks); rotate any key that was ever committed
- [ ] Optional: keep a committed `.env.schema` so the coding agent sees variable names and types but never values, and scan with `varlock scan` (OrcDev's pick; see AI tools). Not tested here, and not a replacement for the secret store above.
- [ ] Spend limit on every AI API key; after an incident report from a host, AI tool or gateway, revoke and replace every key stored there and check the usage and billing pages. Stolen AI keys are resold and used until the money runs out ([Anthropic's threat report](https://www.anthropic.com/threat-intelligence-report-september-2026), Sept 2026; OpenCode reported in Oct 2026 that keys saved in its hosted Console may have been exposed, per The PrimeTime and news reports seen only as search results on 2026-12-31; no notice found on opencode.ai)
- [ ] Dependabot alerts + security updates on. Public repos: secret scanning is free. Private personal repos get none, so rely on gitleaks there ([GitHub](../sources.md#github-dependabot--secret-scanning-push-protection))
  - Easy start (one beginner video, not tested): ask the agent "Enable Dependabot alerts and security updates, then get one fix PR ready for review"; it enabled them, ran `npm audit` and opened a PR bumping an outdated Vite; merge it through the gate (toggle 9). Dependabot is one layer only; add scheduled automations and a check in GitHub Actions on what merges to main. The video's claim that Dependabot has no schedule and only acts when you open a PR is not used: the Docs say it raises alerts and opens security-update PRs by itself.
  - **Keeping Astro updated on client sites:** Dependabot can also open normal version-update PRs (your GitHub account, free) once `.github/dependabot.yml` lists `npm`. Optional, paid, with several sites: Sitereal (AI tools; €69 a year, **account required**) updates them from one screen.
**Pipeline** ([Actions](../sources.md#github-actions-security-hardening))
- [ ] Actions pinned to a full-length commit SHA; top-level `permissions: contents: read`; no `${{ }}` of PR titles/branch names inside `run:`
**Client has no domain, hosting or email yet** ([Punktum dk](../sources.md#punktum-dk-dk-ownership-mitid--resellers-from-1-july-2026) · [Simply.com](../sources.md#simplycom-domain-dns-email--account-security) · [Hostinger](../sources.md#hostinger-domain-dns-email--account-security))
- [ ] The client creates the account, pays with their own card, and is the registrant (their CVR/MitID). You get invited: Simply role **Udvikler**, Hostinger role **Collaborator**. Never shared logins
- [ ] Client completes Punktum's .dk activation + MitID check straight away (Hostinger deletes an unactivated .dk after 4 days)
- [ ] .dk: always [Simply.com](http://simply.com/), never Hostinger (decision 2026-11-27). Since 1 July 2026 .dk domains are only managed via a reseller
- [ ] 2FA with an authenticator app on the client's account and on yours
- [ ] Auto-renewal on with a card; the account email is one the client reads. Simply renews webhotel and domain separately
- [ ] Email: SPF + DKIM + DMARC from the provider. DMARC ends at `p=reject` (Simply default; Hostinger starts at `p=none`)
- [ ] Moving DNS to Cloudflare: copy MX, SPF, DKIM and DMARC first, then switch nameservers, then add Cloudflare's DS record at the registrar
  > 💡 *Why: MX tells the internet where to deliver the client's email. Move house without passing on the address and the post goes missing.*
- [ ] Handover: remove your access when done (Simply: change FTP/DB passwords too)
- [ ] Client email: a real mailbox (Simply) added as a separate account in the Gmail app / Outlook / Apple Mail. No external forwarding (Simply advises against it), and no Gmail "Send as" (ends January 2027) ([Gmail](../sources.md#gmail-third-party-accounts-pop-gmailify-send-as-ending))
- [ ] Cloudflare Email Routing only for receive-only addresses (e.g. a form address → the client's inbox). It's not a mailbox and can't send normal email ([Email Routing](../sources.md#cloudflare-email-routing-forwarding--email-sending))
**Pages CMS** ([details](../sources.md#pages-cms-safe-setup-for-client-editing))
- [ ] GitHub App installed with "Only select repositories" → only the site repo; uninstall or suspend when the project ends
- [ ] Client invited as a collaborator by email (can edit content and media, not `.pages.yml`); `settings.commit.identity: user`
- [ ] `delete`/`rename` turned off where the client shouldn't remove pages; media limited by `extensions` + `rename: safe`
- [ ] Rich-text HTML only from trusted editors if rendered with `set:html`
- [ ] A save removes keys the form doesn't describe (`settings.content.merge` is off by default): keep flags and credits in hidden or readonly fields, or in a file the client never edits, and add a test that fails on stray keys
**Cloudflare Workers deploy** ([details](../sources.md#cloudflare-workers-deploys-previews--custom-domains))
- [ ] Production on a Custom Domain; `"workers_dev": false`
- [ ] Preview URLs behind Cloudflare Access (they're public by default); preview secrets set by command
- [ ] Cloudflare GitHub app installed on the site repo only
**Domain & DNS** ([DNSSEC + CAA](../sources.md#cloudflare-dnssec--caa-records) · [email](../sources.md#cloudflare-email-anti-spoofing-spf-dkim-dmarc))
- [ ] DNSSEC on, DS record at the registrar (automatic with Cloudflare Registrar); turn it off before ever moving nameservers
- [ ] CAA record added (Cloudflare adds its own CAs automatically with Universal SSL)
- [ ] SPF, DKIM, DMARC set via DMARC Management. Domain that sends no email: `v=spf1 -all` · `v=DMARC1; p=reject; sp=reject` · `*._domainkey` → `v=DKIM1; p=` · null MX `0 .`
- [ ] `/.well-known/security.txt` with Contact + Expires (< 1 year) ([RFC 9116](../sources.md#rfc-9116-securitytxt))
**Forms & input** ([Actions](../sources.md#astro-actions--sethtml) · [checkOrigin](../sources.md#astro-security-config-checkorigin-csp) · [Turnstile](../sources.md#cloudflare-turnstile-waf-rate-limiting-hsts))
- [ ] Validate on the server with Astro Actions (Zod)
  > 💡 *Why: a check in the browser is a polite sign on the door, and anyone can walk past it. The server check is the lock.*
- [ ] Turnstile on public forms, with the widget visible (ours; why: [toggle 16](16-where-the-creators-disagree.md), "Turnstile on every public form?"), verified server-side with Siteverify
- [ ] Rate-limit form and login paths (Free plan: path-based rules)
- [ ] Public form endpoint hardened: a body-size limit (about 2 KB), only the exact fields you expect, a second rate limit per (hashed) email address, the same neutral "request received" reply for new and known addresses, cheap checks first so only clean requests reach the database and email ([Flavio Copes](https://flaviocopes.com/harden-public-form-endpoint/))
- [ ] `security.checkOrigin` stays on; JSON endpoints get their own origin check
**Output & headers** ([Astro](../sources.md#astro-security-config-checkorigin-csp) · [Cloudflare](../sources.md#cloudflare-workers-headers--secrets) · [OWASP](../sources.md#owasp-top-102025--http-headers))
- [ ] Nothing untrusted goes into `set:html`
- [ ] `security.csp: true` in the Astro config
- [ ] Static files: headers in `_headers`. Server-rendered pages: the same headers in Astro middleware ([how](../sources.md#astro-middleware-headers-for-server-rendered-pages))
- [ ] `nosniff` · `strict-origin-when-cross-origin` · HSTS · CSP `frame-ancestors` · no `X-XSS-Protection`
- [ ] HSTS: start with a short max-age; add preload last
- [ ] Every CDN `&lt;script&gt;`/`&lt;link&gt;` has `integrity="sha384-…"` + `crossorigin="anonymous"`, or is self-hosted ([SRI](../sources.md#mdn-subresource-integrity-sri))
- [ ] MDN HTTP Observatory grade A (90+) or better on the live site ([Observatory](../sources.md#mdn-http-observatory-header-scanner))
**AI access to a live client site** (ours)
- [ ] The AI gets its own user or token with only the rights the job needs, never your login or the client's admin
- [ ] Try the change on a test copy first (preview with test data); back up before touching live
- [ ] Set an end date, and remove the access at handover
- [ ] Form entries and comments are untrusted input: anyone can write instructions in them. An AI that reads leads gets no send, delete or deploy rights in the same session
- [ ] Sorting form entries with AI (Bart Slodyczka, in n8n): form → one AI step that only answers "lead, support or spam" → fixed workflow steps route it. The AI step has no tools (no email, database or files), so a message can't make it send or delete anything
**Cloudflare account** ([details](../sources.md#cloudflare-turnstile-waf-rate-limiting-hsts))
- [ ] Free Managed Ruleset (WAF) turned on
- [ ] SSL mode Full (strict) · API tokens, never the Global API key · 2FA on Cloudflare and GitHub · admin pages behind Cloudflare Access (Zero Trust Free plan)
**App code: accounts, payments, AI** (apps with logins or money; from Kyle's attack walkthrough, Web Dev Simplified; access checks, allowed fields, login, uploads, CSRF and prompt injection checked against OWASP and MDN, 2026-12-24; the rest is from the video)
- [ ] Every read, update and delete checks that the signed-in user owns that record, not only that they're signed in (change an ID in the URL to test). Random IDs help but don't replace the check
- [ ] Send the browser only the fields the page shows: select those columns, never pass a whole user row (password hash, reset token, Stripe ID) to the client
- [ ] Updates accept a list of allowed fields (a Zod schema), never the raw request body, or a user sets their own `role` or `credits`
- [ ] Prices come from the server; quantities must be positive whole numbers
- [ ] Verify signatures: Stripe webhooks with `constructEvent` on the raw request body; login tokens (JWT) verified, not only decoded
- [ ] Limit one-time codes and logins per account, not only per IP; cap anything that costs you money per call (SMS, AI)
- [ ] Check-then-write on balances, credits or stock happens in one step (conditional update, transaction or lock), so 10 parallel requests can't all pass
- [ ] Database queries use parameters; user input passed to a shell command or file path is validated first
- [ ] User text is shown as text (`textContent`), or sanitised before it becomes HTML
- [ ] Nothing changes on a GET request; session cookies set `SameSite` explicitly (the video uses POST + `Lax` and says modern browsers don't send cookies on cross-site POSTs; however, only [some browsers default to `Lax`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)); CORS lists your own origins (never "any origin" with cookies)
- [ ] Private pages send `Cache-Control: private, no-store`; CDN cache rules cover the asset folder, not every URL ending in `.css` or `.png`
- [ ] User uploads: re-encode images to one format such as WebP (an SVG can run script)
- [ ] Length limit before any regular expression runs on user input
- [ ] Login and reset give the same message and take about the same time whether the account exists (compare a dummy password hash when it doesn't)
- [ ] AI with tools: each tool reaches only the data for the current task (this ticket's customer, not all customers), and images in the model's Markdown output are stripped (their URL can carry data out)
**Repos and agent config** (the "AI Hulud" worm, Better Stack's sandbox run of a sample, Jan 2027; reports by [AIR](https://www.air.security/blog-posts/ai-hulud) and [Crimson7](https://crimson7.io/resources/blogs/ai-hulud), read 2027-01-02)
- [ ] Before you open or run an agent in a repo you pulled (your own too): look for anything that starts a script by itself or tells the agent to: a VS Code task that runs on folder open, a Claude Code or Gemini CLI session-start hook (`.claude/settings.json`), a Cursor rule
- [ ] Check `.github/` for an action nobody on the project added, and for a `setup.js` over 1 MB. Copied commit messages and dates can hide the change, so read the files, not only the history
- [ ] Unattended runs trust the repo: `claude -p` runs its project hooks and connects its `.mcp.json` servers with no trust dialog, even in a folder you never trusted ([Claude Code docs](https://code.claude.com/docs/en/headless), read 2027-01-02). In code you didn't write add `--setting-sources user` (reads none of the project's settings or `.mcp.json`), or `--bare` (needs an API key, not your plan login) ([what runs before you trust a folder](https://code.claude.com/docs/en/permissions#what-runs-before-you-trust-a-folder))
- [ ] If you think you were hit: **don't open the suspect repo in VS Code, Cursor, Claude Code or Gemini CLI; read it on GitHub's website** (AIR, Crimson7). **Isolate the computer first, remove the worm's background monitor and updater, then revoke the GitHub token from a clean device.** On Windows look for a scheduled task and a Run key named `UpdateMonitor`; a `.cheopis` folder in your home folder is a sign it ran (commands in Crimson7's report). Then, also from the clean device, change every other key the machine held (AWS, Claude, SSH, npm, Docker) (ours). The code tries to delete the home folder when the stolen token is rejected. Also check Claude Code's settings (user and repo) for an added hook, and GitHub for a repo or AWS for users you didn't create
**Dependencies** (OWASP A03:2025, Software Supply Chain)
- [ ] Every package the AI adds is real and correctly spelled; lockfile committed; CI/deploy uses `npm ci` + `npm audit --audit-level=high`, clean ([npm](../sources.md#npm-audit-ci--lockfiles))
- [ ] A known hole gets fixed now, not put off because an attack seems unlikely: agents can try attacks cheaply (Arjay McCandless).
- [ ] Wait before taking brand-new releases (pnpm `minimumReleaseAge`, in minutes, default 1 day; npm `min-release-age`, in days) and don't let packages run install scripts unless needed ([npm config](https://docs.npmjs.com/cli/v11/using-npm/config), [pnpm settings](https://pnpm.io/settings))
- [ ] Optional extra scan, not required: OpenAI's Daybreak Defense Factory scans a GitHub repo from ChatGPT/Codex (personal GitHub connection; a local scan can send code to the model provider). Setup and rules: [sources](../sources.md#openai-daybreak-defense-factory-codex-security-setup)
- [ ] Optional: an agent audit of dependencies and CI (Trail of Bits' `supply-chain-risk-auditor` and `agentic-actions-auditor` skills; AI tools → AI Skills; not tested)
- [ ] Scan before a release: `npx safe-anything@1.2.1 .` (free, no account; version pinned because it is very new; README read, not tested). A clean scan isn't proof. Optional, paid, for an app with logins: ShipSafe ($9 for one audit, **account required**) also checks the live site from outside.
**Accessibility, privacy & legal** ([WCAG + EAA](../sources.md#wcag-22--eu-accessibility-act) · [cookies](../sources.md#danish-cookie-rules-datatilsynet))
- [ ] WCAG 2.2 AA; check with axe
- [ ] Keyboard only, no mouse: everything works, focus order matches what you see (don't reorder content with CSS such as `column-reverse`), a "skip to main content" link comes first
- [ ] Real `<button>`s, not a `div` with `role="button"`; add ARIA only when no HTML element does the job
- [ ] Form errors linked to their field with `aria-describedby`; messages that appear later sit in an `aria-live="polite"` region that is already on the page ([MDN](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions)); `autocomplete` on name, email, address and password fields
- [ ] One `<main>`, and the site header and footer are real `<header>` and `<footer>` tags, not `div`s. Check in DevTools after using a page builder or visual editor: you may have to set the tag yourself (The Admin Bar, in GeneratePress)
- [ ] Hidden drawers get `inert`, and so does the page behind an open one; a `<dialog>` opened with `showModal()` does this for you ([MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert))
- [ ] Buttons and other targets at least 24×24 CSS px (WCAG 2.5.8 AA, small ones pass if spaced far enough apart); 44×44 is the stricter AAA size, good for touch ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html))
- [ ] Chrome DevTools: Rendering tab (reduced motion, contrast, colour blindness), 200% text size, contrast ratio in the colour picker, Lighthouse accessibility (catches only the basics)
- [ ] Motion and hover rules (pause control over 5 s, marquee exception, no hover-only menus): see the lead-gen rules in toggle 13
- [ ] EU Accessibility Act: applies only to listed consumer services (e-commerce, banking, e-books, electronic communications, audiovisual media, passenger transport). Microenterprises (under 10 staff and ≤ €2M turnover or balance sheet) are exempt under Art. 4(5). WCAG 2.2 AA is our standard either way
- [ ] Consent before any cookie that isn't technically necessary (statistics, marketing), per Datatilsynet; Cloudflare Web Analytics collects no personal data
- [ ] Privacy policy: start from [Datatilsynet's example](https://www.datatilsynet.dk/regler-og-vejledning/gdpr-univers-for-smaa-virksomheder/trin-4-oplys-om-at-du-behandler-personoplysninger) (Danish, free, no account). It is written for a hairdresser, but they say the structure works for privacy policies in general. Claude fills it in from what the site really does; a human reviews it.
- [ ] Every US service on the site (embeds, fonts, forms, analytics) is on the DPF participant list, or EU-hosted instead. Embeds and statistics that set cookies or similar need consent: you're responsible for what you embed
- **Client needs data kept in the EU?** Check where the database lives before you promise it (D1's location options in Cloudflare's docs, or Supabase with an EU region).
- **Leads live in the client's own database** (D1 in their Cloudflare account), saved before any mail is sent (toggle 13, "Never lose a lead"). When they need statuses, notes and follow-up, add a **CRM: a handmade front end on that same database**, with automations (instant alert, confirmation, follow-up reminder, weekly summary). For several salespeople a hosted CRM is the fallback. (However, a custom CRM or email tool is your responsibility, with no SOC 2 behind it, so the risk is a leaked or lost lead list.) It needs: login on the server (Cloudflare Access, email code), access rules for who sees and changes what (the "App code" list above), backups (below), upkeep, a DNS check before sending mail, consent recorded per contact and unsubscribe in every marketing mail.
- **Make the product match the privacy policy:** strip personal data in the browser before upload, say plainly what isn't stored, warn before closing the tab loses the chat.
- [ ] Apps that take payments: test success, failure, refund and cancellation before launch ([Startup Club checklist](https://www.startupclub.community/ai-app-builder-security-checklist-for-founders), vendor content)
- [ ] Apps with accounts: users can delete their account and data themselves (GDPR right to erasure). Agents rarely add this unless asked.
- [ ] Fonts self-hosted (no Google Fonts CDN); YouTube/maps/video load only after consent (click to load; `youtube-nocookie.com` is no exception, which follows from the joint guidance that you answer for third-party content you embed; use a click-to-load facade or a compressed self-hosted video; maps: static image; footer social feeds are embeds too, use a static image grid that links to the profile); embedded third parties named in the cookie/privacy text ([guidance](../sources.md#datatilsynet-transfers-to-the-us-data-privacy-framework)) ([transfers](../sources.md#datatilsynet-transfers-to-the-us-data-privacy-framework))
**Backups, and if hacked** (mostly ours)
- [ ] The lead database is backed up: rolling back code does not bring leads back. [D1 Time Travel](https://developers.cloudflare.com/d1/reference/time-travel/) goes back 7 days on Free, 30 on Paid. It overwrites the database, so export first or newer leads are lost
- [ ] A copy outside the provider on a fixed schedule (`wrangler d1 export <database> --remote --output=backup.sql`, plus uploaded files; code is already in Git). It holds personal data: keep it private and delete old copies
- [ ] A failed backup tells you: the backup job sends you a message (e.g. a Telegram bot) when it fails (Nimrod). Done when you have broken it once on purpose and the message arrived (ours)
- [ ] One tested restore before handover: load the export into an empty test database. Done when the row counts match and the date is written down
- **If hacked, in this order:** (1) take the site offline or roll back (the "Roll back" steps in `HANDOVER.md`, toggle 17) → (2) change all keys and passwords (if a worm stole them, clean the machine first: see "Repos and agent config" above) → (3) find and close the way in → (4) restore → (5) check whether personal data leaked → (6) tell the client without undue delay. You are their data processor; the 72 hours to report to Datatilsynet is the client's deadline, as data controller
**Performance** ([web.dev](../sources.md#webdev-core-web-vitals))
- [ ] LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1 (Lighthouse shows LCP and CLS; it can't measure INP, so click through the page or use real-visitor data)
