# 🧰 **17 · Templates & checklists** (copy these into new projects)

- ▸ 📄 Starter `CLAUDE.md`
  ```markdown
  # Project: <name>
  <One sentence: what this is and who it's for.>
  
  ## Stack & commands
  - <e.g. Next.js + TypeScript + Tailwind + shadcn/ui, Convex, Vercel>
  - Dev: npm run dev · Test: npm test · Types: npm run typecheck · Lint: npm run lint
  
  ## How we work
  1. Never build on main. Every task starts in its own git worktree off origin/main.
  2. Before coding: restate the task, the files you'll touch and the acceptance criteria.
  3. Deliver only what was asked. No extra refactors, cleanups or features. Don't build for hypothetical future needs.
  4. Before saying done: run typecheck, lint and tests, and check the UI on desktop and mobile with no console errors: in Chrome on the PC, with playwright-cli in a cloud session.
  5. Report exactly which checks passed, failed or were not run. Never claim completion without evidence.
  6. Open a PR with before/after screenshots and the rollback plan, then run greploop (max 2 rounds; skip on docs/content PRs) and merge only when the whole gate passes: CI green, fresh review, security checks, Greptile 5/5 with no open comments, preview checked. Ask me in one sentence before anything that can't be undone.
  7. At the end of a session, append to docs/project-log.md: what was asked, what was decided and why, what shipped.
  
  ## Skills (pick the right one yourself)
  I won't remember skill names. When a row fits, use that skill without being asked and tell me in one line which one and why. If it isn't installed, say so. If only I can start it, give me the exact line to paste. My approvals still count: stop where the skill says stop.
  - New idea → fstack-roast. New project → fstack-interview.
  - Small but unclear task → fstack-nail. Big feature or new project → grilling + domain-modeling (together they are /grill-with-docs).
  - Clear feature → fstack-plan, and after my OK fstack-build. Typo or one-line fix → no skill.
  - Prices, forms, permissions or other logic that must be right → tdd, while building.
  - Bug with no obvious cause → diagnosing-bugs.
  - New page or site → the design principles skill if installed. Page looks off → fstack-design.
  - Before you say done → fstack-check. Risky change → also /security-review.
  - Work approved → fstack-push to the feature branch, then the PR and merge gate above.
  - Code feels bloated → fstack-simplify. Small changes keep touching many files → suggest /improve-codebase-architecture (I start it).
  - Long session or I'm stopping → suggest /handoff (I start it).
  
  ## Design
  - Always use docs/design-system.md. Never invent new colors, fonts, spacing or icons.
  
  ## Security (non-negotiable)
  - Secrets only in server environment variables. Never in client code.
  - Auth, permissions, rate limits and plan checks happen on the server.
  - The client never talks to the database directly.
  
  ## Gotchas
  - <add a line only when Claude repeats the same mistake 2-3 times>
  
  ## Docs
  - docs/brain.md is the index: SPEC, ROADMAP, DECISIONS, project-log, design-system.
  ```
- ▸ 📄 Plan template
  ```markdown
  # Plan: <feature>
  
  ## What we're doing
  <2-3 sentences: the outcome, for whom, why>
  
  ## Steps
  1.
  2.
  
  ## What we're NOT doing
  -
  
  ## How we'll verify (acceptance criteria)
  - [ ] <observable behavior, e.g. "logged-out user is redirected to /login">
  - [ ] Works on mobile, no console errors
  - [ ] Tests for <...> pass
  ```
- ▸ 📄 Ticket template (bugs & features)
  ```markdown
  ## Summary
  ## Steps to reproduce
  ## Expected behavior
  ## Actual behavior
  ## Impact (who's affected, how badly)
  ## Suggested next step
  ```
