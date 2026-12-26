# 🔬 **8 · Testing & verification**

> 🎯 **Goal:** proof, not promises. Agents confidently say "done" even when they're not, so verification is built into every task.
**Every task**
- Claude checks its own work in the real browser (`claude --chrome`): clicks the flow, screenshots desktop + mobile, reads the console.
- **Don't accept "tested on mobile" or "reviewed all files" as claims:** ask for screenshots at 320–375 px (menu button fully on screen) and for the list of files actually read. "I didn't re-read everything" means not done.
- **Pull the plug:** go offline (or switch the backend off) and tap through every screen. Every spot with no reaction or a confusing one is a message you still have to write; each error should say what went wrong, why, and what the user can do (a bare "login failed" gave no way to fix a paused backend).
- **Break the UI on purpose:** have Claude try weird input in every form (very long unbroken email, long names, right-to-left text, empty) and show screenshots.
- **Also junk the server:** send malformed and oversized input straight to the endpoints, not only through the form (fuzz testing).
- **Design QA pass:** screenshot key pages on desktop, tablet and mobile in light and dark, have Claude score them against your design principles and list only the top 3 systemic problems. Fix, re-run; mark accepted ones as deliberate.
- Claude runs typecheck, lint and tests, and reports exactly what **passed, failed or wasn't run**. Fast checks inside the loop (typecheck and lint after each edit, about a second); the full test suite before calling it done.
- Proof includes the Network tab: no API key or secret visible in any request or the page source.
- **Let the agent sign in.** An agent can't click "Sign in with Google". Give the dev or preview build an email-and-password login (or a test login) so it can register, log in, test end to end and attach screenshots to the PR. Decide before launch whether that login stays (the video left it on) (Leon van Zyl).
- PRs include proof: before/after screenshots or a short recording (put it in `AGENTS.md` so the agent adds a screenshot to every design PR itself; the PR then doubles as a visual history if you need to roll back). For non-visual work, numbers (e.g. "page load 850 ms → 60 ms"). Measured numbers beat screenshots.
- **Test in the real runtime.** Node tests passed while the Worker failed with "Illegal invocation" (a detached `fetch`). Run server code in workerd (`wrangler dev` or a preview) and check the logs/traces before calling it done.
- **Mobile apps: test on a real phone before you call it done.** Simulators and emulators miss haptics and animation choppiness (e.g. a modal opening), and the agent does not catch those either. Use the simulator of the original platform as the answer key when porting an app, and the real device for feel.
**Bugs**
1. Reproduce first and show evidence (this also catches "bugs" that are user error).
2. Explain the cause.
3. Fix.
4. Prove the fix with a before/after.
5. Keep the reproduction as a regression test (for logic: write the failing test first, then fix). Check the test can actually fail.
**Tests**
- **Default to a lean test suite:** a fast unit test for each feature's logic (for important logic, write the test first) and end-to-end browser tests only for the core flows (sign-in, checkout, the main form). Say this in the first prompt, or the agent writes a huge suite and every deploy waits 15–20 minutes for it (Leon van Zyl). Add a test when a bug gets through, not in advance.
- **Checks for long runs** (Lydia Hallie, Anthropic): the same prompt can move auth to a new API but leave the old one, or log everyone out, and all look reasonable. Define "done" as pass/fail checks (tests, build, screenshot), ask the agent to split the work into tasks that each have their own test and to show the real output. For checks that must run, use hooks: lint on every edit, the tests for the touched area when a task is marked done, the full suite before the session ends. Review the checks instead of the whole diff.
- Check the tests test the *requirements*, not just repeat the implementation.
- **Three documented test commands** (in `AGENTS.md`): one test file, one feature area, and the checks required before done. The agent reports exactly which files or patterns it ran; "tests passed" alone means nothing.
- **Test at the boundary that can be wrong:** a query bug needs the real query against a test database, not a mock that returns what you expected. Failures should say what broke (compare the actual list, not true/false). No silent retries for flaky tests: find the cause or mark it uncertain ([Flavio Copes](https://flaviocopes.com/fast-tests-for-agents/)). → tool: AI tools → Testcontainers.
- **AI features and prompts:** keep a set of examples with known answers and re-run all of them after each prompt change, changing one thing at a time, so you see which change helped or broke something.
- **Prove each new test can fail:** break the fix on purpose, run the test, see it fail, then restore it. Clear stale caches first (Astro's content cache, an old `dist/`), or a broken build can look green. Data types matter too: in YAML, `year: 2023` is a number and `year: "2023"` is text.
- Test a module through its small public interface, not one test per line, so the inside can change without rewriting the tests.
- **Property tests for rules that must always hold** (money, stock, permissions): state the rule ("a balance never goes below zero") and let the computer try many random inputs; a failure comes back as a small example. Ask Claude for "property tests" (in JavaScript/TypeScript, [fast-check](https://fast-check.dev/docs/introduction/)). Random inputs can still miss a bug.
- **Turn review comments into checks:** when you write the same review comment twice, make the mistake impossible instead. A type rule (no `any`), a lint rule or a test beats a line in `CLAUDE.md`; choose the deterministic check whenever you can. Theo's order (crediting Lauren Tan): first change the code so the mistake is hard to make, then a lint or type rule, and only then `CLAUDE.md`, `REVIEW.md` or a skill. A strict lint config does this for common AI slop (useless comments, `any` types): the error names the file and line, so the agent fixes it before it can finish. Order of the "clean the slop" skills (Useful AI Skills That'll Clean Your Slop): Oxlint config as the permanent gate, deslop and thermo-nuclear review after the agent finishes (each in a different conversation than the one that wrote the code), create-verification-skill once per project, and for UI Impeccable → better-interface → Emil's animation skills (all in AI Skills). One creator's pick is Cloudflare's Oxlint config (`cloudflare/oxlint-config`; repo and install steps checked, see AI tools in the Resources). Add it at the start of every JS/TS project.
- **Errors must fail loud** (Code Head): agents "fix" a failing API call by returning mock data or a safe fallback, and the task looks green. Turn on ESLint's `no-empty` rule (an empty `catch` fails unless it holds a comment, [ESLint docs](https://eslint.org/docs/latest/rules/no-empty)), make every `catch` log or rethrow, and before merging search the diff for `mock` and `fallback` and ask "is any of this data fake?" Give each TODO a ticket number or date.
- **Stricter TypeScript on top of `strict: true`** (Kyle, Web Dev Simplified): the compiler is a free check. Worth adding: `noUncheckedIndexedAccess`, `noFallthroughCasesInSwitch`, `noUnusedLocals`, `noUnusedParameters`, `allowUnreachableCode: false`, `allowUnusedLabels: false`, `noUncheckedSideEffectImports` (already on from TypeScript 6.0). Optional: `noPropertyAccessFromIndexSignature`, `erasableSyntaxOnly` (no enums, so Node can run the files directly), `exactOptionalPropertyTypes`. End every `switch` over a fixed set of values with `default: value satisfies never` (and throw), so a new value breaks the build until it's handled. `satisfies` also type-checks a config object without widening its type.
- **"Done, all tests pass" that isn't true:** run a create-verification skill once (Lauren Tan's, per one creator; not checked here). It writes a second skill for your app: how to start it, how to use it like a real user, and what proof to save. Later tasks use that skill instead of the agent's say-so. Run slop-cleanup or review skills in a different conversation from the one that wrote the code.
- **Fake the outside services so the agent can test itself** (Elie Steinbock): when an integration needs a real login (Google sign-in with two-factor), have the agent build or use a local stand-in for that service and test against it. He names [emulate.dev](https://emulate.dev/) for this (Vercel; `npx emulate` runs local stand-ins for Stripe, GitHub, Google, Slack, Resend, AWS and more, with no keys or network; not tested).
**Regular audits**
- **Dead and copied code (JS/TS):** [Fallow](https://github.com/fallow-rs/fallow) (free MIT command-line tool, no AI) lists unused files and exports, duplicated code and over-complex functions. Order (Kyle, Web Dev Simplified): `npx fallow` → add a config that ignores tests, generated files and data → have the agent build the feature, then run `npx fallow audit` (only what the branch added) and fix it → run the same audit on every PR in CI. Preview auto-fixes with `npx fallow fix --dry-run` first.
- Performance + SEO: Lighthouse /goal to 100, plus Addy Osmani's web-quality-skills (`npx skills add addyosmani/web-quality-skills`: performance, Core Web Vitals, SEO, best practices).
- UX + accessibility: Vercel's web-design-guidelines skill reviews focus states, labels, keyboard use and forms; ask Claude to mark each issue on the page itself. Impeccable: on a frozen design only the scan (`npx impeccable detect`), fixing findings by hand; its `/audit` and `/quieter` only on new designs, tested against plain Claude first (toggle 2). Check WCAG 2.4.11 (Focus Not Obscured): a sticky header must never cover the focused element (`scroll-padding-top`).
- Security: OWASP Top 10 review + dependency audit, especially for anything with logins or money. Repeat before every launch.
- **shadcn apps (React):** shadscan (OrcDev's, free, no AI) scores a project against 59 fixed shadcn rules (config, theme provider, favicon, dark-mode shortcut…), writes a fix prompt for the agent and runs in GitHub Actions. It audits React shadcn components; the site (v0.18.0, read 2026-12-04) lists Next.js, Vite, TanStack Start, Laravel, Astro and React Router, so in Astro it only helps where shadcn React components are used (not Connectric). Run: `npx @shadscan/cli` ([shadscan.com](https://www.shadscan.com/)).
- **Security as a gate, not a prompt:** a script (`npm audit`, Semgrep or CodeQL in GitHub Actions) runs on every PR; Claude fixes everything red and re-runs it, and the PR is only ready when it's green. Add a secret scanner before commits.
- **Make it try to break in instead of asking "is it secure?"** Launch three subagents logged in as user A, user B and an admin. User A tries to read user B's data and reach admin pages. Each hole needs proof; fix them all, then re-run (Nate Herk).
- **Deep security audit with Cloudflare's skill** (Cloudflare; walkthrough by the video's creator): see AI Skills → security-audit. Ideas worth copying into any audit prompt: a finding counts only with a source trace and a result someone observed; a hunch goes to "needs validation", not "critical" (open that list first); a fresh agent that never saw the hunt tries to disprove each finding; never treat one clean run as a clean codebase, run it twice on the part that worries you. It only runs the target's code inside an OS sandbox and refuses without one. It never edits your code: review its suggested fixes as feature changes too. Use it as an occasional sweep (hours, real cost), not on every PR; keep `npm audit` for dependencies, its sandbox has no network.
- **"Make no mistakes" does not make Claude verify** (Nate Herk's 100-round experiment on a small gym-tracker app, one creator, Opus, not repeated here): with that line plus "add one feature, confirm it works, list problems" the app kept growing, Claude found old bugs and wrote them down but never fixed them (it read "one feature per round" as "touch nothing else"), tested only to confirm, not to break, and later reports said "no problems" while a separate checker found bugs, including a delete + undo that was lost after switching units. Prompt for the verification instead: ask it to try to break what it built, fix the known bugs before adding anything, re-test the existing features the change touches (units, settings, undo), and prove it. Warning sign: the claim is bigger than the test (it tested one new feature and says the whole app is clean; "no console errors" does not mean no bugs). For important work, have a second Claude only test the app like a user and report, without changing code.
- **Your QA walk:** after a batch of work, Claude writes a step-by-step QA plan; you walk it and log every defect as its own task for an agent to fix while you keep testing.
- Full-app QA: Claude writes a test plan for every page and feature, runs it, and reports.
- **Find the hidden states.** Prompt: "Find all the implicit state machines in my app (loading, halfway through checkout, error, signed out), then improve them for users, developers and agents without breaking anything." Bugs hide in modes nobody planned (Nate Herk; the "over a million views" claim not checked).
**You still**
- Try every feature in the preview when you can; the agent's browser check is part of the merge gate (toggle 9).
- **Watch five real people use it:** hand your phone or laptop to someone who has never seen the app, say nothing, don't ask them to explain (they will say it's great), and note where they hesitate or get stuck. Fix, then run it again with new people. You know too much about your own product to see these problems yourself. Before designing, write down the one number you want to move and test two versions against it instead of voting. (Brutally Honest Advice About App Design in 18 Minutes)
- Use the product for real. Real use finds edge cases tests miss.
- **Reproduce before you fix:** prove the bug exists (a failing sample, a screenshot, a number), fix the cause, then run the same check again to prove it's gone.
- **Comparing speed (Lighthouse):** clean builds of main and the branch, runs interleaved in the same sitting, compare medians. Numbers drift about 0.1 s between sittings, so isolate variants before chasing a small difference.
**Definition of done**
- [ ] Acceptance criteria from the plan are met
- [ ] Typecheck, lint and tests pass (and the tests are meaningful)
- [ ] Checked in the browser on desktop + mobile, no console errors
- [ ] Empty, loading and error states work
- [ ] Security implications considered
- [ ] Reviewed: the merge gate in toggle 9 (hands-off build and merge) passed; comments resolved
- [ ] I tested it myself
- [ ] `project-log.md` and docs updated
- ▸ 📋 Prompts to copy
  ```javascript
  /diagnosing-bugs [What you did, what you expected, what happened.] First reproduce this bug and show me evidence (screenshot or recording). Then explain the cause, fix it, and prove the fix with a before/after.
  ```
  ```javascript
  Create a testing plan that covers every page and every feature of this app. Run it in the browser, record what passes and fails, then we fix the failures one by one.
  ```
  Only the changes on this branch (built into Claude Code):
  ```javascript
  /security-review
  ```
  The whole app:
  ```javascript
  Review this app for security issues against the OWASP Top 10, including a dependency audit. For each finding, show proof it's real before fixing anything.
  ```
- ▸ 📖 Learn more (docs and articles)
  - [web-quality-skills (Addy Osmani, GitHub)](https://github.com/addyosmani/web-quality-skills) — Lighthouse + Core Web Vitals audit skills
