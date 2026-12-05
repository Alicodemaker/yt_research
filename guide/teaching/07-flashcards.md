# 🃏 **Flashcards** (open a question, answer out loud, then check)

- ▸ What does WCAG 2.2.2 require, and what is our deliberate exception?
  Level A: anything that moves by itself for more than 5 s needs a pause control. House exception: a decorative logo marquee with no pause button, but it pauses on hover and keyboard focus and shows a static row under reduced motion.
- ▸ How long does the prompt cache last in Claude Code?
  1 hour on a subscription within included usage. 5 minutes with an API key, on usage credits, over the limit, and for subagents. So don't leave Fable sessions on usage credits idle.
- ▸ A 📚 Docs row still has an open ⚠️. Which Status does it get?
  Partly verified, never Verified. Verified only when every ⚠️ is closed (the AI Act Art. 50 row waits on Art. 113).
- ▸ What 4 sections does every plan have?
  What we're doing · steps · what we're NOT doing · how we'll verify (acceptance criteria).
- ▸ Why never build on main?
  Parallel agents would edit the same files. One feature = one worktree = one agent = one PR.
- ▸ What does "a finish line Claude can check" mean? Give 3 examples.
  Something the agent can test itself: tests pass, Lighthouse 100, a screenshot matching the mockup, a recording of the flow working, Greptile 5/5.
- ▸ When should you start a fresh session?
  At about 50% of a 200k window (by ~120k tokens on 1M windows; house rule, not an official figure), when switching tasks, or after correcting Claude 2–3 times. Write a handoff first: why, what's next, which files.
- ▸ What belongs in `CLAUDE.md` vs a skill vs docs?
  `CLAUDE.md`: what Claude can't see in the code and needs every session. Skills: step-by-step workflows. Docs: everything else, linked from `brain.md`.
- ▸ Why prefer a CLI over an MCP?
  MCP tool definitions load on demand by default (tool search); check the real cost with /context. A CLI still needs no server, is scriptable, and models know CLIs well.
- ▸ What is greploop?
  Claude fixes Greptile's review comments, pushes and re-reviews until 5/5 with zero unresolved comments.
- ▸ What should every bug-fix PR contain?
  Evidence the bug was reproduced, the cause, and before/after proof the fix works.
- ▸ What must the browser never do?
  Talk to the database directly or hold secrets. Browser → server → database.
- ▸ Where are limits, permissions and paid-plan checks enforced?
  On the server, in code. Never in prompts or the frontend.
- ▸ Design-system loop in order?
  Inspiration → design system from a screenshot → landing page → iterate the page → sync back → variants → freeze → build.
- ▸ Which 4 states should every screen show in the mockup?
  Empty, loading, full, error.
- ▸ What's the north-star metric after launch?
  Week-1 retention.
- ▸ Name the limits every AI feature needs.
  Max input size, per-user rate limit, per-user spend cap, global spend cap, kill switch.
- ▸ When is /goal or a loop a good idea?
  Only with a measurable finish line, and after you've shipped things by hand.
- ▸ Subagents for tasks or roles?
  Tasks (researcher, no-context reviewer, QA). Role-play agents performed worse.
- ▸ What's the boss/worker pattern?
  A strong model plans, briefs and reviews; cheaper models build in their own worktrees; the boss merges.
- ▸ Claude failed the same thing 2–3 times. Now what?
  /rewind or a fresh session with a better prompt. Don't keep correcting.
- ▸ The killer-demo rule?
  A stranger understands and wants it in under 10 seconds, without explanation.
- ▸ Why can't you use Vercel Hobby for client work?
  It's for non-commercial use only. Use Vercel Pro or Cloudflare.
- ▸ How do you build a good skill?
  Do the task by hand with Claude until it works → "review what you did and create a skill" → after failures, "update the skill so this doesn't happen again".
- ▸ What actually makes learning stick?
  Producing: doing it without help, quizzes, explaining it back. Not rereading or watching.
- ▸ Why is `Read` safe to allow, but `.env` still needs a deny rule?
  Reading changes nothing on disk, but it puts the file's contents into Claude's context. Deny keeps secrets out completely.
- ▸ Where does a real API key live in dev vs. production on Cloudflare?
  Dev: `.dev.vars` (git-ignored and denied). Production: Cloudflare dashboard → Variables and Secrets. In git: only `.dev.vars.example` with the names.
