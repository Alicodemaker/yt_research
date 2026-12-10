# 🔨 **7 · Building with agents**

> 🎯 **Goal:** ship features fast without chaos or spaghetti.
**The rules**
- **One focused task per prompt.** Build vertical slices: one feature all the way through UI, backend and database.
- **Order inside one slice** (Raroque): (1) UI with dummy data, nothing hooked up, so the agent only thinks about the screen; (2) from that UI, have it write the data model and SQL (read the SQL before you run it); (3) connect feature by feature ("load real meetings instead of dummy data, with loading and error states"); (4) polish and animations last, 2-3 changes per prompt. Fits the vertical-slice rule: the slice is built in this order.
- **Run the dev server as a Claude Code background task** ("run the server in the background"): the agent reads the live logs itself, so you stop pasting errors. Also ask it to double-check its work for edge cases when it finishes.
- **Research before a hard feature:** ask Claude Code to search the web and write a comparison plan to a markdown file, or run deep research in the Claude app and paste the result into Claude Code.
- **One feature = one git worktree = one agent = one PR.** `claude --worktree feature-login`. Never build on main. Clean up worktrees after merging.
- Every prompt has: expected behavior, files involved, constraints, **how Claude should verify it**, and **why** (one line per task). With the reason, Claude handles edge cases you didn't list. Reasons that should last go into a file, because Claude doesn't remember between sessions.
- **Talk to it like a senior colleague:** *"What do you think? Is there a better way?"*
- **Ownership line for refactors:** add "You are the owner and long-term maintainer of this codebase; its design is up to you." Per Anthropic's prompting guide (seen via Simon Willison), it makes the model merge duplicated code far more often, but it costs more tokens and makes changes you didn't ask for, so leave it out of small fixes (Nate Herk; effect size not checked).
- **Failed 2–3 times?** /rewind or start a fresh session with a better prompt. Don't keep correcting.
- **Commit often as your checkpoint:** commit each time you are happy with a change; if the next one goes wrong, discard it or revert the commit. Then review the diff like a pull request before accepting, even when the agent is usually right.
- **Give it the sibling codebase as read context:** when working on the front end, point Claude at the back end's folder (or add it as an extra directory) so it knows how the API works. Say whether it may edit there or only read.
- Ask Claude to explain important changes, so you learn the codebase while you build.
**Running several agents**
- 2–4 at a time is plenty. Too many if Claude is waiting on you more than 10–20% of the time.
- Fire a prompt, switch tab while it thinks, rotate.
- **Treat sessions as an inbox:** one session per task, close it when the task is merged or parked, aim for zero open. With many open, ask one session to list which are easiest to close and what each needs from you. Move anything not happening now to Backlog, so Doing stays honest.
- **Give the agent the problem, not your fix:** bring it in when you start thinking ("is there a simpler solution I'm missing?"), and hand it the screenshot plus what's wrong. If it fails, you know the problem needs your own thinking (Theo).
- **Start small, build up:** one huge first prompt that asked for everything gave a pile of errors (Chris, 48-hour MVP, about 100 prompts). Order that works: bare app with a home page, then auth, then the database with one table, then the first feature, checking each step. Claude read the vendor docs and handled Plaid well once the steps were small.
- **Write the whole path into the prompt** so the next time you look, it's ready: *"Build it, open a PR, start a preview I can try, then watch the review and fix the comments."* Make undo cheap too: if reverting a bad change takes more than about 15 seconds, fix that before letting agents run longer (Theo).
- **Don't tell an agent to "go faster":** it skips checks and quality drops. To speed up, remove a step on purpose (per one video, Cole Medin).
- **Boss/worker:** a strong model plans and writes a brief for each worker; workers on a cheaper model build in their own worktree; the boss reviews and merges. Cuts cost a lot.
- **Porting an existing app to another platform (native mobile):** pick the stack first. If you only need the second platform and the first app is native, write the second one native too (an iOS Swift app becomes Android Kotlin): code reuse barely matters when the agent rewrites the code, and React Native and Flutter lean on third-party packages for custom gestures and scroll views, while native supports them out of the box. Building one small version in each (about 3 days) is cheap and settles it; if you already chose React Native or Flutter, there is no reason to switch. Then, in this order: (1) dictate one big markdown checklist of every flow plus the details you care about and expect it to get wrong (widgets, a drag-and-drop animation, page swipes); (2) mock the target screens (Claude Design) and match the existing app one-to-one at first; (3) give a Codex agent the checklist and designs, an iOS simulator as the answer key and an Android emulator, and have it drive Claude Code through its CLI to write the code (the tool, the language and the effort level named in the prompt); (4) start it with `/goal` and let it run overnight. Why Codex drives and Claude builds: a different model is a better verifier than the builder, and he found Codex stronger at computer use (his own comparison, not checked here). Expect a working but incomplete app (here: attachments missing, drag and drop weak), then days of polish (Chris Raroque, Ellie for Android: about 15 hours unattended, about 4 days to a beta).
- **Subagents for tasks, not roles:** researcher (cheap model, returns a short summary), no-context code reviewer, QA tester. Role-play agents ("PM", "designer") performed worse. Have subagents write results to files instead of dumping text back. Usually just give the job to one agent and let Claude decide when to split; a custom subagent is worth it only if it holds a checklist Claude can't see or restricts tools.
  - **Skill or subagent? Three questions (Simon Scrapes, checked against Claude Code docs and Anthropic's research post):** use a subagent if the side task will flood your main session with searches, logs or big files you won't use again; if it needs different tools, permissions or a cheaper model (e.g. a read-only research worker on Haiku); or if it splits into parts that run in parallel. If all three answers are no, keep it in the main session, with a skill if it needs specific know-how. Stay in the main session too when the work needs back-and-forth with you, the steps share a lot of context (plan, build, test) or it is a quick change, because a subagent starts fresh. Cost: Anthropic reports agents use about 4x the tokens of a chat and multi-agent systems about 15x, so keep teams for jobs worth that. Combine them: keep the skill as the orchestrator and send the heavy step (e.g. image generation with big style references and scripts) to a subagent, either by listing the skill in the subagent's `skills` field (preloads it) or by setting `context: fork` in the skill (it runs in its own context). "Don't build agents, build skills" (Anthropic talk, Dec 2025) means don't build a new custom agent per job; a separate agent still fits something that runs inside your own product (Agent SDK).
**Loops and /goal**
- Only with a **measurable finish line**: tests pass, Lighthouse 100, a screen recording of the flow working, Greptile 5/5.
- **Scheduled agents:** a measurable goal or stop condition, a memory file, and one manual run before you automate it. In CI use an API key with a spend limit: the docs reserve subscription login for individual use, and headless `--bare` needs `ANTHROPIC_API_KEY`.
- Great for: speeding up a slow site, fixing all type errors, QA passes.
- **Where the model is poorly trained** (new platform APIs, Mac-native audio; Raroque): it hallucinated iOS-only APIs and went in circles, and even Context7 and pasted docs didn't teach it a brand-new design system, while the platform vendor's own AI did. Feed official docs, use the agent as a teacher for the concepts and ask it for alternatives when it's stuck (it suggested a lower-level layer that fixed a gesture bug the same agent couldn't solve for days). Complex work like this is hard to vibe code if you aren't technical. Rewriting an integration from docs (polling to webhooks) took about 30 minutes, and a new integration an afternoon, with docs fed in and the result tested by hand.
- Not for building whole apps until you've shipped a few by hand. Without a finish line it produces slop and burns your limits.
- **Size a big goal with two questions:** can something score the result clearly, and how bad is a wrong result? Clear + cheap: go big. Fuzzy + cheap: throwaway spike. Clear + costly: only with tests and you watching. Fuzzy + costly (data model, new features): you decide. Give the agent the scorer (tests, spec, timing) before the goal.
- **Verify section by section in a long run:** tell the agent to check and fix one screen or section at a time (home, then settings), each in its own small loop, then run one full pass at the end. A full re-verification after every tiny fix makes a long run take many times longer.
- **Write a /goal in 4 parts:** one end state · the proof Claude must *print* in the chat (the goal judge only sees the chat, not your files) · what must not change · a turn limit.
- ▸ 📋 Prompts to copy
  ```javascript
  Task: [one feature]. Expected behavior: [...]. Files likely involved: [...]. Don't change anything outside this scope.
  When done, verify it in Chrome on desktop and mobile, check the console for errors, and show me screenshots. Keep going until it works.
  ```
  ```javascript
  You are the boss. Plan these cards from docs/ROADMAP.md: [1], [2], [3]. For each, write a clear brief and hand it to a worker subagent on a cheaper model in its own worktree. Review each worker's result, send back fixes, merge when it passes, and give me a testing brief at the end.
  ```
  ```javascript
  /goal Use the browser to run a Lighthouse test on the homepage. Make it fast and accessible until all four scores are 100. Print the before and after scores in the chat. Don't change the design or the content. Stop after 15 turns.
  ```
  ```javascript
  Explain the change you just made like I'm learning [Next.js / Astro]: what each file does and why. Then ask me 3 questions to check I understood.
  ```
- ▸ ⚠️ Pitfalls
  - Leaving a script that generates committed files (e.g. processed images) in the scratchpad. The scratchpad gets wiped: commit it to `scripts/` with a `--check` mode that reproduces the committed output.
  - Two agents in the same folder or branch overwrite each other's files. This is why worktrees exist: one agent, one worktree.
  - Parallel tasks that touch the same files conflict at merge, even in separate worktrees. Run those one after another.
  - Worktrees still share the database and dev-server ports: give parallel sessions different ports (e.g. 4321, 4322).
  - **Windows:** remove a worktree from the main repo folder, never from inside it. Windows locks a folder that's a program's working directory, so `git worktree remove` fails with "Permission denied".
  - **Close the session before merging or cleaning up** its worktree (end its `claude.exe` if needed). An open session locks the folder and can keep committing.
  - Giant autonomous tasks: hard to review, easy to go off the rails from one wrong early assumption.
