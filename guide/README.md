# Build with AI

The guide, one file per topic. Videos are in [`videos/`](../videos/), official sources in [sources.md](sources.md).

## Guide changelog

- [Guide changelog](changelog.md)
- [Changelog archive](changelog-archive.md)

## Ultimate workflow guide

- [About this part](workflow/README.md)
- [0 · The whole workflow on one page](workflow/00-the-whole-workflow-on-one-page.md)
- [1 · Setup & environment](workflow/01-setup-environment.md)
- [2 · Project memory & context](workflow/02-project-memory-context.md)
- [3 · Idea & validation](workflow/03-idea-validation.md)
- [4 · Planning & specs](workflow/04-planning-specs.md)
- [5 · Design & UI](workflow/05-design-ui.md)
- [6 · Architecture & your default stack](workflow/06-architecture-your-default-stack.md)
- [7 · Building with agents](workflow/07-building-with-agents.md)
- [8 · Testing & verification](workflow/08-testing-verification.md)
- [9 · Code review](workflow/09-code-review.md)
- [10 · Ship & deploy](workflow/10-ship-deploy.md)
- [11 · Launch & monitoring](workflow/11-launch-monitoring.md)
- [12 · AI features inside your apps](workflow/12-ai-features-inside-your-apps.md)
- [13 · Client website playbook](workflow/13-client-website-playbook.md)
- [14 · Models & cost](workflow/14-models-cost.md)
- [15 · Advanced: automation](workflow/15-advanced-automation.md)
- [16 · Where the creators disagree](workflow/16-where-the-creators-disagree.md)
- [17 · Templates & checklists](workflow/17-templates-checklists.md)
- [18 · Security, privacy & accessibility](workflow/18-security-privacy-accessibility.md)
- [19 · Marketing & traffic](workflow/19-marketing-traffic.md)

## Teaching path

- [About this part](teaching/README.md)
- [How to start a lesson](teaching/00-how-to-start-a-lesson.md)
- [The lesson method](teaching/01-the-lesson-method.md)
- [Progress tracker](teaching/02-progress-tracker.md)
- [Phase 0–1 · Foundations](teaching/03-phase-0-1-foundations.md)
- [Phase 2 · Project 1: your own website in Astro](teaching/04-phase-2-project-1-your-own-website-in-astro.md)
- [Phase 3 · Project 2: your Client Operating System (SaaS)](teaching/05-phase-3-project-2-your-client-operating-system-saa.md)
- [Phase 4 · Project 3: your own product](teaching/06-phase-4-project-3-your-own-product.md)
- [Learning log](teaching/08-learning-log.md)
- [Tutor prompts](teaching/09-tutor-prompts.md)

## Projects

- [Connectric website redesign](projects/00-connectric-website-redesign.md)
- [Owner dashboard](projects/01-owner-dashboard.md)
- [yt channels](resources/00-yt-channels.md)
- [Text](resources/01-text.md)
- [AI tools](resources/02-ai-tools.md)
- [Tools not used yet](resources/06-tools-not-used-yet.md)
- [Client OS starting prompt](resources/03-client-os-starting-prompt.md)
- [Design recipes](resources/design-recipes.md)
- [Prompt library](resources/04-prompts.md)
- [WordPress route: Rino's method](resources/05-wordpress-route.md)

## How this guide works

- **Scope:** building websites and web apps with AI, and web design itself. A video about one tool (Framer, Webflow, WordPress) still counts when its technique carries over: file the technique, not the tool.
- **Videos:** one file each in [`videos/`](../videos/); `status`: No transcript → New → On hold (reason in `note`) or Filed (guide updated + changelog row). A video is never deleted without asking the user; one with nothing to keep is On hold as a delete candidate. Every tool it names goes in [AI tools](resources/02-ai-tools.md) or [Tools not used yet](resources/06-tools-not-used-yet.md).
- **Articles:** [text](resources/01-text.md) → guides, one entry per article, newest at the top, in the format below.

### Article entry format

Every article gets this treatment, whoever adds it:

```markdown
  - ▸ [**Article title**](https://link-to-the-article)
    - Situation or question: **what the article says to do**, with its numbers and examples.
    - Another situation: **what to do**. Why, in a few words, if the article says why.
    - Not a fit for / before you ship: the article's own limits or checklist, if it has one.
```

- One bullet per situation, 4 to 10 bullets. No intro line, no "this article explains".
- The action is **bold**. Keep the article's concrete numbers, tool names and examples.
- Only what the article says: no own opinions, no guessing. A dead or unreadable link gets a note instead of a summary.
- If it changes a rule in the guide, also make the smallest edit in that toggle and add the link under its Learn more.
- Add a row at the top of the [changelog](changelog.md).
- **Workflows:** [text](resources/01-text.md) → workflows, one entry per workflow.
- **Skills:** [AI tools](resources/02-ai-tools.md) → AI Skills. Plugins, MCPs and connectors: AI tools → AI Plugins. Apps that run or wrap coding agents (T3 Code, Orca, bb, Herdr): AI tools → AI Harness.
- **Text sources** (blogs, newsletters, repos worth reading): [text](resources/01-text.md) → sources.
- **Official sources:** [sources.md](sources.md). Docs outrank YouTube.
- **Every guide edit** gets a row in the [changelog](changelog.md), **newest row at the top**.
- **Top lists** (toggles 1, 2, 5, 13 and 18) summarise their toggle. When a rule changes, update its top-list line in the same edit.
- **Who does what:** new videos and channels are filed in the yt_research Claude Code sessions. Articles can be filed there or in the Connectric project chat, always in the article entry format above, with a changelog row. In the Connectric project, "continue" means catch up: read the changelog rows added since the last session (older rows are in [changelog-archive.md](changelog-archive.md); read it only if the last session is older than the changelog), apply what changes Connectric, and list rows whose *Lessons affected* include a lesson marked done, as refreshers.
