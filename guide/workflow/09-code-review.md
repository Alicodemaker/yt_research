# 🔍 **9 · Code review**

> 🎯 **Goal:** a second pair of eyes on every change. The agent that wrote the code is the worst one to review it.
- **Always go through a PR, even when it works locally.** Greptile once caught that Ras Mic had removed auth from endpoints for testing and forgot to put it back. Neither Claude Code nor Codex noticed.
- **Review budget by PR type** (Nov 2026, after 84 credits on 23 PRs: 7 high-value findings, 33 credits wasted on repeat and log-only rounds): a fresh **pr-review subagent** on every PR before it opens. **On Greptile Starter (50 credits/month, from 2026-11-30): 1 round on every PR that changes code, config, CMS schema, data or security**, after the pr-review fixes, triggered by hand with `@greptile review`; none on content, copy or docs-only PRs; a second round only when you ask. Under 10 credits left in a month → Greptile only on risky PRs (form/API/email/server code, secrets/headers, hooks, launch guard, CMS schema, new dependencies, contact values). Keep PRs as drafts while pushing, and no log commits during a review loop. The subagent and Greptile catch different things (26 vs 19 issues, 7 overlap), so risky PRs get both.
- **Greploop** (only when you ask for more than 1 round): Greptile gives a 1–5 confidence score; Claude fixes real comments, pushes and re-reviews until 5/5 with zero unresolved comments or the round cap. 4/5 after the last round is fine if you read the remaining comments yourself. Stuck at 3/5 on a big PR (1,000+ lines)? Split it into smaller stacked PRs. Stuck cycling at 4/5? Review it yourself and decide.
- **Greptile setup:** install the GitHub app on selected repos only. PR summary: confidence score + findings on, summary collapsible, sequence diagrams off (static sites). Sensitivity Medium (drop to Low for one security-heavy PR, like a form or login). Automatic reviews off (dashboard: Never, drafts off; `"autoReview": []` in `.greptile/config.json`): a review only runs when you comment `@greptile review`, and each one costs a credit. Update PR description off (Claude writes the body). Auto-approve off: you approve. Prompt to fix with AI on, fix button for Claude Code only.
- **Greptile cost** ([pricing](https://www.greptile.com/pricing), Nov 2026): 14-day Pro trial (100 credits). Starter is free: 1 developer, 50 credits/month, unlimited repos (the page doesn't say if the trial drops to Starter; check Billing before it ends). Pro is $1 per credit: Base review 1, Plus 3, Apex 10. Free for non-commercial open source with an OSI license (apply). Never make a client repo public to get free reviews: it exposes client details, setup and git history.
- **Fresh-session review** of the diff against the spec: looks for missing work *and* work nobody asked for. Use /ultrareview for important branches.
- **Split the review by angle** (Cole Medin), each in its own fresh session: the code (including security), the tests, and a real user journey in the browser. A last step decides: **merge, fix, or back to planning**.
- **Second model for hard problems:** have Codex (or a top model at max effort) do a second pass and compare conclusions.
- **Your final check:** watch the proof, read the PR description, look at function names, database changes and anything touching auth or money. Then test it yourself.
- Reviewers can be wrong too. Judge their feedback; don't accept it blindly.
- **Merge danger decides how hard you review** (Matt Pocock): have the PR state it. A one-way door (data loss, an email to every customer, a migration) with a big blast radius: review it yourself and try to break it. A two-way door with a small blast radius: test it and merge. The PR body also gives a short visual summary and evidence (screenshot or run output).
- **CI is the reviewer you don't have to be** (Lydia Hallie, Anthropic): every session ends in a PR and CI runs the same checks on all of them. Turn on CI auto-fix so Claude fixes a failing check itself; "merge when ready" lets GitHub merge once checks pass (not the default, depends on risk). Anthropic's own rule: a fresh Claude session (not the one that wrote it) reviews every PR first; docs or copy need no person once checks are green, ordinary product changes one reviewer, risky changes two. Our decision stays "you merge" (toggle 16), revisit only for docs-only PRs.
- For delegated work, give a verdict: **accept / patch / re-brief.** If something big failed, fix the brief instead of quietly patching.
- ▸ 📋 Prompts to copy
  ```javascript
  Comment "@greptile review" on the PR and wait for it to finish. Go through every comment, fix anything that's real, push, and repeat until Greptile gives 5/5 with zero unresolved comments. Max 2 rounds (3 for hooks). If it's still 4/5 after the last round, stop and list the open comments with your verdict on each. Then give me the PR link.
  ```
  ```javascript
  Review the current diff with fresh eyes against docs/SPEC.md and the plan. List: 1) acceptance criteria not met, 2) changes nobody asked for, 3) bugs, edge cases and security risks. Don't fix anything yet.
  ```
  ```javascript
  Answer in three parts: 1. Confirmed behavior, with file and function references. 2. Assumptions you could not verify. 3. The smallest commands or tests that would resolve those assumptions.
  ```
- ▸ 🎥 Learn more from these videos
  - [The 4-Step Agentic Engineering Workflow I Use to Ship Real Apps](https://www.youtube.com/watch?v=8rEAkEvhhcQ) — greploop
  - [How My App Is Doing (Kind of Stuck)](https://www.youtube.com/watch?v=kLEM58wpbmo) — Raroque's Greptile setup
  - [I've changed how I build software](https://www.youtube.com/watch?v=jKSsUUHIDqg) — the forgotten-auth story, cross-model plan check
  - [My Agentic Engineering Workflow (step by step workflow)](https://www.youtube.com/watch?v=WIDIV8oDDC8) — greploop live, splitting big PRs
  - [Subagents (docs)](https://code.claude.com/docs/en/sub-agents) — the fresh pr-review subagent
  - [Watch My AI Software Factory Ship Your Ideas LIVE](https://www.youtube.com/watch?v=IsWEWB-Ownk) — Cole Medin: review split by angle
