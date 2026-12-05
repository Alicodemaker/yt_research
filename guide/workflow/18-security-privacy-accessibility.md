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
- [ ] Deploy on Cloudflare Workers with static assets, not Pages ([why](https://app.notion.com/p/4250409facda814da781eb8d21838be6))
**Secrets** ([Astro](https://app.notion.com/p/4250409facda81258d7fee9131d1ff10) · [Cloudflare](https://app.notion.com/p/4250409facda814da781eb8d21838be6))
- [ ] Secrets set with `wrangler secret put`; local ones in `.dev.vars` / `.env`, both git-ignored
- [ ] Astro: `context: "server", access: "secret"`; nothing secret in `PUBLIC_` variables
- [ ] ⚠️ Secret scan before every push (gitleaks); rotate any key that was ever committed
- [ ] Spend limit on every AI API key; after a host incident report, rotate all keys stored there
- [ ] Dependabot alerts + security updates on. Public repos: secret scanning is free. Private personal repos get none, so rely on gitleaks there ([GitHub](https://app.notion.com/p/4250409facda817d9b11f281197124f0))
**Pipeline** ([Actions](https://app.notion.com/p/4250409facda81c0b3a6c027a1c723f2))
- [ ] Actions pinned to a full-length commit SHA; top-level `permissions: contents: read`; no `${{ }}` of PR titles/branch names inside `run:`
**Client has no domain, hosting or email yet** ([Punktum dk](https://app.notion.com/p/4250409facda81c3b2a2eee49dc93a66) · [Simply.com](https://app.notion.com/p/4250409facda815bb00ef5c98d66b95b) · [Hostinger](https://app.notion.com/p/4250409facda81a4981aff0960f3e150))
- [ ] The client creates the account, pays with their own card, and is the registrant (their CVR/MitID). You get invited: Simply role **Udvikler**, Hostinger role **Collaborator**. Never shared logins
- [ ] Client completes Punktum's .dk activation + MitID check straight away (Hostinger deletes an unactivated .dk after 4 days)
- [ ] .dk: always [Simply.com](http://simply.com/), never Hostinger (decision 2026-11-27). Since 1 July 2026 .dk domains are only managed via a reseller
- [ ] 2FA with an authenticator app on the client's account and on yours
- [ ] Auto-renewal on with a card; the account email is one the client reads. Simply renews webhotel and domain separately
- [ ] Email: SPF + DKIM + DMARC from the provider. DMARC ends at `p=reject` (Simply default; Hostinger starts at `p=none`)
- [ ] Moving DNS to Cloudflare: copy MX, SPF, DKIM and DMARC first, then switch nameservers, then add Cloudflare's DS record at the registrar
- [ ] Handover: remove your access when done (Simply: change FTP/DB passwords too)
- [ ] Client email: a real mailbox (Simply) added as a separate account in the Gmail app / Outlook / Apple Mail. No external forwarding (Simply advises against it), and no Gmail "Send as" (ends January 2027) ([Gmail](https://app.notion.com/p/4250409facda81bab669db8be9caf11c))
- [ ] Cloudflare Email Routing only for receive-only addresses (e.g. a form address → the client's inbox). It's not a mailbox and can't send normal email ([Email Routing](https://app.notion.com/p/4250409facda81dfb3eddcaae4e96996))
**Pages CMS** ([details](https://app.notion.com/p/4250409facda8191b74dccfad7c85246))
- [ ] GitHub App installed with "Only select repositories" → only the site repo; uninstall or suspend when the project ends
- [ ] Client invited as a collaborator by email (can edit content and media, not `.pages.yml`); `settings.commit.identity: user`
- [ ] `delete`/`rename` turned off where the client shouldn't remove pages; media limited by `extensions` + `rename: safe`
- [ ] Rich-text HTML only from trusted editors if rendered with `set:html`
- [ ] A save removes keys the form doesn't describe (`settings.content.merge` is off by default): keep flags and credits in hidden or readonly fields, or in a file the client never edits, and add a test that fails on stray keys
**Cloudflare Workers deploy** ([details](https://app.notion.com/p/4250409facda81968a49c49dc53e0f83))
- [ ] Production on a Custom Domain; `"workers_dev": false`
- [ ] Preview URLs behind Cloudflare Access (they're public by default); preview secrets set by command
- [ ] Cloudflare GitHub app installed on the site repo only
**Domain & DNS** ([DNSSEC + CAA](https://app.notion.com/p/4250409facda811da0dbcdb37aae7ac8) · [email](https://app.notion.com/p/4250409facda8171af75d9cb034f07dc))
- [ ] DNSSEC on, DS record at the registrar (automatic with Cloudflare Registrar); turn it off before ever moving nameservers
- [ ] CAA record added (Cloudflare adds its own CAs automatically with Universal SSL)
- [ ] SPF, DKIM, DMARC set via DMARC Management. Domain that sends no email: `v=spf1 -all` · `v=DMARC1; p=reject; sp=reject` · `*._domainkey` → `v=DKIM1; p=` · null MX `0 .`
- [ ] `/.well-known/security.txt` with Contact + Expires (< 1 year) ([RFC 9116](https://app.notion.com/p/4250409facda818d860eff37ddcb0339))
**Forms & input** ([Actions](https://app.notion.com/p/4250409facda8147a376c2aeac8a9177) · [checkOrigin](https://app.notion.com/p/4250409facda81dbbdacf0696c2efa60) · [Turnstile](https://app.notion.com/p/4250409facda8125ab8af6abbc3d499e))
- [ ] Validate on the server with Astro Actions (Zod)
- [ ] Turnstile on public forms, verified server-side with Siteverify
- [ ] Rate-limit form and login paths (Free plan: path-based rules)
- [ ] Public form endpoint hardened: a body-size limit (about 2 KB), only the exact fields you expect, a second rate limit per (hashed) email address, the same neutral "request received" reply for new and known addresses, cheap checks first so only clean requests reach the database and email ([Flavio Copes](https://flaviocopes.com/harden-public-form-endpoint/))
- [ ] `security.checkOrigin` stays on; JSON endpoints get their own origin check
**Output & headers** ([Astro](https://app.notion.com/p/4250409facda81dbbdacf0696c2efa60) · [Cloudflare](https://app.notion.com/p/4250409facda814da781eb8d21838be6) · [OWASP](https://app.notion.com/p/4250409facda8185b344f79d8a061b63))
- [ ] Nothing untrusted goes into `set:html`
- [ ] `security.csp: true` in the Astro config
- [ ] Static files: headers in `_headers`. Server-rendered pages: the same headers in Astro middleware ([how](https://app.notion.com/p/4250409facda81768a4bc222ed4ab473))
- [ ] `nosniff` · `strict-origin-when-cross-origin` · HSTS · CSP `frame-ancestors` · no `X-XSS-Protection`
- [ ] HSTS: start with a short max-age; add preload last
- [ ] Every CDN `&lt;script&gt;`/`&lt;link&gt;` has `integrity="sha384-…"` + `crossorigin="anonymous"`, or is self-hosted ([SRI](https://app.notion.com/p/4250409facda8158ae30fb95e455714e))
- [ ] MDN HTTP Observatory grade A (90+) or better on the live site ([Observatory](https://app.notion.com/p/4250409facda81029d55e92e0ce0b5e4))
**Cloudflare account** ([details](https://app.notion.com/p/4250409facda8125ab8af6abbc3d499e))
- [ ] Free Managed Ruleset (WAF) turned on
- [ ] SSL mode Full (strict) · API tokens, never the Global API key · 2FA on Cloudflare and GitHub · admin pages behind Cloudflare Access (Zero Trust Free plan)
**Dependencies** (OWASP A03:2025, Software Supply Chain)
- [ ] Every package the AI adds is real and correctly spelled; lockfile committed; `npm audit` clean
- [ ] CI/deploy uses `npm ci` + `npm audit --audit-level=high` ([npm](https://app.notion.com/p/4250409facda81168a16fd607cba4d70))
**Accessibility, privacy & legal** ([WCAG + EAA](https://app.notion.com/p/4250409facda816ca5eee59c9e4efb96) · [cookies](https://app.notion.com/p/4250409facda818b91bbf6fcae86bb14))
- [ ] WCAG 2.2 AA; check with axe
- [ ] Auto-motion over 5 s has a pause control, or is a decorative marquee with hover/focus pause + reduced-motion static row
- [ ] Dropdown menus open on click, tap or focus, not hover only (or the menu is flat)
- [ ] EU Accessibility Act: applies only to listed consumer services (e-commerce, banking, e-books, electronic communications, audiovisual media, passenger transport). Microenterprises (under 10 staff and ≤ €2M turnover or balance sheet) are exempt under Art. 4(5). WCAG 2.2 AA is our standard either way
- [ ] Consent before any cookie that isn't technically necessary (statistics, marketing), per Datatilsynet; Cloudflare Web Analytics collects no personal data
- [ ] Every US service on the site (embeds, fonts, forms, analytics) is on the DPF participant list, or EU-hosted instead. Embeds and statistics that set cookies or similar need consent: you're responsible for what you embed
- **Client needs data kept in the EU?** Check where the database lives before you promise it (D1's location options in Cloudflare's docs, or Supabase with an EU region).
- **A custom CRM or email tool is your responsibility:** there's no SOC 2 behind it. Email-code login, a DNS check, consent recorded per contact, unsubscribe in every mail.
- **Make the product match the privacy policy:** strip personal data in the browser before upload, say plainly what isn't stored, warn before closing the tab loses the chat.
- [ ] Apps with accounts: users can delete their account and data themselves (GDPR right to erasure). Agents rarely add this unless asked.
- [ ] Fonts self-hosted (no Google Fonts CDN); YouTube/maps/video load only after consent (click to load; `youtube-nocookie.com` is no exception, which follows from the joint guidance that you answer for third-party content you embed; use a click-to-load facade or a compressed self-hosted video; maps: static image; footer social feeds are embeds too, use a static image grid that links to the profile); embedded third parties named in the cookie/privacy text ([guidance](https://app.notion.com/p/4250409facda81e4ba5bce025e4667ab)) ([transfers](https://app.notion.com/p/4250409facda81e4ba5bce025e4667ab))
**Performance** ([web.dev](https://app.notion.com/p/4250409facda816ea531dec021477db6))
- [ ] LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1 (check with Lighthouse)
