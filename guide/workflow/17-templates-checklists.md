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
  6. Open a PR with before/after screenshots, then run greploop until Greptile gives 5/5.
  7. At the end of a session, append to docs/project-log.md: what was asked, what was decided and why, what shipped.
  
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
- ▸ ✅ Pre-launch checklist
  - [ ] Security review (OWASP Top 10 + dependency audit) done and fixed
  - [ ] Secrets only in server env vars; nothing sensitive in the browser's network tab
  - [ ] Lighthouse 90–100 on key pages, mobile checked
  - [ ] Analytics, error tracking and emails tested
  - [ ] Google/Apple sign-in works
  - [ ] Legal pages + cookie banner, read by a human
  - [ ] SEO: titles, descriptions, OG images, sitemap, robots.txt, llms.txt
  - [ ] Spending caps and budget alerts on every paid service
  - [ ] Backups / export of data possible
  - [ ] Custom domain + HTTPS
