# 🔨 **7 · Building with agents**

> 🎯 **Goal:** ship features fast without chaos or spaghetti.
**The rules**
- **One focused task per prompt.** Build vertical slices: one feature all the way through UI, backend and database.
- **One feature = one git worktree = one agent = one PR.** `claude --worktree feature-login`. Never build on main. Clean up worktrees after merging.
- Every prompt has: expected behavior, files involved, constraints, **how Claude should verify it**, and **why** (one line per task). With the reason, Claude handles edge cases you didn't list. Reasons that should last go into a file, because Claude doesn't remember between sessions.
- **Talk to it like a senior colleague:** *"What do you think? Is there a better way?"*
- **Ownership line for refactors:** add "You are the owner and long-term maintainer of this codebase; its design is up to you." Per Anthropic's prompting guide (seen via Simon Willison), it makes the model merge duplicated code far more often, but it costs more tokens and makes changes you didn't ask for, so leave it out of small fixes (Nate Herk; effect size not checked).
- **Failed 2–3 times?** /rewind or start a fresh session with a better prompt. Don't keep correcting.
- Ask Claude to explain important changes, so you learn the codebase while you build.
**Running several agents**
- 2–4 at a time is plenty. Too many if Claude is waiting on you more than 10–20% of the time.
- Fire a prompt, switch tab while it thinks, rotate.
- **Treat sessions as an inbox:** one session per task, close it when the task is merged or parked, aim for zero open. With many open, ask one session to list which are easiest to close and what each needs from you. Move anything not happening now to Backlog, so Doing stays honest.
- **Give the agent the problem, not your fix:** bring it in when you start thinking ("is there a simpler solution I'm missing?"), and hand it the screenshot plus what's wrong. If it fails, you know the problem needs your own thinking (Theo).
- **Write the whole path into the prompt** so the next time you look, it's ready: *"Build it, open a PR, start a preview I can try, then watch the review and fix the comments."* Make undo cheap too: if reverting a bad change takes more than about 15 seconds, fix that before letting agents run longer (Theo).
- **Don't tell an agent to "go faster":** it skips checks and quality drops. To speed up, remove a step on purpose (per one video, Cole Medin).
- **Boss/worker:** a strong model plans and writes a brief for each worker; workers on a cheaper model build in their own worktree; the boss reviews and merges. Cuts cost a lot.
- **Subagents for tasks, not roles:** researcher (cheap model, returns a short summary), no-context code reviewer, QA tester. Role-play agents ("PM", "designer") performed worse. Have subagents write results to files instead of dumping text back. Usually just give the job to one agent and let Claude decide when to split; a custom subagent is worth it only if it holds a checklist Claude can't see or restricts tools.
**Loops and /goal**
- Only with a **measurable finish line**: tests pass, Lighthouse 100, a screen recording of the flow working, Greptile 5/5.
- **Scheduled agents:** a measurable goal or stop condition, a memory file, and one manual run before you automate it. In CI use an API key with a spend limit: the docs reserve subscription login for individual use, and headless `--bare` needs `ANTHROPIC_API_KEY`.
- Great for: speeding up a slow site, fixing all type errors, QA passes.
- Not for building whole apps until you've shipped a few by hand. Without a finish line it produces slop and burns your limits.
- **Size a big goal with two questions:** can something score the result clearly, and how bad is a wrong result? Clear + cheap: go big. Fuzzy + cheap: throwaway spike. Clear + costly: only with tests and you watching. Fuzzy + costly (data model, new features): you decide. Give the agent the scorer (tests, spec, timing) before the goal.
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
  - Two agents in the same folder/branch. They overwrite each other's files.
  - Parallel tasks that touch the same files conflict at merge, even in separate worktrees. Run those one after another.
  - Worktrees still share the database and dev-server ports.
  - **Windows:** remove a worktree from the main repo folder, never from inside it. Windows locks a folder that's a program's working directory, so `git worktree remove` fails with "Permission denied".
  - **Close the session before merging or cleaning up** its worktree (end its `claude.exe` if needed). An open session locks the folder and can keep committing.
  - Parallel sessions need different dev-server ports (e.g. 4321, 4322).
  - Giant autonomous tasks: hard to review, easy to go off the rails from one wrong early assumption.
- ▸ 🎥 Learn more from these videos
  - [How I Run 6 Coding Agents at Once](https://www.youtube.com/watch?v=dDeoblrGRGM) — Raroque
  - [The 4-Step Agentic Engineering Workflow I Use to Ship Real Apps](https://www.youtube.com/watch?v=8rEAkEvhhcQ) — Ras Mic — must watch
  - [I have a software factory, it's just all skills](https://www.youtube.com/watch?v=blI10_91xgA)
  - [Boss + Worker Agents Cut My Claude Bill by 80%](https://www.youtube.com/watch?v=k5oiv4O5vzE) — Omar
  - [I ship more than you](https://www.youtube.com/watch?v=Ju81iK_5OD8) — loops done right
  - [Agentic Prompt Engineering with Claude Code](https://www.youtube.com/watch?v=luqKnexhpFs) — reusable prompt format
  - [How the Top 1% Use Claude Code Differently](https://www.youtube.com/watch?v=J9NQTYUP6k0) — /goal wording, short briefs
  - [I Told Claude to "Make it better" 100 Times](https://www.youtube.com/watch?v=DByAR5Su1Yw) — why loops without a finish line fail
  - [Your AI Prompts Should Feel a Little Delusional (Apparently)](https://www.youtube.com/watch?v=KNaiEGPfzhc) — sizing a big goal
  - [Watch My AI Software Factory Ship Your Ideas LIVE](https://www.youtube.com/watch?v=IsWEWB-Ownk) — Cole Medin: don't tell an agent to go faster
  - [39 Essential Claude Code Tricks in Just 17 Minutes](https://www.youtube.com/watch?v=hdFfDdPXRVk) — ownership line for refactors
  - [Claude Code Cuts Token Usage by 94% | Here's Why](https://www.youtube.com/watch?v=UvVVATGIm7k) — Ponytail on demand, audit first
