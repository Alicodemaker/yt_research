# 🗺️ **0 · The whole workflow on one page** (start here)

> 🎯 **The idea in one line:** you decide *what* to build and approve the result. Claude builds small pieces, checks its own work and proves it. A second reviewer catches what Claude missed.
**The loop**
```mermaid
flowchart TD
A["💡 Idea"] --> B["✅ Validate<br>killer demo + waitlist"]
B --> C["📝 Plan<br>interview me, write spec files"]
C --> D["🎨 Design<br>design system, HTML mockup"]
D --> E["🔨 Build<br>1 feature = 1 worktree = 1 PR"]
E --> F["🔬 Verify<br>agent tests itself + shows proof"]
F --> G["🔍 Review<br>subagent, checks and Greptile, then the merge gate"]
G --> H["🚀 Ship<br>merge, auto-deploy"]
H --> I["📈 Monitor<br>analytics, errors, feedback"]
I --> E
```
**10 rules almost every creator agrees on**
1. **Plan in files, not in chat.** Anything that matters lives in the repo (spec, plan, log), so any fresh session can pick it up.
2. **Design system before pages.** Without one, every AI-built app looks the same.
3. **One feature = one git worktree = one agent = one PR.** Never build on main.
4. **Give every task a finish line Claude can check itself:** a passing test, a screenshot that matches, a Lighthouse score, a screen recording.
5. **Never accept "done" without evidence.** "Done" is where your checking starts.
6. **A second reviewer checks every PR:** Greptile, a fresh session or another model.
7. **Keep context lean:** a short `CLAUDE.md`, knowledge in skills and docs, a new session at about 50% context (house rule, see toggle 2).
8. **Do it by hand 2–3 times, then turn it into a skill.**
9. **Money, data and permissions are enforced in server code**, never in prompts or the frontend.
10. **A strong model plans and reviews, cheaper models do the bulk work.**
**Can't remember the skill names?** You don't have to. Put the "Skills" block from the starter `CLAUDE.md` (toggle 17) in every project and Claude picks the skill itself. The prompts in this guide already start with the right `/skill-name`; they need the skills installed in the project (commands in toggle 2). Or start with one word: `/fstack [what you want]` picks the right fstack skill for you.
**Your daily loop (cheat sheet)**
1. Pick the next card from `docs/ROADMAP.md`.
2. Start a fresh worktree: `claude --worktree <feature-name>`.
3. Plan: let Claude interview you, write the plan with a "not doing" and a "how we verify" section (`/fstack-plan`; vague small task first `/fstack-nail`, big feature first `/grill-with-docs`).
4. UI work? Ask for a throwaway HTML mockup first, showing every state.
5. Build in small steps (`/fstack-build`).
6. Claude verifies in Chrome (desktop + mobile) and shows you screenshots.
7. A fresh review subagent checks the diff (`/fstack-check`) → open the PR. Code PR? Greptile, max 2 rounds to 5/5. Merge only when the gate passes (toggle 9, hands-off build and merge).
8. The orchestrator merges when the gate passes; you look at the proof, try the preview when you can, and answer one-way-door questions.
9. Auto-deploy runs. Claude appends to `docs/project-log.md`.
> 💡 The models and tools change every 2–3 months (in these videos Claude Code, Codex and Cursor all took turns being “the best”). **The loops above are what lasts.** When a new model comes out, keep the loops and re-test the tools.
