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
  4. Before saying done: run typecheck, lint and tests, and check the UI in Chrome on desktop and mobile with no console errors.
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
- ▸ ✅ Pre-launch checklist: the launch items are in toggle 11 and the security items in toggle 18. Also check: Lighthouse 90–100 on key pages, backups/export of data possible, custom domain + HTTPS.
