# 📝 **4 · Planning & specs**

> 🎯 **Goal:** Claude builds what you *mean*, not what it guesses. "If your plan sucks, you're just donating money to Anthropic."
**Steps**
1. **Brain-dump** (dictate) the feature: who it's for, what it does, why, and *how each part is presented* (page, modal, dashboard). If you don't say, Claude assumes.
2. **Think in features, not product descriptions.** If the 4 core features work, you have the product.
3. **Get interviewed.** Ask Claude to grill you with the AskUserQuestion tool. When a decision is made, say *"lock it"* = write it into the spec.
4. **Write the plan to a file** with 4 sections: what we're doing · steps · **what we're NOT doing** (incl. guardrails: what must not be touched) · **how we'll verify** (acceptance criteria).
   > 💡 *Why: AI fills gaps with guesses. It's like a client brief: what you leave out comes back as a surprise.*
5. **Keep a glossary** in `docs/CONTEXT.md`: each term, what it means, aliases to avoid. Let the interview update it and use the same words in code, UI and with the client (e.g. "service page", "quote request"). **Keep decisions with their reason too** (Tenacity): one short architecture decision record (ADR) per choice in `docs/adr/`, numbered and named, e.g. "session in an HttpOnly cookie, because page scripts can't read it". `CLAUDE.md` only points there, so agents stop guessing and don't load every decision every time (`/grill-with-docs` and the domain-modeling skill write them).
6. **Big jobs:** a phased roadmap of tickets, each small enough for one session; do the riskiest part first. Review each phase before giving the go for the next one.
7. **UI work:** ask for an HTML mockup instead of reading a long technical plan (toggle 5).
8. **Hard decisions:** get a second opinion. Paste the plan into another model or a fresh session: *"What do you think of this plan?"*
9. **Check a new plan against SPEC before committing.** The agent *lists* contradictions and unsourced facts without fixing them; you decide. Every fact gets a source + date; anything unconfirmed goes in a "Confirm with client before launch" section in SPEC.
**Plan mode or plan files?**
- **Plan mode (Shift+Tab):** fine for a task that fits in one session.
- **Plan files:** for anything multi-session or multi-agent. This is where most creators moved.
- **How much to plan depends on the work:** front-end features are too stateful to spec fully, so review as it builds. Back-end: plan, then tests first. Refactors and migrations: plan in full, tests first, then let it run. A one-line fix needs one test, not a spec.
- **A "simple" feature hides cases: list them before you scope it** (Chris Raroque, budgeting app "accounts": planned as a quick add, took over a month). Before building, open 2-3 competing apps and list every case they handle for that feature. His list: account types behave differently (a credit card balance is what you owe), a starting balance, manual balance adjustments (reconciliation), a third transaction type (transfers) that touches the data model, widgets and forms. Each case changed the data structure, so decide the data model first, and decide how the extra input fields change the most-used screen (his new-transaction form took about 20 iterations) so a feature does not hurt the app's simplicity.
- **Ask for prior art before the plan** (Christopher Lawley, own apps): in the first prompt say whether the app is internal or for the public (and that internal doesn't mean sloppy), and add "Search GitHub for open-source projects similar to ours, compare their approaches with what you would do, and choose the most reliable one." Then plan mode.
- **One problem per release, and how you'll measure it, at the top of the PRD** (Cole Medin; skill read, see AI Skills → one-problem-prd). Building is cheap with agents, so the risk is building everything and shipping nothing. Order: brain-dump everything you picture first, then pick the single user and the single problem that would make them start using it, and write both at the top of the PRD with a measure (a query on real data with today's value and a target, an A/B test, or for a tool only you use: do you still use it after 1-2 weeks; if not, drop it). Have the agent write and run the measuring query before planning features; if the data isn't recorded, adding it is the first task. Everything else goes under "Later". Filter new issues and ideas with "who runs into this, and what happens to them?" If the measure shows no change, go back to the user instead of trying five ideas at once.
- **Work in fixed cycles** (Dave Foy, after Shape Up): 6 weeks on one project (two at most), 1 week for loose ends and planning the next, 1 week off. Keep the date and cut scope, not the core. Count weekly jobs (content, newsletter) into the plan. With client work, tell clients how you work; it fits your own products better.
- **OpenSpec** (explore → propose → apply → archive): adopt it later for bigger client projects; its specs become living documentation.
- **GitHub Spec Kit** (any agent: constitution → specify → clarify → plan → tasks → implement). Worth copying without the tool: write the *what* before the *how*, number the tasks (T001…), and commit + clear the chat after each step.
**Build one feature in seven steps** (Chris Raroque, floating-timer build; he skips steps for tiny features): 1) assess the problem: what exists, what is the real problem, what are the options → 2) design research: look at how other apps solve it (Mobbin, the App Store, apps in other fields), save a collection of what you like → 3) technical research: list the risks and check the stack can do it (read the docs and the client library; ask the vendor; a wrapper on top of Electron can lack options Electron has) and code a small experiment if unsure → 4) write a V1 to V5 roadmap: picture the feature in 6 to 12 months, work backwards, and make the V1 data and structure choices that make V5 easy; V1 must be worth shipping alone → 5) mockup only if the feature is big (code was faster than Figma for him) → 6) build V1, then use it yourself and show 2 to 3 people → 7) turn each piece of feedback into a setting or the next version (e.g. an option to turn auto-advance off, a no-background option for users who get distracted).
**Ticket format** (for bugs and features)
- Summary · steps to reproduce · **expected vs actual** · impact.
- "Expected vs actual" becomes the agent's finish line.
- A ticket for an agent links the spec, names the files involved and lists acceptance criteria, so it needs no follow-up questions. For a big feature, a parent ticket holds the project context and each child ticket points to it.
- **Answer interview questions by voice** (Austin Marchese): a voice-to-text tool (WhisperFlow, or Hex as the free open-source option) is about 10 times faster than typing, so you give fuller context. A screenshot of a prompt works as well as typing it.
- ▸ 📋 Prompts to copy
  Small but unclear task (at most 5 questions):
  ```javascript
  /fstack-nail I want [what you want, in your own words].
  ```
  Big feature or new project (many rounds; also writes a glossary and the important decisions):
  ```javascript
  /grill-with-docs Read docs/SPEC.md. Interview me in detail using the AskUserQuestion tool about literally anything: technical implementation, UI/UX, edge cases and tradeoffs. Ask in rounds. When we're done, update SPEC.md.
  ```
  One feature, once it's clear:
  ```javascript
  /fstack-plan [feature]. Include how we'll check it on desktop and mobile.
  ```
  Several phases (no skill: `/fstack-plan` keeps to one page):
  ```javascript
  This is a multi-phase project. Help me build a spec, plan and phased roadmap in docs/. Every plan has: what we're doing, steps, what we're NOT doing, and how we'll verify each phase. Ask me any clarifying questions. Don't start implementation yet.
  ```
  ```javascript
  Review the plan in docs/ and its roadmap, and start on phase 1. Stop after phase 1 and show me the proof that it works.
  ```
  A new app: get the files written before any code (adapted from Takashi Murakami's folder prompt; the same app built from files was far better than from a one-line idea). You read the files, then build one phase at a time:
  ```javascript
  /grill-with-docs I want to build [app] on my own. The one thing mine does that others don't: [...]. Don't write code yet. Ask me one question at a time, suggest an answer for each, and tell me if I ask for something version 1 doesn't need. Then write docs/PRD.md (what, for whom, every screen, price and trial, version 1 and later), docs/MILESTONES.md (phases with boxes to tick and how we know each is done; phase 1 is the smallest releasable version), docs/ARCHITECTURE.md, docs/DESIGN.md (colours, two fonts, one card, one button, spacing) and short rules in AGENTS.md. Stop when the files are written.
  ```
- ▸ ⚠️ Pitfalls
  - Letting Claude decide UI and architecture by not mentioning them. You end up with a product you're not excited about.
  - No "not doing" section. Review the diff for missing work *and* for extra work nobody asked for.
- ▸ 📖 Learn more (docs and articles)
  - [8-Week Cycles](https://www.davefoy.com/blog/8-week-cycles/) (Dave Foy) — one project per cycle, fixed time, variable scope