- ▸ 📄 `docs/brain.md` + `project-log.md`
  ```markdown
  # brain.md — start here
  - SPEC.md — what we're building + acceptance criteria
  - ROADMAP.md — headings are columns (Backlog / Doing / Done), bullets are cards
  - DECISIONS.md — important decisions and why: the options you rejected and the exact constraint that ruled them out, what would make you reconsider, a status (proposed / accepted / superseded, linking the replacement), and "reason not recorded" rather than a reason the agent invents later. Read an agent's draft before committing it: "we considered X" easily turns into "X is planned" ([Flavio Copes](https://flaviocopes.com/project-decisions/))
  - project-log.md — append-only session log
  - design-system.md — tokens and components
  ```
  ```markdown
  # project-log.md (append only, newest at the bottom)
  ## 2026-10-17 — <feature>
  - Asked: ...
  - Decided (and why): ...
  - Shipped: ... (PR link)
  - Next: ...
  ```
- ▸ 📄 Design system prompts (Chip's workbook, Paper + Claude Code or Codex; replace the [brackets])
  - **Build the design system** (Paper open, a brand artboard and a template design system artboard in the file):
    ```
    Inputs
    - Source brand: [brand name], found in the artboard [artboard name] on the [page name] page of this Paper file.
    - Template: [existing design system artboard]. Use it for structure and depth only.
    - Document fonts: [heading font] for headings, [body font] for body text, [mono font] for values and specs.

    Task
    Build a complete design system for the source brand as a new artboard. Don't edit the template or the source artboard. Replace any earlier attempt I name, and leave everything else alone.

    1. Record the source brand first, before designing anything. Read the source artboard and extract exact values with get_computed_styles and get_jsx. Don't estimate from screenshots. Build an inventory of everything that appears:
    - every colour, with its hex, where it's used and what it's used for
    - every font family, size, weight, line height, letter spacing and text case
    - corner radii, borders, shadows, spacing and gaps
    - every distinct component and its variants and states
    - every icon, illustration, image and decorative device
    - the wordmark and logo, in every colour version that appears
    Show me the inventory in the chat before you build, and flag anything ambiguous or inconsistent.

    2. Use the template for structure only. Copy its section order, how deep each section goes, and the pattern for each specimen: a label, the example, and a spec line. The sections are: Brand, Colour, Typography, Components, Icons, Illustration and imagery. Skip or add sections only where the source brand requires it.

    3. Don't carry anything over from the template's brand. No colours, fonts, copy, logos, icons or imagery from the template's brand. Every image and icon must come from the source artboard or be drawn in its style. If the source doesn't contain an asset a section needs, leave a labelled placeholder and list it at the end. Don't substitute an asset from another brand.

    4. Match the source brand's character. Describe the brand's style in your own words from what you recorded: its tone, density, shape language and use of colour. Make the document itself feel like the brand, with the same section styling, display type treatment and decorative devices. Keep the specimens clean and legible.

    5. Tokens. Replace the template's tokens in the file with the source brand's: colour, font, radius and spacing. Bind the new artboard's fills and text to them.

    6. Finish with a screenshot review of every section, a list of values you could not read exactly, a list of missing assets, and the tokens you created.
    ```
  - **A part is missing:** `Add the missing [part] to the design system artboard. Use exact values from the source artboard. Don't use anything from the template's brand.`
  - **A new page:** `Referring to "[your design system artboard]" artboard, please create a [page] for [my product], which [what people can do or see on it].` (mobile: say 375 px wide) In Claude Code you can add a slash command with the frame link: the workbook prints `/paper-desktop:code-to-design [link to your design system artboard]`, but toggle 5 uses `/paper-desktop:design-to-code`. Paper's MCP docs (read 2026-12-09) name neither, so which is right is not verified; try the one your Paper install lists.
  - **Slop fixes, one line per problem:**
    1. `Remove the small text above each headline.`
    2. `Remove all gradients unless the design system defines one.`
    3. `Use only the fonts in the design system. Use mono only for values and specs.`
    4. `Remove the badges and pills. Keep one primary button in each section.`
    5. `Replace emoji and stock icons with icons in the design system's icon style.`
    6. `Vary the section layouts and spacing. Don't repeat the same card layout more than twice in a row.`
  - **End every prompt with:** `Use only the colours, fonts, sizes and spacing from the design system artboard.`
  - **Keep going** (the workbook's own next steps, not tried here): keep the tokens in your code and in Paper the same; add checks that catch colours and fonts outside your system; share rules across products and versions; decide who owns the design system and how changes get made.
- ▸ 📄 AI use case discovery + agent brief (Optimizely template; adapt "marketing" to your own work)
  1. **Map the current workflow** of one frequent, repeatable task (e.g. campaign launch, content production, reporting), every step from plan to done, as it happens today. Their stages: Plan → Create → Layout/Publish → Personalize → Experiment → Analyze (examples: pull historic performance to inform the plan, create UTMs for a social campaign, build the landing page, set up dynamic content variants, A/B test headline copy, pull performance dashboards). No solutions yet.
  2. **Mark the opportunities:** steps that are time-consuming, high-effort, or not the quality needed (examples: admin-heavy campaign set-up, long feedback loops for emails and blog posts, finding and analysing historic performance, inconsistent UTM creation or naming).
  3. **Find the root cause:** for each marked step ask "why?" up to five times. Root cause = problem statement.
  4. **Write the agent brief:**

     | Section | What it contains |
     | --- | --- |
     | Problem statement | The pain point: what was slow, expensive, manual or broken before, from the team's view |
     | Use cases | 3–5 realistic scenarios of who uses it for what |
     | Purpose | Why it exists in the wider workflow: the gap it fills and who it's for |
     | How it works | Plain language: inputs in, process, outputs out |
     | Required inputs | Table of every parameter, with a description and an example value |
     | Deliverables | Bullet list of what it actually produces |
     | Time & cost savings | Before/after time and cost per run, plus monthly and annual impact |

  - **Their example, "Web traffic report – GA4":** problem: pulling basic traffic data meant configuring reports across views by hand. Inputs: date range (last 30 days), comparison period (previous 30 days), property, metrics focus (traffic, conversions, bounce rate). Deliverables: traffic summary, period-over-period comparison, top pages and sources, growth signals and areas to improve. Savings: 2–3 hours → about 5 minutes per report (their figures, not checked).
- ▸ 📄 Client intake (form for the client + call questions)
  Use it on every client project (toggle 13, step 1): send the link with your first contact. The form is `docs/client-intake/index.html` (English and Danish; add `#da` or `#en` to the link). It asks only what the website and your offer use. The answer about an earlier website (`previous`) is a private note for the call and your offer: keep it out of `client.md` and off the site. The form and questions are ours, built from Rino's two exercise projects. Done when a test answer with a photo has reached your e-mail, and the folder holds the transcript and the client's answers.
  - **Set up once (free; the form needs a host that can send it):** (1) make a free Netlify account; (2) drag the `client-intake` folder onto [app.netlify.com/drop](https://app.netlify.com/drop); (3) on the site, open Forms, enable form detection, and deploy the folder again; (4) under Forms, add an email notification with your own address; (5) send a test with a photo and check the answer and the file arrive, and repeat it after any new deploy. If an answer is missing, look in the spam list under Forms. Netlify's docs: form requests are limited to 8 MB, one file per field (the page shrinks up to 8 photos to fit).
  - **As a Claude artifact it is a preview only:** it cannot send, so it offers the text to copy.
  - **Client data:** answers are stored in your Netlify account. Delete them when the project ends, and say in your privacy text that you use Netlify.
  Ask these on the call:
  ```markdown
  1. Who are you, who is on the team, and what makes you different?
  2. Who are your customers, and which group matters most?
  3. Why a website now? What is wrong with the current one?
  4. What should visitors be able to do? How do enquiries reach you today, and do any get lost?
  5. Who updates what after launch?
  6. Which pages do you want, and what must be on them?
  7. What feel and colours? Which sites do you like or hate? What tone of voice? Any taglines?
  8. Do you have photos and a logo? Which language?
  9. Which practical rules apply (order notice, payment, delivery), and how should people contact you?
  10. What do you never want (pop-ups, chat bubble, stock clichés)?
  11. What does success look like in 3 months and in a year?
  12. How will people find the site (search, social, ads, referrals), and who does the marketing?
  13. If you had a website builder or agency before: what went wrong, and why not them again?
  ```
  - **12 and 13** are also in the form: if they are answered there, ask about the answer instead of asking again.
  - **12:** ask it even of clients who only want a site (Jeffrey, Lytbox). If they haven't thought about it, say plainly that a site alone won't bring customers, and offer what you can do. If they have a marketing person or agency, ask to work with them.
  - **13:** the answer shows what to avoid and which worries to answer before you quote (Jeffrey).
- ▸ 📄 Site-launch check (prompt)
  Run it in the client's project before launch, and again after the domain move (links, redirects and addresses can break in a move). It only reports. Done when the verdict is **go**.
  ```javascript
  Check this website before launch. Report only: change nothing and fix nothing. The one exception is form tests: tell me first and wait, because they reach the client's inbox and lead list, and mark them "TEST" so they can be told from real leads.
  Site: [URL]. Client's lead address: [email]. Old site, if there is one: [URL].

  Check each point on the whole site:
  1. Forms: each one stores the lead in the database, the owner mail goes to the client's address (not mine) and arrives, the visitor mail arrives, and both come from the client's own domain.
  2. Content: broken links (run `npx linkinator <url> --recurse`), typos, test or sample text, stock or AI faces shown as staff, links to a preview or staging address.
  3. Pages: favicon, own 404 page (open a made-up address), thank-you page, legal pages, share preview (image, title, description).
  4. Search: public pages can be indexed; thank-you, internal and other utility pages are noindex; Search Console is set up and the sitemap submitted.
  5. Old site: every old address still works or redirects.
  6. Before any DNS move: every mail record (MX, SPF, DKIM, DMARC) is listed and will be copied.
  7. Safety: how we roll back the site, where the backup is, and when a restore was last tested.
  8. Legal: company name, address and CVR are shown; no non-essential cookie or tracking runs before consent; the privacy text matches what the site really does.
  9. Quality: Core Web Vitals pass (run Lighthouse locally 3 times and take the middle score: LCP 2.5 s or less, CLS 0.1 or less; Lighthouse can't measure INP, so ask me to click through the site, or use real-visitor data for the 200 ms limit), text and button contrast, and the site works in Safari, Firefox and on an iPhone.

  Answer with one table: point, pass / fail / not checked / does not apply (say why), and the proof (result file, screenshot, command output or URL) with its date. What you can't test yourself (inboxes, a real iPhone, Search Console) is "not checked": tell me exactly what to do and what to send you. Then one verdict: go or no-go. Any fail or not checked means no-go. List the fixes in order of damage, and wait for my OK.
  ```
- ▸ 📄 HTML prototype to Astro (prompt)
  Use it when the client has approved the HTML prototype. Do the "Content model" step first (toggle 13). Done when the comparison table has no differences you haven't accepted.
  ```javascript
  /fstack-plan Turn the approved HTML prototype in [folder] into an Astro site. It must look and behave like the prototype; add nothing I haven't asked for. Plan these steps in this order and wait for my OK:
  1. Design tokens (colours, type, spacing, radius) into one file.
  2. The shared layout: header, footer, page head.
  3. One component per section, built one page at a time.
  4. Content collections from the content model in [file], so repeated items and facts (phone, address, hours) are data, not fixed text, and .pages.yml describes every field (Pages CMS drops the others on save).
  5. Forms: the Worker saves each lead in the client's D1 database before it sends any mail.
  6. Compare the build with the prototype and show a table: item counts per list, every interaction (menu, filters, slider, form), every category and link clicked, fixed text that should be data, and anything added that I didn't ask for. Check desktop and mobile and drag the window slowly from wide to narrow.
  Done when the comparison table has no differences I haven't accepted.
  ```
- ▸ 📄 First prototype (prompt)
  Put the client files in one folder and install the design skills you use (Rino uses his design principles and CSS framework skills). The start check, the placeholder rule, the contact line, the old-website, no-logo, conflict and internal-data lines are ours; the rest follows Rino's prompt. Done when you have a home page, and a detail page if the plan has one, to show.
  ```javascript
  /rino-design-principles:rino-design-principles You are a professional web designer. This is a real client project; take your time.

  Start check: list the files in this folder and the design skills you found. If the call transcript, the business facts or a skill is missing, stop and tell me; mark anything else as missing and go on.
  - [call transcript]: what the client wants. Read all of it.
  - [business PDF / notes]: the facts (services, prices, hours).
  - [old website, if any]: content and contact facts.
  - [logo.svg]: use this logo ([old logo file] is not to be used). No logo: set the business name as the logo.
  - [photo of the client's place or team]: use it.
  - [reference screenshot]: learn from its layout and typography. Do not copy it.
  - Skills: [design principles skill], [CSS framework skill].

  Facts come only from these files. If they disagree, ask me. Never publish internal data (for example commission). Anything missing is a visible placeholder; never invent reviews, numbers or claims.
  Photos: use the client's first. Fill gaps with free stock photos that fit the style; mark every stock face "placeholder", never present it as staff. Use: [kinds of photo]. Avoid: [kinds]. Don't generate images.
  Contact: [audience 1] reaches us by [form / phone / direct to a person]; [audience 2] by [...].
  Build the home page and one detail page if the plan has one ([e.g. one project]; a service page only if the client buys SEO, toggle 13), HTML with the CSS in a separate file, in a new folder prototype-v1. Show me the plan first.
  ```
- ▸ 📄 HANDOVER.md template
  Keep it as `docs/HANDOVER.md` in the client's private repo (Rino's skill makes a private page on the WordPress site; the file is our version for sites without WordPress). Done when someone new can deploy and restore using only this file. Never put passwords, keys or tokens in it, only where to ask for them. First save the template below as that file, then run the prompt under it.
  ```markdown
  # Handover: <site> (updated YYYY-MM-DD)
  ## Run it
  <install and local dev commands>
  ## Deploy
  <what triggers a deploy, and how to check it worked>
  ## Roll back
  <steps to return to the last good version; this rolls back code, not data>
  ## Restore
  <steps to restore the database and files from backup; date last tested>
  ## Forms, email and tracking
  <each form, where leads are stored, who gets the mail, sending service and domain, statistics and other outside services>
  ## Hosting
  <where the site, database (leads) and mail sending live>
  ## DNS
  <registrar, where DNS is managed, the mail records that must not be lost>
  ## Backups
  <what, how often, where the copy outside the provider is; see toggle 18, "Backups, and if hacked">
  ## Account owners
  | Account | Owner | Who else has access |
  | --- | --- | --- |
  ## Content types
  | Type | Where it lives | Who edits it, with what | Where it shows |
  | --- | --- | --- | --- |
  ## Known problems
  -
  ## Unknowns
  <write "Unknown" instead of guessing>
  ## My own notes
  <Written by me. Claude keeps this section unchanged when it updates the file.>
  ```
  ```javascript
  Update docs/HANDOVER.md (if the file is missing, stop and ask me to paste the template). Fill each heading using only what you can read in this repo and the connected accounts. Write "Unknown" where you can't check. Keep "My own notes" unchanged. No passwords, keys or tokens. Set today's date. Done when every heading is filled or says "Unknown".
  ```
- ▸ ✅ Pre-launch checklist: the launch items are in toggle 11 and the security items in toggle 18. For a website, run the Site-launch check (prompt) above. Also check: Core Web Vitals pass and Lighthouse is as high as reasonable (up to about 99) on key pages, backups/export of data possible, custom domain + HTTPS.
