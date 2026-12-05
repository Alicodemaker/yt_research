# 🛰️ **15 · Advanced: automation** (after you've shipped 2–3 projects)

> 🔒 **Goal:** agents that work while you don't. Only after the basics are solid: "you can't scale something you don't understand."
- **Cloud agents:** assign a ticket → a cloud agent reproduces, fixes and records a video → opens a PR → greploop. You wake up to PRs with proof.
- **Scheduled tasks:** a daily security scan and crash triage that open PRs and message you. Rules for scheduled agents: toggle 7.
- **Your own software factory:** `AGENTS.md` + a chain of skills (isolate → build → prove → ship) that you reuse on every project.
- **Triage feeds:** a script drops new items (competitor price changes, mentions, reviews) into a queue; an agent closes the noise and surfaces only what needs your decision.
- **Self-improving loop** (e.g. a client's social posts): log the results after 24 hours and 7 days, review weekly in a lessons file, and update the skill from it. To post from code, Social SDK publishes one post to X, Threads, Instagram, LinkedIn and others (OrcDev cross-posts every X post this way; watch, not tested).
- **Hooks:** scripts that force steps instead of hoping Claude remembers (e.g. a Stop hook that blocks finishing until tests ran or the changelog is updated). Any rule you'd write in ALL CAPS belongs here.
- **Post-merge QA agent:** every merged PR gets tested in a browser with screenshots, and problems come back as a fix PR. A scheduled design-drift check compares pages to the design system and opens issues.
- **Agent teams** for deep audits, with two "devil's advocate" agents debating findings.
- **Sandboxes** (e.g. Sandcastle) for agents running unattended.
- **Hand agents a responsibility, not a task:** one row per responsibility: goal, scope and what it may not do, how often it runs, the number that shows it works, when to ask you and where (urgent only by text, the rest in the normal chat), an end date, a status (proposed, active, paused) so you can pause it. Start with 1–2 and add about 2 a week up to 10–12; make the agent confirm things like document access in a logged-out browser. To find gaps, ask the agent: "what are you keeping an eye on for me? When do you check and when will I hear from you? Flag anything we discussed but never set up."
- **Two numbers for an automated pipeline** (Cole Medin): time from ticket to PR, and how often you reject the result when you review it. Slow → it loops between build and review too often; bad results → make the review skill stricter. In his experience the usual problem is slowness, not bad code.
- **One record per task, not per session:** each task (e.g. its GitHub issue) holds the decisions, your answers and the review rounds, and every fresh session reads it first. A crash or rate limit then only restarts that step (Cole Medin: the change that made his pipeline reliable).
- **Builder + reviewer agent:** one agent builds, a second reviews against a written review skill and sends fixes back; you finish the last part. Only once you have a design system, references and a saved skill.
- **What an agent may do alone** ([Flavio Copes](https://flaviocopes.com/agents-unattended/)): run the tests and build and report; read logs and explain an incident without changing anything; scan for leaks; answer questions about code; mechanical changes across independent files; a cloud agent that opens a PR you merge yourself. **Never alone:** push to main or rewrite history; delete files, branches or data; change things outside the repo; spend money; email real people; touch a production database or server; read or rotate secrets; use force flags or full-access modes to skip prompts; run agents with no end. (See the PocketOS and TV4 articles under *Text → guides*.)
- **Tuned system prompt** (`claude --append-system-prompt`) with scope rules and short aliases.
- ▸ 🎥 Learn more from these videos
  - [Trust me, you're sleeping on Cloud Agents](https://www.youtube.com/watch?v=G1VRGryuAII)
  - [I have a software factory, it's just all skills](https://www.youtube.com/watch?v=blI10_91xgA)
  - [My Super Simple Software Factory (For Agentic Engineers)](https://www.youtube.com/watch?v=haUfb1ievTE)
  - [Agentic Engineering Operating Level](https://www.youtube.com/watch?v=rPWCYB62wvI) — when to automate vs stay hands-on
  - [CLAUDE CODE FULL COURSE 4 HOURS](https://www.youtube.com/watch?v=QoQBzR1NIqI) — reference: subagents, agent teams, worktrees
  - [How I Use Claude Code to QA Every Pull Request](https://www.youtube.com/watch?v=-ByhhmeKG_A) — automated QA agent
  - [How Smart People Use AI in 2027 (9 Insane Use Cases)](https://www.youtube.com/watch?v=bkPkPmwCaU0) — responsibilities, not tasks
  - [How to Give ChatGPT Dots Real Jobs (Steal My Setup)](https://www.youtube.com/watch?v=djB-2L5STiA) — the ROCKETS responsibility template (responsibility, operations, cadence, key result, engagement, term, status)
  - [She Designs Real Apps With AI (No Coding Required)](https://www.youtube.com/watch?v=3iFwjyyVNCA) — builder plus reviewer agent
  - [I don't use my macbook anymore](https://www.youtube.com/watch?v=a1Vfvx9RIqE)
  - [Watch My AI Software Factory Ship Your Ideas LIVE](https://www.youtube.com/watch?v=IsWEWB-Ownk) — Cole Medin, 2.5 h livestream (lessons in the second half): two pipeline numbers, one record per task
