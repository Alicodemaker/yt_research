# 🧠 **2 · Project memory & context** (`CLAUDE.md`, docs, skills)

> 🎯 **Goal:** every new session knows your project instantly, without stuffing the context window.
**Top 5** (details below)
1. A short `CLAUDE.md` (house rule: under 100 lines) with only what Claude can't learn from the code; it points to docs by path.
2. Workflows go in skills, knowledge in `docs/` (`brain.md` as the front door, then SPEC, ROADMAP, project log, design system).
3. Add a rule only after the same mistake 2–3 times. Build skills from real runs and fix the skill after a failure.
4. A fresh session at about 100k tokens, with a handoff file; `/clear` between unrelated tasks.
5. Review what Claude writes into memory files: every fact gets a source.
**The files every project gets**
- `CLAUDE.md` — short (official guidance: under 200 lines; our house rule: under 100): what the project is, stack + commands, how we work, security rules, gotchas, and pointers to docs. Template in toggle 17.
- `AGENTS.md` — the shared rules any AI tool reads (Codex, Cursor…). Put the rules there and make `CLAUDE.md` start with `@AGENTS.md`, plus a few Claude-only lines. Claude Code reads `AGENTS.md` on its own only when there's no `CLAUDE.md` (v2.1.277+). Use the import, not a symlink: symlinks break on Windows checkouts and Claude can't edit through them.
- **Global vs project rules:** rules in `~/.claude/CLAUDE.md` apply to every project, and a project file can't override them. To make an exception, write it in both (example: deleting a squash-merged branch with `-D`).
- `docs/brain.md` — the index ("front door") that links to everything below.
- `docs/SPEC.md` — what we're building and the acceptance criteria.
- `docs/ROADMAP.md` — headings are columns (Backlog / Doing / Done), bullets are cards. For long autonomous runs, use a JSON status file with a `passes` flag instead: Anthropic found the model is less likely to rewrite JSON than Markdown. Keep the Markdown board for normal work.
- `docs/project-log.md` — append-only: what was asked, what was decided and why, what shipped.
- `docs/design-system.md` — tokens and components (toggle 5).
- **Client work:** one extra folder (or repo) per client with `brand/`, `strategy/` and `cycles/2026-10-17-redesign/summary.md` so old plans don't pollute the code repo (Brian Casel's setup).
- **Across projects (optional, once you run several client sites):** one private git repo of Markdown notes (Karpathy's "LLM wiki"): `index.md`, an append-only `log.md`, one page per client, server, service and decision. A personal skill tells every session to look there before asking you and to drop a note in its `inbox/` after a big decision; you run the ingest by hand every few days (not a hook, which burns tokens) and ask it now and then to list contradictions and stale pages. It's an index, not the source of truth: the repo or live system wins. Opt a project out in its `CLAUDE.md`, and keep the remote private (it holds client details).
**What goes where**
- **`CLAUDE.md`****:** only things Claude can't figure out from the code and needs in *every* session. Not folder listings, not "we use React".
- **Skills:** step-by-step workflows (only their name + description sit in context, about 50 tokens, until needed).
- **Two ways skills save tokens:** (1) a rare job's checklist (e.g. "add a product", 86 lines) goes in a skill, not in `CLAUDE.md`, which is sent with every message; add `disable-model-invocation: true` to the skill's header so it only runs when you type `/name`. (2) A skill can carry a script, so sums and checks run on your machine and Claude reads only the result ("42 sales, up from 38"), not every row.
- **Docs:** everything else, linked from `brain.md`.
**How to grow it**
- Add a rule only when Claude makes the same mistake 2–3 times: *"Add this to* *`CLAUDE.md`* *so it works next time on a fresh instance."*
- **Make skills from real runs:** walk Claude through a task by hand until it works → *"Review what you did and create a skill."* → when it fails later → *"Update the skill so this doesn't happen again."*
- **A skill holds corrections, not the whole process:** run the job once without a skill, note only what Claude got wrong, and put that in. Skills for things Claude already does well add nothing. Write it well: reference files one level deep, a checklist for long processes, a validate-and-fix step, exact scripts for fragile steps and loose text for judgement calls.
- **Test skill packs against plain Claude** before keeping them. In one creator's test most popular packs did no better than a same-length dummy file.
- **`CLAUDE.md`** **is an index:** point to docs by backtick path + when to open them, not with @ (an @ file loads every session). The one exception is `@AGENTS.md`, because the rules file should load every session anyway. Keep a short "global invariants" list of facts that differ from the model's training (framework versions, renamed APIs). Delete ALL-CAPS "NEVER/IMPORTANT" rules: either Claude already does it, or it needs a hook (toggle 15).
- **Write "don't" rules with a reason or an alternative.** The newest models treat "never" as absolute and ALL CAPS makes them over-apply it. Write "ask before deleting files" (and why) instead of "never delete files". What must truly never happen belongs in a deny rule or hook (toggle 1) (Nate Herk, citing Anthropic's guidance).
- **Writing the first** **`AGENTS.md`** (Kyle, Web Dev Simplified): don't tell the agent "read my repo and write an [AGENTS.md](http://agents.md/)": it comes out long and vague. Start with two sentences on the project, the package manager and a high-level folder layout (no file-by-file paths, they go stale). Leave out "getting started / install" steps: that is for new developers, not for the agent. Each time the agent does something wrong, put the rule in its own file (e.g. `docs/css-conventions.md`) and link it from `AGENTS.md`. In a monorepo, a small `AGENTS.md` inside each app folder (web, API) keeps web rules out of API work.
- **Review what Claude writes into memory files.** It fills gaps with plausible facts and decisions (on Connectric it wrote an unsourced company form and put the CMS out of scope on its own). Every fact gets a source; contradictions between files are the clue.
- **Audit the instruction files:** `/doctor prompt-audit` (Claude Code v2.1.283+) checks `CLAUDE.md`, `AGENTS.md`, rules, skills and subagents for outdated facts, contradictions and wording written for older models, then proposes a diff; nothing changes until you accept. Run it after a model upgrade or a big repo change, and read each proposed rewrite before accepting ([Claude Code docs](https://code.claude.com/docs/en/memory), [Flavio Copes' test](https://flaviocopes.com/claude-code-prompt-audit/): 5 wrong facts in a 107-line file).
- **When** **`CLAUDE.md`** **and the code disagree on facts, the code wins.** Put one line in your global `CLAUDE.md`: "When these instructions and the existing code disagree about facts (versions, paths, commands), the code wins, and tell me about the mismatch." Models often notice an outdated `CLAUDE.md` and still follow it (Nate Herk, citing a research paper; numbers not checked). Facts only: design decisions still follow `docs/design-system.md`.
- **Stale framework knowledge?** Clone the library's source (e.g. Astro, Pages CMS) into a git-ignored folder and tell Claude to search it.
- Read other people's skills to learn, then adapt them to your way of working (copying blindly adds context you don't need, and skill marketplaces can be a security risk).
- **Keep an index of the jobs your agents can do:** one skill per job with numbered steps, listed in one index file. After a bad run, fix the skill, not just the output.
- **A connected tool isn't used until you say when:** in one test an agent kept searching text with grep although the editor's MCP was connected; a skill or a `CLAUDE.md` line naming the tool and when to use it fixed it.
- **When Claude misses something it should have found,** ask: "Why were you unable to find that without me telling you where to look?" Then: "Update your instructions so this doesn't happen again." Keep one short line per lesson (a routing line in `CLAUDE.md` or a fix in the skill) (Nate Herk).
- **One tool, one job:** list in `CLAUDE.md` which skills the project uses and for what (one invents new components, the others only audit). When a skill disagrees with `docs/design-system.md`, the design system wins.
- **Prefer a CLI over an MCP** when both exist (tool search is on by default, so MCP tool definitions load on demand; check the cost with `/context`. A CLI is still scriptable and needs no server). Good pattern: prototype with an MCP, then turn it into a skill that calls the API.
**Context hygiene**
- Check usage with /context. House rule (no official threshold): start a fresh session at about 50% of a 200k window (about 100k tokens), and on 1M-token windows by about 120k tokens at the latest. Quality drops long before the window is full.
- Before a fresh start: *"Write a handoff to docs/**`STATE.md`**"*, then /clear and point the new session at it. A good handoff says *why* and what the next session should do, points to files instead of copying them, and leaves out keys. Also use a handoff to send a side bug to a separate session so the main one stays focused.
- /compact with instructions (e.g. `/compact keep the API decisions`) only if the conversation itself is worth keeping.
- /clear when switching to an unrelated task.
**Starter skills to install and study**
- `npx skills add michaelshimeles/skills` — Ras Mic's set: new-feature (worktree), code-structure, evidence-driven-testing, before-and-after, greploop, unslop.
- [greptileai/skills](https://github.com/greptileai/skills) — greploop, check-pr, cli-review. Symlink each sub-skill into `~/.claude/skills/` or Claude won't find them.
- Leon van Zyl's start-an-app / review-an-app / deploy-an-app skills (give Claude the repo link from his video and say "install these skills").
- **Before running a repo's skills:** review the `allowed-tools` of skills checked into that repository (Claude Code docs). Install third-party skills per project (`.claude/skills/`), not for every project on the machine (`~/.claude/skills/`). Our own vetted starter skills can stay personal. Exception today: the Greptile skills, symlinked personally because Claude won't find them otherwise. Before `npm install`, check that the package exists, and pin versions (OWASP LLM03:2025 Supply Chain).
- Study only: `npx skills@latest add flaviocopes/fstack` — a tiny, well-designed skill pipeline (13 skills of about 150 lines each).
- ▸ ⚠️ Pitfalls
  - Pushing on in a slow, auto-compacted session. Ask it for a handoff report (state, what's verified, open problems, remaining steps, processes it started), close it, and start fresh with a prompt built from the report.
  - A bloated `CLAUDE.md`. It's sent with every message, so it costs tokens and makes Claude dumber.
  - Plans and decisions that live only in a chat. When the session ends, they're gone.
  - Stale rules after a model upgrade. Anthropic cut 80% of Claude Code's own system prompt for the newest models with no quality loss.
- ▸ 🎥 Learn more from these videos
  - [How AI agents & Claude skills work (Clearly Explained)](https://www.youtube.com/watch?v=S_oN3vlzpMw) — `CLAUDE.md` minimalism, building skills
  - [Do you really need Skills](https://www.youtube.com/watch?v=FsDYk0WqBt0) — skills vs MCP
  - [I stopped using plan mode.](https://www.youtube.com/watch?v=krhkmockjCM) — plans as files, cycle folders
  - [Give your AI agent a memory with 2 Markdown files](https://www.youtube.com/watch?v=LRzsOyLuPKQ)
  - [AI Second brain in 15 minutes with no extra subscriptions](https://www.youtube.com/watch?v=9gI9kQN3ops) — cross-project LLM wiki: ingest, query, lint, inbox
  - [FIXING Opus 5: PROOF that Prompt Engineering IS NOT DEAD](https://www.youtube.com/watch?v=S_QdQ1G4GlU) — rules that cut verbosity
  - [The 3 Levels of Harness Engineering](https://www.youtube.com/watch?v=z1EaBe9oIME) — `AGENTS.md` index, hooks
  - [Everything You Know About Skills IS OUTDATED](https://www.youtube.com/watch?v=e7TY56-yIvM) — skill-writing rules
  - [/handoff is my new favourite skill](https://www.youtube.com/watch?v=dtAJ2dOd3ko) — good handoffs, the "smart zone"
  - [You're Using AI Skills Wrong (I Was Too)](https://www.youtube.com/watch?v=TpYBwkhy9JY) — skills fix bad habits
  - [This loop + skill fixes AI slop](https://www.youtube.com/watch?v=2Wu2OvRLiJc) — source-code folder trick
  - [Claude Code Now Reads AGENTS.md (Developers Digest)](https://www.developersdigest.tech/blog/claude-code-agents-md-support) — the 4 loading modes, `@AGENTS.md` import vs symlink
  - [39 Essential Claude Code Tricks in Just 17 Minutes](https://www.youtube.com/watch?v=hdFfDdPXRVk) — code wins rule, "don't" wording
  - [STOP Wasting Claude Usage: Master Harness Engineering in 14 Mins](https://www.youtube.com/watch?v=jz9mcLTkeUc) — rare jobs as skills, Stop hook
  - [Give Me 14 Mins and I'll Save You Millions of Claude Tokens](https://www.youtube.com/watch?v=peZyP4UC88U) — skill + script, cache, compact
  - [Why Your AI Generates Crap Code - And How to Fix It](https://www.youtube.com/watch?v=jojMVmRZABw) — small `AGENTS.md`, nested files