- ▸ Plan mode vs. auto mode?
  Plan decides *what* to build (Claude can't edit). Auto decides *who approves* actions while building. Plan first, then auto: users reject 39% of plans but only 3% of single actions.
- ▸ Why did `.dev.vars` need its own deny rule when `.env*` was already blocked?
  Deny rules match exact file name patterns. Every new tool's secrets file has to be named.
- ▸ Why keep `CLAUDE.md` / `AGENTS.md` short?
  They're sent with every message: they cost tokens, and a full context makes Claude follow rules worse. Big things go in docs, read when needed.
- ▸ `AGENTS.md` vs `CLAUDE.md`?
  `AGENTS.md` = shared rules for any AI tool. `CLAUDE.md` = `@AGENTS.md` + Claude-only lines. Use the `@` import, not a symlink (breaks on Windows).
- ▸ Claude wrote "ApS" and "CMS out of scope" into the docs on its own. What's the pattern, and the fix?
  It fills gaps with plausible facts and decisions. Facts need a source; review memory files, and treat contradictions between files as the clue.
- ▸ What does the padlock 🔒 prove, and what doesn't it?
  Identity (really [connectric.dk](http://connectric.dk/)) and encryption. Not that the request is legit: bots get the padlock too.
- ▸ Why does the server verify the Turnstile token with a secret key?
  Browser data is only a claim. Only your server and Turnstile share the secret, so only the server can confirm the token is real, recent and unused.
- ▸ An Astro env var starts with `PUBLIC_`. What does that mean?
  It ships to the browser, so anyone can read it. Secrets go in the Pages Function's `env`; prove it in the Network tab.
- ▸ All Node tests pass, but the deployed Worker fails with "Illegal invocation". What happened and what's the lesson?
  A detached `fetch` (e.g. `cfg.fetchFn(...)`) loses its `this` in workerd. Fix with `fetch.bind(globalThis)`. Lesson: test server code in the real runtime, not just Node.
- ▸ Build variables vs runtime Secrets on Cloudflare Workers?
  Build variables only exist while the site builds. Runtime Secrets (type Secret) are what the Worker reads per request. API keys always go in Secrets.
- ▸ Why save the lead to D1 before sending the email?
  If the email fails, the lead still exists and can be resent. Never lose a customer because a third-party service was down.
- ▸ Why does `git branch -d` refuse after a squash merge, and is `-D` safe?
  A squash merge copies the changes into one new commit on main, so git can't see the branch's own commits there. Once the PR is merged, `-D` loses nothing.
- ▸ Why apply a database migration before merging code that writes the new column?
  The form saves every lead to D1 first. If the column doesn't exist yet, the save fails and the lead is lost.
- ▸ Tag vs chip vs badge?
  A tag labels something and isn't clickable (town, service, year). A chip is an interactive filter or choice. A badge shows status or trust (e.g. the authorisation badge).
- ▸ Why isn't a Pages CMS email login enough for the client's independence?
  Email collaborators can only edit content and media. Managing editors and the CMS setup needs a GitHub user with repo access, so the client must own the GitHub org.
- ▸ An ask rule and an allow rule match the same call. Which wins?
  Ask, in every settings scope. To allow some cases, remove the broad ask rule and let a hook ask for everything else.
- ▸ Where did 33 of 84 Greptile credits go?
  Auto-review on every push plus greploop asking again for the same commit, and reviews of log-only commits. Fix: autoReview off (repo config + dashboard Never), trigger by hand, max 2 rounds, no log commits during a review loop.
- ▸ Why can lazy-loaded logos in a CSS marquee stay blank until you touch the screen?
  They only enter the view by moving (transform), never by scrolling, so the browser never re-checks them. Fix: swap in the real image source with a small script, or load them right away at low priority.
- ▸ How do you compare LCP fairly between main and a branch?
  Clean builds of both, runs interleaved in the same sitting, compare medians. Results drift about 0.1 s between sittings.
- ▸ Where does a script that generates committed files belong?
  In `scripts/`, with a `--check` mode that reproduces the committed output. The scratchpad gets wiped.
- ▸ A client saves a project in Pages CMS. What happens to a frontmatter key that `.pages.yml` doesn't describe?
  Pages CMS removes it (`settings.content.merge` is off by default). Keep such keys in hidden or readonly fields, or in a file the client never edits, and add a test that fails on stray keys.
- ▸ How do you prove a new test actually protects something?
  Break the fix on purpose, run the test, check it fails, then restore. Clear stale caches first (Astro's content cache, an old `dist/`), or a broken build can look green.
- ▸ A CMS dropdown opens the keyboard on the client's phone. What do you do?
  Use switches or tick boxes instead, and test every client form on a real phone before it ships.
