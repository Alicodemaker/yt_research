# 📝 **4 · Planning & specs**

> 🎯 **Goal:** Claude builds what you *mean*, not what it guesses. "If your plan sucks, you're just donating money to Anthropic."
**Steps**
1. **Brain-dump** (dictate) the feature: who it's for, what it does, why, and *how each part is presented* (page, modal, dashboard). If you don't say, Claude assumes.
2. **Think in features, not product descriptions.** If the 4 core features work, you have the product.
3. **Get interviewed.** Ask Claude to grill you with the AskUserQuestion tool. When a decision is made, say *"lock it"* = write it into the spec.
4. **Write the plan to a file** with 4 sections: what we're doing · steps · **what we're NOT doing** (incl. guardrails: what must not be touched) · **how we'll verify** (acceptance criteria).
5. **Keep a glossary** in `docs/CONTEXT.md`: each term, what it means, aliases to avoid. Let the interview update it and use the same words in code, UI and with the client (e.g. "service page", "quote request").
6. **Big jobs:** a phased roadmap of tickets, each small enough for one session; do the riskiest part first. Review each phase before giving the go for the next one.
7. **UI work:** ask for an HTML mockup instead of reading a long technical plan (toggle 5).
8. **Hard decisions:** get a second opinion. Paste the plan into another model or a fresh session: *"What do you think of this plan?"*
9. **Check a new plan against SPEC before committing.** The agent *lists* contradictions and unsourced facts without fixing them; you decide. Every fact gets a source + date; anything unconfirmed goes in a "Confirm with client before launch" section in SPEC.
**Plan mode or plan files?**
- **Plan mode (Shift+Tab):** fine for a task that fits in one session.
- **Plan files:** for anything multi-session or multi-agent. This is where most creators moved.
- **How much to plan depends on the work:** front-end features are too stateful to spec fully, so stay in the loop and review as it builds. Back-end features: plan, then tests first. Refactors and migrations: plan in full, tests first, then let it run. "5 minutes of planning saves 30 minutes of reviewing." Size the process to the task too: a one-line fix needs one test, not a spec.
- **OpenSpec** (spec-driven tool: explore → propose → apply → archive): adopt it later for bigger client projects. Its specs become living documentation.
- **GitHub Spec Kit** (same idea, works in any agent: constitution → specify → clarify → plan → tasks → implement). Worth copying even without the tool: write the *what* (business rules) before the *how* (stack), number the tasks (T001…) so you can say "implement phase 1", and commit + clear the chat after each step.
**Ticket format** (for bugs and features)
- Summary · steps to reproduce · **expected vs actual** · impact.
- "Expected vs actual" becomes the agent's finish line.
- A ticket for an agent links the spec, names the files involved and lists acceptance criteria, so it needs no follow-up questions. For a big feature, a parent ticket holds the project context and each child ticket points to it.
- ▸ 📋 Prompts to copy
  ```javascript
  Read docs/SPEC.md. Interview me in detail using the AskUserQuestion tool about literally anything: technical implementation, UI/UX, edge cases and tradeoffs. Ask in rounds. When we're done, update SPEC.md.
  ```
  ```javascript
  This is a multi-phase project. Help me build a spec, plan and phased roadmap in docs/. Every plan has: what we're doing, steps, what we're NOT doing, and how we'll verify each phase. Ask me any clarifying questions. Don't start implementation yet.
  ```
  ```javascript
  Review the plan in docs/ and its roadmap, and start on phase 1. Stop after phase 1 and show me the proof that it works.
  ```
- ▸ ⚠️ Pitfalls
  - Letting Claude decide UI and architecture by not mentioning them. You end up with a product you're not excited about.
  - No "not doing" section. Review the diff for missing work *and* for extra work nobody asked for.
- ▸ 🎥 Learn more from these videos
  - [Claude Code Clearly Explained (and how to use it)](https://www.youtube.com/watch?v=zxMjOqM7DFs) — features + the interview prompt
  - [I stopped using plan mode.](https://www.youtube.com/watch?v=krhkmockjCM) — strategy → mockups → roadmap → phased build
  - [OpenSpec Will Change How You Vibe Code Forever](https://www.youtube.com/watch?v=nFq4POtqom4)
  - [Multitasking With Agents: My 2026 Workflow](https://www.youtube.com/watch?v=eFf2NszosQo) — 90% spec, 10% review
  - [5 Claude Code skills I use every single day](https://www.youtube.com/watch?v=EJyuu6zlQCg) — grill-me, spec, tracer-bullet tickets
  - [mattpocock/skills: A complete AI Coding workflow](https://www.youtube.com/watch?v=M6mYodf0dJM) — glossary, spec → tickets → build
  - [Spec Kit: How to Build Production-Ready Apps with AI Agents](https://www.youtube.com/watch?v=8jtIXRyGMQU) — specify → clarify → plan → numbered tasks, one commit per step
  - [Software Engineering Is Becoming Plan and Review](https://www.youtube.com/watch?v=W76woOYHlvY) — Louis Knight-Webb: plan-heavy vs review-heavy by type of work
