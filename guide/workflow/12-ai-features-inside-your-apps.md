# 🤖 **12 · AI features inside your apps**

> 🎯 **Goal:** AI features that can't bankrupt you or be abused. Before shipping, answer: *what can one user cost me this month? All users? What happens when a limit is hit?* If any answer is "unlimited", it's not ready.
- API keys only on the server. The app calls your backend, your backend calls the AI provider.
- Track AI cost per user from day one (PostHog LLM analytics).
- **Limits:** max input size · per-user rate limit (e.g. 100/day, 1,000/month) · per-user spend cap · a global monthly spend cap · a per-user kill switch. Let short bursts through, then slow down.
- Keep the system prompt short and send only the last 10 or so messages, not the whole chat history.
- Use the Vercel AI SDK (streaming, tools, retries) instead of writing it yourself.
- **An agent inside your app** (e.g. a support bot): Vercel's Eve describes the agent as files in one folder: `instructions.md` (who it is, what it knows, rules), typed `tools/` (e.g. the FAQ), optional skills, `schedules/` (cron) and `channels/` (HTTP, Slack). Start with just the instructions file and one tool (OrcDev; the video is sponsored by Vercel). The same limits and costs rules above apply.
- Use structured outputs (schemas), not regex on the AI's text.
- **Numbers come from code, not the model:** prices, scores, rankings and anything for a quote or invoice are computed in code (integer cents) from your own data; the model only writes the explanation, and the page shows the code's numbers. The feature still works when the model is down ([Flavio Copes](https://flaviocopes.com/dont-let-the-llm-do-the-math/)). Applies to quotes in the Client Operating System.
- Use several models: a cheap one for most calls, a stronger one for hard ones, and a cheap model as a router that picks.
- Prompt caching for the parts that don't change; batch jobs for work that isn't urgent; prompts in git like code.
- **The interface:** a prompt box that previews attachments and collapses pasted code; stream the answer with a placeholder where it will land; show the steps and sources it used; let people edit a selected part instead of regenerating everything; history they can search and delete; if the app remembers things, a panel where they can see and delete what it remembers.
- **When the AI can't help:** say what it can't do and why, what it can do instead, and where to go (links or chips). Run your 50 hardest prompts before and after launch.
- **Starter prompts from real data:** write them from your 20 most common real questions (search logs, support tickets) in the asker's own words. Show sources with a last-updated date, a skip button for animated answers, and a handoff to a person that carries the context.
- **Measure quality:** define what "good" means, collect examples, and for subjective quality use an AI judge you've checked against about 100 of your own good/bad labels.
- ▸ 🎥 Learn more from these videos
  - [So... Shipping AI Apps Is Hard](https://www.youtube.com/watch?v=IM43l7jQsyQ) — Raroque — cost and abuse checklist
  - [How I'm Rebuilding My App for the AI Era](https://www.youtube.com/watch?v=Et45hFGwSqQ) — API + MCP so agents can use your app
  - [How to Actually Build & Sell Software with AI as a Non-Techie](https://www.youtube.com/watch?v=l8ywUsEJ2XQ) — evals and AI judges
  - [The 7 UI Components to Design Like Unicorn AI Startups](https://www.youtube.com/watch?v=If7iCPDy2vk) — prompt box, history, memory, inline edits, visible steps
  - [I tried America.gov's new AI (4 lessons + ideas for designers)](https://www.youtube.com/watch?v=ndDhl1gszi8) — out-of-scope answers, starter prompts
Article on this page: *How to safely add paid AI features to a desktop app* (Flavio Copes) — the three layers of limits.
