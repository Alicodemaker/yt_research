<!-- Notion page "Build with AI", last edited 2026-12-04T22:02:00.000Z. Made by tools/guide_snapshot.py; don't edit by hand. -->
# Build with AI

- ▸ Readme
  > 🤖 **How this page works** (for you and for Claude)
    - **Scope:** building websites and web apps with AI, *and* web design itself. A video about one tool (Framer, Webflow, WordPress, Elementor) still counts when its technique carries over, e.g. shaders for a wow factor. File the technique, not the tool.
    - **Videos:** one row each in 🎬 YT videos (inside *yt vids*). Status: No transcript → New → On hold (read, not used yet; the reason is in Note) → Filed (guide updated + changelog row). Remove: read, nothing to keep; Claude never deletes rows, you delete Remove rows yourself.
    - **Articles:** *text → guides*, one toggle per article with a bullet list (situation → what to do).
    - **Workflows:** *Text → workflows*, one toggle per workflow.
    - **Skills:** *AI tools → AI Skills*. Plugins, MCPs and connectors: *AI tools → AI Plugins*. Apps that run or wrap coding agents (T3 Code, Orca, bb, Herdr): *AI tools → AI Harness*.
    - **Text sources** (blogs, newsletters, repos worth reading): *Text → sources*.
    - **Official sources:** 📚 docs (inside *text*). Docs outrank YouTube.
    - **Every guide edit** gets a row in the guide changelog, **newest row at the top**.
    - **Top lists** (toggles 1, 2, 5, 13 and 18) summarise their toggle. When a rule changes, update its top-list line in the same edit.
    - **Who does what:** new videos, articles and channels are filed in the yt_research Claude Code session. In the Connectric project, "continue" means catch up: read the changelog rows added since the last session, apply what changes Connectric, and list rows whose *Lessons affected* include a lesson marked done, as refreshers.

#### 📝 Guide changelog
**Rule:** every guide edit (toggle text, flashcards, learning log, Docs rules) gets its changelog row in the same step, before the step is reported done. Videos are set to Filed only after that row exists. New rows go at the top of the table (newest first).
| Date | What came in | Guide changes | Lessons affected |
| --- | --- | --- | --- |
| 2026-12-04 | Re-read at your request: Claude Code Made Me Less Productive (W03_VhsqWDI), was Remove | Toggle 3: Pitfalls — new prototype feels like work; Learn more | None |
| 2026-12-04 | 2 On hold videos re-read at your request: Vite+ (J37YeB63LVI), Testcontainers (sFD1hJiiNCc). Not checked (left out): Vite+ speed claims, its maturity beyond the GitHub page, [testcontainers.com](http://testcontainers.com/) details, the "50% more reliable" figure (the creator says he made it up), the Testcontainers history and acquisition story | AI tools: Vite+ toggle, Testcontainers toggle; toggle 8 pointer | None |
| 2026-12-04 | Re-read of 3 Pi videos (were On hold, then Remove) at your request. Not checked (left out): benchmark scores and cost per task (Pi vs DeepSeek Harness), the "Pi wins 3–2" ranking, DeepSeek privacy/data-storage and Pi analytics claims, tokens-per-second and one-run cost figures, GPT 5.5 on low reasoning as the best model for Pi, whether a Claude subscription works in Pi, Pi Durable and the hosted classifier (experimental/paid, demo only) | AI Harness: Pi bullet → Pi toggle with the top tips + Learn more | None |
| 2026-12-04 | 48 New yt vids read by 4 Sonnet workers (transcripts in full), plus your decisions D1–D10: 23 Filed, 10 On hold, 15 Remove. Filed: 39 Essential Claude Code Tricks, You Need to Start Using Claude Code Like This, I Cut My Claude Token Usage By 94.6%, the Graphify 27-run test, Claude Code + RTK (D3, was On hold), 9 Insane Claude Mods (D8, was On hold), Learn 90% Of Pi Agent (D7, was On hold), Ponytail 94%, App Design in 18 Minutes, Harness Engineering in 14 Mins, Save You Millions of Tokens, Five Copywriting Principles, Google Just Fixed AI Slop, Why Every AI Website Looks the Same, Perfect Auth System, Why Your AI Generates Crap Code, Top 10 GitHub Repos (Nov 23–29), Rethinking Claude Code Best Practices (Lydia Hallie), The NEW Claude Apps, Security Audit Skill (Cloudflare), Claude Code Can Wipe Your Drive, Secret Behind Apps People Trust, Hallmark vs Impeccable vs unslop vs Taste. On hold (10): J37YeB63LVI, 6xXjHM3V1zM, GruN1EOV1Pw, sFD1hJiiNCc, xXS83RALMtc, 4d6OK7IGdBU, H_U_TlJShZE, gGqi-wcyHc4, W03_VhsqWDI, 3giACfGjwpE. Remove (15): lead-gen, agent-framework, Pi, Rust and workspace-app videos. Not checked (named in the Notes): auto-mode 14%/89% block rates, 30-day session-history default, Explore agent on Haiku, all Graphify and RTK figures, Claude-app hosting claims, Cloudflare audit statistics, modern-web-guidance eval numbers, the Hallmark 50 themes and 0/12 trigger rate, one-run design-skill scores, creator name for the 39 Tricks video (inferred as Nate Herk) | Toggle 1: session history 30 days, auto mode + deny rules, deny rules are a fence, what a deny rule can't stop, Mods (D8), Learn more. Toggle 2: code wins on facts only (D1), "don't" rules with a reason, first [AGENTS.md](http://agents.md/) (@[AGENTS.md](http://agents.md/) import kept, no symlink advice, D4), when Claude misses something, one merged bullet on two ways skills save tokens (D10), Learn more. Toggle 5: modern-web-guidance, Hallmark in full, one-run test of four design skills, one unique thing, "so what?" test, three doubts, design-skills line (Ras Mic's unslop vs Demir's, D9), Learn more. Toggle 6: permissions in one place, where a small app lives (D6, Claude-app details marked not checked), Learn more. Toggle 7: ownership line, Learn more. Toggle 8: break-in test, Cloudflare audit, hidden states, agent sign-in, lean test suite (replaces the old test bullet, D2), checks for long runs, five real people, Learn more. Toggle 9: CI as reviewer. Toggle 10: hello-world deploy first, Learn more. Toggle 14: RTK sentence sharpened (D3), Explore helper, usage-credit cap, skip code-graph tools, Learn more. Toggle 16: Graphify row, RTK demo in the Caveman row, Skip permissions row. AI tools: Graphify. AI Plugins: DCG. AI Skills: modern-web-guidance, Stitch Skills, security-audit, DCG, graphify, unslop (D9), hallmark and Ponytail lines extended. AI Harness: Pi (D7). Windows-sandbox claim left out (D5) | None |
| 2026-12-04 | On hold review, videos 33–34 of 34 (review done: 0 On hold left). Remove: The 5 Things Every Website Needs (2nd read, all in T5/T8/T13/T16). Filed: This AI Coding Workflow Is a GAME CHANGER (private tool; the Notion MCP overhead point confirmed in this session: one fetch of this page was ~381k characters) | Toggle 14: Notion-through-MCP is token-heavy (fetch once, save, search; tasks in docs/[ROADMAP.md](http://roadmap.md/)) + Learn more | None |
| 2026-12-04 | On hold review, video 32 of 34: This Open Source Project Is a Must in the Agentic Era (Copybook, OrcDev at Neon), transcript read in full; skill file checked via GitHub code search (neon-solutions/copybook: skills/copybook/[SKILL.md](http://skill.md/)) | AI Skills: copybook line pointing to its AI tools entry (your skill-file rule). The AI tools entry already covered the video | None |
| 2026-12-04 | On hold review, videos 23–31 of 34, transcripts read in full. Remove: Shadcn cn (nanosecond gain), Viktor (paid ad, against T1/T9/T15), audiocn (no audio features), TanStack AI 1.0 (alternative to the Vercel AI SDK), ImageKit video (privacy check, rarely needed), Cloudways ×2 (paid ads, not our hosting), Neon Realtime (Convex already live). Filed: safe-anything overview. Skill files checked via GitHub code search: safe-anything and shieldcn both ship a [SKILL.md](http://skill.md/) (your rule: a tool with a skill file is also listed under AI Skills) | AI Plugins, safe-anything: noise control (inline suppress, hashed baseline). AI Skills: safe-anything and shieldcn-badges lines pointing to their full entries | None |
| 2026-12-04 | On hold review, videos 21–22 of 34, transcripts read in full. Remove: INSANE Websites People Are Building to get Hired (portfolio reactions, motion and usability points already in T5). Filed: The Perfect README in Under 5 Minutes (OrcDev); tool name checked via GitHub search (jal-co/shieldcn, ~970 stars; the transcript says [shields.io](http://shields.io/)) | AI tools: shieldcn entry (README badges + agent skill, public repos only) | None |
| 2026-12-04 | On hold review, video 20 of 34: Everyone Wants Apps, Nobody Wants Mobile Devs (sponsored by Serverpod), transcript read in full | AI tools, Exact entry: alternative (agent writes native Swift + Kotlin, Shopify per the video); testing on real devices and App Review are the slow parts. Not checked: Shopify 12 weeks, App Review times, Google 16 KB page deadline (Feb 2027), all numbers | None |
| 2026-12-04 | On hold review, video 18 of 34: Exact Is the Most Exciting Framework of the Year (Elie, Rakazo), transcript read in full; repo checked via GitHub search (expo/exact, Expo org, ~5,900 stars; README not read: access blocked here) | AI tools: Exact entry (native mobile + desktop apps from one codebase, watch, not tested). Not checked: performance claims | None |
| 2026-12-04 | On hold review, videos 12–17 and 19 of 34, transcripts read in full: the Made by Chip videos (Five Motion Graphics, One Artboard Zero Code, Five Shaders, ChatGPT on-brand, Paper vs Figma, Feedback Tunnel ×2). All Remove: every lesson already in their Text → guides toggles, T5 and AI tools | Toggle 5 Learn more: the Made by Chip line now says the videos were read and add nothing beyond the articles | None |
| 2026-12-04 | On hold review, videos 9–11 of 34, transcripts read in full. Remove: AI Just Changed the Rules of the Internet (post-quantum news; Cloudflare handles it, 2FA already in), I Stopped Hiring People Who Don't Use AI (hiring). Filed: I Redesigned Bitwarden's Onboarding (Chip) | Toggle 5 onboarding bullet: 3 small touches from the video (pick up where they left off after another tab, plain choice cards for e.g. US/EU data region, tailor to what they already use) + Learn more | None |
| 2026-12-04 | On hold review, videos 3–8 of 34, transcripts read in full. Marked Remove (new status: you delete Remove rows yourself): Exploring UNHINGED subreddits (added by mistake), Open Source + AI is Creating Millionaires (license table offered, you chose Remove), Vercel Board (experimental, covered by T1/T2/T15), Higgsfield (company pitch), Build a Directory (Ultima Press + Hostinger affiliate). Filed: How To Use GitHub Repositories For Beginners | Toggle 10: `*.log` added to the .gitignore list (logs can contain keys) + Learn more. 🎬 YT videos: new Status option Remove | None |
| 2026-12-04 | On hold review, video 2 of 34: 17 Github Repos That Feel Illegal to Know in 2027, transcript read in full: 17 hobby and hardware repos (VR, trackpad audio, lidar, local AI video, TV home screen, Whoop clone, image → 3D), no web technique | None. Deleted from 🎬 YT videos at your request (in Notion Trash) | None |
| 2026-12-04 | On hold review, video 1 of 34 (your request: go through every On hold video one by one): Watch My AI Software Factory Ship Your Ideas LIVE (Cole Medin), transcript re-read in full; the first pass's "already in guide" note was too quick → Filed | Toggle 15: two bullets (two numbers for an automated pipeline; one record per task, not per session). Toggle 9: split the review by angle. Toggle 7: don't tell an agent to "go faster". The video added to the Learn more lists of toggles 7, 9 and 15. Left out: reviewing a batch of merged PRs on staging (goes against merging every PR yourself), local models (not our stack). Not checked: 30–60 min per PR, 20 PRs overnight, cheaper than Fable for everything | None |
| 2026-12-04 | logo-design-skill repo (looked up for the "Stop Getting Ugly AI Logos" video; README read). Your decisions on the 3 new toggle 16 rows: all kept as written | AI Skills: logo-design entry. Toggle 5: the logo bullet links the repo; the left-edge-bar AI tell reworded as its own sentence. WordPress custom-theme bullet moved from toggle 5 to toggle 13 | None |
| 2026-12-04 | 48 New YT videos read (transcripts read by Sonnet workers, decisions by Opus): 27 filed, 21 On hold | Toggles 1, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 18: new bullets (see the video Notes); toggle 16: 3 rows (client CMS vs retainer, AI OS vs [CLAUDE.md](http://claude.md/), Caveman vs plain instruction). Left out (couldn't check): browser-support dates for new CSS, Claude plan/limit/cache figures, auto-mode stats, the logo skill's repo, D1 EU default, all revenue and traffic figures | L5 (done, refresher) |
| 2026-12-04 | Reddit post "Inherited a 3-month-old repo from a vibe engineer" (post + comments you pasted; screenshot not seen) | Text → guides: the post's ⚠️ not-read note replaced by its bullet summary (post + main comment advice). No rule changed | None |
| 2026-12-04 | r/ClaudeCode (your link) | Text → sources: r/ClaudeCode entry (posts are anecdotes; paste text to file, Reddit is blocked in the cloud) | None |
| 2026-12-04 | 6 links (yours): Claude Code Quest, phonedriver (README + site), claude-retro-skill (READMEs read); Reddit post "Inherited a 3-month-old repo from a vibe engineer" (not read: Reddit blocked); Nate Herk's channel | AI Plugins: phonedriver. AI Skills: claude-retro-skill. Text → sources: Claude Code Quest (mapped to L1–L2, L15, L16). Text → guides: Reddit post toggle with a ⚠️ not-read note. yt channels: Nate Herk raised from #11 Strong support to #6 Core, #6–#10 now #7–#11 | None |
| 2026-12-04 | Illustration Skills repo (your link; README read) | AI Skills: the existing entry expanded to all 3 skills (Guild Enamel, Premium 3D Claymorphism, Soft 3D Otter), the setup and the licence note | None |
| 2026-12-04 | 6 tool links (yours): WorkOS AuthKit (page + pricing), Clerk (home + pricing), Copybook, Better Auth Starter (README), Orcanva, shadscan; all read. Not checked: either auth provider's data processing terms | AI tools: an entry each (prices, setup command, when to use; Clerk vs WorkOS; Better Auth Starter as the self-hosted option). Toggle 8 + OrcDev entry: shadscan's "React only, not Astro" corrected to React shadcn components in any listed framework, Astro included. Copybook's repo is under Neon | None |
| 2026-12-04 | 7 Made by Chip posts (your links, all read in full): Feedback Tunnel, ChatGPT stays on-brand, One Brief Two Designers, Five Motion Graphics, One Artboard Zero Code, Five Shaders, Paper vs Figma (Stephen Zhang). Also read: feedback-tunnel and text-to-lottie READMEs, Cloudflare Quick Tunnels docs. Not checked: Paper, Conductor and HTML to Link sites; the posts' videos | Toggle 5: loop step 2 (Snapshot ~80%, Figma → Paper import losses), step 3 (Paper `design-to-code`), step 8 (tuner sliders for motion), wow-factor (Paper shaders how-to with each shader's settings, from your note that the post is about usage, not speed; Lottie + web rules), AI tells (eyebrow on every section, near-identical sizes, loud icons), checklist (asymmetric easing), onboarding order + five questions, 4 prompting tips, illustration pitfall (style skill, logo per message), Learn more. AI tools: Paper expanded, Feedback Tunnel, text-to-lottie, Illustration Skills, Conductor. Text → guides: 7 article toggles. Text → sources: Chip entry. 📚 Docs: Cloudflare Quick Tunnels. 5 conflicts decided by you → toggle 16 (directions, stacked shaders, one kind of change per prompt, client comments, agents per worktree ⚠️ research). AI tools: every other tool from the posts (Mobbin, Wispr Flow, HTML to Link, Paper Shaders, Paidax preview, lottie-web, Live Server, cloudflared, Heroicons, Cal Sans, Figma, Lovable) | L5 (done, refresher) |
| 2026-12-04 | Chip's design workflow (your request), from his video description; transcript not read (Supadata quota used up) | Toggle 5 design-system loop step 2: Path A (capture with Paper → design system via the Paper MCP) and Path B ([getdesign.md](http://getdesign.md/)), font step (font pairing playground → design system → self-host), Chip's workbook. Craft checklist: Chip's extra visual AI tells. Learn more: Chip's "AI websites look the same" video. AI tools: font playground entry corrected to the two-family rule (it wrongly said one family) | L5 (done, refresher) |
| 2026-12-01 | [orcdev.com](https://www.orcdev.com/) (your link, re-read): counted as a tool | AI tools: OrcDev's tools entry (shadscan, starters, Copybook, Orcanva), pointing to the existing text → sources block | None |
| 2026-12-01 | 1 channel: Made by Chip (@[madebychip.design](http://madebychip.design/)). 4 resources (your links): [getdesign.md](http://getdesign.md/), [fontpair.co](http://fontpair.co/) playground, Rakazo ([rakazo.com](http://rakazo.com/)  • GitHub README read), [madebychip.com](http://madebychip.com/). Sites other than GitHub were blocked in the cloud environment: their details come from Chip's video descriptions and the getdesign npm README | yt channels: Chip added as #20 (Strong support, design), old #20–#41 renumbered to #21–#42. AI tools: [getdesign.md](http://getdesign.md/), font pairing playground (with the two-family rule; fixed 2026-12-04), Rakazo (toggle 15 fit). Text → sources: [madebychip.com](http://madebychip.com/) | None |
| 2026-11-30 | Wrap-up of the Connectric CMS session (no new resources) | 3 flashcards (CMS save removes undescribed keys, prove a test can fail, dropdown opens the keyboard), 2026-11-30 learning-log row | Flashcards, learning log |
| 2026-11-30 | Owner dashboard idea (Connectric CMS session) | 🛠️ Projects: new idea toggle "Owner dashboard" (email-code login, step-by-step Nyt projekt form, project list; a reusable product, next fstack project) | None |
| 2026-11-30 | Lesson from your global and project rules (branch-delete exception) | Toggle 2: global `~/.claude/CLAUDE.md` rules apply everywhere and a project file can't override them; write an exception in both | L2 (done, refresher) |
| 2026-11-30 | Your decision: Greptile on Starter (50 credits/month) | Toggle 9: review budget rewritten (1 round on code/config/schema/data/security PRs after pr-review, none on content/docs PRs, risky-only under 10 credits); greploop only on request | L7 |
| 2026-11-30 | Connectric CMS tests (rounds 2–4) | Toggle 8: prove each new test can fail (break, run, restore; clear stale caches); YAML number vs text | L6 |
| 2026-11-30 | Pages CMS docs (`settings.content.merge`) + Connectric CMS rounds | Toggle 18 Pages CMS group: a save removes keys the form doesn't describe; keep flags in hidden/readonly fields or a separate file, test for stray keys | L7, L12 |
| 2026-11-30 | Connectric phone tests rounds 1–3; CMS options reviewed (Sveltia, Tally, Fillout, Keystatic, TinaCMS, CloudCannon, AstroAdmin, Scribe, EmDash) | Toggle 13: new "Client CMS forms" bullet (design on a phone, page order, photo + alt grouped, no searchable dropdowns, plain photo limits, real-format examples); step 6 watch list adds AstroAdmin and Scribe (not checked) | L5 (done, refresher), L7 |
| 2026-11-29 | Font rule changed by you: two families from now on; Connectric keeps Manrope + Inter | Toggle 5: Top 20 rule 6, page anatomy and craft checklist now say two families (headings + body text). Toggle 16 How many fonts? row updated | L5 (done, refresher) |
| 2026-11-29 | 32 New yt vids, all read in full (Theo's 66-min video: first two thirds in full, the rest searched): 20 filed, 12 On hold. 28 OrcDev, plus Nick Saraev, Alex Hitt, Ryan Doser and Theo. UI with AI + shadcn (10), animation + 3D (2), open-source tool roundups (8), AI coding setup + costs (5), hosting + backend + app tools (6), channel news (1). Sponsored or own-product videos marked in each Note. Blocked here: [shadscan.com](http://shadscan.com/) | Toggle 5: library-first UI with shadcn (preset → blocks → restyle), HTML in Canvas (watch), templates that come with their prompt (three UI), state in the URL (App screens), resource list (remocn, Typeset, Shark, UI SDK, Font Trio, [interior.dev](http://interior.dev/), icons0, Shoogle, TypeUI) + 12 videos in Learn more. Toggle 6: Better-T-Stack; Svelte Bits in the Svelte notes. Toggle 7: give the agent the problem, not your fix; the whole path in the prompt + cheap undo. Toggle 8: shadscan for shadcn apps. Toggle 12: an agent inside your app (Eve). Toggle 14: keep your work portable. Toggle 15: Social SDK (watch). Toggle 16: new row on multi-account proxies (Theo vs the 📚 Docs sign-in rule: we don't). AI tools: Handy, Ponytail, cmux, Ghostex (skip its account switching). Text → sources: Orcanva warning (public designs; "remove AI metadata" vs AI Act disclosure), shadscan link. yt channels: OrcDev works at Neon. Not added (unverified): UI SDK benchmark, Ponytail's 54% figure, the 30× cn speed-up, plan limits in the subscription videos | L5 (done, refresher), L8, L11, L12 |
| 2026-11-29 | Flavio Copes' blog reviewed (your request): 2,024 posts indexed, about 450 descriptions read, 17 posts read in full; 11 additions accepted by you. Source check: Anthropic crawler help page and Claude Code memory docs (prompt-audit) read; OpenAI's bot docs not read (blocked here). Duplicate membership-site toggle deleted at your request | Toggle 2: `/doctor prompt-audit`. Toggle 5 craft checklist: defaults with a point of view. Toggle 8: three test commands, test at the real boundary, no silent retries. Toggle 12: numbers from code, not the model. Toggle 13: AI crawlers in robots.txt, newsletter bot defence + scanner-safe opt-in, Worker preview settings and noindex. Toggle 15: what an agent may do alone. Toggle 17: [DECISIONS.md](http://decisions.md/) contents. Toggle 18: hardened public form endpoint. L3: 10 fundamentals reading | L3, L5 (done, refresher), L6, L7, L12 |
| 2026-11-29 | 2 articles you added under Text → guides: Flavio Copes on a faster Astro build (summarised); the membership-site toggle is a duplicate of an existing one (marked) | Article summary only. No rule changed | None |
| 2026-11-29 | safe-anything (your link; README and repo read, v1.1.0, first release 22 Nov 2026; not run: the test run was blocked here). [svelte.dev](http://svelte.dev/) and [shadcn-svelte.com](http://shadcn-svelte.com/) allowed in the cloud environment | AI tools → AI Plugins: safe-anything (what it checks, plugin install, scan third-party skills/MCPs before installing, pin the version, untested). No rule changed | None |
| 2026-11-29 | Svelte findings written up (your request) | Toggle 6: new "Svelte notes" block (decision, what Svelte and SvelteKit are, AI + official plugin, shadcn-svelte and the block gap, ecosystem, no reasons against in the video); the earlier "if you try it" line folded into it. Unchecked creator claims marked (Strawberry rewrite, 95% estimate). No rule changed | None |
| 2026-11-29 | Svelte tools from Ras Mic's Svelte video (your request): the official Svelte skills/plugin ([sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) docs and skill files) and shadcn-svelte ([README](https://github.com/huntabyte/shadcn-svelte), npm 1.8.2) | AI tools → AI Skills: Svelte skills + Claude Code plugin install. Toggle 6: "if you try SvelteKit" line (plugin + shadcn-svelte). No rule changed: Next.js stays the default | None |
| 2026-11-29 | [orcdev.com](https://orcdev.com/) read (allowed in the cloud environment at your request); Svelte video ending explained by you (the "why you shouldn't" part is a joke with no reasons) | Text → sources: OrcDev entry now lists his UI tools (shadscan, Just Fucking Use shadcn, 8bitcn/ui), Next.js starters and other tools. No rule changed | None |
| 2026-11-29 | Your page restructure noted (Readme toggle, capitalised headings, a *Text → workflows* toggle again, 📚 docs below workflows, new *AI tools → AI Harness* toggle); new channel OrcDev (@orcdev) + his newsletter [orcdev.com](https://orcdev.com/); your question: Svelte instead of Next.js for apps? (Ras Mic, "I'm never going back") | Changelog sorted newest first (rule + Readme say so). Readme: workflows and AI Harness locations, Text → sources line. yt channels: OrcDev #4 Core (design); old #4–#40 renumbered #5–#41 (older rows use older numbers). Text → sources: [orcdev.com](http://orcdev.com/)  • his GitHub. Svelte: no rule changed, toggle 6 "Why not SvelteKit" stands | None |
| 2026-11-29 | The 3 Partly verified CMS 📚 Docs rows finished on the official sites (now reachable): Sanity (pricing, roles, datasets, data safety), Payload (stable 3.x docs, Payload Cloud update), Sveltia (start guide, Astro guide, Additions overview + setup). All 3 now Verified | Toggle 13 step 6: Sanity Free = public content + client as Administrator; Payload Cloud closed to new projects. Payload row rewritten from the 4.0 beta to stable 3.x (corrected: in 3.x the Local API skips access control by default). Pages CMS stays the default | None |
| 2026-11-29 | 5 📚 Docs rows for CMSs (your request): Sveltia CMS (Partly verified), Keystatic (Verified), Sanity (Partly verified), Payload (Partly verified), Strapi (Verified). Read from each project's GitHub docs source; their websites ([sanity.io](http://sanity.io/), [payloadcms.com](http://payloadcms.com/), [strapi.io](http://strapi.io/), [keystatic.com](http://keystatic.com/), [sveltiacms.app](http://sveltiacms.app/)) are blocked in this session, so prices, Sanity plan limits and roles, Payload stable docs (GitHub main is 4.0 beta) and Sveltia's setup pages are unchecked and named in each row. Shopify skipped at your request | Toggle 13 step 6: links to the 6 CMS Docs rows (Pages CMS stays the default; no rule changed) | None |
| 2026-11-29 | Cloudflare Pages → Workers everywhere (your decision: Pages is being phased out, Workers is the way forward); new "AI Plugins" toggle | Toggle 13 step 8: deploy to Cloudflare Workers (static assets), not Pages; step 4: Workers branch preview. L7 "Do with Claude": GitHub → Cloudflare Workers. ai tools: claude-video and MCP SuperAssistant moved into a new "AI Plugins" toggle (plugins, MCPs, connectors); page note updated | L7 |
| 2026-11-29 | Page restructure (no new resources), your request: the "workflows" toggle removed | Workflows now sit directly under text, rewritten as clear steps: client website, agents in a sandbox (Sandcastle), client operating system (prompt unchanged). "using hermes as a teacher" deleted: a copied forum comment, the 🎓 learning path already covers learning with Claude as teacher, and its "agent runs the site with no input" goes against toggle 15. ai skills moved into a new "AI Skills" toggle inside ai tools, together with humanizer and hallmark. Toggle 13, Phase 3 Project 2 and the page note point to the new places | None |
| 2026-11-29 | Top lists for the long toggles (no new resources) | Top 5 for toggles 1 and 2, top 10 for toggles 13 and 18 (summaries only, no new rules); page note: update a toggle's top list in the same edit as the rule | L1 (done, refresher), L2 (done, refresher), L7, L12 |
| 2026-11-29 | Toggle 5 tidy-up (no new resources) | Toggle 5: "Top 20 design rules" summary at the top; merged duplicates: hero copy + background, motion lines (5-second test and personality now point to one motion rule), 60-30-10 scoped once, grid + spacing, feedback + long waits, empty + error + failure states, progressive disclosure (App screens line folded into the checklist, first-run help moved to onboarding), forms + payment-field animation, the two reference tips. No rule removed | L5 (done, refresher) |
| 2026-11-29 | The 19 On hold yt vids from the 66-video batch re-read for tips (your request: extract every design detail): 18 filed; Building a Software Factory (every point already in the guide) deleted from 🎬 YT videos at your request (in Notion Trash). Font rule decided by you | Toggle 5: font rule = one family, always one for the first 5 websites, a second only when a later project calls for it (checklist, page anatomy, toggle 16 row); new "Inspiration library" toggle (micro-interactions, sidebar details, desktop-app patterns, trends, effect styles, designer habits, resource list). Toggle 1: artifact apps get full access only if you built them. Toggle 2: job index, tell agents when to use a connected tool. Toggle 4: size the process to the task. Toggle 7: Backlog keeps Doing honest; parallel tasks on the same files conflict. Toggle 8: fast checks in the loop. Toggle 13: artifact links for quick mockups. Toggle 15: triage feeds, self-improving loop. ai tools: bb (alpha, not in use) | L2 (done, refresher), L5 (done, refresher), L8, L11, L16 |
| 2026-11-29 | 66 New yt vids, all read in full: 47 filed, 19 On hold. Agent workspaces (14 read): T3 Code ×3, Herdr/Orca/Rex/T3 comparison, Orca ×3, bb, agent IDE, Vibe Kanban ×2, Multica, Auto Claude, 100+ projects setup | Toggle 1: agent-workspace bullet (optional; only with several plans; permissions, no share links, Tailscale/LAN over vendor relay), least-access tokens spelled out (scoped keys, read-only database user, MCP proxy); 4 videos. Toggle 4: how much to plan by type of work; 1 video. Toggle 7: sessions as an inbox. Not added (unverified): T3 relay decrypts traffic, account auto-switching gets accounts banned, Meta bought Conductor, IDE-vs-terminal timings. Linear + software factory (8 read: Linear design, Jira and Linear are legacy, Linear for a SaaS, Claude Code + Linear ×2, Linear daily workflows, OpenAI's factory, software factory course): toggle 5 craft checklist (menus/pickers, tooltips, defaults and input sizes) + 1 video; toggle 4 agent tickets; toggle 11 close the loop on requests; toggle 16 three rows (spec vs prototype first, Markdown roadmap vs board, agent auto-merge). Not added: Linear's agent-usage figures. Claude products + misc (8 read: Claude Apps, Artifacts upgrade, 9 free ways, faceless Instagram, second brain, 38 tools, Astro CMS, vibe-coder tells): toggle 1 workspace bullet + sign-in rule from the Claude Code legal docs (new 📚 Docs row, Verified) + docs link; toggle 2 cross-project LLM wiki + 1 video; toggle 5 three checklist items (elements earn their place, Tesler's law, linked pages), onboarding that builds, have an opinion before prompting + 1 video; toggle 13 Git-based vs hosted CMS + 1 video. Not added: NN/g onboarding figures (cited, not checked), session retention period, free-model test scores. Product-engineering essays (2 read: Figma, software must lie): toggle 5 two checklist items (undo instead of confirm, progressive disclosure + reuse existing patterns) + 2 videos. UI and web design, part 1 (22 read, mostly Kole Jain): toggle 5 new "App screens" block (data drives the form, dashboard layout, popover/modal/page, charts, progressive disclosure, mobile, product colour, dark mode), 5 checklist items (edges and emphasis, spacing groups, ways out and messy content, letter-spacing and nested radii, forms and card links), page anatomy (hero copy and image, pricing details, SaaS home, 5-second test, personality without clutter) + 16 videos; toggle 12 AI interface + 1 video; toggle 13 client presentation + 1 video. Kept against videos: no word-by-word headline animation on the first screen, one icon set (not mixed by area), footer rule for service sites. Not added: AI confidence-score pills, iOS 17 px vs macOS 13 px figures. UI and web design, part 2 (12 read): toggle 5 type rule (one or two families, scale, clamp, line height) and shadow settings in the checklist, layout rhythm and section formats, motion extras, flows not screens, visible progress and rewards, clean real-product references, 3D objects in the wow-factor block + 9 videos; toggle 16 three rows (how many fonts, mixing icon styles, animated first-screen headline). Kept against videos: font files are never pulled from another site's source (licences) | L1 (done, refresher), L2 (done, refresher), L5 (done, refresher), L7, L8, L13, L16, L17 |
| 2026-11-29 | 2 new channels: Nimrod (@nimrodnnagy), Enrico Tartarotti (@enricotartarotti); Kole Jain was added twice (merged) | yt channels re-sorted by tier and renumbered #1–#40 (Core → Strong support → design → websites → Occasionally useful → Not about workflow); channel numbers in older changelog rows refer to the old order. Article summaries: "The short answer:" lines removed. Page note: who does what (filing here, catch-up in the Connectric project) | None |
| 2026-11-29 | The 23 On hold yt vids re-read under the wider scope (web design + building with AI): 21 filed, 2 stay On hold (The 5 Things Every Website Needs: nothing new; This AI Coding Workflow Is a GAME CHANGER: private tool, pattern already covered) | Toggle 5: new "Page anatomy" block (hero three questions + 80–90% height, sections, sub pages, layouts by item count, footer, pricing, contact, free sample, 60-30-10, depth, motion with a job, identity vs wireframe), 8 prompting tips (surgical changes, real assets, references, static first, behaviour, describe-back, separate judge, own critique), design-skills list, borrowed [DESIGN.md](http://design.md/) rule, design folder contents, 4 more visual tells, 17 videos in Learn more. Toggle 8: test through the interface, review comments → deterministic checks. Toggle 9: merge danger (one-way/two-way door, blast radius). Toggle 13: pitch with a concept mockup. Toggle 14: when higher effort pays off, Fable use, subagent instead of /model, /compact after cache expiry, loops, subagent return format, name the file, /usage; 4 videos. Toggle 16: effort and references rows. Toggle 18: account deletion. Kept against videos: Docs-based effort default, [CLAUDE.md](http://claude.md/) links by path not @ (memory docs), AI images of a real founder need disclosure (AI Act). Not added (unverified): tool added mid-session breaks the cache, subagent cache TTL variable, effort change breaks the cache | L5 (done, refresher), L6, L11 |
| 2026-11-29 | 2 held yt vids filed under the wider scope: Easily Add Shaders to WordPress In Minutes, WebGL effects with no code | Toggle 5: new "Wow-factor effects: shaders and WebGL" block (visual tool → plain JS → Claude, host class + ID, overlay, static fallback, one per view, pause control per WCAG 2.2.2 from toggle 13); 2 videos in Learn more | L5 (done, refresher) |
| 2026-11-29 | 10 articles under text → guides summarised as "The short answer:" bullet lists (8 [flaviocopes.com](http://flaviocopes.com/), Tom's Hardware on TV4, Cloudflare Pages → Workers docs); PocketOS reformatted ([computing.co.uk](http://computing.co.uk/) blocks reading, so the earlier summary was kept). The Astro documentation-site link is dead (404) | None (article summaries only) | None |
| 2026-11-29 | Page restructure (no new resources): Status "On hold" + Note column added to 🎬 YT videos; the 23 held videos moved from New to On hold; 📥 Resource inbox removed (it was empty; in Trash); 📚 Docs and the YT videos source database put inside toggles, with a view on the page; scope widened to web design | Page top: "How this page works" note (scope, statuses, articles, Docs) | None |
| 2026-11-28 | 7 of 32 held yt vids filed (A20 + low-relevance checks): Squoosh, How to Optimize Your Framer Website, 50 MORE Web Design Mistakes, Give Me 7 Minutes, AI Makes Us WAY Faster, How I Keep Up with AI, Every AI model makes this mistake. Sources: Pages CMS media config, WCAG 1.4.11 Understanding | Toggle 13 images: Pages CMS `media.input`/`output`, pre-optimise uploads that land in `public/` (Squoosh defaults) or test `src/`  • `image()`; Squoosh added to Learn more. No change: ghost buttons (WCAG 1.4.11: a readable label identifies the button, border contrast only needed when the border is the sole cue), parallel sessions (2–3 already covers 2), Haiku subagents, "removal means gone" (untested), uppercase/one-page claims in 50 MORE (unsupported by Google docs; doorway rule already set) | L5 (done, refresher) |
| 2026-11-28 | Wrap-up of the 195-video filing (no new resources) | 3 flashcards (WCAG 2.2.2 + marquee exception, cache lifetime, ⚠️ = Partly verified), 2026-11-28 learning-log row, Status rule written into the 📚 Docs database description | Flashcards, learning log |
| 2026-11-28 | 16 more yt vids filed after Group 1 research (A2, A9, A10, A22, A25, A28, unverified claims): Build $10,000 Websites, Relume, 10 cybersecurity terms, AI Skills Like A Senior Developer, Every Claude Code Skill I Use, How I Actually Use Claude Artifacts, Claude Code Projects, Run AI Agents 24/7, 1000+ Hours, Why is everything getting hacked, Ignoring Your Rules, Fully Automated Email Marketing, Repurpose Content, Heading Hierarchy, 50 Website Design Mistakes, Footers | Edits above. No change: Ignoring Your Rules (Anthropic's blog confirms the 80% system-prompt cut) | None |
| 2026-11-28 | Group 1 research: Google SEO starter guide | Toggle 13: headings in order for accessibility and readers; Google says heading order doesn't matter for Search and E-E-A-T is not a ranking factor | None |
| 2026-11-28 | Group 1 research: markedsføringsloven § 10 | Toggle 13: newsletter (only if added): unticked opt-in, one-click unsubscribe, no sequences without consent (20,000 kr fine for auto sign-up); third-party email tools in opt-in consent mode | None |
| 2026-11-28 | Group 1 research: Railway incident 21 Oct 2026 | Toggle 6 and 18: spend limit on every AI API key; rotate all keys when a host reports an incident | None |
| 2026-11-28 | Group 1 research: Claude Code docs on scheduled and headless runs | Toggle 7 (pointer in 15): scheduled agents need a measurable goal or stop condition, a memory file and one manual run first; in CI use an API key with a spend limit (docs reserve subscription login for individual use; headless --bare needs ANTHROPIC_API_KEY) | None |
| 2026-11-28 | Group 1 research: Claude Code Projects and Remote Control | Toggle 1: Projects are cloud sessions that run with the PC off (public beta, Pro/Max); Remote Control drives your own PC, which must stay on | None |
| 2026-11-28 | Group 1 research: Claude Code prompt-caching docs | Toggle 14: cache lasts 1 h on a subscription within included usage, 5 min with an API key, usage credits, over the limit and for subagents; Fable on usage credits = 5 min cache, don't leave Fable sessions idle | None |
| 2026-11-28 | Group 1 research: OWASP LLM03:2025 Supply Chain | Toggle 2: check a package exists before npm install; pin versions | None |
| 2026-11-28 | Group 1 research: EU AI Act Art. 3(60), 50(4), 99(4)(g), recital 179 | Toggle 13: an AI image of a real person or place is a deep fake and must be disclosed; fines up to €15M or 3%; applies from 2 Aug 2026. Docs row EU AI Act Art. 50 set to Partly verified (Art. 113 not read) | None |
| 2026-11-28 | Group 1 research (yt_research session): Google Places API policies | Toggle 13: Google reviews on the site only via the Places API, live, with author name and avatar, a link to each review on Google Maps and Maps attribution; never copy or store review text; otherwise own client testimonials | None |
| 2026-11-28 | 147 of 195 New yt vids filed after a full read and source check (yt contradictions review): 107 with nothing to flag, 18 behind the edits above (9 Free Repos, Context7 Search, Software Factory, both Code Mode videos, Everyone Ignore These Claude Concepts, Brutally Honest, Website Navigations, How I signed 5 clients, Web Design Workflow, Awwward, Handy CSS, Dangerously Good, Supabase, Second Brain, Jev, WordPress MCP safely, Claude to Webflow), 22 low-relevance notes. 48 stay New for open checks | Edits E1–E13 above. No change: the 107, plus the Dangerously Good, secrets-in-chat, Claude Design location and 22 low-relevance videos | None |
| 2026-11-28 | EU AI Act Art. 50 via law-firm summaries, Art. 50 text not yet read (E13) | Toggle 13: AI images never stand in for real staff, premises or work; flagged samples only | None |
| 2026-11-28 | Claude Code skills docs (E12) | Toggle 2: review allowed-tools of repo skills before running; third-party skills per project | None |
| 2026-11-28 | Anthropic long-running harness article (E11) | Toggle 2: JSON status file with a passes flag for long autonomous runs; Markdown ROADMAP stays for normal work | None |
| 2026-11-28 | 📚 Docs WCAG + EAA row, Directive 2019/882 Art. 4(5) (E10) | Toggle 18: EAA wording tightened (listed services only, microenterprise exemption), AA stays the standard | None |
| 2026-11-28 | Astro images docs (E9) | Toggle 13: keep images in src/ and use Image/Picture; public/ is not optimised (Pages CMS upload path still open) | None |
| 2026-11-28 | 📚 Docs Datatilsynet US-transfers row (joint guidance, May 2025) (E8) | Toggle 18: youtube-nocookie is no exception (follows from the joint guidance); click-to-load facade or self-hosted video; static map; footer social feeds are embeds | None |
| 2026-11-28 | Google Maps UGC policy + Forbrugerombudsmanden / Rekom case (E7) | Toggle 13: two review rules replace one: Google reviews from real customers only (no family, friends only if genuine paying customers and never as a seeding campaign, nothing in return); own-site testimonials must be genuine, relationships stated, how reviews are collected shown. Forbrugerombudsmanden 2016 guidelines not yet read (⚠️) | None |
| 2026-11-28 | Google spam policies (doorway abuse) (E6) | Toggle 13: area pages only with real unique local content, otherwise one service page listing the areas | None |
| 2026-11-28 | WCAG 2.2.2 (A), 2.3.3 (AAA), 1.4.13 (AA) + 📚 Docs WCAG + EAA row (E5) | Toggle 13: pause control for auto-motion over 5 s (required), prefers-reduced-motion (best practice), deliberate house exception for a decorative logo marquee (hover + focus pause, static row under reduced motion; knowingly departs from 2.2.2 because EAA most likely doesn't apply and AA is a house standard), no hover-only dropdowns. Toggle 18: two matching checkboxes | None |
| 2026-11-28 | Claude Code memory docs (E4) | Toggle 2: [CLAUDE.md](http://claude.md/) official guidance under 200 lines, our 100 marked as a house rule. Fresh-session figures (50% of 200k, 120k on 1M) marked as a house rule and made consistent in toggle 0, toggle 2 and the flashcard | None |
| 2026-11-28 | Claude Code MCP + tool search docs (E3) | Toggle 2 and its flashcard: the 13–20k per session MCP figure replaced with: tool definitions load on demand by default, check with /context; CLI preference kept for other reasons | None |
| 2026-11-28 | Code Mode docs (E2) | Toggle 1: skip Code Mode (experimental, terminal only, no VS Code panel, desktop or cloud sessions, disables Claude in Chrome and computer use) | None |
| 2026-11-28 | yt contradictions review + source check (E1): Docs rows Claude Code model config, prompt caching | Toggle 14: effort default medium on Fable 5.2 / Opus 5.5 / Sonnet 5.5 / Haiku 5.5 (levels low to max); Fable 5.2 is no plan's default and can bill to usage credits (v2.1.321+); each model has its own cache, switching recomputes the whole request. Toggle 1 /config: same effort wording + cold-cache note | None |
| 2026-11-27 | 8 of 203 New yt vids filed (client sites, Astro/CMS, security, conversion): Building and Managing Client Websites With Claude, EmDash + Astro, From Hacked WordPress to Astro on Azure, Most Business Websites Are Invisible to ChatGPT, Hackers Are Coming for Your AI Coding Agent, Psychology of a High Converting Website, Local Business Website Marketing, These Mobile mistakes drop conversion. Inbox: Orca, T3 Code, Herdr already in "ai tools" (rows not yet deleted) | New: startup-hook audit, `settings.local.json`, no secrets in chat, API key limits (1) · EmDash watch note (13) · one or two actions per page, after-form follow-up, Google Business Profile + review texts + homepage FAQ, `llms.txt` unverified (13) · stock icon tells (5). No change: Building and Managing Client Websites (Framer-based), WordPress → Astro on Azure | L1 (done), L5 (done), L7 |
| 2026-11-27 | Decisions: no Hostinger for .dk domains ([Simply.com](http://simply.com/) only); rich-text + `set:html` house rule adopted | Toggle 18 .dk item; Hostinger and Pages CMS rows | None |
| 2026-11-27 | Cloudflare plan check: DNS "Available on all plans", Universal SSL free, Cloudflare blog (2015, 2019) DNSSEC free for all users | DNSSEC & CAA row: both confirmed on the Free plan, last ⚠️ removed | None |
| 2026-11-27 | Datatilsynet/DIGST cookie guidance (May 2025) PDF + GDPR recital 30 + CJEU Breyer (C-582/14), PDFs from the user | Datatilsynet row → no open ⚠️; Toggle 18: self-hosted fonts, consent-gated embeds | None |
| 2026-11-27 | 4 📚 Docs rows: Pages CMS safe setup, Cloudflare Workers deploys/previews/custom domains, Cloudflare Email Routing + Sending, Gmail third-party changes (Send as ends January 2027). Simply forwarding warning; Hostinger .dk guide confirmed outdated | Toggle 18: client email items + new Pages CMS and Workers deploy groups | None |
| 2026-11-27 | 3 📚 Docs rows for clients without a domain, hosting or email: Punktum dk (.dk resellers from 1 July 2026, registrant roles, MitID), [Simply.com](http://simply.com/) and Hostinger (access roles, 2FA, DNSSEC, SPF/DKIM/DMARC, renewal) | Toggle 18: new group "Client has no domain, hosting or email yet" (⚠️ Hostinger .dk reseller status unclear) | None |
| 2026-11-27 | 9 📚 Docs rows for static-site security: Cloudflare DNSSEC + CAA (verified), Cloudflare email anti-spoofing + Datatilsynet US transfers (partly verified), GitHub push protection/Dependabot, GitHub Actions hardening, MDN SRI, MDN Observatory, RFC 9116 security.txt, npm audit/ci (all verified after allowing the docs hosts; correction: no GitHub secret scanning for private personal repos). Extra sources: [gov.uk](http://gov.uk/) no-mail domain guide + RFCs 7208/7489/6376/7505, Datatilsynet on Google Analytics, statistics consent and embeds, GitHub plans (Dependabot alerts free) | Toggle 18: new Pipeline and Domain & DNS groups; SRI, Observatory, npm ci, DPF check added | None |
| 2026-11-22 | Connectric session 2026-11-22 (own lessons, no new resources): Greptile 5/5 sources reviewed, review alternatives (CodeRabbit, Codex, local checks), logo marquee bug, Lighthouse drift, session handoffs | Toggle 0 + 9: subagent always, Greptile on risky PRs, max 2 rounds, 4/5 + own review OK · Toggle 2: handoff report when a session compacts · Toggle 7: generator scripts in `scripts/` with `--check` · Toggle 8: reproduce before fix, same-sitting Lighthouse, definition of done uses the new review rule · Toggle 10: pre-push test gate | L6, L7, L11 |
| 2026-11-21 | Connectric session 2026-11-21: repo + account ownership move, Greptile value analysis (84 credits, PRs #1–#23), review policy, hook bypass fixes, WebFetch host check, Remote Control server mode, Pages CMS collaborator docs, Simply/Hostinger/Resend/Cloudflare multi-account research | Toggle 13: "client owns, you operate" replaces hosting models A/B, client work identity (one GitHub login), [Simply.com](http://simply.com/) for domain + email, handover call · Toggle 9: review budget by PR type (subagent always, Greptile only risky, manual `@greptile review`, max 2 rounds, brake under 15 credits), automatic reviews off · Toggle 1: ask beats allow, hook as WebFetch allowlist, no curl allow rule, Remote Control server mode · Toggle 10: `git merge origin/main` when force pushes are blocked, `worktree remove --force` only after a status check | L1 (done, refresher), L7, L11 |
| 2026-11-20 | Connectric sessions 2026-11-18 → 20 (PRs #15–#23) + skills research (UI-skills video: frontend-design, UI UX Pro Max, Impeccable, UI Skills, Vercel web-design-guidelines, webapp-testing; Addy Osmani's web-quality-skills) + Remote Control docs | Toggle 1: Remote Control (`/rc`), `/model opus` for merge/fix sessions, Windows leftover processes, Lighthouse via Playwright + Edge · Toggle 2: one tool one job, design system wins · Toggle 5: invent vs audit design skills by phase · Toggle 8: web-quality-skills, `npx impeccable detect`, WCAG 2.4.11 · Toggle 10: `_headers` one block per path, `git branch -D` after squash · Toggle 13: mine the old site, borrowed photos + launch guard, DAWA 410, sell with a video first | L1 (done), L5 (done), L6, L7 |
| 2026-11-15 | Connectric sessions 2026-11-12 → 15: Workers move, quote form, safety hooks, notifications | Toggle 1: notification hook incl. `permission_prompt`; hooks + deny rules (push to main) · Toggle 6: default stack now Workers · Toggle 7: close the session before merge, ports per session · Toggle 8: test in the real runtime · Toggle 10: Workers, `wrangler preview`, runtime secrets, D1 Console, observability · Toggle 13: sample content + launch guard | L5 (done), L6, L7, L12 |
| 2026-11-14 | Connectric session: signing up for services with personal accounts while building client sites | Toggle 13: new "Accounts, ownership & data" block (business email + GitHub org, client owns domain/DNS/GBP, hosting model A/B in the contract, GDPR data processor + DPA, handover clause, secrets) | L7, L13 (future) |
| 2026-11-12 | Greptile setup session + [greptile.com/pricing](http://greptile.com/pricing) | Toggle 9: Greptile setup settings, plans + cost, open-source plan rule (never make client repos public) | L6 (future) |
| 2026-11-11 | Removing the empty astro-scaffold worktree failed on Windows ("Permission denied") | Toggle 7 pitfalls: remove worktrees from the main repo folder, not from inside them | L4 |
| 2026-11-11 | L3 session findings (quote-form plan, doc review with Claude Code) | Toggle 4: check plans against SPEC, sources + "confirm with client" list. Toggle 6: leaked keys still work. Toggle 8: Network-tab check, report vs done when. Toggle 13: DNS move (TTL, MX records) | L3 (current), L6, L7 |
| 2026-11-11 | New rule from Ali: my own output always gets optimized by AI | Teaching path: lesson method step 5, L2 + L4 do-alone, 2 openers/tutor prompts: grade my version, then rewrite it into the best one with a "what changed and why" list | L2 (done), L4 |
| 2026-11-10 | L2 session findings + Developers Digest article on Claude Code's `AGENTS.md` support (v2.1.277) | Toggle 2: `AGENTS.md`  • `@AGENTS.md` import (the one @ exception), review memory files for invented facts and decisions. Toggle 7: "why" as the fifth part of every prompt | L2 (done) |
| 2026-11-10 | L1 leftover session: git identity, `.gitignore`, GitHub account switch + settings (GitHub ToS, plans, docs) | Toggles 1, 10: git identity + noreply email, one account + organization, wrong-account fix, `.gitignore` check before first push, no branch protection on Free private repos | L1 (done) |
| 2026-11-09 | 13 yt vids moved from 🆕 to yt vids with transcripts: Spec Kit, Goodbye Elementor, WordPress → new stack for a client, Opus 5.5 vs GPT6 Astra prototype, web design when AI does 80%, client copywriting, own & host a Lovable site, design-build-launch with Claude Code, Fable 5 web design one-shots, Claude Design workflow, Figma + Claude Code, Relume MCP, Claude skills for web design | Toggles 5, 8, 13, 16: Claude Design from existing code + handoff to Claude Code, outside-in fixes, visual AI tells, named section library, UX/accessibility audit skills, copy before design, client comments on live prototypes, `CLAUDE.md` vs design-system row | L5, L6, L7 (future) |
| 2026-11-09 | L1 session findings + Anthropic docs (auto mode default, Chrome, VS Code extension, model config) | Toggle 1: Windows setup + PATH fix, official VS Code extension, `opusplan`, project permissions in git + `.dev.vars` deny, Edge + separate profile, auto mode after plan (39% vs 3%), /doctor leftovers, token-based status line | L1 (done), L2 |
| 2026-11-07 | 7 channels: Rino de Boer (#32), Lytbox Academy (#33), WPTuts (#34), Flux Academy (#35), Kole Jain (#36), DesignCourse (#37), Kevin Powell (#38) | None (channels only) | None |
| 2026-11-07 | 1 yt vid: Spec Kit: How to Build Production-Ready Apps with AI Agents (Leon van Zyl), title + transcript (yt-research, Supadata existing captions), filed in 🆕 new yt vids | New: GitHub Spec Kit next to OpenSpec, what-before-how, numbered tasks, commit + clear chat per step (4) | L8 |
| 2026-11-05 | 26 yt vids from the 10 new channels (Nate Herk, Matt Pocock, Cole Medin, Tim Gabe, uxpeak, Malewicz, Wyatt Feaster, Payton Clark Smith, Peter Yang, Jesse Showalter), with transcripts (yt-research, Supadata existing captions) | New: lead-gen rules for client sites (13), failure states + no AI copy tells (5), glossary + guardrails in plans (4), handoffs + ~120k context limit (2), variants on the real page, frontend-design skill + brand folder, consistency pass (5) | L0 (refresher), L5, L7, L8 |
| 2026-11-05 | 40 yt vids from a scan of the yt channels list (21 picks across the channels incl. 4 near-repeats, plus 19 Omar Farook design videos/shorts), with transcripts (yt-research, Supadata existing captions) | Outdated: effort default → medium (1, 14), Claude Design now in chats (5). New: /goal 4 parts (7), `CLAUDE.md` as index + skill rules (2), security gate + regression tests (8), split stuck PRs (9), public env vars + per-IP limits (6), QA agent (15), Claude Design editing tools (5) | L0 (refresher), L1, L2, L6, L11, L12 |
| 2026-11-05 | 10 channels: Nate Herk (#22), Matt Pocock (#23), Cole Medin (#24), Tim Gabe (#25), uxpeak (#26), Malewicz (#27), Wyatt Feaster (#28), Payton Clark Smith (#29), Peter Yang (#30), Jesse Showalter (#31) | None (channels only) | None |
| 2026-11-05 | 26 yt vids from the inbox: titles + transcripts filled (yt-research, Supadata existing captions) and moved to yt vids | Toggles 2, 5, 13, 14: smaller skills, Paper locked-UI pages, never-use word list, Sonnet over Haiku | L0 (refresher), L2, L5 |
| 2026-10-25 | 2 channels: Corbin Brown (#10), Jack Roberts (#17) | None (channels only; their videos came in on 2026-11-05) | None |
| 2026-10-23 | Inbox + changelog set up | None | None |

#### 🧭 Ultimate workflow guide
> 🧭 **How to use this guide:** each toggle is one stage of the workflow, in the order you use them. Start with **0**. Built from the 75 videos, the articles and your own notes on this page (October 2026). Most decisions are what the creators agree on; where I picked something for you, it says so.
- ▸ 🗺️ **0 · The whole workflow on one page** (start here)
  > 🎯 **The idea in one line:** you decide *what* to build and approve the result. Claude builds small pieces, checks its own work and proves it. A second reviewer catches what Claude missed.
  **The loop**
  ```mermaid
  flowchart TD
  A["💡 Idea"] --> B["✅ Validate<br>killer demo + waitlist"]
  B --> C["📝 Plan<br>interview me, write spec files"]
  C --> D["🎨 Design<br>design system, HTML mockup"]
  D --> E["🔨 Build<br>1 feature = 1 worktree = 1 PR"]
  E --> F["🔬 Verify<br>agent tests itself + shows proof"]
  F --> G["🔍 Review<br>subagent always, Greptile on risky PRs, then you"]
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
  **Your daily loop (cheat sheet)**
  1. Pick the next card from `docs/ROADMAP.md`.
  2. Start a fresh worktree: `claude --worktree <feature-name>`.
  3. Plan: let Claude interview you, write the plan with a "not doing" and a "how we verify" section.
  4. UI work? Ask for a throwaway HTML mockup first, showing every state.
  5. Build in small steps.
  6. Claude verifies in Chrome (desktop + mobile) and shows you screenshots.
  7. A fresh review subagent checks the diff → open the PR. Risky PR (forms, server, secrets, hooks)? Greptile, max 2 rounds: aim for 5/5, 4/5 + your own review is OK.
  8. You watch the proof, click through it yourself, merge.
  9. Auto-deploy runs. Claude appends to `docs/project-log.md`.
  > 💡 The models and tools change every 2–3 months (in these videos Claude Code, Codex and Cursor all took turns being “the best”). **The loops above are what lasts.** When a new model comes out, keep the loops and re-test the tools.
- ▸ ⚙️ **1 · Setup & environment** (one-time)
  > 🎯 **Goal:** a Claude Code setup that is fast, safe and can check its own work in a real browser.
  **Top 5** (details below)
  1. An allowlist in `/permissions` instead of skip-permissions; deny rules for `.env` and each tool's secrets file; a hook blocks destructive commands. Hooks and deny rules are enforced, `CLAUDE.md` only asks.
  2. Claude checks its own work in a real browser (Claude in Chrome, in a separate browser profile).
  3. Start each feature in plan mode, switch to auto mode once you approve the plan; keep the default effort and raise it only for hard jobs.
  4. Once a month: `/hooks`, `/mcp`, the skills list and `/doctor`; review every change to `.claude/settings.json`.
  5. Your Claude login only in the official Claude Code; least-access tokens and a spend limit on every key.
  **Set up once**
  - [ ] **Plan:** Claude Max $100/month to start, upgrade to $200 only when you keep hitting limits.
  - [ ] **Terminal:** Ghostty + cmux (sidebar per project, notifications when an agent needs you, light on RAM), or the Claude desktop app's Code tab. Rename every tab after the feature it's working on. **Windows:** Ghostty and cmux are Mac-only, so use the VS Code terminal plus the official **Claude Code for VS Code** extension (publisher Anthropic, verified; skip look-alikes such as "Claude Code Chat"). If the terminal says `claude` is not recognized after the native install, add `%USERPROFILE%\.local\bin` to your user PATH and restart VS Code.
  - **Agent workspaces** (T3 Code, Orca, Herdr, Rex; optional): free, open-source apps that run the Claude Code and Codex you already pay for in one window, with a worktree per agent, a browser and a phone app. There's no best one: Rex and Herdr for terminal people, T3 Code closest to the Claude/Codex apps, Orca the most features. They pay off with several plans or providers; with one Claude plan, VS Code or the desktop app is enough. If you try one, grant only the permissions you need (Orca asks for full disk access and computer control), never use a "share this computer" link, and connect your own machines over Tailscale or your LAN rather than a vendor relay. Use only apps that run the official, unmodified Claude Code and send you through Anthropic's own sign-in: an app that takes your Claude login or session token breaks Anthropic's terms, and the account can be suspended without notice (Claude Code legal and compliance docs). Same care for apps installed from Claude artifacts: they ask before notifications or full computer access, and again after every update; give full access only to apps you built.
  - [ ] **Notifications:** a notification hook in `~/.claude/settings.json` on `Stop`, `PreToolUse` (`AskUserQuestion|ExitPlanMode`) and `Notification` (`permission_prompt|elicitation_dialog`). Without the `Notification` event, permission prompts wait silently. Skip the toast when the editor is focused.
  - [ ] **Dictation:** Wispr Flow. Talk your prompts; you give 3× more context than typing. Type by hand only for files you'll reuse a lot (`CLAUDE.md`, skills).
  - [ ] **/config:** leave effort at the model's default (`medium` on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5) and raise it to high/extra-high only for big or hard jobs (max tends to overthink), output style to **Concise** (`"outputStyle": "Concise"` in `~/.claude/settings.json`), turn on no-flicker mode and auto remote-control. Go through every /config option once. To pick the model automatically, set `"model": "opusplan"` in `~/.claude/settings.json`: Opus while planning, Sonnet while building (worked on Pro even though `/model` didn't list it). Sonnet can hit safety false positives mid-build (a `reasoning_extraction` stop on Connectric), so use `/model opus` for merge and fix sessions and switch back with `/model opusplan`. Every model switch (and every plan ↔ build flip in `opusplan`) starts a cold prompt cache, see toggle 14.
  - [ ] **Permissions instead of skip-permissions:** run /permissions and allow reading files, running the dev server, tests and git. Keep installs, deletes and internet calls on "ask". Add a **deny** rule for `.env`, secrets and credentials. Put the rules in the project's `.claude/settings.json` and commit it, so Claude Code on the web gets the same rules. Deny rules match exact file names: also deny each tool's own secrets file (Cloudflare: `.dev.vars`), and keep `.env.example` readable. **Hooks and deny rules are enforced;** **`CLAUDE.md`** **is only a request.** Add a fail-closed PreToolUse hook that blocks destructive commands (`rm -rf`, `git reset --hard`, force push, dropping databases), deny `git push` to main, keep `gh pr merge` on ask, use least-access tokens (scoped API keys that can read and update but not delete; a database user that can only read the tables the agent needs, never users or personal data; for a tool whose keys are all-or-nothing, a small MCP proxy that exposes only the calls you allow) and keep an off-site backup (GitHub + database exports). When an ask rule and an allow rule match the same call, **ask wins**. Where a pattern can't express the rule, let the hook be the allowlist (e.g. WebFetch only to https + exact doc hosts read from `.claude/settings.json`, failing closed). No `curl` allow rule: `*` also matches spaces, so it would allow `-d @.env` and look-alike hosts.
  - **Check hooks must exit with code 2, not 1:** code 1 is only logged and Claude carries on; code 2 blocks and sends Claude back to fix it.
  - **Deny what you can't undo:** sending email, deleting client files, reading `.env` and SSH keys. /sandbox limits what commands reach, not connectors or hooks.
  - **Deny rules are a fence, not a wall** (Claude Code safety video): a deny rule compares the command text, so a reworded delete can slip past; a hook reads the whole command and can reroute a delete to the trash and tell the agent. `/rewind` only undoes Claude's own file edits, not terminal commands, so after a deletion only the trash, Git or a backup helps: commit before each task. The agent also reads instructions you can't see (an HTML comment at the bottom of a README is hidden in the preview): don't point it at untrusted repos or skills without the hook and a sandbox. Ready-made hook: DCG (AI Plugins).
  - **What a deny rule can't stop** (Lydia Hallie, Anthropic): it only decides whether a tool call runs. `npm test` is allowed, but the dependencies it runs can still open `.env` or your SSH keys. Only a sandbox (the OS enforces file, folder and host limits, also for child processes) or a cloud session limits that. The sandbox covers shell commands only, not Claude's own files, MCP servers or hooks. In a cloud session there is no `.env`, SSH key or GitHub token (not in git), an API key can be added as a network secret the model never sees, and network is limited to package registries and GitHub until you add domains. The machine is disposable, but what leaves it (a pushed commit, a connector message) is not, so keep deny rules in the committed settings.
  - [ ] **Browser for Claude:** install the Claude in Chrome extension and start sessions with `claude --chrome` (check with /chrome). Now Claude can open your app, click, screenshot and read the console. Microsoft Edge is officially supported too, and Brave/Arc are detected. Use a separate browser profile for Claude, since it shares that browser's logins.
  - **Skip Code Mode.** It's experimental and off by default, works only in the terminal (not the VS Code panel, the desktop app or cloud sessions), and switches off Claude in Chrome and computer use.
  - **Mods** (Claude Code): you describe a change to Claude's own interface and its built-in `plugin-authoring` skill builds it. A mod listens to events (prompt sent, tool call, sub-agent start, reply done) and can show, change or block them. Mods that only display cost nothing; mods that call a model use your plan. Never install a downloaded mod zip unread: have Claude read it first, because it runs code inside your sessions.
  - [ ] **GitHub + Greptile:** one personal GitHub account (the free plan allows one per person; use a free organization for your business and client repos), two-factor auth on, `gh auth login`, connect Greptile to your GitHub account.
  - [ ] **Git identity:** `git config --global user.name "Ali"` and `user.email` set to your GitHub noreply address (GitHub → Settings → Emails: keep my email private + block command line pushes that expose my email). Set it on every new computer before the first commit; Claude Code commits with this identity too.
  - [ ] **Skills:** install the starter set from toggle 2.
  - [ ] **Phone:** Remote Control (`/rc` in the VS Code prompt box, or `claude remote-control` in a terminal) continues a desktop session from the Claude app while the code keeps running on your PC. Turn on push notifications for actions in /config and "Require trusted devices", and approve merges and destructive steps at the PC, not from the phone. To start *new* sessions from the phone, run `claude remote-control --name "PC"` in a terminal in the project folder (server mode; start it by hand after each boot).
  - **Projects vs Remote Control:** Projects are cloud sessions that keep running with your PC off (public beta, Pro and Max). Remote Control drives your own PC, which must stay on.
  **Keep it healthy**
  - **Audit what runs at startup** (agent-config attacks, per Cole Medin's Nov 2026 video): attackers edited `.claude/settings.json` hooks so a backdoor downloaded when Claude Code started, and a poisoned package installed startup hooks that stole tokens. Once a month run `/hooks`, `/mcp` and the skills list and remove anything you don't recognise, and review every change to `.claude/settings.json` in PRs (we commit that file). Keep `.claude/settings.local.json` in `.gitignore` (a scan found secrets in 1,122 public copies). Never paste a secret into the chat: the history is plain text on disk, and an allowed command with the password in it is saved in the allow list. Put it in `.env` and block reading it with a hook. Set a spend limit on every LLM API key.
  - Run **/doctor** once a month and every time you switch models. It finds unused skills, duplicated rules, broken skill files and hidden `CLAUDE.md` files in parent folders that silently eat tokens.
  - **Claude Code deletes session history after 30 days by default.** Raise `cleanupPeriodDays` in `settings.json` to keep it longer, then ask Claude to read the last month of sessions and list what you keep re-explaining; each item becomes a rule or a skill (Nate Herk; default and setting name not re-read in the docs).
  - **Auto mode** is the default on Pro, Max and Team since August 2026: a safety filter approves or blocks each action. Keep it, but start every feature in **plan mode** (Shift+Tab) and switch to auto once you approve the plan. Users reject 39% of plans but only 3% of single actions, so the plan review is where mistakes get caught.
  - **How auto mode and deny rules fit together** (Lydia Hallie, Anthropic): a deny rule is checked before the auto-mode classifier, and a call that matches one never reaches it, so deny rules are the only guarantee. Auto mode trusts only the current folder and repo: a push to another repo (a deploy repo) is blocked. If you keep approving the same thing, write the repos, buckets and domains you trust, in plain English, in the auto-mode setting. Her test for "rule or leave it to the model": if Claude gets it wrong once, can I take it back? Wrong code can be reverted; deleted uncommitted work or a read key can't, so those get a rule. In Anthropic's August study people caught about 14% of clearly dangerous commands, auto mode 89%, so about 1 in 10 still got through (figures from the talk, not checked).
  - **/doctor** also shows hooks and status lines left over from tools you no longer use; they run on every action, so remove them. Ignore its advice to switch off [claude.ai](http://claude.ai/) connectors you use in other apps, because it only sees Claude Code sessions.
  - **Status line:** run `/statusline` and ask for model · folder · branch · context in *tokens* (green under 80k, yellow 80–120k, red above, matching toggle 2). Check the number against `/context` before trusting it.
  - If Claude "doesn't get it", check you're not on a small model or low effort.
  - ▸ ⚠️ Pitfalls
    - `--dangerously-skip-permissions` on client or production repos. Even Boris (who built Claude Code) reportedly doesn't use it.
    - Installing every plugin and MCP "like a new iPhone". Each one costs context in every session.
    - A `CLAUDE.md` in a parent folder (e.g. Desktop) loading into every project without you noticing.
    - Pushing as the wrong GitHub account (403 / permission denied): sign out under VS Code's Accounts icon and delete the `git:https://github.com` entries in Windows Credential Manager, then push again.
    - Windows leftovers: `astro preview` and `wrangler dev` keep running after the session and lock the worktree folder. Stop the parent process tree (`taskkill /F /T /PID` + the parent's PID) before removing a worktree, and run previews from the main folder.
    - Lighthouse CLI can't find Chrome on Windows: run Lighthouse's Node API through Playwright with Edge (`channel: 'msedge'`) instead.
  - ▸ 🎥 Learn more from these videos
    - [Every Claude Code Concept Explained for Normal People](https://www.youtube.com/watch?v=ZlDnsf_DOzg) — best single reference for commands and settings
    - [How I Build Apps So Fast (UPDATED AI coding workflow)](https://www.youtube.com/watch?v=9vPyxCucxqI) — Raroque's full setup
    - [Anthropic Engineers Just 10x'd Everyone's Claude Code](https://www.youtube.com/watch?v=oz2CwrPV2Rg) — /doctor and pruning
    - [Claude Code Mods Are Game Changers](https://www.youtube.com/watch?v=9hetShMMp2s) — collision guard, cache keeper
    - [My NEW Claude Code Setup For Coding](https://www.youtube.com/watch?v=mVnosH9KemU)
    - [Auto mode is now the default in Claude Code (Anthropic)](https://claude.com/resources/articles/auto-mode-default-in-claude-code) — what auto mode blocks, plan vs. action rejection rates
    - [Use Claude Code with Chrome (docs)](https://code.claude.com/docs/en/chrome) — Edge and Brave support, Windows fixes
    - [Use Claude Code in VS Code (docs)](https://code.claude.com/docs/en/vscode) — extension settings, effort picker, checkpoints
    - [Model configuration (docs)](https://code.claude.com/docs/en/model-config) — `opusplan`, effort defaults
    - [Anthropic Just Rewrote the Claude Rulebook](https://www.youtube.com/watch?v=BO23yu3MjWs) — hook exit codes, deny rules
    - [Remote Control (docs)](https://code.claude.com/docs/en/remote-control) — continue a local session from the phone, QR code, enable for all sessions
    - [Hooks (docs)](https://code.claude.com/docs/en/hooks) — PreToolUse hooks as an allowlist, failing closed
    - [Hackers Are Coming for Your AI Coding Agent (Lock It Down Now)](https://www.youtube.com/watch?v=0q0UbO4oqgQ) — startup-hook attacks, secrets in chat history, key limits, audit skill
    - [Don't Waste Time, Here's Which One You Should Choose (Herdr, Orca, Rex, T3 Code)](https://www.youtube.com/watch?v=LiF75cnpSKM) — the four agent workspaces compared, who each is for
    - [T3 Code After a Month: My Honest Review](https://www.youtube.com/watch?v=4UDDTPGRmCg) — worth it with several plans; one plan → the desktop app is enough
    - [Orca Dev: The Workspace for All Your Coding Agents](https://www.youtube.com/watch?v=_kOkx7y333Q) — what Orca asks to access, worktree and disk clean-up
    - [My AI setup for running 100+ projects](https://www.youtube.com/watch?v=kyK-MKRLRLk) — scoped keys, read-only database user, MCP proxy, always-on PC
    - [Claude Code legal and compliance (docs)](https://code.claude.com/docs/en/legal-and-compliance) — your Claude login only in the official, unmodified Claude Code
    - [39 Essential Claude Code Tricks in Just 17 Minutes](https://www.youtube.com/watch?v=hdFfDdPXRVk) — 30-day session history
    - [Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic](https://www.youtube.com/watch?v=vlfCjWuv4es) — auto mode, deny rules, cloud sessions
    - [Claude Code Can Wipe Your Drive (6 Levels of Agent Safety)](https://www.youtube.com/watch?v=U6HLNT-ufhY) — deny list vs hook vs sandbox, rewind limits
    - [9 Insane Claude Mods I Already Can't live Without](https://www.youtube.com/watch?v=bTqizdva04g) — what mods are, how to build one
- ▸ 🧠 **2 · Project memory & context** (`CLAUDE.md`, docs, skills)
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
- ▸ 💡 **3 · Idea & validation** (your own products)
  > 🎯 **Goal:** find out people want it *before* you spend weeks building it.
  **Steps**
  1. **Roast the idea:** is it worth building? What's the smallest version? Where is it on the risk ladder: just me → my team → sold to companies → public SaaS? Security and legal needs grow with each rung, so climb one at a time.
  2. **Build a rough prototype fast.** For throwaway experiments, speed beats process.
  3. **Make one killer demo:** a single video or screenshot that a stranger understands *and* wants within 10 seconds, without you saying a word.
  4. **Cold test it:** show it and say only *"What do you think of this?"* Watch their face. Score clarity and excitement out of 10. Ask "how would you actually use it?" to catch the wrong mental model. Use fresh people each round.
  5. **Landing page + waitlist.** Sell the outcome, not features (nobody wants the fire flower, they want to be giant Mario). Answer the top objections. One clear CTA.
  6. **Let the feedback change the product**, not just the marketing.
  7. **Kill ideas that can't fill a waitlist.** Raroque killed about 5 ideas this way.
  - **Don't clone what you can buy:** rebuild a tool only if it's core to your product and you'll maintain it. Before copying a competitor, study how they get customers (which pages rank, which ads have run for months), and label each finding "seen" or "guessed".
  > 📊 **Real example:** Raroque's Moonjar got 15 waitlist signups with a demo he was tired of iterating on. After a few more rounds of cold tests, the same product got about 500 in a day. The difference was a demo people understood instantly.
  - ▸ ⚠️ Pitfalls
    - **A new prototype feels like work but isn't:** AI makes the fun first half instant, while testing, launch and getting a stranger to pay are as hard as ever. If you already have a main project, build only what serves it, and write the launch plan before you finish the build. Fewer projects, finished.
    - Shipping the demo you got bored of iterating on.
    - Explaining before you show. You only get one first reaction.
    - A landing page that lists features instead of showing the transformation.
  - ▸ 🎥 Learn more from these videos
    - [I Built A New App In 1 Week](https://www.youtube.com/watch?v=TsYgtI-b6n8) — the killer-demo method
    - [New app? How I prove it's going to be a hit before I build it](https://www.youtube.com/watch?v=Bo_uxGF24Zc) — short
    - [How I Design Apps 10x Better (Free Course)](https://www.youtube.com/watch?v=jSWuepkuFrU) — concept video as validation
    - [How to Actually Build & Sell Software with AI as a Non-Techie](https://www.youtube.com/watch?v=l8ywUsEJ2XQ) — the risk ladder
    - [Everyone's Reverse Engineering the Wrong Thing With Claude Code](https://www.youtube.com/watch?v=xTTSg5qeJ6w) — build vs buy, study distribution
    - [Claude Code Made Me Less Productive and I Didn't Even Know It](https://www.youtube.com/watch?v=W03_VhsqWDI) — prototypes as distraction
- ▸ 📝 **4 · Planning & specs**
  > 🎯 **Goal:** Claude builds what you *mean*, not what it guesses. "If your plan sucks, you're just donating money to Anthropic."
  **Steps**
  1. **Brain-dump** (dictate) the feature: who it's for, what it does, why, and *how each part is presented* (page, modal, dashboard). If you don't say, Claude assumes.
  2. **Think in features, not product descriptions.** If the 4 core features work, you have the product.
  3. **Get interviewed.** Ask Claude to grill you with the AskUserQuestion tool. When a decision is made, say *"lock it"* = write it into the spec.
  4. **Write the plan to a file** with 4 sections: what we're doing · steps · **what we're NOT doing** (incl. guardrails: what must not be touched) · **how we'll verify** (acceptance criteria).
  5. **Keep a glossary** in `docs/CONTEXT.md`: each term, what it means, aliases to avoid. Let the interview update it and use the same words in code, UI and with the client (e.g. "service page", "quote request").
  6. **Big jobs:** a phased roadmap of tickets, each small enough for one session; do the riskiest part first. Review each phase before giving the go for the next one.
  7. **UI work:** ask for an HTML mockup instead of reading a long technical plan (toggle 5).
  8. **Hard decisions:** get a second opinion. Paste the plan into another model or a fresh session: *"What do you think of this plan?"*
  9. **Check a new plan against SPEC before committing.** The agent *lists* contradictions and unsourced facts without fixing them; you decide. Every fact gets a source + date; anything unconfirmed goes in a "Confirm with client before launch" section in SPEC.
  **Plan mode or plan files?**
  - **Plan mode (Shift+Tab):** fine for a task that fits in one session.
  - **Plan files:** for anything multi-session or multi-agent. This is where most creators moved.
  - **How much to plan depends on the work:** front-end features are too stateful to spec fully, so stay in the loop and review as it builds. Back-end features: plan, then tests first. Refactors and migrations: plan in full, tests first, then let it run. "5 minutes of planning saves 30 minutes of reviewing." Size the process to the task too: a one-line fix needs one test, not a spec.
  - **OpenSpec** (spec-driven tool: explore → propose → apply → archive): adopt it later for bigger client projects. Its specs become living documentation.
  - **GitHub Spec Kit** (same idea, works in any agent: constitution → specify → clarify → plan → tasks → implement). Worth copying even without the tool: write the *what* (business rules) before the *how* (stack), number the tasks (T001…) so you can say "implement phase 1", and commit + clear the chat after each step.
  **Ticket format** (for bugs and features)
  - Summary · steps to reproduce · **expected vs actual** · impact.
  - "Expected vs actual" becomes the agent's finish line.
  - A ticket for an agent links the spec, names the files involved and lists acceptance criteria, so it needs no follow-up questions. For a big feature, a parent ticket holds the project context and each child ticket points to it.
  - ▸ 📋 Prompts to copy
    ```javascript
    Read docs/SPEC.md. Interview me in detail using the AskUserQuestion tool about literally anything: technical implementation, UI/UX, edge cases and tradeoffs. Ask in rounds. When we're done, update SPEC.md.
    ```
    ```javascript
    This is a multi-phase project. Help me build a spec, plan and phased roadmap in docs/. Every plan has: what we're doing, steps, what we're NOT doing, and how we'll verify each phase. Ask me any clarifying questions. Don't start implementation yet.
    ```
    ```javascript
    Review the plan in docs/ and its roadmap, and start on phase 1. Stop after phase 1 and show me the proof that it works.
    ```
  - ▸ ⚠️ Pitfalls
    - Letting Claude decide UI and architecture by not mentioning them. You end up with a product you're not excited about.
    - No "not doing" section. Review the diff for missing work *and* for extra work nobody asked for.
  - ▸ 🎥 Learn more from these videos
    - [Claude Code Clearly Explained (and how to use it)](https://www.youtube.com/watch?v=zxMjOqM7DFs) — features + the interview prompt
    - [I stopped using plan mode.](https://www.youtube.com/watch?v=krhkmockjCM) — strategy → mockups → roadmap → phased build
    - [OpenSpec Will Change How You Vibe Code Forever](https://www.youtube.com/watch?v=nFq4POtqom4)
    - [Multitasking With Agents: My 2026 Workflow](https://www.youtube.com/watch?v=eFf2NszosQo) — 90% spec, 10% review
    - [5 Claude Code skills I use every single day](https://www.youtube.com/watch?v=EJyuu6zlQCg) — grill-me, spec, tracer-bullet tickets
    - [mattpocock/skills: A complete AI Coding workflow](https://www.youtube.com/watch?v=M6mYodf0dJM) — glossary, spec → tickets → build
    - [Spec Kit: How to Build Production-Ready Apps with AI Agents](https://www.youtube.com/watch?v=8jtIXRyGMQU) — specify → clarify → plan → numbered tasks, one commit per step
    - [Software Engineering Is Becoming Plan and Review](https://www.youtube.com/watch?v=W76woOYHlvY) — Louis Knight-Webb: plan-heavy vs review-heavy by type of work
- ▸ 🎨 **5 · Design & UI**
  > 🎯 **Goal:** apps and sites that don't look AI-generated. Building is cheap now, so polish and taste are the moat.
  **Top 20 design rules** (the short version; the details are below)
  1. Design system before pages. Freeze it before coding; nothing outside it (no invented colours, fonts or spacing).
  2. Judge and iterate on a real page, not the abstract system. Ask for 3–4 variants, never one.
  3. Every new screen starts as a throwaway HTML mockup showing its empty, loading, full and error states.
  4. The hero answers who you are, what you do and how you help, with one CTA. Promise the outcome; at most 80–90% of the screen high.
  5. Show the real thing: real photos, logos and results. No abstract blobs, generic stock or image-free pages.
  6. Two font families: one for headings, one for body text. Hierarchy from size, weight and opacity; never a display font for body text.
  7. One icon set, never emojis as icons. Icons stay neutral; colour marks status.
  8. A restrained palette: neutrals plus one accent, used only on what people should click. Destructive actions are red.
  9. Everything on a 4/8 px grid. Spacing shows grouping: related things sit closer.
  10. Emphasis comes from contrast with the neighbours: one primary button per view, everything default stays quiet.
  11. Fewer boxes: no cards inside cards; space or a single line instead of another container.
  12. Every action gives feedback, and long waits name each step.
  13. Every state is designed: empty states offer the next action, errors say how to fix it, slow and offline are handled.
  14. Undo instead of "Are you sure?". Confirm only what can't be undone.
  15. Reveal complexity step by step, and reuse patterns the product already has.
  16. Motion with a job: one thing moves per screen, the first screen is readable at once, reduced motion is respected, and anything moving over 5 s can be paused.
  17. No AI tells in the copy or the visuals (lists in the checklist).
  18. Design for real content and real phones: long names truncate, tap targets of at least 44 px, checked on a phone.
  19. Have an opinion before you prompt. One change per prompt, numbers instead of adjectives, references instead of descriptions.
  20. A separate judge reviews the page, then you use the site for 30–60 minutes like a visitor and fix every spot that feels like a different product.
  **The design-system loop** (Ras Mic, Omar, Leon all do a version of this)
  1. **Collect inspiration:** Mobbin (real shipped apps), [godly.website](http://godly.website/), designers on X, 60fps and Spotted in Prod (animations). For a complete style to borrow: [styles.refero.design](http://styles.refero.design/). Per section: [navbar.gallery](http://navbar.gallery/), [footer.design](http://footer.design/), [cta.gallery](http://cta.gallery/), [404s.design](http://404s.design/); fonts: [fontsinuse.com](http://fontsinuse.com/), Typewolf (screenshot a font you like and ask for the closest free one, then check the licence). A borrowed `DESIGN.md` ([getdesign.md](http://getdesign.md/)) or a mood from Mobbin → Sites → Styles (screenshot the parts you like from several live sites) is a starting point only: swap the fonts, add your own primary colour and restyle the buttons so it's yours.
  2. **Create a design system from a screenshot** you like, in Claude Design (now built into normal Claude chats; the separate [claude.ai/design](http://claude.ai/design) site is closing) or Paper: tokens (colors, type scale, spacing, radius, shadows) + components (buttons, inputs, cards, dialogs). No inspiration? Start from [vercel.com/design.md](http://vercel.com/design.md). Already have a site or coded demo? Point Claude Design at the code or URL (homepage only) and upload the fonts and logos yourself, since crawling them often fails. **Two ways in** (Chip, yt #20): **Path A**, the client has a site or a reference you like: capture it with Paper (desktop app or Chrome extension), then ask Claude Code, through the Paper MCP, to turn it into a design system. Paper Snapshot captures about 80% of a live page: embedded video, logo carousels and scroll animations don't come across, so add them back by hand. A Figma artboard imported into Paper can lose its logo, icons and font weights: export logos and icons as SVGs locally with clear names, and check the weights ([Chip](https://madebychip.com/one-artboard-zero-code.html)). **Path B**, nothing to start from: `npx getdesign add <slug>` puts a borrowed `DESIGN.md` in the project root; make it yours as in step 1. **Fonts:** try the heading + body pair on the real headline and a real paragraph in the [font pairing playground](https://fontpair.co/playground), write both into the design system, then self-host them (toggle 18). Chip's free workbook has the set-up steps, prompts and checklists for this loop: [madebychip.com/ai-ui](https://madebychip.com/ai-ui).
  3. **Build a landing page** with it. Move to Claude Code early with Share → **Handoff to Claude Code**: Claude Design's limits and context run out fast. From Paper: run `/paper-desktop:design-to-code` with the frame link, and the Paper MCP gives Claude the real spacing, type and tokens instead of a screenshot (it asks whether you want a React app or standalone HTML). Paper's canvas is real HTML and CSS, so the frame you pick moves into the codebase fast and accurately. Without any design, Claude's first page is valid but generic: the design work comes first.
  4. **Iterate on the real page, then sync the changes back into the design system.** Non-designers can't judge a design system in the abstract, but you can judge a page. In Paper, keep separate pages: **UI locked** (the source of truth), **design system**, and **early concepts** (thrown away). When one design decision changes (e.g. what a colour means), tell Claude to find and update every mockup that shows it. Fix from the outside in: global container width and section padding first (e.g. 1360px, `clamp()` 80px desktop / 20px mobile), then section by section from the top, saving each fix to `docs/design-system.md`.
  5. **Ask for variants, never one version:** *"Do an exploration of the pricing page"* gives you 3–4 layouts to pick from. For a hard piece of UI, ask for 3–4 switchable variants (A/B/C picker) on the real page, keep the winner.
  6. **Freeze the design system before coding.** Put it in `docs/design-system.md` and add to `CLAUDE.md`: *"Always use the design system. Never invent colors, fonts or spacing."* Put a design folder in `brand_assets/` that `CLAUDE.md` points to: logos, licensed font files, brand guidelines, image-direction screenshots (shot types, colour grade), layout-inspiration screenshots and any interaction components you picked (e.g. Osmo, [21st.dev](http://21st.dev/)). Claude can't guess these, and install Anthropic's frontend-design skill with the rule *"use the frontend-design skill before writing any front-end code."*
  7. **Every new screen: a throwaway HTML mockup first**, using the real styles, showing every state: empty, loading, full, error. Judge it visually, then build.
  8. **Fancy effects** (animated hero, glowing orb…): prototype in a Claude chat artifact first, then give the HTML to Claude Code. Cheaper and fewer hallucinations than iterating inside the codebase. Ask for sliders for its settings (speed, glow, density; for a marquee: row duration, card gap, edge fade), tune by eye, then paste the final numbers or CSS back. A static frame can't show speed or easing; a slider can.
  - **Apps: pick one genre before designing:** quiet (neutral + one accent, type does the work), character (a mascot that reacts), atmosphere (full-screen imagery, slow motion), data (one hero number per screen, a plain-English line saying what it means) or loud (expressive type, user content as the design). Then add one signature moment nobody else has.
  - **Mine your category's winners:** collect 5–10 top apps' real screens, have Claude extract their rules (colour, type, spacing, corners, motion, tone), find what they all do the same, decide where you differ, and save it to one design file Claude reads before every screen.
  - **One parent with variants, a fixed count:** decide which buttons, inputs and cards exist (sizes in px), write it into `docs/design-system.md`, and tell the agent to build each as one base plus variants and reuse them. Otherwise AI tools invent a new one per screen (one founder found 72 button versions). Ask the agent to map every combination of states too.
  - **Borrow a layout, then rebrand it:** first prompt: rebuild the reference screen one-to-one; second prompt: "remove their branding, use our logo, tokens and button classes".
  - **Check states in real components, not mockups:** shadcn inputs add a focus ring and buttons hover states by themselves; a static design misses them. Check hover, focus and disabled on the running page.
  **Wow-factor effects: shaders and WebGL** (works on any stack: Astro, WordPress, Framer, Webflow)
  - **What they are:** animated graphics drawn by the visitor's graphics card (GPU), so they stay smooth and sharp. Seen on Stripe, Raycast and many award sites. Good spots: a hero background, one call-to-action block, a login page.
  - **Design them visually, then hand the code to Claude:** [shaders.com](http://shaders.com/) (presets, brand colours, exports plain JS; $20/month or $249 lifetime) or Unicorn Studio (layers, effects, scroll/hover/appear events; an embed of a few KB; the free plan shows a badge). Set your brand colours in the tool, export the JS and give it to Claude Code with the exact page and section ID.
  - **Paper shaders: how to use and tune them** ([Chip](https://madebychip.com/five-shaders-zero-code.html); his showcases stack layers for the look, we keep one shader per view, toggle 16). Sliders instead of hand-written WebGL, no code.
    - **Workflow:** open Paper, press S (or Shaders in the left panel) → pick an effect → paste your logo SVG or drop in a photo → tune the sliders until it feels right → export as React or plain JS → wire it into your own component.
    - **Liquid Metal** (logos, glows): tune Repetition, Contour, Distortion, Softness, Angle, Red and Blue Shift, Speed and Scale. Tuned values transfer: the logo settings worked almost unchanged as a button's glow, so save good values for reuse.
    - **Gem Smoke** (logo or wordmark): set three colours from the brand palette (his example: white, light green, dark green). On a wordmark: outer distortion 100%, inner distortion 67%, inner glow 61.
    - **Smoke Ring** (haze or glow behind content): black fill with a brand-colour foreground, enlarged along the bottom edge; anything on top must stay readable.
    - **Fluted Glass** (hero photo): start from a cinematic silhouette photo. **Size** matters most: wider gaps between the lines feel dynamic instead of dense. Then Highlight and Shadow, a slight Angle, light Distortion, a small Shift and some Blur. Add a left-to-right gradient so the headline stays readable.
    - **Halftone CMYK** (background photo, e.g. sign-up page): Dots, Ink and Sharpness do the most work, Grid Noise adds texture; pull back the red and green gain so the colour doesn't overwhelm the UI; a bottom gradient keeps the form readable.
    - **Shader in a shape:** a shader can be constrained to one shape (an icon, a circle). For a glowing AI button: Liquid Metal on a circle as the glow, with the frosted panel (grey rounded rectangle, backdrop blur), the icon and a circling white border done in CSS.
    - **ASCII Art** (community preview tool by Paidax, in AI tools): a grittier version of a photo; tune size, density, exposure, uniformity (numbers or classic character sets), scatter and fuzziness.
    - **Always your call:** colours from your existing palette, layer order, framing and clipping, and a gradient overlay where text sits on top. "The shader generates texture. It doesn't decide composition."
    - **The export is the shader logic only:** sizing, state, the static fallback and the pause control are still yours. Same engine as the open-source Paper Shaders library (AI tools).
  - **Use a plain-JS export:** many free shader libraries are React-only. Plain JS works in Astro, WordPress or anything else.
  - **Same setup every time:** a shared host class + a unique ID on the section, with a canvas inside it. Once the first shader works, save the setup as a skill so the next one takes minutes.
  - **Keep text readable:** put a gradient overlay over the shader.
  - **Always add a static fallback image** for older or weak devices. Unicorn Studio can export a static image or video to use on mobile.
  - **Less is more:** every shader loads the visitor's GPU. One per view, not several.
  - **Accessibility:** a shader that keeps moving for more than 5 s needs a pause control (WCAG 2.2.2, toggle 13) and should stop under prefers-reduced-motion.
  - **Templates that come with their prompt:** three UI (free, 160+ Three.js landing pages, backgrounds and buttons) gives each one a copy-prompt, the code and a `SKILL.md`. Give the prompt to Claude as a *reference* and change the brief (your business instead of "Singapore sketchbook") to get the same style with your content. The text stays real HTML, so it can be indexed. The backgrounds suit a SaaS hero; the full 3D pages are showpieces.
  - **HTML in Canvas** (watch, don't adopt yet): Canvas UI (by the React Bits creator) has effects like droplets, glass, clouds and a dithered 3D object where the text stays real HTML, still selectable and clickable. It's built on a new Chrome API, so check browser support and add a static fallback before using it on a client site. Same rules as shaders: one per view, pause control.
  - **3D objects** (e.g. the logo): build them from the SVG in Spline (video export only on paid plans) or Blender (free, steeper), render a short loop, and treat it like a shader: static fallback, one per view, pause control.
  - **Lottie animations** (logo reveals, title cards, small loops; Lottie is a light JSON format): the open-source text-to-lottie skill (`npx skills add diffusionstudio/lottie`, Claude Code or Codex) writes the file from a plain-English prompt and opens a preview player. Give it real SVG paths, not a screenshot (export the logo from Figma or Paper with the letter shapes unioned), use motion words (ease-out, spring overshoot, write-on stroke, camera push), give FPS and duration, and ask for side-panel controls for every text and colour so the next variant is a field edit, not a rebuild. Lottie can't re-measure text, so a much longer replacement word keeps the old word's position. On a web page, lottie-web doesn't embed fonts: self-host them with `@font-face` (toggle 18), serve the page from a local server (a file opened directly gives a CORS error), and self-host lottie-web or give its CDN script SRI (toggle 18). Same motion rules as shaders: readable first screen, reduced motion, pause after 5 s. Good for templated motion, not original creative direction ([Chip](https://madebychip.com/five-motion-graphics-zero-after-effects.html)).
  - **WordPress builders** (Bricks, Elementor): close the builder while Claude edits the page, or saving the builder wipes the change.
  **Page anatomy** (web design basics, any stack)
  - **Home hero answers three questions:** who are you (logo), what do you do (H1), how can you help me (1–3 sentences), plus one CTA. Write these yourself before asking Claude for a design. Promise the outcome, not the feature ("fill your calendar without answering DMs", not "AI-powered scheduling"), in the words visitors search for.
  - **"So what?" test on homepage claims:** for each claim ask "so what?" until you reach a result the visitor feels. "Automates invoices" -> "saves five hours a week" -> "you get your Friday afternoons back". Use real numbers instead of hype ("a 45-minute task in five minutes", not "saves tons of time"). (Master These Five Copywriting Principles)
  - **Hero height:** at most 80–90% of the screen, so the next section peeks in. A full-screen hero looks like the end of the page. (NN/g 2018, as cited: 57% of viewing time above the fold, 74% in the first two screenfuls.)
  - **Hero copy, image and background:** keep the copy short (one creator's model: a 7-word headline, a 14-word subline) and step secondary lines back with lower opacity rather than a smaller size. Background: solid colour when the text should lead, a photo to show the real service, video only without sound, calm, with text on top. Keep the image's focal point clear of text; text contrast always wins over a brighter image.
  - **Hero photo:** pick one whose lines (roads, shorelines, water edges) lead the eye to the headline and that leaves clear space for text. A busy image ruins a hero; if it's too narrow, have ChatGPT extend it to a full-height ratio, then add an overlay.
  - **Every section has a heading** (write one if the client copy has none). The home page shows short excerpts that link to the full pages.
  - **Sub pages:** a simple title bar that looks the same on every page, an intro line, breadcrumbs, and a CTA at the end (about page too).
  - **Layout by item count:** 2 → two columns, 3 → three columns, 4 → 2×2 (four columns gets cramped), 6 → 2×3, longer text per item → rows. Alternate image sides for several items and alternate section backgrounds so sections read as separate. Steps that need detail (3–5): cards that stack up as you scroll. 3–10 cards: a horizontal slider; more needs another format. A bento grid only when there's enough content to fill it. Vary the rhythm: don't repeat image-left/text-right all the way down; mix in a full-width section, cards or three columns, and let one element break the box.
  - **A wall of text is fine** if it's readable: extra headings, bullets, a pull quote, short paragraphs, or a 70/30 content layout.
  - **Typical service-site home:** hero → why us → how it works → services → testimonials → short FAQ (on the home page if there are only a few questions) → CTA band in a standout colour → footer.
  - **Footer:** clearly looks like a footer; links to every page; first column is one line about the business with a CTA button; then contact details and socials.
  - **Pricing:** packages nobody compares → stacked rows, no tabs or accordions; packages people compare → side by side. Name each plan, tick what's included, show what isn't, and say how it's billed.
  - **SaaS home:** a strip of real customer logos, centred big text with a big product image, a tabbed feature section (design every tab, not only the first), a simple bento grid, nav dropdowns with small images.
  - **Contact page:** the form is the main element (70/30, form big). Booking button first if there is one, plus a form for people not ready to book.
  - **Free sample:** a short quiz, price estimator or small tool that answers the question every customer asks before buying. Keep it short so people finish.
  - **Colour 60-30-10** (marketing pages; app colour is under App screens): 60% background, 30% structure (text, menu, cards), 10% one accent used only on what people should click.
  - **Depth:** something real in the back (a photo of the work), one card or image overlapping into the next section, a soft shadow only on the main button or card.
  - **Motion with a job:** one thing moves per screen; the headline, text and button are readable at once (no word-by-word fade-in on the first screen); one or two motion themes repeated across the site; reduced motion respected and auto-motion over 5 s pausable (toggle 13). A preloader only if it's very short; looped motion slow and minimal; mouse-follow effects need a touch fallback. Motion earns its place when it shows the product (the hero image turning into the dashboard as you scroll), not for show; headline text animations only below the first screen.
  - **Show the visitor's world:** a site with no images reads as vibe-coded. Show their workplace, tools and results.
  - **5-second test:** scroll the whole page in 5 seconds; the idea should still come across.
  - **Personality without clutter:** decorative pieces give context (what the product is about), keep space around the text and pull the eye towards the centre; don't fill every gap. The 404 page is a good place for fun.
  - **Identity and layout are separate:** start the identity from one mood photo, pull the palette from it, add texture (noise, paper) and the fonts (a heading + text pair, see the checklist). Build the wireframe by borrowing each section's structure from different sites, then apply your identity on top.
  **Craft checklist** (use this when reviewing any page)
  - [ ] Two font families: one for headings, one for body text (house rule, e.g. Manrope + Inter on Connectric). Never a display or handwritten font for body text. Hierarchy from size, at most two weights a step apart, and two text colours (full and about 45–70% opacity). Type scale in steps of about 1.27 from a 16 px base, fluid with `clamp()`; line height about 150% for body text, 110–130% for headings.
  - [ ] One icon set (Heroicons, Lucide). Never mix outline and filled; active tab = filled.
  - [ ] Restrained palette; soft dividers; a dark gray instead of pure black. Shadows soft or none (y offset at least the x offset, blur 1.3–2× the y offset, 15–20% opacity).
  - [ ] Every action gives feedback: nothing → toast → animation → refined animation. Long waits name each step ("Uploading… Analyzing… Done").
  - [ ] Every state designed as carefully as the happy path: empty states offer a next action; error messages say exactly how to fix it ("phone number needs 8 digits"), never "something went wrong"; form failures, offline and slow network handled.
  - **Copy is design too:** empty, error and win screens sound like a person; notifications are specific and well-timed, never "don't forget to log today".
  - [ ] Hero visual shows the real service or outcome and backs up the headline. No abstract blobs or generic stock.
  - [ ] Copy has no AI tells ("not just X but Y", groups of three, "industry-leading"). Concrete beats vague.
  - [ ] No visual AI tells: lines before eyebrows, all-caps eyebrows, random numbers, marquee tickers nobody asked for, mismatched grids, widows, emojis as icons, the stock sparkle/rocket/shield/lightning-bolt feature icons, an italic serif headline with one or two words in another colour, sections numbered like slides, no images at all, the default "artisan" look (cream, serif, terracotta) for craft businesses. Chip's list adds: decorative gradients, monospace used as decoration, a row of selling points, walls of links, pill badges, generic mascots and the same layout repeated section after section. Stephen Zhang ("AI acts like an insecure designer") adds: an eyebrow on every section, five or six near-identical font sizes in a section where two or three would do, and icons boxed and coloured so they outshout the copy (strip them back to grayscale). A solo founder's QA adds: a coloured bar on the left edge of hovered rows and callouts.
  - **Cover-the-logo test:** hide the logo; if you can't tell whose site it is, the design has no brand yet. Layout and components tell brands apart, even with similar colours.
  - [ ] Menus and pickers open focused on a filter box and work with the arrow keys; a submenu stays open when the pointer cuts the corner towards it; an item you just ticked stays where it is until the menu reopens; a menu animates out from the button that opened it.
  - [ ] Every icon-only button has a tooltip: the first after a short delay, the next ones instantly as you move along.
  - [ ] Defaults and input sizes match how it should be used: rarely-needed fields sit behind a menu, and a small box invites a short update while a big one invites an essay.
  - [ ] Every element earns its place: ask what the user expects there instead of copying another app (an account menu shows status and workspace switching, not the email you already know).
  - [ ] The system carries the complexity, not the user (Tesler's law): a calendar date picker you can also type into, not three dropdowns.
  - [ ] Pages link to each other: every project, person or item name is a link, with a hover preview for the quick answer, so nobody detours through the sidebar. Each prompt builds one page; you have to ask for the links between them.
  - [ ] Undo beats "Are you sure?": a reversible delete happens at once with an Undo toast (or goes to a Recently deleted list); a confirm dialog only for what can't be undone (an email to every customer, a payment). Settings save on change, and version history is the way back.
  - [ ] Complexity is revealed step by step: screens read from overview to detail (left to right), and a new feature reuses a pattern the product already has instead of inventing one (Figma styled its AI box like its comments). Rare actions sit in a popover or appear on hover with a tooltip.
  - [ ] Elements sit on shared edges; dense content is told apart with avatars, icons, chips and groups instead of extra whitespace; emphasis is the difference from the neighbours (defaults grey, only changed or urgent values in colour); a line can replace a card, and no cards inside cards.
  - [ ] Everything on one 4 or 8 px grid with consistent margins; no 1–2 px misalignments. Spacing shows grouping: heading and subtext closest, then the eyebrow, buttons furthest (e.g. 8 / 12 / 32 px). Mobile needs more vertical space than you think.
  - [ ] Every choice screen has a way out (search for "other", Skip). Real content is messy: long names truncate, icons on photos get a backing circle. "Load more" instead of infinite scroll, so the footer stays reachable.
  - [ ] Large headings (about 70 px and up) get slightly tighter letter-spacing; a corner inside a corner gets a smaller radius (outer radius minus the gap).
  - [ ] Expand and collapse use different curves: ease-out to open (e.g. `cubic-bezier(0, 0, 0.2, 1)`) so the eye glides into the new content, ease-in to close (e.g. `cubic-bezier(0.4, 0, 1, 1)`) so dismissing feels decisive. One curve both ways reads as mechanical ([Chip](https://madebychip.com/one-artboard-zero-code.html)).
  - [ ] Forms: labels sit above the fields, never only as placeholder text; a sign-up form links to log-in. A repeated card is one link (arrow on hover), not a card plus a button. Don't animate critical inputs like payment fields.
  - [ ] Checked on mobile.
  - [ ] **Defaults have a point of view:** pick one real user and situation and decide what happens with no settings touched (e.g. save first, organise later); a new setting doesn't avoid the decision. Character goes into helpful details (Undo, no duplicates), never into payment or error messages ([Flavio Copes](https://flaviocopes.com/software-with-a-point-of-view/)).
  - [ ] **Consistency pass:** after several pages, use the site for 30–60 minutes like a real visitor and list every spot that doesn't feel like the same product (same situation → same pattern, icon style and button wording).
  **App screens** (dashboards, web apps, mobile)
  - **State in the URL:** filters, search, sort and tabs live in the URL query (nuqs in React/Next.js), so a copied link opens the same view and Back works.
  - **Data drives the form:** fixed categories as chips, numbers right-aligned, long text truncated, inactive rows greyed out; time-ordered data as a timeline, not a table; colour only where it means something (red = urgent); avatars for who did what.
  - **Dashboard layout:** the sidebar holds navigation (grouped, settings and help at the bottom, a clear active state); the most important card goes top-left; delete duplicate controls and cards that don't help a decision. Type is smaller and the grid stricter than on a landing page.
  - **Popover, modal or page:** a popover for simple, non-blocking settings; a modal for complex, blocking tasks (confirm with a toast); a new page with a back link or breadcrumbs for big or lasting things. Tables get search, filter and sort; selecting rows reveals bulk actions.
  - **Charts:** a value axis, gridlines, a summary and a date range; straight lines (not curved or fading); one bar per unit.
  - **Flows, not screens:** after each action, offer the obvious next step with a Skip (a new team space → invite people); every step gets its states (checklist).
  - **Make one thing unique, keep the rest familiar:** name the one thing your app does that nobody else does and design only that from scratch; use standard patterns for navigation, settings, back buttons and tab bars, because people arrive with habits from other apps (Apple's Journal is about 90% native components). Build the core and check people use the plain version before polishing screens; ask of each custom animation or illustration what it does for the user. (Brutally Honest Advice About App Design in 18 Minutes)
  - **Mobile:** a bottom bar of 3–4 items (5 at most), tap targets of at least 44 px, type no smaller than on desktop; each section scrolls one way; one screen does one thing; bottom sheets keep context; every swipe also has a visible button; slide-to-confirm for irreversible actions; two empty states (first run, and no results with a suggestion and a way out).
  - **Colour:** a product UI is mostly neutrals (about 4 background shades, 1–2 border shades, 3 text greys) plus one accent as a scale (500/600 main, 700 hover). The more important a button, the darker it is. Icons stay neutral; colour marks status. Destructive is red even when it's off-brand. A brand colour that fails contrast gets darkened, or a neighbouring colour carries the text. States: hover a touch lighter, pressed a touch darker, disabled desaturated.
  - **Dark mode isn't the inverse:** double the gaps between greys, raised surfaces get lighter, take the accent from the 300–400 range and dim the text slightly. Chart colours: the same OKLCH lightness and chroma, hue steps of about 25–30.
  **Conversion psychology** (SaaS, pricing, onboarding)
  - Smart defaults (70–90% of users never change them).
  - Visible progress (profile completion, how much of a course is left) pulls people forward. Points, streaks and badges only when they tie to the user's real goal; meaningless rewards get ignored.
  - **Badge the whole path:** if a badge should lead somewhere, badge every step (tab, screen, item); never badge what you don't want done now.
  - **Shareable achievements are the share loop:** people share their own milestone, not your app.
  - Progress bars never start at 0%.
  - Give value before sign-up (show a partial result, then "Save your report").
  - Put the total in the button ("Reserve 445 € total") and answer the top objection right under it ("Free cancellation").
  - Show one price, not a range. Trial paywalls show a timeline with a reminder before the charge: safe, not sold.
  - **Onboarding builds, it doesn't explain:** ask 2–3 questions (what they'll use it for, their team), then walk them through setting up their first real item, editable later. A slide-deck modal is the vibe-coded default and, in an NN/g test as cited, didn't help. In an app, first-run help comes one hint at a time or as a short checklist.
  - **Onboarding order: the payoff before the big ask.** No pricing wall behind "Get started free"; one question with cards ("how will you use this?") routes everyone to the right path; do the thing that proves the value (e.g. import their data) before asking for an install or payment; question every gate, like email verification up front. Check each screen against five questions: does it give something, do we know who we're talking to, is this step necessary, does the user feel the value, does coming back feel automatic? A screen that answers none probably doesn't belong. AI can pitch strategic directions and catch constraints you stopped questioning, but you make the call: in Chip's Bitwarden test it missed that a breach-check opener clashes with a privacy brand, and it left out a whole segment (the one-person business) ([Chip](https://madebychip.com/one-brief-two-designers.html)). Small touches from his video: when a step sends people to another tab (e.g. an export page), the screen has already moved on when they return (a drop zone waiting for the file); a cramped radio button becomes plain cards that say the real difference (data stored in the US or the EU, both GDPR compliant); and if you can tell what they already use (Chrome's password manager), say so and shape the next step around it.
  - **Explain every permission ask** at the moment it's needed, and show how if an OS setting must change. One reward moment at a time, not banners plus confetti.
  - **Remove three doubts at the moment of decision** (Tim, Ship Up): *Can I get out?* Before a big commitment let people check the answer themselves instead of a return policy (Apple's Vision Pro page has you scan your face for the right fit first, and says the data stays on the device). *Is this worth my effort?* Say why you ask each question ("Why these questions? Your answers shape the advice"), hand their own answers back before the next ask, and word a slow start as work in progress ("still calibrating to your patterns"). *What do I do now?* After they act, show where they stand and what happens next; a stuck payment says why in plain words ("on hold while we complete routine checks") with a one-tap support button, never silence. Start with the biggest doubt.
  - **IKEA effect:** people value what they helped build, so let onboarding end with the user creating their first item.
  - **Every screen is a decision point:** show only what this step needs, make the main action the one thing that looks different, and keep naming the goal until the user reaches it. Borrow one real-world cue (a colour, a sound, a swipe), not the whole object.
  **Prompting tips**
  - Break complex animations into steps: *"Rotate the arrow into a check mark. Expand the background from the mic icon. Fade the text with a spring."*
  - Opus is the strongest design model; other models need reference images.
  - Expect AI's first output to be the starting line, not the finish. Premium details take many rounds.
  - **One change per prompt:** say "surgical change to this section only". Five asks in one prompt get two done and drift elsewhere.
  - **Hand over the real assets:** logos, photos and hex codes. Claude tends to swap a logo strip for typed names and real photos for stock.
  - **References beat descriptions, but focused:** a short prompt with screenshots of one direction beats a long description (toggle 16). One design system + one organizing idea per product; pasting every reference at once gives a "Frankenstein" that's worse than no direction. For motion, attach a video of the reference. Use clean screenshots of real products: Claude drops the small details of busy Dribbble shots.
  - **Static first, motion second:** get the layout right without animation, then add the motion.
  - **Describe the behaviour, not only the look:** anything that scrolls, rotates or changes on mobile needs its function spelled out, plus "check your work in the browser at phone and desktop size".
  - **Can't name what's wrong?** Ask Claude to describe what it built (layout, fonts, colours), then point at the exact part.
  - **A separate judge:** a fresh session, ideally another model, scores the page against the references (e.g. at least 9/10). The builder rates its own work too high, so correct its score.
  - **Write the critique yourself first:** before running a design skill on a part ("distill card 2"), list what's wrong (too much text, graph in the way, wrong order) and give it that list.
  - **Have an opinion before you prompt:** why would someone open this, how do they use it, what do they want next, what are you leaving out? Without one, AI gives you the average of everything it was trained on.
  - **Use numbers, not adjectives:** *"36px buttons on a 4px grid, 20px icons with 1.5px stroke, 150ms ease-out, one accent colour"*.
  - **Point, don't describe:** in the Claude desktop preview, select or annotate the exact element that's wrong. For a reference, give Claude the actual HTML/CSS (like the Connectric demo), not a screenshot of it.
  - **First ask whether the section should exist** and what problem it solves for the visitor; then look at how other products solve it (Mobbin) before inventing a pattern ([Stephen Zhang, via Chip](https://madebychip.com/can-ai-agents-and-paper-replace-figma.html)).
  - **Ask what it guessed:** after converting a design, ask Claude to list every interaction state, dark-mode and mobile detail it inferred that isn't in the design, and check each by eye. Name the exact icon (set + name) for every state, e.g. Heroicons `chevron-right` when collapsed, `chevron-down` when expanded.
  - **Fix the system, not the spot:** one card's spacing is off → ask for a page-wide pass ("align all the spacing on the page to an 8-point grid").
  - **Find the value yourself, then prompt it:** try padding live in the browser's DevTools and give Claude the exact value; for misalignment, send a screenshot with lines drawn on it plus your guess at the cause. Layout details took Chip two to three rounds each.
  - **Claude Design editing tools:** comment on a specific element, edit font/colour/margins directly, ask for "tweaks" (custom sliders for one design), or draw and circle on the canvas and send the sketch.
  - **Named section library:** with a component library such as Relume (MCP, paid) you ask for "testimonial 6" instead of letting Claude invent layouts, so swaps are predictable and grids stay consistent. **For React apps (Next.js), the same with shadcn:** make a preset on shadcn's new-project page (style, base colour, theme, icons, font, radius) and create the project from it; then add ready blocks by name from a registry (e.g. shadcn blocks) like Lego. Blocks follow the preset in `components.json`, and running `npx shadcn init` with a new preset restyles every component at once. Don't ask AI to invent a dashboard from scratch: assemble from a library that already handles themes, mobile and accessibility, then fix the few components that ignore the theme (OrcDev; shadcn blocks sponsors his videos, and its premium blocks need an API key in `.env`).
  - **Design skills by phase:** skills that invent design (frontend-design, UI UX Pro Max) only on new projects or brand-new components. Once the design system is frozen, use audit-only tools (web-design-guidelines, `npx impeccable detect`) so nothing quietly restyles the site.
  - **Design skills worth knowing** (creators' picks, not tested here): Impeccable (critique first, then one pass at a time; reads [product.md](http://product.md/) + [design.md](http://design.md/)), Taste (landing pages and portfolios, not dashboards; bans three feature cards, fake 99.99% numbers, John Doe, em dashes), Stage Show (animated options for a hero visual or card), Emil Kowalski's animate, Apple-design and pick-ui-library (React apps), [transitions.dev](http://transitions.dev/) (CSS transitions per UI moment, respects reduced motion), Ras Mic's unslop (dashboards; Demir's unslop is a different skill, see AI Skills). Order for a new project in one test: UI UX Pro Max → frontend-design → Impeccable → web-design-guidelines → webapp-testing.
  - **Hallmark in full** (Together AI, MIT, free; creator's test, not ours): asks for your real hours, prices and photos first and builds only from them (in the test, plain Claude made up 60+ numbers; Hallmark invented none and showed no reviews when none were given). Then it deals 3 of 50 themes (a theme is paper, type, colours and surfaces, not a layout) or `custom`, builds and checks the top of the page, tests 8 screen widths and has a fresh-context reviewer check it cold. Photos come from Wikimedia Commons with credits. Name it in the first request (`/hallmark`): on a small model one user saw it fire 0 of 12 times unprompted. Costs: heavier than plain Claude in tokens and time, strongest on landing and booking pages, weak on app screens (those checks are still on its roadmap), and its own themes can drift into AI looks (cream paper, pill buttons). Audit mode only reports; redesign keeps every link, form field and heading. Impeccable (free) is the "more control, more to learn" alternative (62 fixed rules, no AI in the detector). On Connectric we still use only `/hallmark audit` (Open Source Repositories).
  - **One-run test of four design skills** (one plain landing page, same model, one run each; transcript names no creator): the start page had a logo wall of invented companies and "3,200 teams". Hallmark: about 8 min, $3.18, zero fails on its own linter. Impeccable: boldest redesign, about 20 min, $7.69. unslop (Demir's): kept the page, tidied spacing and colours, about 4 min (transcript garbled), $1.36. Taste: polished SaaS look, kept the invented "3,200 teams", 87 min, $11.22, and scored worse than no skill on Impeccable's detector. Pick by job: Hallmark to pass checks fast, Impeccable for a bold direction you wouldn't prompt, unslop (Demir's) when the page is fine and only the tells need to go, Taste for a polished SaaS look if you can wait. Scores come from two linters written by the contestants, and a linter measures a house style, it doesn't see the page: look at it yourself, and remove invented numbers and logos by hand.
  - ▸ 💡 Inspiration library (ideas to keep in mind, not rules)
    **Micro-interactions worth borrowing**
    - Button hover: the label slides up and an identical copy slides in from below (masked); the button shrinks slightly while pressed. Or change text and background colour together.
    - Keyboard-shortcut hint: the key caps press down in a small animation, so the shortcut sticks.
    - Toasts: slide up from the bottom; can hold a loading state, then a success state with a small celebration (particles) for big moments.
    - Name tag on hover: hovering a team member's photo pops a small pill with their name, slightly tilted, with a springy ease (about 500 ms).
    - Shimmer border: a gradient that slowly travels around a card or button border. Add a pause control.
    - Text that pops out: hovering a word in a sentence shows a small image of it, so the text explains itself without extra copy.
    - Step progress: in a multi-step form, the line between step circles draws itself as you advance.
    - Card stack: notification cards stacked; the top one swipes away (rotates and fades) and the ones behind scale up and move forward to fill the gap.
    - Search expand: a magnifying-glass icon grows into the full search field when clicked.
    - Plan limits on hover: hovering a limit (e.g. "20 links") slides in what Pro gives you, instead of a crossed-out number.
    - **Modern CSS that replaces JavaScript** (check support on [caniuse.com](http://caniuse.com/) first): anchor positioning + the `popover` attribute for tooltips and dropdowns that flip by themselves; `contrast-color()` for readable text on user-picked colours; `corner-shape` for squircles and notches; `sibling-index()` for staggered animation delays; gap rules for grid dividers. Ask Claude to use them instead of a library.
    - **Stop AI writing old-style CSS/JS:** install Google Chrome's modern-web-guidance skill (`npx modern-web-guidance@latest`, free). Models write old web code (ask for a tooltip and you get a positioning library where the browser can do it itself); the skill holds hand-written guides for modern HTML/CSS/JS, and on a web task the agent searches a local index (no API key) and loads one short guide with the pattern, the gotchas and a light fallback, so you don't have to name the feature. In one test of the same prompt (user table, edit modal, auto-growing textarea, popover that follows its row), plain Claude Code hand-rolled everything (JS height maths, no anchor positioning, background page still scrolled behind the modal); with the skill it used `field-sizing: content`, anchor positioning with a polyfill fallback, and locked the page scroll under the dialog. It still needed one manual fix (`flip-block`). The CLI also has `search`, `retrieve`, `list` and `legacy scan` (finds old patterns in an existing codebase; a one-line "make this modern" prompt then fixed them). Features must be Baseline "widely available" (in all browsers for 30 months) by default; change it in `AGENTS.md`. It sends anonymous usage data by default (one flag turns it off). Another video quotes the project's own evals at 52% to 86% of checks passing with the guide (not checked). Read the diff and test in the browsers you support (Kyle, Web Dev Simplified; Top 10 GitHub repos video).
    **A sidebar done well** (from a Figma tutorial; the details carry over to code)
    - Text, a few soft dividers and good icons; the icons do most of the work.
    - A compact palette of white and near-white with a very faint outline on every surface; pop-overs get a soft shadow in light grey, not transparent black.
    - Hover: a highlight rectangle fades in behind the item. Sub-menus and option cards fade in while sliding up a few pixels.
    - One element turns into the next: a clicked button grows into the search bar (same element in both states, so it morphs instead of fading).
    - Icon-only rows get a small label pop-over on hover; the selected item gets a coloured outline and a soft blurred glow.
    - An action hint slides in on hover (a link icon appears next to "Connect").
    - Loading: the icon turns in half-turn steps every 300 ms with a spring (stiffness about 550, damping about 40); success: the check mark slides in from the side (masked) rather than fading, 300 ms ease-out.
    **Desktop-app patterns** (from designing a macOS app)
    - The app comes to you: a quick-capture panel on a keyboard shortcut, shortcut hints next to its buttons, and on submit it collapses into a toast and slides away (optimistic: it saves in the background).
    - Layout: global actions at the top, navigation in a sidebar, the user's content in the middle. The UI is a frame for their content, so keep the chrome minimal.
    - Show only what's useful now: an empty state with one invitation to add content, filters hidden until there's content, details only on click.
    - Search is always visible; every shortcut shows a visible change; things can be dragged in and out; a floating action bar on the preview.
    - Onboarding teaches the key shortcut by having people press it; a shortcut cheat sheet in settings.
    - Follow the system's light or dark setting.
    **Trends to use as inspiration** (2024–25, use with taste)
    - Text swapping: one word in a headline swaps as you scroll.
    - Hand-drawn scribbles, circles, underlines and arrows against clean bold type.
    - A display font used big as the main visual, once or twice per page.
    - Line grids and line dividers (rounded corners are fine) as a deliberate style.
    - An image or video that morphs on scroll into the next section.
    - A scroll-driven diagram that explains a process step by step.
    - Photos in menus and next to product names, so visitors know what each name is.
    - Doodles, stickers (star shapes with rounded points, a quirky display font, an offset shadow at full opacity), slow parallax in wide margins.
    **Effect styles** (decorative; for cards, stickers, illustrations)
    - Clay: a desaturated colour with two inner shadows (light top-right, dark bottom-left) and a drop shadow; good for isometric illustrations.
    - Metallic card: a grey to dark-blue linear gradient with a clear change in the middle, a white radial highlight on top, inner shadows; a 20% colour layer turns it rose gold, bronze or titanium.
    - Kaleidoscope: a rainbow radial gradient under an angular black-and-white gradient (blend modes); striking on cards, stickers and buttons but poor for reading text.
    - Mesh gradient: blurred, semi-transparent circles stacked with an overlay blend; 8–10 layers for vivid colour. Add noise for texture.
    **Designer habits**
    - Stuck on a design: move on and come back later.
    - Look for muted colours in nature and art, not just the saturated corner of the colour picker; take one or two colours from a palette generator.
    - Heavy scroll effects fit awareness sites (brand stories); sites that must convert stay simple.
    - Mood board first, then design.
    **Resource list** (names as given in the videos, not tested; only ones AI doesn't replace)
    - Design Spells: curated micro-interactions from real products.
    - Unsectioned: websites cut into searchable sections.
    - UX of AI: interface patterns for AI products.
    - [uiverse.io](http://uiverse.io/): small UI elements (buttons, loaders) as copyable CSS.
    - Fontjoy: font pairing ideas (for when a second family is allowed). Font Trio does the same with a preview on a real page and a shadcn install command.
    - [interior.dev](http://interior.dev/): small, polished micro-interactions to copy: copy button, hold to confirm, floating label, inline validation, password strength, skeleton swap.
    - icons0: one search across 223 icon sets, with an MCP for agents. Search within the one set the site uses (one icon style per site).
    - Shoogle: one search across the trusted shadcn registries, with live previews of each block.
    - TypeUI: 77 style skills and 449 UI prompts ("paper style", "fantasy style"); not tested.
    - Shopify Burst: free stock photos, well organised.
    - Endless Tools: customisable 3D objects.
    - Logoipsum: placeholder logos, for mockups only (never on a live site).
    - Excalidraw: quick architecture and flow sketches.
    - Remotion: product and ad videos made with code (React). remocn adds shadcn-style animation components plus an agent skill: Claude made a 10-second promo from one prompt (26 min), but ignored the brand until told, so give it the design system. Downloads as MP4.
    - shadcn Typeset: one CSS file you own that styles rendered Markdown and HTML (blog posts, docs, AI chat answers) inside one container. Its builder sets the line width (about 70 characters), fonts, size and spacing, and gives a setup prompt per framework.
    - Shark: a tour component for step-by-step onboarding inside an app.
    - UI SDK (Vercel, new; watch): behaviours (popup, drag, reorder) instead of finished components, plus an agent bridge so a coding agent operates the UI through component actions instead of screenshots. Vercel's benchmark (17 → 7 tool calls, about 300k → 70k tokens) not checked.
    - Obsidian: browse a folder of Markdown notes as a linked graph (fits the cross-project wiki in toggle 2).
  - ▸ ⚠️ Pitfalls
    - Tweaking the design system in the abstract instead of on a real page.
    - Changing the design system after coding started. Changes then ripple everywhere.
    - Default icons and default fonts. They're the #1 sign of a vibe-coded app.
    - Open-ended "make it better" loops. In a 100-round test the site ended up bloated and broken. Give a direction and stop when you like it.
    - AI-made illustrations with no direction. Commission a base style (a few hundred dollars) and generate variants from it. Or lock a style in a skill with your own reference images: Chip's Illustration Skills for a ChatGPT Project keep the brand hex codes in the instructions, memory set to Project only, the references in Sources and **the logo attached to every message** (ChatGPT often ignores images in Sources when it renders and invents a logo; rules written as text hold). The repo's example images aren't MIT-licensed, so make your own set ([Chip](https://madebychip.com/chatgpt-can-actually-stay-on-brand-now.html)).
    - **The character changes between images:** attach the hero reference image to every message, even if it's in Sources. For one-off colours, put the primary and accent hex codes in the request; the style stays.
    - **Logos: don't ask for "a logo".** Use a logo-design skill that writes a brief, researches the category, builds 3 SVG concepts and tests each at 16 px, in one colour and beside competitors, then waits for your pick before building the kit. Its score checks construction, not taste; run a trademark search yourself. ([logo-design-skill](https://github.com/kaankiziltug/logo-design-skill), details in *AI tools → AI Skills*.)
  - ▸ 🎥 Learn more from these videos
    - [How I Build Beautiful UIs with AI (My design workflow)](https://www.youtube.com/watch?v=H1l66NhU-_8) — Ras Mic, Paper — the main one
    - [Why All AI-Generated Websites Look the Same (And How to Fix It)](https://www.youtube.com/watch?v=7ZUD9H431FE) — Chip, nine signs of AI slop, Path A (capture with Paper) and Path B ([getdesign.md](http://getdesign.md/) + font pairing). cover-the-logo test
    - Made by Chip articles (each has a video; videos read 2026-12-04, nothing beyond the articles except the Bitwarden touches in the onboarding bullet): [One Artboard, Zero Code](https://madebychip.com/one-artboard-zero-code.html) — Figma → Paper → Claude Code, prompts for icons, easing and spacing · [Can AI Agents and Paper Replace Figma?](https://madebychip.com/can-ai-agents-and-paper-replace-figma.html) — Stephen Zhang, AI tells, tuner · [Five Shaders, Zero Code](https://madebychip.com/five-shaders-zero-code.html) — Paper shaders · [Five Motion Graphics, Zero After Effects](https://madebychip.com/five-motion-graphics-zero-after-effects.html) — text-to-lottie · [One Brief, Two Designers](https://madebychip.com/one-brief-two-designers.html) — onboarding · [ChatGPT Can Actually Stay On-Brand Now](https://madebychip.com/chatgpt-can-actually-stay-on-brand-now.html) — illustration skill
    - [Building beautiful UI using AI (My design workflow)](https://www.youtube.com/watch?v=vpU9lZY69O4) — Ras Mic, design tokens + Claude Design
    - [I Moved My Entire Design System from Figma to Claude](https://www.youtube.com/watch?v=rYbqXNSIYcM) — Omar, coded component library
    - [Stop reading your agent's plans. Make it show you instead](https://www.youtube.com/watch?v=zE7Wh5hMkBQ) — HTML mockup trick, short
    - [I Vibe Coded a Beautiful AI Orb With Claude Code](https://www.youtube.com/watch?v=vT8lwtlcE8k) — artifact → codebase
    - [The Only Formula Behind Truly Great Apps](https://www.youtube.com/watch?v=YS7uOXjmJTA) — taste and focused direction
    - [How I Make Apps FEEL Premium (5 examples)](https://www.youtube.com/watch?v=MXLF8b15GhQ)
    - [How I Make Apps FEEL 10x Better (5 Design Secrets)](https://www.youtube.com/watch?v=8mMH6Pq8qnE)
    - [This UI/UX Redesign Will Teach You More Than 100 Tutorials Combined](https://www.youtube.com/watch?v=GGg61sdEjeI) — 15-point checklist
    - [The UX Psychology Behind Apps People Can't Stop Using](https://www.youtube.com/watch?v=2TlIg3VokY8)
    - [Top 3 UX/UI Redesigns That Make You Design Like a Pro](https://www.youtube.com/watch?v=zr37ibqXl1U) — paywalls, pricing
    - [How I designed my new app with Claude & Paper](https://www.youtube.com/watch?v=pGhRBJZRMvk) — locked-UI page, updating every mockup
    - [Claude Design Pt2: Building a Carousel Post](https://www.youtube.com/watch?v=eXR0F5vUOXk) — comment, edit, tweak and draw tools
    - [Building Beautiful Websites with Claude Code Is Too Easy](https://www.youtube.com/watch?v=86HM0RUWhCk) — frontend-design skill, brand folder
    - [Design trends that kill sales](https://www.youtube.com/watch?v=lpqTva43Bxo) — hero visual must match the headline
    - [Don't waste time on specs: /prototype instead](https://www.youtube.com/watch?v=n0VhIVtviC0) — switchable variants on the real page
    - [Claude Code Course For Product Designers](https://www.youtube.com/watch?v=oXCcevo9Vj0) — preview pane, select + annotate
    - [How to NOT design AI SLOP](https://www.youtube.com/watch?v=uJ3KtEEM66I) — spotting slop, typography
    - [These 12 Mistakes Make Your App Feel CHEAP](https://www.youtube.com/watch?v=q4TdOOkCDbw) — quick polish checklist
    - [The Claude Design Workflow Nobody Is Showing Yet](https://www.youtube.com/watch?v=NXo02yw_1Ac) — design system from an existing site, handoff to Claude Code
    - [Design, Build & Launch Live Websites with Claude Code](https://www.youtube.com/watch?v=aFPKFPoQhf0) — design brief, outside-in fixes, rules as you go
    - [Claude Fable 5 Web Design One-Shots](https://www.youtube.com/watch?v=-NgS2vzOeUQ) — visual AI tells
    - [Relume MCP Gives Claude Super Powers](https://www.youtube.com/watch?v=Ne20A_kwwFE) — named section library
    - [I Tested Claude Skills for Web Design](https://www.youtube.com/watch?v=jT5YdajTg6I) — which design skills invent and which only audit
    - [These Mobile mistakes drop conversion](https://www.youtube.com/watch?v=P2_8dTsno1s) — mobile hero checks, stock icons that read as AI
    - [Easily Add Shaders to WordPress In Minutes (Claude Code)](https://www.youtube.com/watch?v=zLUwrhWNOIg) — [shaders.com](http://shaders.com/) → plain JS → Claude Code; the technique works outside WordPress too
    - [WebGL effects with no code](https://www.youtube.com/watch?v=e45q6FbAbDw) — Unicorn Studio effects, events and embeds
    - [Everything About Above The Folds](https://www.youtube.com/watch?v=b8pS6p5GScw) — hero three questions, 80–90% height, sub-page title bars
    - [A Practical Guide To Website Page Layouts (3/3)](https://www.youtube.com/watch?v=vLOhb8cifI8) — client copy into layouts
    - [Breaking Down a Real Client Website Design](https://www.youtube.com/watch?v=m3ICYGr-H60) — home order, footer, pricing, contact
    - [I Studied 10,000 AI Websites](https://www.youtube.com/watch?v=mImbbszCjCI) — mirror test, 60-30-10, depth, motion with a job, free sample
    - [The one thing vibe coding CAN'T fix](https://www.youtube.com/watch?v=RCneB_MQ7qs) — identity from a mood photo, wireframe from many sites
    - [Claude Just Changed Web Design Forever](https://www.youtube.com/watch?v=iVRsoSG3WuI) — real assets, surgical changes, pitch mockups
    - [Creator Of The Best Design Skill Unveiled His AI Design Workflow](https://www.youtube.com/watch?v=-bv2xKQzZio) — references, numeric bar, separate judge
    - [Claude Skills for Designers](https://www.youtube.com/watch?v=ia8xgSqqQ_0) — Taste, Impeccable, Mobbin, [transitions.dev](http://transitions.dev/)
    - [This Claude Skill Changed UI Design Forever](https://www.youtube.com/watch?v=_ZSrFN_ayZs) — six design skills tested, stacking order
    - [Give Claude a Senior Designer's Taste](https://www.youtube.com/watch?v=Bhc3CL-cQm0) — Stage Show, Emil's motion skills, unslop
    - [Fable 5 VS Web Designer](https://www.youtube.com/watch?v=inRonh4mTYQ) — designer process vs Impeccable
    - [New way to prompt Fable 5 to design amazing websites](https://www.youtube.com/watch?v=eiz7FwVSBNk) — the design folder Claude Code reads
    - [Using Claude Design 2.0 to NOT Produce SLOP](https://www.youtube.com/watch?v=YSYqFBq68Wk) — mood screenshots, editing the system and its voice
    - [Copying other website's Design.MD File](https://www.youtube.com/watch?v=nl6zw_L1j_U) — borrowed design systems, make them yours
    - [Making Vibe Designed Layouts Better](https://www.youtube.com/watch?v=k472CaM72Jk) — hand-built composition + AI, A/B test the fancy hero
    - [Claude Fable 5 UI/UX One-Shots](https://www.youtube.com/watch?v=tSg3FAdWvzI) — video references, browser self-check
    - [Behind The Scenes Of Linear's INSANE Design (w. Linear Team)](https://www.youtube.com/watch?v=icRjQePEa_A) — menu and tooltip details, opinionated defaults, animate only with a purpose
    - [Why everyone can tell you're a vibe coder](https://www.youtube.com/watch?v=NHOCPS1G1xw) — copied components, Tesler's law, onboarding that builds, linked pages
    - [Why the best software must LIE to you](https://www.youtube.com/watch?v=S8DcTJm8pYM) — undo instead of confirm, click vs double-click, safe triangles, press-and-release
    - [The Ridiculous Engineering Of Figma (ft. Figma Team)](https://www.youtube.com/watch?v=5t8dh3DSdBk) — small rules that make it feel simple, progressive disclosure, new patterns
    - [The secret behind weirdly perfect UI designs](https://www.youtube.com/watch?v=neE6wOuBIP8) — edges, telling dense content apart, emphasis by contrast
    - [The stupid simple way to learn UI/UX design in exactly 10 minutes](https://www.youtube.com/watch?v=9WVt1CelBfg) — spacing groups, short hero copy, learn by copying a design exactly
    - [The 3 dashboard UI flaws that give away you've NEVER built one](https://www.youtube.com/watch?v=Ksx9C2-3yMo) — data drives the form, progressive disclosure, hidden UI
    - [EVERYTHING you need to know to build a Dashboard UI in 8 minutes](https://www.youtube.com/watch?v=B7k5rOgmOGY) — sidebar, popover vs modal vs page, charts
    - [Redesigning a Finance Dashboard UI from SCRATCH](https://www.youtube.com/watch?v=Yr2uIcFZDDQ) — rank cards by importance, cut what doesn't help a decision
    - [Everything you need to know about Mobile App UI's in 8 minutes](https://www.youtube.com/watch?v=Gfsd8NNuD9g) — bottom bar, one direction per section, bottom sheets, empty states
    - [Master the 3 Types of CRAZY Mobile UI Swipe Interactions](https://www.youtube.com/watch?v=14h1VnkQvIc) — swipes with a button fallback, slide-to-confirm
    - [Why the 60-30-10 Rule is RUINING Your UI Designs](https://www.youtube.com/watch?v=66oOi9OLMCw) — neutral layers, accent scales, dark mode, OKLCH chart colours
    - [The 7 Color Mistakes that RUIN your UI Designs](https://www.youtube.com/watch?v=EOcY3hPMQkk) — neutral icons, adapting brand colours, element states
    - [The 8 UI/UX Cheat Codes for INSTANTLY Better Designs](https://www.youtube.com/watch?v=c1TvOcKdBVE) — letter-spacing on big text, nested radii, fewer lines
    - [Upgrading 9 CRUCIAL UI Elements](https://www.youtube.com/watch?v=gKM6b2EnW1k) — tab bar, charts, cards, pricing, forms, footer
    - [7 UI/UX mistakes that SCREAM you're a beginner](https://www.youtube.com/watch?v=AH_ugxmLeUM) — flow gaps, effects, spacing, consistency
    - [How to think like a GENIUS UI/UX designer](https://www.youtube.com/watch?v=HE4rLEQpiXY) — user intent first, messy content, load more
    - [The Formula Behind Truly Captivating UI Sections](https://www.youtube.com/watch?v=tNMAFjzapOk) — 5-second test, motion that shows the product
    - [4 UI Design Hacks to KILL boring designs](https://www.youtube.com/watch?v=SfX43uIubj4) — playful context without clutter, a fun 404
    - [7 Modern UI Layouts from 50 Top Software Companies](https://www.youtube.com/watch?v=VPeTgU7la34) — the SaaS home-page sections
    - [Mathematically Perfect Typography for Web Design](https://www.youtube.com/watch?v=7sUUzOCv47U) — font count, type scale, clamp(), line height
    - [8 Web Design Hacks To ACTUALLY Make Your Designs Better](https://www.youtube.com/watch?v=Lp6ey4AyDzA) — two weights and two text colours, shadow settings
    - [Website Layouts To Make A Professional Website Design in 2024](https://www.youtube.com/watch?v=P2ksReDwWkE) — stacking cards, sliders, bento, interludes
    - [Awful To AMAZING Web Designs Easily](https://www.youtube.com/watch?v=ulSOdTgoGeY) — vary the rhythm, break the box
    - [5 Trendy Animations to Steal for Your Next Web Design](https://www.youtube.com/watch?v=ZsP20PN14O0) — five kinds of motion, short preloaders, touch fallbacks
    - [Stop Making Pretty UIs. Think Like a Product Designer](https://www.youtube.com/watch?v=ADaQuZS04Rc) — states, flows and the next step
    - [I spent a week gamifying apps](https://www.youtube.com/watch?v=jSxxAFxjxbU) — progress, currency and rewards tied to real goals
    - [Vibe Coding a Pro UI in SECONDS With AI](https://www.youtube.com/watch?v=xHD01_Onac0) — clean real-product references, icon library in the prompt
    - [How hard is it to REALLY make a no-code 3D animated website?](https://www.youtube.com/watch?v=A_Ozpb0XDuw) — a 3D logo from its SVG in Spline or Blender
    - [You're Using AI for UI Completely Wrong](https://www.youtube.com/watch?v=7Nkx_Yh8FEY) — OrcDev: assemble UI from a library, don't generate it
    - [Stop Burning Tokens - Use Shadcn Blocks Instead](https://www.youtube.com/watch?v=BU1UYqAZW4Y) — shadcn preset → blocks → restyle with one command
    - [UI SDK Might Change How We Build UI Forever](https://www.youtube.com/watch?v=zQPZ2982i78) — behaviours + agent bridge
    - [The Biggest Web UI Breakthrough in Years](https://www.youtube.com/watch?v=aVgR5YHk4QA) — Canvas UI, HTML in Canvas
    - [Shadcn Just Fixed Markdown](https://www.youtube.com/watch?v=oD5l1dIyZxA) — Typeset for rendered Markdown
    - [You Can Build Videos with Shadcn UI Now](https://www.youtube.com/watch?v=gb2LJv992Sw) — remocn promo videos
    - [4 UI Libraries You've Never Heard Of](https://www.youtube.com/watch?v=DTD3OoEwoLU) — Shark tour component, dot-matrix loaders
    - [This Open Source 3D Library Is INSANE](https://www.youtube.com/watch?v=1xwi0hKMsGc) — three UI templates with their prompts
    - [4 Open Source Tools That Feel Illegal To Be Free](https://www.youtube.com/watch?v=ZeXz1CHnCFg) — [interior.dev](http://interior.dev/), Social SDK, Ponytail, Ghostex
    - [These 5 Open Source Tools Shouldn't Be Free](https://www.youtube.com/watch?v=XK1-c3fK7Y8) — TypeUI, nuqs, Font Trio, Better-T-Stack
    - [5 Open Source Tools That Feel Illegal To Be Free (July)](https://www.youtube.com/watch?v=ng8Mar6zIvc) — icons0, DitherKit
    - [5 Open Source Tools That Feel Illegal To Be Free (May)](https://www.youtube.com/watch?v=ZF3XcIyUsAM) — Handy, Shoogle
    - [The Psychology Behind Beautiful Web Design](https://www.youtube.com/watch?v=HAoSwjz9F7g) — choosing a hero photo
    - [Why Your Vibe-Coded App Looks Cheap (And How to Make It Premium)](https://www.youtube.com/watch?v=w7k7Z-6Cg44) — app genres, mining category winners
    - [The design of a fun Quit-Drinking App | App Breakdown #95](https://www.youtube.com/watch?v=HrmQXXI7kzE) — badges, share loop, permission asks
    - [CSS Is Killing JavaScript - 16 New CSS Features](https://www.youtube.com/watch?v=mUdAoSwJ8Uw) — modern CSS replacing JavaScript
    - [ChatGPT presents you something Otterly Cute…](https://www.youtube.com/watch?v=Y475WvXxbPg) — keeping illustrated characters consistent
    - [Stop Getting Ugly AI Logos — Use This Claude Code Skill](https://www.youtube.com/watch?v=FtC38UkSVkA) — logo-design skill workflow
    - [Designing With AI Agents: The New Design-to-Code Workflow](https://www.youtube.com/watch?v=-7eDA1WQ7p8) — borrow a layout, then rebrand
    - [Can AI Finally Fix Design-to-Code Handoff? | Elyx.design in Practice](https://www.youtube.com/watch?v=CGvIXHglTfg) — one parent component with variants
    - [She Designs Real Apps With AI (No Coding Required)](https://www.youtube.com/watch?v=3iFwjyyVNCA) — checking states in real components
    - [How a Solo Founder Ships Her Entire Product and Catches AI Slop](https://www.youtube.com/watch?v=yGnszpz8NAY) — component count, AI tells
    - [The Weird Way Tech Steals From The Real World](https://www.youtube.com/watch?v=gdP8OBDBnLM) — IKEA effect, decision points
    - [I Redesigned Bitwarden's Onboarding. Then AI Did It Too.](https://www.youtube.com/watch?v=DSTfLZmpkb4) — Chip: onboarding order, picking up where they left off, plain choice cards
    - [Google Just Fixed AI Slop - At Least For Web Devs](https://www.youtube.com/watch?v=ty277pJL9ec) — modern-web-guidance skill, legacy scan
    - [Top 10 GitHub Repos This Week | Nov 23 – Nov 29 | The Agent Skills That Stuck](https://www.youtube.com/watch?v=H9pzfhjH7Ak) — Google's web-guidance and Stitch skills
    - [Why Every AI Website Looks the Same (and the Free Fix)](https://www.youtube.com/watch?v=4kaKydsZW1U) — Hallmark vs Impeccable, real facts only
    - [Hallmark vs Impeccable vs unslop vs Taste Skill: Who Actually Fixes AI Slop?](https://www.youtube.com/watch?v=BHkjn2rrkJ8) — one-page test: time, cost, when to use
    - [Brutally Honest Advice About App Design in 18 Minutes](https://www.youtube.com/watch?v=x68ZPO8lJ4E) — useful over pretty, watch five users
    - [Master These Five Copywriting Principles](https://www.youtube.com/watch?v=CoEOXJTeAHM) — "so what?" test, specific numbers
    - [The Secret Behind Apps People Trust Instantly](https://www.youtube.com/watch?v=O42ZeNeon1A) — three doubts: exit, effort, next step
- ▸ 🏗️ **6 · Architecture & your default stack**
  > 🎯 **Goal:** pick a stack once, learn it properly and reuse it everywhere. The highest-leverage thing to learn first is *how the pieces talk to each other* (frontend → backend → database → hosting), not every framework detail.
  **Your default stack** (my pick for you, based on the videos — see why below)
  | Building | Default | Why |
  | --- | --- | --- |
  | **Client websites** | Astro + plain CSS tokens (or Tailwind) → Pages CMS (client edits content) → GitHub → Cloudflare Workers (static assets). Framer when the client wants to edit visually. | Your own flow. Astro is the closest framework to plain HTML, so it's the easiest first one. Fast and great for SEO. Cloudflare Workers is free for static sites, also for commercial use, and Cloudflare recommends it over Pages for new projects. |
  | **Web apps / SaaS** | Next.js + TypeScript + Tailwind + shadcn/ui · Convex (database + backend) · Clerk or WorkOS for login (always with Google/Apple sign-in) · Stripe · Resend · Vercel | Next.js has the biggest ecosystem, so most skills, templates and tutorials (Leon, Nick, Snagtime) assume it. Convex keeps everything in TypeScript and the browser never talks to the database directly. |
  | **Every app** | PostHog (analytics, EU cloud) · Sentry (errors) · GitHub · Greptile | Install before launch, not after. |
  **Why Convex over Supabase:** you tagged it "best backend for serious ai projects" yourself, your #1 channel uses it, and it avoids the most common vibe-coding security hole (Supabase with the browser talking to the database, protected only by Row Level Security rules people get wrong). Ras Mic works at Convex, so weigh his enthusiasm. **Alternative:** Supabase is fine and in more tutorials. If you use it, check every RLS policy by hand.
  **Trying another stack quickly:** Better-T-Stack's builder (front end, backend, database, ORM, auth, deploy) gives one CLI command that scaffolds the whole TypeScript project, instead of spending tokens building the skeleton.
  **Why not SvelteKit:** Ras Mic uses it and it's great, but Next.js has far more learning material and starter kits. You can switch later; the workflow stays the same.
  **Svelte notes** (Nov 2026: Ras Mic's [I'm never going back](https://www.youtube.com/watch?v=jooUHmlnTIA), the Svelte team's AI docs, shadcn-svelte)
  - **Decision:** Next.js stays the default for apps through Project 2 (L9 and the Client Operating System are built on it). Try SvelteKit afterwards on one small side app. Websites stay on Astro.
  - **What Svelte is:** a compiler. `.svelte` files compile to plain JavaScript with no virtual DOM and a tiny runtime, so apps are faster and lighter than React. Per the video, the Strawberry browser rewrote 130,000 lines from React to Svelte in 2 weeks with AI (the creator's claim, not checked).
  - **SvelteKit = the Next.js of Svelte:** folder routes (`src/routes/about/+page.svelte`), server rendering, data loading, builds. The Next.js mental model carries over. It isn't a backend choice: Convex stays the backend either way.
  - **AI and Svelte:** "AI doesn't know Svelte" no longer holds: the agent learns from the project's own code and the docs. Use the official Svelte plugin for Claude Code (skills `svelte-code-writer` + `svelte-core-bestpractices`, the Svelte MCP server and a `svelte-file-editor` subagent): `/plugin marketplace add sveltejs/ai-tools`, then `/plugin install svelte` (details in *AI tools → AI Skills*).
  - **UI components:** [shadcn-svelte](https://www.shadcn-svelte.com/) is the Svelte port of shadcn/ui: copy-paste components, MIT, community-led and unofficial but made with shadcn's blessing. Setup in SvelteKit: `sv create my-app --add tailwindcss`, then its CLI. The real gap: React-only shadcn blocks and templates (most of OrcDev's) must be ported. For animation there is Svelte Bits, the Svelte version of React Bits by the same creator: 100+ free animated text effects, components and backgrounds through the shadcn registry ([video](https://www.youtube.com/watch?v=aHLVqP5pnDc)).
  - **Ecosystem:** most services ship a plain JavaScript SDK that works in SvelteKit even without a Svelte package (the video's example: WorkOS). The video's "95% of React libraries exist for Svelte" is the creator's estimate.
  - **When not to use it:** the video gives no reasons (the closing "why you shouldn't" is a joke). For you the cost is learning material, starter kits and ready-made blocks, not the framework itself.
  **Architecture rules**
  - The browser never talks to the database directly: browser → server → database.
  - **Stripe checkout inside your site:** AI often defaults to a redirect to Stripe's hosted page; ask for embedded checkout if you want it on your own page.
  - Secrets only in server environment variables. Never in client code (check the browser's network tab). Any env var the frontend can read is public: in Astro that's everything with the `PUBLIC_` prefix.
  - A leaked key works perfectly: security bugs don't break the feature, so "it works" proves nothing. Check the Network tab (toggle 8).
  - Rate limits per user **and** per IP, in server code (e.g. the quote form's Pages Function). Frontend limits are bypassed from the network tab.
  - Never store plan, credits or limits where the user can edit them. Audit with: *"Can a user change their plan, raise their limit or read another user's rows?"*
  - Login, permissions, rate limits and paid-plan checks happen on the server.
  - **Permissions in one place** (Kyle, Web Dev Simplified): AI scatters role checks over the API, the UI and the queries, so UI and server drift apart and every change costs tokens and a long review. Keep one permissions file or folder with a single `can(user, action, thing)` function that the UI, the API and a service layer all call. Start with attribute-based rules (role + who made it + same department + a `locked` flag), not roles alone: plain roles break at "invited to this project" or "edit only your own". Bonus: let the same file produce the database WHERE filter (he does it with Drizzle) and the list of fields a user may edit, so one file decides what a query returns. Skip relationship-based rules (Google Drive-style folder inheritance) and a database-stored permission matrix until the product truly needs them. Prompt: *"Attribute-based access control, one source of truth, a service layer for all reads and writes, converted into database queries."*
  - **You design the database tables yourself** and review any change Claude makes to them. "A lot of the product is the data."
  - Postgres (or Convex) for anything deployed. SQLite only for throwaway toys.
  - One repo (monorepo with Turborepo) once you have more than one app (web + admin + mobile).
  - **Where a small app lives** (Jay, Robonuggets), ask "who is it for?": just you testing an idea → a Claude app (an artifact installed as a desktop app; per one video, not checked: it is hosted in your Claude account, needs internet, uses your usage and disappears if the artifact is deleted or unshared); you, every day → a local web app on `localhost` (data stays on your PC, only you, only while it's on); other people, with updates → a PWA (installed from a link, one update reaches everyone); a real desktop program for people's files or to sell → Electron (often over 100 MB). To leave a Claude app, ask Claude for its code and rebuild elsewhere (per the same video, not checked). Websites and the default stack above are unaffected.
  - Code structure: keep "what happens when" (business rules, auth checks) separate from reusable "how" functions. Ras Mic's code-structure skill enforces this.
  - Delete abandoned experiments, or they turn into spaghetti that new features depend on.
  - **Vercel Hobby is non-commercial only.** Client or paid projects need Vercel Pro ($20/month) or Cloudflare.
  - ▸ 📋 Prompts to copy
    ```javascript
    I'm building [X] for [who]. What would be the best stack? Do I need a separate backend and frontend? What database? What's the simplest solution that fits? Compare 2 options with tradeoffs, then recommend one.
    ```
    ```javascript
    Draw a diagram of how this app works: frontend, backend, database, external services and where each is hosted. Then explain each arrow to me like I'm learning web development.
    ```
  - ▸ 🎥 Learn more from these videos
    - [If you're building with AI, watch this (System Design Overview)](https://www.youtube.com/watch?v=4jy0T98dYoI) — Ras Mic — must watch
    - [My Agentic Development Stack](https://www.youtube.com/watch?v=T1dQhQAm8Tc) — Ras Mic's full stack
    - [How to Actually Build & Sell Software with AI as a Non-Techie](https://www.youtube.com/watch?v=l8ywUsEJ2XQ) — architecture + security basics
    - [Your AI App Isn't Finished Until You Do This](https://www.youtube.com/watch?v=tqi4cTZZWzQ) — Leon's production defaults
    - [Agentic Engineering Operating Level](https://www.youtube.com/watch?v=rPWCYB62wvI) — which layers you must understand
    - [Vibe Coding Has A Security Problem (And How To Fix It)](https://www.youtube.com/watch?v=tK4NQtzfZbM) — RLS holes, public env vars, rate limits
    - [EmDash + Astro: The CMS Combo That Could Power Your Next Site](https://www.youtube.com/watch?v=RTrbg5z_UBk) — Cloudflare's WordPress-style CMS for Astro, early look
    - [I Replaced WooCommerce with Claude (Full Store + Admin Backend)](https://www.youtube.com/watch?v=o27nDC4P-EQ) — embedded Stripe checkout
    - [How To Design The Perfect Auth System In The Age of AI](https://www.youtube.com/watch?v=FbXPaIcpvww) — one permissions file, ABAC
    - [The NEW Claude Apps is Unreal for Custom Software](https://www.youtube.com/watch?v=at053oNEsgc) — where an app should live
- ▸ 🔨 **7 · Building with agents**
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
- ▸ 🔬 **8 · Testing & verification**
  > 🎯 **Goal:** proof, not promises. Agents confidently say "done" even when they're not, so verification is built into every task.
  **Every task**
  - Claude checks its own work in the real browser (`claude --chrome`): clicks the flow, screenshots desktop + mobile, reads the console.
  - **Don't accept "tested on mobile" or "reviewed all files" as claims:** ask for screenshots at 320–375 px (menu button fully on screen) and for the list of files actually read.
  - **Break the UI on purpose:** have Claude try weird input in every form (very long unbroken email, long names, right-to-left text, empty) and show screenshots.
  - **Design QA pass:** screenshot key pages on desktop, tablet and mobile in light and dark, have Claude score them against your design principles and list only the top 3 systemic problems. Fix, re-run; mark accepted ones as deliberate.
  - Claude runs typecheck, lint and tests, and reports exactly what **passed, failed or wasn't run**. Fast checks inside the loop (typecheck and lint after each edit, about a second); the full test suite before calling it done.
  - Proof includes the Network tab: no API key or secret visible in any request or the page source.
  - **Let the agent sign in.** An agent can't click "Sign in with Google". Give the dev or preview build an email-and-password login (or a test login) so it can register, log in, test end to end and attach screenshots to the PR. Decide before launch whether that login stays (the video left it on) (Leon van Zyl).
  - Check the agent's report against the done when: "I didn't re-read everything" means not done.
  - PRs include proof: before/after screenshots or a short recording. For non-visual work, numbers (e.g. "page load 850 ms → 60 ms"). Measured numbers beat screenshots.
  - **Test in the real runtime.** Node tests passed while the Worker failed with "Illegal invocation" (a detached `fetch`). Run server code in workerd (`wrangler dev` or a preview) and check the logs/traces before calling it done.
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
  - **Prove each new test can fail:** break the fix on purpose, run the test, see it fail, then restore it. Clear stale caches first (Astro's content cache, an old `dist/`), or a broken build can look green. Data types matter too: in YAML, `year: 2023` is a number and `year: "2023"` is text.
  - Test a module through its small public interface, not one test per line, so the inside can change without rewriting the tests.
  - **Turn review comments into checks:** when you write the same review comment twice, make the mistake impossible instead. A type rule (no `any`), a lint rule or a test beats a line in `CLAUDE.md`; choose the deterministic check whenever you can.
  **Regular audits**
  - Performance + SEO: Lighthouse /goal to 100, plus Addy Osmani's web-quality-skills (`npx skills add addyosmani/web-quality-skills`: performance, Core Web Vitals, SEO, best practices).
  - UX + accessibility: Vercel's web-design-guidelines skill reviews focus states, labels, keyboard use and forms; ask Claude to mark each issue on the page itself. Impeccable: on a frozen design only the scan (`npx impeccable detect`), fixing findings by hand; its `/audit` and `/quieter` only on new designs, tested against plain Claude first (toggle 2). Check WCAG 2.4.11 (Focus Not Obscured): a sticky header must never cover the focused element (`scroll-padding-top`).
  - Security: OWASP Top 10 review + dependency audit, especially for anything with logins or money. Repeat before every launch.
  - **shadcn apps (React):** shadscan (OrcDev's, free, no AI) scores a project against 59 fixed shadcn rules (config, theme provider, favicon, dark-mode shortcut…), writes a fix prompt for the agent and runs in GitHub Actions. It audits React shadcn components; the site (v0.18.0, read 2026-12-04) lists Next.js, Vite, TanStack Start, Laravel, Astro and React Router, so in Astro it only helps where shadcn React components are used (not Connectric). Run: `npx @shadscan/cli` ([shadscan.com](https://www.shadscan.com/)).
  - **Security as a gate, not a prompt:** a script (`npm audit`, Semgrep or CodeQL in GitHub Actions) runs on every PR; Claude fixes everything red and re-runs it, and the PR is only ready when it's green. Add a secret scanner before commits.
  - **Make it try to break in instead of asking "is it secure?"** Launch three subagents logged in as user A, user B and an admin. User A tries to read user B's data and reach admin pages. Each hole needs proof; fix them all, then re-run (Nate Herk).
  - **Deep security audit with Cloudflare's skill** (Cloudflare; walkthrough by the video's creator): see AI Skills → security-audit. Ideas worth copying into any audit prompt: a finding counts only with a source trace and a result someone observed; a hunch goes to "needs validation", not "critical" (open that list first); a fresh agent that never saw the hunt tries to disprove each finding; never treat one clean run as a clean codebase, run it twice on the part that worries you. It only runs the target's code inside an OS sandbox and refuses without one. It never edits your code: review its suggested fixes as feature changes too. Use it as an occasional sweep (hours, real cost), not on every PR; keep `npm audit` for dependencies, its sandbox has no network.
  - **Your QA walk:** after a batch of work, Claude writes a step-by-step QA plan; you walk it and log every defect as its own task for an agent to fix while you keep testing.
  - Full-app QA: Claude writes a test plan for every page and feature, runs it, and reports.
  - **Find the hidden states.** Prompt: "Find all the implicit state machines in my app (loading, halfway through checkout, error, signed out), then improve them for users, developers and agents without breaking anything." Bugs hide in modes nobody planned (Nate Herk; the "over a million views" claim not checked).
  **You still**
  - Click through every feature yourself before merging.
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
  - [ ] Reviewed: fresh review subagent, plus Greptile 4/5+ on risky PRs; comments resolved
  - [ ] I tested it myself
  - [ ] `project-log.md` and docs updated
  - ▸ 📋 Prompts to copy
    ```javascript
    First reproduce this bug and show me evidence (screenshot or recording). Then explain the cause, fix it, and prove the fix with a before/after.
    ```
    ```javascript
    Create a testing plan that covers every page and every feature of this app. Run it in the browser, record what passes and fails, then we fix the failures one by one.
    ```
    ```javascript
    Review this app for security issues against the OWASP Top 10, including a dependency audit. For each finding, show proof it's real before fixing anything.
    ```
  - ▸ 🎥 Learn more from these videos
    - [How I Build Apps So Fast (UPDATED AI coding workflow)](https://www.youtube.com/watch?v=9vPyxCucxqI) — self-testing with Claude in Chrome
    - [Trust me, you're sleeping on Cloud Agents](https://www.youtube.com/watch?v=G1VRGryuAII) — reproduce first, full QA
    - [How I build and test iOS apps with Claude Code](https://www.youtube.com/watch?v=3V2NmlyX5s4) — clear completion criteria + /goal, short
    - [My Agentic Workflow with GPT 6 Astra](https://www.youtube.com/watch?v=F98hTo4Yx5E) — performance + security audits
    - [The Best Free Local AI Coding Setup Right Now](https://www.youtube.com/watch?v=npnaL1r4i0E) — "read the code that comes out, not the summary"
    - [How to trust code that AI wrote](https://www.youtube.com/watch?v=Yk4d2Hk90UQ) — verification loops, browser CLI
    - [No One Talks Enough About Security for AI Coding](https://www.youtube.com/watch?v=SGodxQHnVxc) — scripted security gate (sponsored; take the idea)
    - [I Tested Claude Skills for Web Design](https://www.youtube.com/watch?v=jT5YdajTg6I) — frontend-design, Impeccable, UI/UX Pro Max, Vercel guidelines
    - [web-quality-skills (Addy Osmani, GitHub)](https://github.com/addyosmani/web-quality-skills) — Lighthouse + Core Web Vitals audit skills
    - [Your AI Prompts Should Feel a Little Delusional (Apparently)](https://www.youtube.com/watch?v=KNaiEGPfzhc) — don't accept claims, ask for proof
    - [I Gave Claude 100 Real Freelance Jobs (It Earned $12,564)](https://www.youtube.com/watch?v=T8IReVFl-lM) — mobile claims, check screenshots
    - [Designing With AI Agents: The New Design-to-Code Workflow](https://www.youtube.com/watch?v=-7eDA1WQ7p8) — break the UI on purpose
    - [How a Solo Founder Ships Her Entire Product and Catches AI Slop](https://www.youtube.com/watch?v=yGnszpz8NAY) — design QA pass
    - [39 Essential Claude Code Tricks in Just 17 Minutes](https://www.youtube.com/watch?v=hdFfDdPXRVk) — user A/B/admin attack, hidden states
    - [You Need to Start Using Claude Code Like This](https://www.youtube.com/watch?v=LqgvLRF5O4k) — agent sign-in, lean CI tests
    - [Security Audit Skill - Cloudflare's Agent Auditor (Full Tutorial)](https://www.youtube.com/watch?v=gcP6NnH2pPE) — six-phase audit, verifier agents
- ▸ 🔍 **9 · Code review**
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
- ▸ 🚀 **10 · Ship & deploy**
  > 🎯 **Goal:** merging is boring and safe. Push → checks → deploy happens automatically.
  - **Git:** a private GitHub repo from day one. Before the first push, create `.gitignore` (`.env*`, `.dev.vars`, `node_modules/`, `dist/`, `.astro/`, `*.log`: logs can contain keys) and prove it with `git check-ignore -v .env .dev.vars`. Protect main (only merges through PRs); on the Free plan branch protection doesn't work on private repos, so until you upgrade the habit is the rule. Turn on "Automatically delete head branches" and Dependabot alerts. Small commits and small PRs.
  - **Flow:** worktree branch → PR → Greptile → merge → auto-deploy (Vercel or Cloudflare). SaaS gets a staging environment too.
  - **Deploy a hello-world page first.** Before any feature, push a one-line page through the whole path (git → GitHub → host). You learn early whether your stack fits the host (agents like SQLite, which doesn't deploy to Vercel or Netlify, so name the host in the first prompt) and you get the live domain that sign-in setup and legal pages need. Per the video, Google's sign-in consent screen can't be published without a privacy-policy URL (Leon van Zyl).
  - **Checks in layers:** fast checks on commit (format, lint) → full tests on push → GitHub Actions as the final gate. Turn on Dependabot and CodeQL.
  - **Secrets:** environment variables per environment (local, staging, production). `.env` is never committed; commit a `.env.example` with placeholders.
  - **Let Claude do the ops:** ask *"can you do all this for me?"* — it can set env vars, create the database, configure DNS and click through dashboards with Claude in Chrome. You handle logins, payments, legal and tax steps.
  - **Ask for a deployment sheet:** what was set up, where, and what it costs per month.
  - **Budget alerts and hard spending caps on day one**, for hosting, AI APIs and email. Set a spend limit on every AI provider API key. When a host reports an incident, rotate all keys stored there (Railway, 21 Oct 2026: environment variables were decrypted and the attacker searched for AI provider keys).
  - **Hosting cheat sheet:** static and client sites → Cloudflare Workers with static assets (Cloudflare now recommends Workers over Pages for new projects) · apps → Vercel (Pro for anything commercial) · always-on servers, bots, workers → Railway.
  - After merge: delete the worktree, then the branch. After a squash merge `git branch -d` refuses (the commits differ), so `git branch -D` is expected once the PR shows merged. Force pushes are blocked by your hook, so update a pushed branch with `git merge origin/main`, not rebase. A worktree with untracked files: check `git status --porcelain --ignored` first, then `git worktree remove --force`.
  - **Cloudflare Workers:** Workers Builds deploy from main; branch previews via `npx wrangler preview` with `"previews": {}` in `wrangler.jsonc`. Secrets go in the Worker's runtime **Secrets** (type Secret), never in Build variables. Plain dashboard vars can be wiped on deploy unless `keep_vars` is set, so keep non-secret vars in `wrangler.jsonc`. In `_headers`, keep all headers for a path in one block (splitting them dropped the noindex header once) and curl the headers after every change.
  - **Live means merged to main:** a local commit or an unmerged branch is not live; ask Claude whether it's live and let it check the deploy.
  - **www → bare domain:** attach both to the Worker, then add one Cloudflare redirect rule from www to the bare domain.
  - **D1:** run migrations with wrangler; if you use the dashboard Console, paste one-line SQL without `--` comments (it flattens the paste).
  - **Observability from day one:** logs and traces on in `wrangler.jsonc`. A missing span (e.g. no fetch to the email API) points straight at the bug.
  - ▸ 📋 Prompts to copy
    ```javascript
    Set up deployment: create a private GitHub repo, connect it so every push to main deploys to [Vercel/Cloudflare], set up the production database and environment variables, and test the live URL. Do as much as you can yourself and tell me exactly which steps need me. Finish with a deployment sheet: what's where and the monthly cost.
    ```
  - ▸ ⚠️ Pitfalls
    - Chaining `git push` after a test command without checking its exit code: a failing test got pushed. Add a git pre-push hook that runs the tests.
    - Netlify's free plan: when the credits run out, all sites go down.
    - Testing remote MCP or OAuth on a temporary domain — it needs a real domain.
    - AI-written privacy policy and terms published without a human reading them.
  - ▸ 🎥 Learn more from these videos
    - [Your AI App Isn't Finished Until You Do This](https://www.youtube.com/watch?v=tqi4cTZZWzQ) — deploy-an-app skill
    - [Claude Code Built My Entire iOS App Company](https://www.youtube.com/watch?v=J17j1wiisCs) — Claude in Chrome doing the ops
    - [I don't use my macbook anymore](https://www.youtube.com/watch?v=a1Vfvx9RIqE) — worktree per feature, auto-deploy
    - [How I Build Websites in 2027 (70+ Sites, No WordPress)](https://www.youtube.com/watch?v=c1OvCXXqU9Q) — live means merged, www redirect
    - [How To Use GitHub Repositories For Beginners](https://www.youtube.com/watch?v=0IkPdwGrpCc) — Corbin Brown: GitHub basics, logs in .gitignore
    - [You Need to Start Using Claude Code Like This](https://www.youtube.com/watch?v=LqgvLRF5O4k) — hello-world deploy first, issues → PRs
- ▸ 📈 **11 · Launch & monitoring**
  > 🎯 **Goal:** know what users do, catch errors before they report them, and keep them coming back.
  **Before launch checklist**
  - [ ] PostHog analytics with the key events (signup, onboarding done, the main action)
  - [ ] Sentry error tracking (send a test error to check it works)
  - [ ] Emails: welcome, a nudge after 7 inactive days, a few feature-tip emails over the first 2 weeks (Loops or Resend)
  - [ ] Feedback board with upvotes, easy to find inside the app
  - [ ] Google + Apple sign-in (Raroque's signups went from 40–60% to about 100% after adding them)
  - [ ] Legal pages + cookie banner (you're in the EU, so GDPR applies) — reviewed by a human
  - [ ] SEO basics: titles, meta descriptions, OG images, sitemap, robots.txt, llms.txt
  - [ ] Landing page that sells the outcome
  **After launch**
  - **North-star metric: week-1 retention.** Judge every feature and onboarding change by whether it moves this number.
  - Launch out of beta when testers keep coming back for several days.
  - **Daily automation:** a scheduled agent pulls new Sentry errors, fixes the ones it's confident about and opens PRs for you to review.
  - **SEO as a scheduled agent:** give it one goal (more search clicks) and a measuring tool (Search Console, Bing Webmaster Tools, analytics) so it keeps what moves the number and drops the rest; a short daily report.
  - Find the moment users already come back for on their own, and make that moment the best part of the product.
  - Retention comes from removing friction and fixing small annoyances. New features are optional and off by default.
  - **Close the loop on requests:** link every feature request and bug report to its ticket (the support thread or email URL). When it ships, message each person who asked, before any wider announcement.
  - ▸ 🎥 Learn more from these videos
    - [Things I ALWAYS Do Before Launching New Apps](https://www.youtube.com/watch?v=MnF-zJhyUtE)
    - [My app launch checklist and how I monitor the launch](https://www.youtube.com/watch?v=wFx1qYD8OsI) — short
    - [How I get my apps to fix themselves overnight](https://www.youtube.com/watch?v=aBkrvImmGyQ) — short
    - [How To Build An App In 2026 (Complete Guide)](https://www.youtube.com/watch?v=cXIWx1eYA9w) — week-1 retention, getting first users
    - [I Built An App (But Users KEEP dropping off)](https://www.youtube.com/watch?v=oNRrjbKiF04)
    - [How Top 1% Apps Earn Your Second Visit](https://www.youtube.com/watch?v=YA3QpYIKqNI) — designing the peak moment
    - [How I Market My Apps as a SOLO Founder](https://www.youtube.com/watch?v=3HRra3y6C_8) — offer + ads
    - [Can I Run An Entire Business using Grok Bot?](https://www.youtube.com/watch?v=x0m5Mw2uuwA) — SEO as a scheduled agent
- ▸ 🤖 **12 · AI features inside your apps**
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
- ▸ 🏢 **13 · Client website playbook**
  > 🎯 **Goal:** a repeatable way to deliver premium client sites in weeks, not months.
  **Top 10** (details below)
  1. Discovery: the real goal behind the first answer, the ideal customer, competitors and 2 inspiration picks.
  2. Copy before design, from a knowledge catalog (the old site first, every fact with a source and date). Never invent reviews, numbers or claims.
  3. A design system from their brand, then 2–3 homepage directions shared as a live preview link.
  4. Sell first: a short screen recording or a concept mockup of their own site before any question list.
  5. Lead-gen: the benefit in the headline within 5 seconds, one CTA colour, a named low-friction action, real proof next to it, click-to-call on mobile.
  6. Leads reach the owner instantly, and the thank-you screen says who calls and when.
  7. Pages CMS by default, chosen before the content collections; area pages only with real local content.
  8. Client owns, you operate: their domain, DNS, Google Business Profile and accounts, with you as admin; business accounts, never personal ones.
  9. Legal: a data processing agreement for leads, real reviews only, no AI images of real staff, premises or work, opt-in for any newsletter.
  10. The launch guard blocks launch while sample, placeholder or test content remains; a DNS move copies MX first; handover with a CMS guide and an emergency plan.
  **Steps**
  1. **Discovery call:** the main goal and *why* (the first answer is rarely the real one), ideal customer, tone of voice, competitors (what they like and dislike), which companies they admire and *why*, and 2 inspiration picks (these shape the design).
  2. **Knowledge catalog:** collect everything in the client folder — brand, services, prices, FAQs, testimonials, policies, photos, common customer questions. Mine the client's old site first (projects, contact facts, opening hours) and note the page + date as the source. Every page is generated from it, so you never re-explain the brand. Add a "words we never use" list, and date facts that change (prices, service area). Anything unknown stays a visible placeholder; never invent reviews, numbers or claims. Then **copy before design:** research competitors in the same area, the ideal customer's problems (deep research) and keywords; a Claude project with all of it writes the homepage copy in sections → client feedback → sitemap → design with real copy. Never wait for the client to write it. The questions customers always ask become the FAQ.
  3. **Design system** from their brand (Claude Design or Paper) + an **HTML brand guideline** file in the repo.
  4. **2–3 homepage directions** → client picks one → iterate. Share the HTML prototype as a live link where the client comments on page elements (e.g. a Cloudflare Workers branch preview). Previews don't copy production's bindings (D1, KV, R2) or secrets: give them test versions in the `previews` block and `wrangler preview secret put`, never the production database. On your own domain, add `X-Robots-Tag: noindex` or put Cloudflare Access in front; don't use a blocking robots.txt, because Google can still list a blocked URL ([Worker Previews](https://flaviocopes.com/cloudflare-worker-previews/), Flavio Copes). For a quick mockup or report, a Claude artifact link also works: private until you share it, and each update keeps the same link. The client edits content later; layout changes go through you. **Sell first:** send a short screen recording (benefits + a live CMS edit from the phone) with the preview link before any question list. Or put a quick concept mockup of the prospect's own site in the pitch (one agency: 40 pitches to cold leads, about 33 replies, 10 closed); it's a proof of concept, and the real design comes after signing. In client meetings show the design in context (a device mockup, or the live preview on their phone) and click through a prototype for the interactions; skewed collages and glow backgrounds are for your portfolio.
  5. **Build pages one at a time** from the design system, clearing context between pages.
  6. **CMS:** Pages CMS (Git-based) so the client can edit text and images, or Framer if they want to edit visually. Watch, don't adopt: EmDash (Cloudflare's WordPress-style CMS for Astro, 1.0 but still early, needs a paid Cloudflare account to deploy, almost no plugins yet; per one video, not in 📚 Docs). Pages CMS stays the default. A Git-based CMS (Pages CMS, Sveltia) keeps content in the client's repo; hosted ones keep it in their own store (Sanity's content lake, Payload's database) with paid tiers later. On Sanity's Free plan the content is publicly readable and an editing client must be an Administrator (private datasets and the Editor role need Growth, $15 per seat a month); Payload Cloud takes no new projects, so Payload means self-hosting. Choose the CMS before building the content collections, because the schema follows it; fields are defined in development and the client only fills them. 📚 Docs per CMS: Git-based [Pages CMS](https://app.notion.com/p/4250409facda8191b74dccfad7c85246) · [Sveltia](https://app.notion.com/p/4270409facda8157921ec6da344d46be) · [Keystatic](https://app.notion.com/p/4270409facda813ab149c6d884b79926); with a database [Sanity](https://app.notion.com/p/4270409facda8194a917c40513520f35) · [Payload](https://app.notion.com/p/4270409facda81cea32ee2d05f1b6beb) · [Strapi](https://app.notion.com/p/4270409facda81b99fffcb68cbe2fc31). Watch, not checked: AstroAdmin (builds the edit form from your Astro Zod schemas, MIT) and Scribe (git-backed, edit on the live page). Before trying either, check hosting for the client, login without GitHub and phone use.
  7. **Verify:** mobile, Lighthouse 100, accessibility, SEO basics. Run the [specification.website](http://specification.website/) checklist.
  8. **Deploy:** GitHub → Cloudflare Workers (static assets). Not Cloudflare Pages: Cloudflare is moving Pages projects to Workers, so new sites start on Workers (migration guide under *text → guides*). Keep the domain separate from hosting. Claude can set DNS via Chrome. **DNS move:** lower the TTL a day before, copy every existing record (especially **MX**, or the client's email stops), then switch.
  9. **Handoff:** a short guide or recording on using the CMS, access details, legal pages checked by a human.
  10. **Retainer ops:** meeting notes → tasks, a monthly summary email of what was done, a scheduled security and uptime check.
  **Lead-gen rules** (local service sites)
  - The headline says the benefit in plain words within 5 seconds. One CTA colour, used nowhere else. Concrete, low-friction CTA ("Få et gratis tilbud", not "Get started").
  - Real proof near the CTA: real reviews, authorisation number, years in business. At most one subtle hero animation; no parallax or heavy background images.
  - **Motion, required (WCAG 2.2.2, Level A):** anything that moves by itself for more than 5 s (carousel, rotating tabs, looping video) needs a pause control.
  - **Motion, best practice (WCAG 2.3.3, Level AAA):** honour `prefers-reduced-motion`.
  - **House exception, on purpose:** a decorative logo marquee needs no pause button, but it must pause on hover *and* on keyboard focus, and show a static logo row under `prefers-reduced-motion`. This knowingly departs from 2.2.2, because touch users can't pause it. We accept that because the EU Accessibility Act most likely doesn't apply to an info site (📚 Docs: WCAG 2.2 + EU Accessibility Act) and WCAG AA is our house standard, not a legal duty. Revisit if the client starts selling online.
  - **No hover-only dropdowns** (WCAG 1.4.13, Level AA): open on click, tap or focus, and keep the content dismissible and hoverable. A flat menu is simplest.
  - Forms: "Get a quote" on a service page pre-fills that service. The owner gets the lead instantly (email + SMS/phone ping), because fast replies win urgent jobs. Danish postcode/address auto-fill: DAWA is shut down (410 Gone) and its successor Datafordeler needs an account, so skip it unless it's worth the setup.
  - Service and area pages come from CMS collections (Astro content collections + Pages CMS) with their own SEO title and description, so a new town takes minutes. **Only create an area page that has real, unique local content** (jobs done there, local photos, specifics). Otherwise use one service page that lists the areas: Google treats near-identical city pages as doorway abuse.
  - **Images:** keep them in `src/` and use Astro's `Image` or `Picture` component. Files in `public/` are copied as-is, with no optimisation. Pages CMS uploads go wherever `media.input` in `.pages.yml` points (`output` is the URL written into content): if that is `public/`, pre-optimise before upload (1200–1600 px wide, WebP at about 80%, banners under about 120 KB) or test an `src/` path with Astro's `image()` schema on a branch.
  - **Client CMS forms:** design them on a phone. Fields in the same order as the page, each photo grouped with its alt text, required fields marked, no searchable dropdowns (they open the keyboard; use switches), photo limits in plain words ("Højst 3 MB") with a free tool to shrink them ([tinypng.com](http://tinypng.com/)), and hint examples in the site's exact format. Run a real phone test before handover.
  - **Headings in order** (h1, then h2, then h3) for accessibility and readers. Google says heading order doesn't matter for Search, and E-E-A-T is not a ranking factor (SEO starter guide).
  - **One or two actions per page:** too many choices stall visitors. Main CTA above the fold in a contrasting colour, phone number click-to-call on mobile, about three core services per page with room around them. "Contact us" is a high-friction CTA, so name the action. No dashboards or busy visuals in the hero.
  - **After the form:** the thank-you screen says who calls, from which number and when, and the owner replies within minutes. A price-range step (e.g. lot size) pre-qualifies the lead, but only with ranges the client confirmed.
  - **Local trust + AI visibility:** Google Business Profile with services, areas and a weekly post (the client owns it, you are manager). Ask for reviews by text message with the profile's review link plus a reminder, not by email. Put a homepage FAQ that answers what people ask ChatGPT. `llms.txt` and markdown pages (Elementor "Agent Ready" video) are optional and not in 📚 Docs: unverified, so don't sell them as a fix. **AI crawlers in robots.txt:** training bots (ClaudeBot, GPTBot, CCBot, Google-Extended) are separate from the bots that fetch or index pages for AI answers (Claude-User, Claude-SearchBot, OAI-SearchBot, PerplexityBot). Keep the answer bots allowed on client sites: blocking them "may reduce your site's visibility" ([Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)). Blocking training bots is the client's choice. A crawler matches only its own group, not `User-agent: *` too. robots.txt is a request, not a lock; on Cloudflare also check the AI crawler settings (Search, Training, Agent). OpenAI's bot names and the Cloudflare settings are from [Flavio Copes](https://flaviocopes.com/robots-txt-ai-crawlers/); OpenAI's own docs not read.
  - Run all copy through an anti-slop pass, then the client's real words.
  - Keep your Astro starter as a template repo and turn repeated steps (SEO check, launch check, area pages) into skills.
  - Plain HTML or Astro beats WordPress unless an existing plugin saves you days of work.
  - Framer: its built-in agents and branches are fine for drafts; the Framer MCP was flaky on fine layout and mobile.
  - AI chat widgets on client sites always need a way to reach a human.
  - The client operating system (*text → workflow: client operating system*) is the app to run this whole business from.
  - **Qualify the client in the first call:** clients who want to edit visually or blog themselves need a CMS (Pages CMS) or are better on Framer/WordPress; time-poor clients who email changes are the best fit.
  - **Price the outcome, not the hours:** if Claude makes you 3× faster, an hourly invoice gets 3× smaller. Sell fixed packages, plus what AI doesn't do: scoping, owning the result, fixing it when it breaks.
  - **Rescue jobs:** a client app built in Lovable or similar: audit first (price shown vs price charged, can anyone reach payment without an account, secrets in the page) and quote the rewrite separately.
  - **Scope client work in checkable milestones:** Claude does small, specified jobs well; it stalls on anything it has no access to (CMS login, analytics) and on big projects, where it hands over the first part as done.
  - **Campaign traffic goes to one landing page per offer,** never the homepage: no menu, one action. A booking page answers three things: what this is (plain name, say if it's free), what happens after yes (3 steps), and proof from people like them.
  - **Pages AI can quote:** plain text on what you do, for whom and where, what it costs (or what changes the price), how working together goes, with proof.
  **Accounts, ownership & data** (set up before the first client launch)
  - **Business accounts, not personal ones:** a business email (e.g. [ali@yourstudio.dk](mailto:ali@yourstudio.dk)) for Cloudflare, Resend, Greptile and other services, and a GitHub **organization** for client repos (transferring a repo is one click). Signing up with your personal GitHub or email ties every client to your private accounts.
  - **The client always owns:** the domain and DNS (you get delegated access), their Google Business Profile (you get manager access), logo, photos and texts.
  - **Client owns, you operate** (replaces hosting models A/B, Nov 2026): from day one, one container per client under your login: a Cloudflare account via Create Account, a GitHub organization + repo named after the client, a Resend team. You build and pitch inside it; at handover the client becomes owner and you stay admin, so nothing migrates. Put "client owns, you operate + monthly retainer" in the contract.
  - **WordPress with an agent:** a scaffolded custom theme beats a page builder; small edits land in seconds because the agent doesn't wade through builder markup (one creator, sponsored demo).
  - **One system per client, not one platform:** a custom CRM or shop gets its own Worker, D1 and R2 per client, so one bug or breach never touches the others. A shop admin backend only if the owner insists on logging in; it adds login, 2FA and Cloudflare Access work.
  - **The client's work identity:** one free GitHub account (own 2FA, recovery codes printed) used to sign in to GitHub, Cloudflare, Resend and Pages CMS. An email-only Pages CMS login is not enough for independence. Master keys stay outside GitHub: domain registrar, email inbox, Google Business Profile.
  - **Domain + email for clients without one:** [Simply.com](http://simply.com/) by default (Danish support, .dk). The client creates the account himself (CVR + MitID): domain + email only, auto-renew on. Budget from renewal prices, not the first-year price.
  - **Handover call** (20–25 min): client GitHub account → owner of the org → Sign in with GitHub to Cloudflare (Super Administrator), Resend (Admin) and Pages CMS. Hand over the CMS guide, a one-page emergency plan and a PDF of the client portal.
  - **Client folders:** per client, `incoming/` (photos, copy, a subfolder per page, reference screenshots named after what you like) and `outgoing/` (deliverables). A WordPress site can be migrated from its public URL; Claude needs no login.
  - **GDPR:** leads (names, phone numbers) stored in your D1 or sent through your Resend make you the client's **data processor** and the client the **data controller**. Sign a data processing agreement (databehandleraftale, Datatilsynet has a template), name sub-processors (Cloudflare, Resend) in the privacy policy, and set a retention period.
  - **Handover clause:** how the site, data and accounts move if the client leaves (export D1, new keys, repo transfer).
  - **Secrets** live only in the platform's secret store and a password manager. Never in notes, chats, email or the repo.
  - **Sample content + launch guard:** previews can use realistic sample text and royalty-free photos, flagged as sample in the data. A build script blocks launch (noindex off) while any sample, placeholder, test email mode or test key remains. Never fake reviews, ratings or client logos. Photos borrowed from the old site or a partner get a credit and a flag, so the guard blocks launch until the client confirms permission.
  - **Google reviews: real customers only.** No family. No friends unless they were genuine paying customers, and never as a seeding campaign. Nothing in return (for example a free demo site). Google's Maps user-contributed content policy bans conflict-of-interest content (personal and family relationships among the examples) and content posted because a business offered an incentive.
  - **Own-site testimonials must be genuine.** Friends or family only with the relationship stated, never presented as independent customers. Don't call someone a customer unless they bought something. If you show customer reviews, say how they're collected (for example "collected by email from clients after delivery"). Basis: Danish marketing law (markedsføringsloven) and the EU unfair commercial practices rules; in the Rekom case, undeclared staff reviews led to a 400,000 kr fine. ⚠️ Forbrugerombudsmanden's 2016 review guidelines (PDF) not yet read.
  - **Google reviews on the site:** only through the Places API, live, with the author's name and avatar, a link to each review on Google Maps and Google Maps attribution. Never copy-paste or store review text (Places API policies). Otherwise use your own client testimonials.
  - **AI images are never proof:** never use an AI-generated image of real staff, real premises or real work. Flagged royalty-free samples only. An AI image of a real person or place counts as a "deep fake" (AI Act Art. 3(60)) and must be disclosed (Art. 50(4)). Fines go up to €15M or 3% of turnover (Art. 99(4)(g)). It applies from 2 Aug 2026 (recital 179).
  - **Newsletter (only if added):** an unticked opt-in box, one-click unsubscribe, and no email sequences without consent (markedsføringsloven § 10; a 20,000 kr fine was given for auto sign-up). Run third-party email tools (for example Omnisend) in opt-in consent mode. Double opt-in alone doesn't stop bots (one blog got about 5,000 fake sign-ups): the form posts to your own server code (Turnstile + rate limit), never straight to the email tool, and the confirmation link opens a page with a Confirm button (a POST), because email security scanners open links. Confirmation tokens are single-use, stored hashed and expire after 24 h ([bot attack](https://flaviocopes.com/newsletter-spam-attack/), [scanner-safe opt-in](https://flaviocopes.com/scanner-safe-double-opt-in/), Flavio Copes).
  - Not legal advice: have the contract and DPA template checked once, then reuse them for every client.
  - ▸ 🎥 Learn more from these videos
    - [Your Website Won't Matter In 2 Years. THIS will.](https://www.youtube.com/watch?v=UiHKmj3zhJM) — knowledge catalog
    - [My Actual AI Stack Right Now](https://www.youtube.com/watch?v=zwoyqvMtMSA) — agency owner: Framer + MCP, client ops
    - [I stopped using plan mode.](https://www.youtube.com/watch?v=krhkmockjCM) — client redesign done in phases
    - [Why Beautiful Websites Don't Convert](https://www.youtube.com/watch?v=Toonu-cTE60) — lead-gen conversion basics
    - [Sites I Built This Month With Claude](https://www.youtube.com/watch?v=dCeIH1ikD4Q) — local-service sites, lead routing, area pages
    - [How I build complete client websites in minutes with AI](https://www.youtube.com/watch?v=r5_vyNo-zOU) — location-page CMS pattern
    - [How to never wait for client copywriting again](https://www.youtube.com/watch?v=6oaWs9pP2iw) — copy before design
    - [I Replaced WordPress with this Stack for a Real Client Website](https://www.youtube.com/watch?v=Iz-TC0uP6Gc) — Astro + CMS + Cloudflare, client questionnaire, FAQ from objections
    - [Goodbye Elementor. I'm moving on.](https://www.youtube.com/watch?v=Jsk95W0f3eU) — HTML prototypes with client comments, clients edit content only
    - [Pages CMS docs](https://pagescms.org/docs/) — collaborators, email login, what an editor can and can't change
    - [Psychology of a High Converting Website](https://www.youtube.com/watch?v=rAUFROXxuVU) — first impression, fewer choices, proof next to the CTA, visual hierarchy
    - [Local Business Website Marketing (Copy This To Blow Up Online)](https://www.youtube.com/watch?v=PQ7zH2wlPBo) — quote form + follow-up, Google Business Profile, reviews by text, homepage FAQ
    - [Most Business Websites Are Invisible to ChatGPT](https://www.youtube.com/watch?v=x-ovX64s93E) — find/read/act checks for AI agents (WordPress-specific tool)
    - [Is This The Best FREE Image Optimizer? Squoosh](https://www.youtube.com/watch?v=a3Z8q0bmK30) — resize + WebP defaults for images that skip Astro's optimiser
    - [What CMS should you use for Astro websites? Four choices compared](https://www.youtube.com/watch?v=12CLQ5YGxFI) — Git-based vs hosted CMS, decide before building
    - [The DEFINITIVE process to present UIs like a pro](https://www.youtube.com/watch?v=7cTdCu8HMgM) — client presentation vs portfolio presentation
    - [I Answered Your Angriest Comments About Building Websites With AI](https://www.youtube.com/watch?v=oRHroxGM5hc) — qualify clients, EU data
    - [The Reality Of Freelance Dev in 2027...](https://www.youtube.com/watch?v=UCVEeaJiFng) — price outcomes, rescue jobs
    - [I Gave Claude 100 Real Freelance Jobs (It Earned $12,564)](https://www.youtube.com/watch?v=T8IReVFl-lM) — checkable milestones, where Claude stalls
    - [The Era of the Website Is Over. Here's What's Replacing It.](https://www.youtube.com/watch?v=vIy3i1RScwA) — landing page per offer
    - [How I Build Websites in 2027 (70+ Sites, No WordPress)](https://www.youtube.com/watch?v=c1OvCXXqU9Q) — client folders, WordPress migration
    - [How I Built a Custom CRM & Email Marketing Platform](https://www.youtube.com/watch?v=CL2mxJ3_SSw) — one system per client
    - [I Replaced WooCommerce with Claude (Full Store + Admin Backend)](https://www.youtube.com/watch?v=o27nDC4P-EQ) — shop admin backend trade-offs
    - [A 100% AI Agentic Workflow in WordPress (Shader)](https://www.youtube.com/watch?v=QL0gnZGducw) — custom theme, sponsored demo
- ▸ 💸 **14 · Models & cost**
  > 🎯 **Goal:** the right model for the job, and no surprise bills.
  - Use a subscription, not the pay-per-use API, for your own coding. Start on Max $100.
  - **Routing:** strongest Claude model for planning, design, writing and most coding · top model at max effort, or a second model like Codex, for the nastiest bugs · Sonnet for subagents, research and worker tasks (it can match Opus on clearly specified work); Haiku only for trivial searches, since its mistakes come back as extra fix rounds. Compare total usage, not price per token.
  - **Effort:** the model's default (`medium` on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5; levels: low, medium, high, xhigh, max) for most work, high/extra-high for big or hard jobs. Max burns usage and tends to overthink. A strong setup (tests, browser checks) matters more than effort. Higher effort pays off when Claude verifies its own work, debugs or researches the web, not when it explores the codebase (toggle 16).
  - **Fable 5.2:** not any plan's default, and its usage can bill to usage credits instead of your plan's included limits. It needs Claude Code v2.1.321 or newer. A bigger plan doesn't simply buy more Fable. Creators use it for big architecture plans, rewrites and visual work (motion-graphics explainers, 3D, games) and keep Opus as the daily driver; Fable is slower and, per Ras Mic, about twice the price per token.
  - **Switching models costs a cold cache:** each model has its own prompt cache, and a switch (`/model`, or `opusplan` flipping from plan to build) recomputes the whole request. Pick the model at session start. Use `/model opus` as a deliberate fresh session for merge and fix work. Need a cheap model for one small job? Hand it to a subagent (its own context and cache) instead of switching.
  - **Save tokens:** short `CLAUDE.md` · CLI instead of MCP · /clear between tasks · concise output style · specific prompts · plan before building.
  - Agent teams cost about 7× the tokens. A 15-minute security audit with a team cost one creator about $80.
  - **Cache lifetime** (prompt-caching docs): 1 hour on a subscription within included usage. 5 minutes with an API key, on usage credits, over the limit, and for subagents. Fable on usage credits therefore means a 5-minute cache, so don't leave Fable sessions idle. Coming back after the cache expires re-pays for the whole context, so start fresh with a handoff instead.
  - Don't `/compact` a long chat after its cache has expired: compacting rereads the whole chat at full price. Write a handoff and /clear instead.
  - A /loop, /goal or scheduled task re-sends the whole chat each time it fires, so run them in small sessions.
  - Asking for a subagent: say exactly what it returns ("run the tests, report only the failing ones with their errors"). Every subagent spends the same limit.
  - Name the file and function in the prompt ("the bug is in checkout.js, totalPrice") so Claude reads one file, not dozens.
  - Check /usage to see what is eating your limit.
  - **Notion through MCP is token-heavy:** pages come back with a lot of markup (the Build with AI page is ~380k characters). Fetch a big page once, save it to a scratch file and search that; keep a code project's task list in `docs/ROADMAP.md`, not Notion.
  - **Fewer tokens:** check `/usage` for what eats your limit; set a default model for subagents (one task each) instead of inheriting the main model; lower the auto-compact threshold (`/autocompact`) on 1M-context models. Token-saver tools: RTK only pays off in sessions full of terminal output (big git diffs, long test runs; 76% in one git-heavy demo) and saved little or cost more in normal file-editing work; Caveman saved little. Try a plain "answer concisely" first.
  - **Built-in Explore helper may run on your main model.** Per the video it ran on Haiku until 1 July 2026 and now follows your main model (Opus), so file searches cost top rates. Ask: "Make me a custom explore agent that runs on Haiku"; an agent named `explore` overrides the built-in (Dooby; ⚠️ not checked in the docs).
  - **Cap your usage credits** (Settings → Usage). Past your plan limit Claude keeps going at per-token prices, so set a monthly cap; once you're on credits the cache is only 5 minutes (Dooby; matches the cache-lifetime rule above).
  - **Skip code-graph tools to save tokens** (Graphify test: 27 runs, one 2,100-file Python repo, creator's numbers). Claude Code doesn't load your code at session start (a fresh session was ~27k tokens, none of it your code); it searches and opens files when needed. Plain, a `/init` `CLAUDE.md` and Graphify cost about the same per question (~116k, 126k, 124k tokens, mostly cache hits) and Graphify was slower. Its "9× fewer tokens" compares against pasting every file. What helps: name the file or function in the prompt, and a short `CLAUDE.md`. A code index may help on a far bigger repo (Dynamis AI Mastery channel).
  - Rankings change every few months. Re-test when a new model drops; keep your workflow.
  - **Keep your work portable:** skills, prompts and notes live in your repo or Drive, not only inside one app's projects, so you can move if a plan's limits or prices change (Ryan Doser and Aaron McAuliffe).
  - ▸ 🎥 Learn more from these videos
    - [Which AI Subscription is worth the cost?](https://www.youtube.com/watch?v=63p9hdRRXkM)
    - [Lets talk about Codex (why i switched)](https://www.youtube.com/watch?v=lSjzGHPpzic) — model routing, second opinions
    - [Every AI tool you need to be using in August 2026](https://www.youtube.com/watch?v=u0_5qgc3k0Y)
    - [Every Claude 2.0 Concept Explained for Normal People](https://www.youtube.com/watch?v=tcb5q_6jwvY) — plans, effort levels, newer commands
    - [5 Claude Myths Even "Pros" Fall For](https://www.youtube.com/watch?v=v9YVQoeSp-I) — Sonnet vs Haiku, plugins, plan mode
    - [How to Actually Code with AI (ft. Matt Pocock)](https://www.youtube.com/watch?v=mU8WKII1gpk) — effort, merge danger, deterministic checks
    - [My Fable 5.2 Workflow](https://www.youtube.com/watch?v=fTJ6YLUDrQc) — when Fable, when Opus
    - [Stop Hitting Claude's Token Limit](https://www.youtube.com/watch?v=0RF9ml43ups) — cache, one task per session, subagents
    - [Claude Pros Don't Pay for Max](https://www.youtube.com/watch?v=ZRKAw472Nmk) — /compact cost, loops, /usage
    - [Unfortunately, Never Hitting Your Claude Limit is Too Easy](https://www.youtube.com/watch?v=H2nWsau3ItE) — fewer tokens, plain instruction
    - [This AI Coding Workflow Is a GAME CHANGER](https://www.youtube.com/watch?v=QbLKCTEN-yA) — Notion MCP overhead, plan/implement/review profiles
    - [I Cut My Claude Token Usage By 94.6%](https://www.youtube.com/watch?v=Uw-SRQbI8HU) — Explore on Haiku, credit cap
    - [I Tested 27 Claude Code Runs: Does Graphify Actually Save Tokens?](https://www.youtube.com/watch?v=R8r5Or0Xajg) — graph tool didn't save tokens
    - [Give Me 14 Mins and I'll Save You Millions of Claude Tokens](https://www.youtube.com/watch?v=peZyP4UC88U) — cache, compact, defaults
    - [Claude Code + RTK : Saves 90% Tokens](https://www.youtube.com/watch?v=CncyYt9ozAQ) — RTK: 76% in a git-heavy demo
- ▸ 🛰️ **15 · Advanced: automation** (after you've shipped 2–3 projects)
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
  - **Hand agents a responsibility, not a task:** one row per responsibility: goal, scope and what it may not do, how often it runs, the number that shows it works, when to ask you, an end date.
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
    - [She Designs Real Apps With AI (No Coding Required)](https://www.youtube.com/watch?v=3iFwjyyVNCA) — builder plus reviewer agent
    - [I don't use my macbook anymore](https://www.youtube.com/watch?v=a1Vfvx9RIqE)
    - [Watch My AI Software Factory Ship Your Ideas LIVE](https://www.youtube.com/watch?v=IsWEWB-Ownk) — Cole Medin, 2.5 h livestream (lessons in the second half): two pipeline numbers, one record per task
- ▸ ⚖️ **16 · Where the creators disagree** (and what we do)
  | Question | The debate | What we do |
  | --- | --- | --- |
  | Plan mode? | Raroque and Nick: always. Casel and Dave: stopped using it, plan in files or just build. | Plan mode for one-session tasks; plan files for anything bigger. Everyone still plans. |
  | Claude Code vs Codex? | Ras Mic and Raroque moved mostly to Codex for value and computer use; both keep Claude for design. | Claude Code is your main tool. Add Codex later as a second opinion. |
  | How big a `CLAUDE.md`? | Some say iterate on it forever; Ras Mic says 95% of people don't need one. | Short. Workflows go in skills, knowledge in docs. |
  | MCP or CLI? | MCPs are convenient but cost lots of context. | CLI when one exists; MCP for browsers and design tools. |
  | Let agents run alone? | "Ships overnight" vs "one wrong assumption ruins everything". | Only with a measurable finish line, and only after shipping by hand. |
  | Skip permissions? | Nick always does; others never; the Claude Code safety video's creator also works in bypass mode, with a destructive-command guard hook, a sandbox for runs over 30–40 minutes, a Git snapshot and a backup. | Allowlist + auto mode instead. |
  | Read the code? | IndyDevDan: understand it deeply. Others: rarely read it. | Always read database tables, types, file structure and anything touching auth or money. |
  | A `CLAUDE.md` rule after every fix? | Lytbox: add a rule after each design fix. Toggle 2: only after 2–3 repeats. | Design fixes go into `docs/design-system.md` right away; `CLAUDE.md` rules only after repeats. |
  | How much effort? | Ras Mic: high or extra-high, rarely medium. Matt Pocock: medium, even low; high only when it verifies, debugs or researches. | Anthropic's default (medium) for most work; raise it for verification, debugging and hard planning. Docs outrank YouTube. |
  | How many references? | Leon Lin (Taste skill): 9–12 reference images and a short prompt. Toggle 5: dumping every reference gives a Frankenstein. | Borrow the *structure* section by section from many sites (the wireframe); take the *look* from one direction. Group references by direction and build from one. |
  | Spec first or prototype first? | Spec Kit and plan-first creators: write the spec, then build. Theo: build a scrappy version first to find the hard parts, then write a much simpler plan and build it properly ("build it three times, throw away the first two"). | Unclear UX or unknown feasibility: a throwaway prototype on a `prototype/` branch first, then a short plan from what it taught you. Clear feature: plan file first. |
  | Roadmap in Markdown or a ticket board? | Owen (Linear): Markdown plans fall apart (no status, dependencies or shared view); agents should work from tickets. Toggle 4: `docs/ROADMAP.md` in the repo. | Solo: `docs/ROADMAP.md`, which every session can read. Move to GitHub Issues or Linear (CLI or MCP) once other people or many parallel agents join. |
  | How many fonts? | Kole Jain: one is fine, two is common (a display or serif font for headings, a sans for text), three at most. Toggle 5 said one family, while its page anatomy already used a font pair. | Two families: one for headings, one for body text (decided 2026-11-29, replaces the one-family rule). Never a display or handwritten font for body text. |
  | Mix icon styles? | Kole Jain: different icon styles are fine in visually separate areas (nav vs content). Toggle 5: one icon set, never mix outline and filled. | One icon set. It's simpler to check, and AI mixes sets by accident. |
  | Animated headline on the first screen? | Kole Jain animates the hero text line by line. "I Studied 10,000 AI Websites": the headline, text and button are readable at once. | Readable at once on the first screen; text animation only further down, with reduced motion respected. |
  | More accounts and tokens? | Theo ("If you have a Claude sub, watch this"): several Claude and Codex accounts behind a proxy that keeps sign-ins alive and sends all traffic through one home IP so servers aren't detected; "this might get you banned, this might be against the terms". He agrees a subscription must never serve your users' traffic. | Don't. One account per person, signed in only in the official Claude Code (📚 Docs: Claude Code legal & compliance). Need more? A bigger plan, or the API for anything users touch. |
  | Let agents merge low-risk PRs? | OpenAI's factory (as reported): an agent labels each PR low or high risk and merges the low-risk ones once CI is green. Toggle 9: you merge. | You merge. The PR still states its merge danger (toggle 9), and `gh pr merge` stays on ask. Revisit only for docs-only PRs once CI is solid. |
  | How many design directions? | Stephen Zhang (via Chip): generate 8–10 directions on the Paper canvas and compare them side by side. Toggle 5: ask for 3–4 variants; clients see 2–3. | 8–10 only when exploring a new section's layout on a canvas, where comparing is cheap. 3–4 when iterating a page; 2–3 for the client. |
  | Several shaders in one spot? | Chip's Paper builds stack shader layers: two Liquid Metal layers for a two-tone logo, Gem Smoke on logo and wordmark over a Smoke Ring haze (footer), a Liquid Metal glow plus a shader on the icon (AI button). Toggle 5: one shader per view, since each loads the visitor's GPU. The article doesn't discuss performance. | One per view on client sites. No stacking on real sites: get the look from one well-tuned shader (Chip's per-shader settings are in toggle 5) and do the rest in CSS. Layered builds only as showpieces. |
  | One change per prompt? | Chip names every icon swap for the page in one prompt, and it worked (but each font-weight fix needed its own). Toggle 5: one change per prompt. | One *kind* of change per prompt: a list of related swaps (all icons) is fine; unrelated asks stay apart. |
  | How clients comment on prototypes? | Chip's Feedback Tunnel: a public [trycloudflare.com](http://trycloudflare.com/) link to your local site, comments land in `FEEDBACK.md` for Claude. Toggle 13: a Cloudflare Workers branch preview with noindex or Access and test bindings. | Workers preview stays the default. Feedback Tunnel is an alternative when needed: a short live session, a build with no keys, its "notes are UI requests only" rule in `AGENTS.md`, tunnel closed afterwards (📚 Docs: Quick Tunnels). |
  | Two agents in one worktree? | Conductor (Stephen Zhang): a "new chat" in the same worktree for small parallel tasks, accepting some collision risk. Toggle 7: one feature = one worktree = one agent = one PR. | Keep one agent per worktree. ⚠️ Open: research how to run small parallel tasks effectively before changing this. |
  | Do clients edit their own site? | Doug (Convology): no logins or CMS; clients email changes, he keeps the source and works on retainer. Toggle 13: Pages CMS, client owns the accounts | Offer both: retainer-only suits time-poor clients; a CMS for clients who edit. |
  | How much structure for Claude? | Doug: no "AI OS", just a folder per client and let Claude work. Toggle 2: short [CLAUDE.md](http://claude.md/)  • docs + skills | Ours for apps and long projects; a plain folder is fine for small brochure sites. |
  | Token-saver skills (Caveman) | Guide AI-tools text lists Caveman. The Claude-limit video: a plain "answer concisely" gets most of the saving; RTK cost more in a test. RTK's own demo (git-heavy, one run) saved 76%, but file-editing work saves much less | Try the plain instruction first. |
  | Code-graph tools (Graphify) to save tokens? | A viral reel (1.3M views): a free graph tool makes a $20 plan do what $100 did. Test video: no saving on one repo, slower, and Claude Code doesn't scan your code at start | Don't install it for tokens. Name the file or function; keep `CLAUDE.md` short. Re-test only on a very large repo. |
- ▸ 🧰 **17 · Templates & checklists** (copy these into new projects)
  - ▸ 📄 Starter `CLAUDE.md`
    ```markdown
    # Project: <name>
    <One sentence: what this is and who it's for.>
    
    ## Stack & commands
    - <e.g. Next.js + TypeScript + Tailwind + shadcn/ui, Convex, Vercel>
    - Dev: npm run dev · Test: npm test · Types: npm run typecheck · Lint: npm run lint
    
    ## How we work
    1. Never build on main. Every task starts in its own git worktree off origin/main.
    2. Before coding: restate the task, the files you'll touch and the acceptance criteria.
    3. Deliver only what was asked. No extra refactors, cleanups or features. Don't build for hypothetical future needs.
    4. Before saying done: run typecheck, lint and tests, and check the UI in Chrome on desktop and mobile with no console errors.
    5. Report exactly which checks passed, failed or were not run. Never claim completion without evidence.
    6. Open a PR with before/after screenshots, then run greploop until Greptile gives 5/5.
    7. At the end of a session, append to docs/project-log.md: what was asked, what was decided and why, what shipped.
    
    ## Design
    - Always use docs/design-system.md. Never invent new colors, fonts, spacing or icons.
    
    ## Security (non-negotiable)
    - Secrets only in server environment variables. Never in client code.
    - Auth, permissions, rate limits and plan checks happen on the server.
    - The client never talks to the database directly.
    
    ## Gotchas
    - <add a line only when Claude repeats the same mistake 2-3 times>
    
    ## Docs
    - docs/brain.md is the index: SPEC, ROADMAP, DECISIONS, project-log, design-system.
    ```
  - ▸ 📄 Plan template
    ```markdown
    # Plan: <feature>
    
    ## What we're doing
    <2-3 sentences: the outcome, for whom, why>
    
    ## Steps
    1.
    2.
    
    ## What we're NOT doing
    -
    
    ## How we'll verify (acceptance criteria)
    - [ ] <observable behavior, e.g. "logged-out user is redirected to /login">
    - [ ] Works on mobile, no console errors
    - [ ] Tests for <...> pass
    ```
  - ▸ 📄 Ticket template (bugs & features)
    ```markdown
    ## Summary
    ## Steps to reproduce
    ## Expected behavior
    ## Actual behavior
    ## Impact (who's affected, how badly)
    ## Suggested next step
    ```
  - ▸ 📄 `docs/brain.md` + `project-log.md`
    ```markdown
    # brain.md — start here
    - SPEC.md — what we're building + acceptance criteria
    - ROADMAP.md — headings are columns (Backlog / Doing / Done), bullets are cards
    - DECISIONS.md — important decisions and why: the options you rejected and the exact constraint that ruled them out, what would make you reconsider, a status (proposed / accepted / superseded, linking the replacement), and "reason not recorded" rather than a reason the agent invents later. Read an agent's draft before committing it: "we considered X" easily turns into "X is planned" ([Flavio Copes](https://flaviocopes.com/project-decisions/))
    - project-log.md — append-only session log
    - design-system.md — tokens and components
    ```
    ```markdown
    # project-log.md (append only, newest at the bottom)
    ## 2026-10-17 — <feature>
    - Asked: ...
    - Decided (and why): ...
    - Shipped: ... (PR link)
    - Next: ...
    ```
  - ▸ ✅ Pre-launch checklist
    - [ ] Security review (OWASP Top 10 + dependency audit) done and fixed
    - [ ] Secrets only in server env vars; nothing sensitive in the browser's network tab
    - [ ] Lighthouse 90–100 on key pages, mobile checked
    - [ ] Analytics, error tracking and emails tested
    - [ ] Google/Apple sign-in works
    - [ ] Legal pages + cookie banner, read by a human
    - [ ] SEO: titles, descriptions, OG images, sitemap, robots.txt, llms.txt
    - [ ] Spending caps and budget alerts on every paid service
    - [ ] Backups / export of data possible
    - [ ] Custom domain + HTTPS
- ▸ 🛡️ **18 · Security, privacy & accessibility** (run before every launch)
  Checked against the official docs on 2026-11-26. Sources and details are in the [📚 Docs](https://app.notion.com/p/4250409facda81a6a718cc377ff8b1f8) database. ⚠️ = not verified yet.
  **Top 10** (details below)
  1. Secrets only in the platform's secret store; nothing secret in `PUBLIC_` variables; a secret scan before every push; a spend limit on every AI key.
  2. Forms validated on the server (Astro Actions), Turnstile verified server-side, rate limits on form and login paths.
  3. Security headers and CSP on; nothing untrusted in `set:html`; MDN Observatory grade A.
  4. Every dependency real and correctly spelled; lockfile committed, `npm ci` and `npm audit` in CI.
  5. GitHub Actions pinned to commit SHAs with read-only permissions.
  6. The client is the registrant and pays; you get invited roles, never shared logins; 2FA everywhere.
  7. Email DNS (SPF, DKIM, DMARC ending at `p=reject`); copy every record before moving DNS; DNSSEC and CAA on.
  8. WCAG 2.2 AA: a pause control for auto-motion over 5 s, no hover-only menus, checked with axe.
  9. Consent before non-essential cookies and embeds; fonts self-hosted; video and maps click-to-load; US services on the DPF list.
  10. Core Web Vitals: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
  **Build & deploy**
  - [ ] Pages are static by default; render on demand only where needed (forms, login)
  - [ ] Deploy on Cloudflare Workers with static assets, not Pages ([why](https://app.notion.com/p/4250409facda814da781eb8d21838be6))
  **Secrets** ([Astro](https://app.notion.com/p/4250409facda81258d7fee9131d1ff10) · [Cloudflare](https://app.notion.com/p/4250409facda814da781eb8d21838be6))
  - [ ] Secrets set with `wrangler secret put`; local ones in `.dev.vars` / `.env`, both git-ignored
  - [ ] Astro: `context: "server", access: "secret"`; nothing secret in `PUBLIC_` variables
  - [ ] ⚠️ Secret scan before every push (gitleaks); rotate any key that was ever committed
  - [ ] Spend limit on every AI API key; after a host incident report, rotate all keys stored there
  - [ ] Dependabot alerts + security updates on. Public repos: secret scanning is free. Private personal repos get none, so rely on gitleaks there ([GitHub](https://app.notion.com/p/4250409facda817d9b11f281197124f0))
  **Pipeline** ([Actions](https://app.notion.com/p/4250409facda81c0b3a6c027a1c723f2))
  - [ ] Actions pinned to a full-length commit SHA; top-level `permissions: contents: read`; no `${{ }}` of PR titles/branch names inside `run:`
  **Client has no domain, hosting or email yet** ([Punktum dk](https://app.notion.com/p/4250409facda81c3b2a2eee49dc93a66) · [Simply.com](https://app.notion.com/p/4250409facda815bb00ef5c98d66b95b) · [Hostinger](https://app.notion.com/p/4250409facda81a4981aff0960f3e150))
  - [ ] The client creates the account, pays with their own card, and is the registrant (their CVR/MitID). You get invited: Simply role **Udvikler**, Hostinger role **Collaborator**. Never shared logins
  - [ ] Client completes Punktum's .dk activation + MitID check straight away (Hostinger deletes an unactivated .dk after 4 days)
  - [ ] .dk: always [Simply.com](http://simply.com/), never Hostinger (decision 2026-11-27). Since 1 July 2026 .dk domains are only managed via a reseller
  - [ ] 2FA with an authenticator app on the client's account and on yours
  - [ ] Auto-renewal on with a card; the account email is one the client reads. Simply renews webhotel and domain separately
  - [ ] Email: SPF + DKIM + DMARC from the provider. DMARC ends at `p=reject` (Simply default; Hostinger starts at `p=none`)
  - [ ] Moving DNS to Cloudflare: copy MX, SPF, DKIM and DMARC first, then switch nameservers, then add Cloudflare's DS record at the registrar
  - [ ] Handover: remove your access when done (Simply: change FTP/DB passwords too)
  - [ ] Client email: a real mailbox (Simply) added as a separate account in the Gmail app / Outlook / Apple Mail. No external forwarding (Simply advises against it), and no Gmail "Send as" (ends January 2027) ([Gmail](https://app.notion.com/p/4250409facda81bab669db8be9caf11c))
  - [ ] Cloudflare Email Routing only for receive-only addresses (e.g. a form address → the client's inbox). It's not a mailbox and can't send normal email ([Email Routing](https://app.notion.com/p/4250409facda81dfb3eddcaae4e96996))
  **Pages CMS** ([details](https://app.notion.com/p/4250409facda8191b74dccfad7c85246))
  - [ ] GitHub App installed with "Only select repositories" → only the site repo; uninstall or suspend when the project ends
  - [ ] Client invited as a collaborator by email (can edit content and media, not `.pages.yml`); `settings.commit.identity: user`
  - [ ] `delete`/`rename` turned off where the client shouldn't remove pages; media limited by `extensions` + `rename: safe`
  - [ ] Rich-text HTML only from trusted editors if rendered with `set:html`
  - [ ] A save removes keys the form doesn't describe (`settings.content.merge` is off by default): keep flags and credits in hidden or readonly fields, or in a file the client never edits, and add a test that fails on stray keys
  **Cloudflare Workers deploy** ([details](https://app.notion.com/p/4250409facda81968a49c49dc53e0f83))
  - [ ] Production on a Custom Domain; `"workers_dev": false`
  - [ ] Preview URLs behind Cloudflare Access (they're public by default); preview secrets set by command
  - [ ] Cloudflare GitHub app installed on the site repo only
  **Domain & DNS** ([DNSSEC + CAA](https://app.notion.com/p/4250409facda811da0dbcdb37aae7ac8) · [email](https://app.notion.com/p/4250409facda8171af75d9cb034f07dc))
  - [ ] DNSSEC on, DS record at the registrar (automatic with Cloudflare Registrar); turn it off before ever moving nameservers
  - [ ] CAA record added (Cloudflare adds its own CAs automatically with Universal SSL)
  - [ ] SPF, DKIM, DMARC set via DMARC Management. Domain that sends no email: `v=spf1 -all` · `v=DMARC1; p=reject; sp=reject` · `*._domainkey` → `v=DKIM1; p=` · null MX `0 .`
  - [ ] `/.well-known/security.txt` with Contact + Expires (< 1 year) ([RFC 9116](https://app.notion.com/p/4250409facda818d860eff37ddcb0339))
  **Forms & input** ([Actions](https://app.notion.com/p/4250409facda8147a376c2aeac8a9177) · [checkOrigin](https://app.notion.com/p/4250409facda81dbbdacf0696c2efa60) · [Turnstile](https://app.notion.com/p/4250409facda8125ab8af6abbc3d499e))
  - [ ] Validate on the server with Astro Actions (Zod)
  - [ ] Turnstile on public forms, verified server-side with Siteverify
  - [ ] Rate-limit form and login paths (Free plan: path-based rules)
  - [ ] Public form endpoint hardened: a body-size limit (about 2 KB), only the exact fields you expect, a second rate limit per (hashed) email address, the same neutral "request received" reply for new and known addresses, cheap checks first so only clean requests reach the database and email ([Flavio Copes](https://flaviocopes.com/harden-public-form-endpoint/))
  - [ ] `security.checkOrigin` stays on; JSON endpoints get their own origin check
  **Output & headers** ([Astro](https://app.notion.com/p/4250409facda81dbbdacf0696c2efa60) · [Cloudflare](https://app.notion.com/p/4250409facda814da781eb8d21838be6) · [OWASP](https://app.notion.com/p/4250409facda8185b344f79d8a061b63))
  - [ ] Nothing untrusted goes into `set:html`
  - [ ] `security.csp: true` in the Astro config
  - [ ] Static files: headers in `_headers`. Server-rendered pages: the same headers in Astro middleware ([how](https://app.notion.com/p/4250409facda81768a4bc222ed4ab473))
  - [ ] `nosniff` · `strict-origin-when-cross-origin` · HSTS · CSP `frame-ancestors` · no `X-XSS-Protection`
  - [ ] HSTS: start with a short max-age; add preload last
  - [ ] Every CDN `&lt;script&gt;`/`&lt;link&gt;` has `integrity="sha384-…"` + `crossorigin="anonymous"`, or is self-hosted ([SRI](https://app.notion.com/p/4250409facda8158ae30fb95e455714e))
  - [ ] MDN HTTP Observatory grade A (90+) or better on the live site ([Observatory](https://app.notion.com/p/4250409facda81029d55e92e0ce0b5e4))
  **Cloudflare account** ([details](https://app.notion.com/p/4250409facda8125ab8af6abbc3d499e))
  - [ ] Free Managed Ruleset (WAF) turned on
  - [ ] SSL mode Full (strict) · API tokens, never the Global API key · 2FA on Cloudflare and GitHub · admin pages behind Cloudflare Access (Zero Trust Free plan)
  **Dependencies** (OWASP A03:2025, Software Supply Chain)
  - [ ] Every package the AI adds is real and correctly spelled; lockfile committed; `npm audit` clean
  - [ ] CI/deploy uses `npm ci` + `npm audit --audit-level=high` ([npm](https://app.notion.com/p/4250409facda81168a16fd607cba4d70))
  **Accessibility, privacy & legal** ([WCAG + EAA](https://app.notion.com/p/4250409facda816ca5eee59c9e4efb96) · [cookies](https://app.notion.com/p/4250409facda818b91bbf6fcae86bb14))
  - [ ] WCAG 2.2 AA; check with axe
  - [ ] Auto-motion over 5 s has a pause control, or is a decorative marquee with hover/focus pause + reduced-motion static row
  - [ ] Dropdown menus open on click, tap or focus, not hover only (or the menu is flat)
  - [ ] EU Accessibility Act: applies only to listed consumer services (e-commerce, banking, e-books, electronic communications, audiovisual media, passenger transport). Microenterprises (under 10 staff and ≤ €2M turnover or balance sheet) are exempt under Art. 4(5). WCAG 2.2 AA is our standard either way
  - [ ] Consent before any cookie that isn't technically necessary (statistics, marketing), per Datatilsynet; Cloudflare Web Analytics collects no personal data
  - [ ] Every US service on the site (embeds, fonts, forms, analytics) is on the DPF participant list, or EU-hosted instead. Embeds and statistics that set cookies or similar need consent: you're responsible for what you embed
  - **Client needs data kept in the EU?** Check where the database lives before you promise it (D1's location options in Cloudflare's docs, or Supabase with an EU region).
  - **A custom CRM or email tool is your responsibility:** there's no SOC 2 behind it. Email-code login, a DNS check, consent recorded per contact, unsubscribe in every mail.
  - **Make the product match the privacy policy:** strip personal data in the browser before upload, say plainly what isn't stored, warn before closing the tab loses the chat.
  - [ ] Apps with accounts: users can delete their account and data themselves (GDPR right to erasure). Agents rarely add this unless asked.
  - [ ] Fonts self-hosted (no Google Fonts CDN); YouTube/maps/video load only after consent (click to load; `youtube-nocookie.com` is no exception, which follows from the joint guidance that you answer for third-party content you embed; use a click-to-load facade or a compressed self-hosted video; maps: static image; footer social feeds are embeds too, use a static image grid that links to the profile); embedded third parties named in the cookie/privacy text ([guidance](https://app.notion.com/p/4250409facda81e4ba5bce025e4667ab)) ([transfers](https://app.notion.com/p/4250409facda81e4ba5bce025e4667ab))
  **Performance** ([web.dev](https://app.notion.com/p/4250409facda816ea531dec021477db6))
  - [ ] LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1 (check with Lighthouse)

#### 🎓 Teaching path
> 🎓 **How this works:** Claude is your teacher and you learn by *doing*, not by watching. Each lesson ends with something real you built and something you did **without AI**, because that's what makes it stick. You build 3 real projects along the way: your own site, your client operating system, and your own product.
- ▸ ▶️ **How to start a lesson**
  Open a Claude chat (Cowork or Claude Code) with Notion connected and say:
  ```javascript
  Teach me lesson L3 from the teaching path in my Notion page "using Ai". Follow the lesson method there. Start by asking me what I already know.
  ```
  Other useful openers:
  ```javascript
  Quiz me on guide toggle 7 (Building with agents). One question at a time, harder each time, until I get one wrong. Then tell me my level.
  ```
  ```javascript
  Here's what I built today: [...]. Check my work against the lesson's "done when". Find what's wrong or missing, then rewrite it into the best version and list what changed and why.
  ```
  ```javascript
  Read my learning log in Notion and my last lessons. What am I persistently getting wrong? Give me 3 targeted exercises.
  ```
- ▸ 🧪 **The lesson method** (what every lesson follows)
  1. **Interview** — I ask what you already know, so we skip what you've got.
  2. **Map** — I show the 3–5 concepts in this lesson and how they depend on each other.
  3. **Watch** — only the listed videos (or the listed parts). Not more.
  4. **Build with Claude** — the "do with Claude" task. Ask "explain like I'm learning" for anything new.
  5. **Do it alone** — the "do alone" task, without AI. Stuck? Ask me to explain *just that part*, then redo the whole step from scratch without help. Then I grade your version and rewrite it into the best possible output, with a short "what changed and why" list. Your draft is the learning record; the optimized version is what ships.
  6. **Quiz** — I ask "why" questions and harder questions until you hit your limit. I don't give you the answers; I help you find them.
  7. **Explain it back** — dictate a 1-minute explanation; I grade it and tell you exactly what you missed.
  8. **Flashcards** — add 2–3 new cards to the deck below.
  9. **Log it** — one row in the learning log: what you built, what you got wrong, what's next.
> 💡 **Why this way:** in the studies cited by Nick Saraev, people who reread a text 4× remembered about 40% after a week; people who read it once and tested themselves 3× remembered about 61%. Watching and reading *feel* like learning. Producing is what actually works.
- ▸ ✅ **Progress tracker**
  - [x] L0 · Where are you now?
  - [x] L1 · Set up your workshop
  - [x] L2 · Memory & context
  - [ ] L3 · How the web works
  - [ ] L4 · Astro basics
  - [x] L5 · The design-system loop
  - [ ] L6 · Build & verify your site
  - [ ] L7 · Ship your site
  - [ ] L8 · Plan like a pro
  - [ ] L9 · Next.js + TypeScript fundamentals
  - [ ] L10 · Data & login
  - [ ] L11 · The build loop ×3
  - [ ] L12 · Payments, email & security
  - [ ] L13 · Launch & monitor
  - [ ] L14 · Validate your own product
  - [ ] L15 · Turn your workflow into skills
  - [ ] L16 · Parallel agents & automation
  - [ ] L17 · AI features (optional)
- ▸ 🟢 **Phase 0–1 · Foundations** (about week 1)
  - ▸ **L0 · Where are you now?** · 30 min
    - **Goal:** find your real starting point so we skip what you already know.
    - **Guide toggles:** all
    - **Watch:** —
    - **Do with Claude:** I interview you about each of the 17 guide toggles and give you a short quiz from easy to hard.
    - **Do alone (no AI):** write 3 sentences: what you want to be able to do in 3 months.
    - **Done when:** you have a personal focus list in your learning log.
  - ▸ **L1 · Set up your workshop** · 1–2 h
    - **Goal:** a safe, fast Claude Code setup that can test in a real browser.
    - **Guide toggles:** 1
    - **Watch:** [Every Claude Code Concept Explained (permissions + settings parts)](https://www.youtube.com/watch?v=ZlDnsf_DOzg) · [How I Build Apps So Fast (first half)](https://www.youtube.com/watch?v=9vPyxCucxqI)
    - **Do with Claude:** go through the setup checklist in guide toggle 1: /config, permissions allow + deny list, Concise output, Chrome extension, Wispr Flow, GitHub + Greptile.
    - **Do alone (no AI):** explain out loud why each permission you allowed is safe and each one you blocked is risky.
    - **Done when:** /doctor shows no problems, and Claude opens a website in Chrome, takes a screenshot and reads the console.
  - ▸ **L2 · Memory & context** · 1–2 h
    - **Goal:** every session knows your project without wasting context.
    - **Guide toggles:** 2, 17
    - **Watch:** [How AI agents & Claude skills work](https://www.youtube.com/watch?v=S_oN3vlzpMw) · [Give your AI agent a memory with 2 Markdown files](https://www.youtube.com/watch?v=LRzsOyLuPKQ)
    - **Do with Claude:** make a practice repo with the starter `CLAUDE.md` and the docs/ files; install Ras Mic's and Greptile's skills; try /context and a handoff + /clear.
    - **Do alone (no AI):** write the `CLAUDE.md` for your first real project yourself. I grade it, then optimize it into the final version and show what changed and why.
    - **Done when:** a brand-new session can tell you what the project is and what to do next using only the files.
  - ▸ **L3 · How the web works** · 2–3 h
    - **Goal:** understand how frontend, backend, database and hosting fit together — the most important thing to learn before any framework.
    - **Guide toggles:** 6
    - **Watch:** [If you're building with AI, watch this (System Design Overview)](https://www.youtube.com/watch?v=4jy0T98dYoI)
    - **Read:** [The 10 fundamentals still worth learning when AI writes the code](https://flaviocopes.com/fundamentals-ai-era/) (Flavio Copes): HTTP, Git, SQL, the terminal, how the browser renders, async JavaScript, security basics, DNS, debugging, testing. Use it as a checklist across L3–L10.
    - **Do with Claude:** Claude draws a diagram of a typical web app and I ask you Socratic questions: what runs in the browser vs the server, what an API is, what env vars are, what happens when you type a URL.
    - **Do alone (no AI):** draw the diagram for the Client Operating System app on paper from memory and explain it by voice.
    - **Done when:** you pass the examiner quiz without help.
- ▸ 🔵 **Phase 2 · Project 1: your own website in Astro** (about weeks 2–3)
  > 🌐 **Project:** your own freelance/agency website. It's real, you'll use it to win clients, and it's the exact process you'll repeat for client sites.
  - ▸ **L4 · Astro basics** · 2–3 h
    - **Goal:** your first framework: pages, layouts, components, props, Tailwind, content collections.
    - **Guide toggles:** 6
    - **Watch:** —
    - **Do with Claude:** Claude sets up the project; you go file by file with "explain like I'm learning Astro".
    - **Do alone (no AI):** build one new section component yourself, no AI. Claude grades it, then optimizes it and shows what changed and why.
    - **Done when:** you can explain what every folder in the project does.
  - ▸ **L5 · The design-system loop** · 3–4 h
    - **Goal:** a site that doesn't look AI-made.
    - **Guide toggles:** 5
    - **Watch:** [How I Build Beautiful UIs with AI](https://www.youtube.com/watch?v=H1l66NhU-_8) · [Building beautiful UI using AI](https://www.youtube.com/watch?v=vpU9lZY69O4)
    - **Do with Claude:** inspiration → design system from a screenshot → homepage → 3 variants → pick one → freeze it into `docs/design-system.md`.
    - **Do alone (no AI):** review a page with the craft checklist and write down 5 fixes before Claude does.
    - **Done when:** a design system in the repo and a homepage you're proud of.
  - ▸ **L6 · Build & verify your site** · 3–5 h
    - **Goal:** the build → verify loop.
    - **Guide toggles:** 7, 8
    - **Watch:** [How I Run 6 Coding Agents at Once](https://www.youtube.com/watch?v=dDeoblrGRGM)
    - **Do with Claude:** one worktree per page, Claude verifies each page in Chrome on desktop and mobile, then a Lighthouse /goal and an audit with web-design-guidelines + web-quality-skills.
    - **Do alone (no AI):** write the prompt for one page yourself using the template, including the finish line.
    - **Done when:** all pages built, Lighthouse 95+ on mobile.
  - ▸ **L7 · Ship your site** · 2–3 h
    - **Goal:** go live like a pro.
    - **Guide toggles:** 10, 13
    - **Watch:** [Your AI App Isn't Finished Until You Do This](https://www.youtube.com/watch?v=tqi4cTZZWzQ)
    - **Do with Claude:** GitHub → Cloudflare Workers, Pages CMS, your domain, SEO basics, the [specification.website](http://specification.website/) checklist.
    - **Do alone (no AI):** change some text through the CMS and watch it deploy.
    - **Done when:** your site is live on your own domain.
- ▸ 🟣 **Phase 3 · Project 2: your Client Operating System (SaaS)** (about weeks 4–8)
  > 🧩 **Project:** the Client Operating System (*text → workflow: client operating system*), in Next.js + Convex. You'll run your freelance business from it, and it teaches every part of a real SaaS.
  - ▸ **L8 · Plan like a pro** · 2–3 h
    - **Goal:** a spec good enough that the build goes smoothly.
    - **Guide toggles:** 4
    - **Watch:** [Claude Code Clearly Explained](https://www.youtube.com/watch?v=zxMjOqM7DFs) · [I stopped using plan mode.](https://www.youtube.com/watch?v=krhkmockjCM)
    - **Do with Claude:** the AskUserQuestion interview → `SPEC.md` → `ROADMAP.md` in phases → plans with "not doing" + "how we verify".
    - **Do alone (no AI):** write the acceptance criteria for 3 features yourself.
    - **Done when:** spec and roadmap you'd hand to a developer with confidence.
  - ▸ **L9 · Next.js + TypeScript fundamentals** · 3–4 h
    - **Goal:** read and understand a Next.js app: routes, components, server vs client code, forms, TypeScript types.
    - **Guide toggles:** 6
    - **Watch:** —
    - **Do with Claude:** Claude builds the app shell (Today, Pipeline, Client pages) and explains each file as you go.
    - **Do alone (no AI):** add a page and a component yourself, no AI.
    - **Done when:** you pass the examiner quiz on Next.js basics.
  - ▸ **L10 · Data & login** · 3–4 h
    - **Goal:** own your data model; set up login properly.
    - **Guide toggles:** 6
    - **Watch:** [System Design Overview (Pluto part)](https://www.youtube.com/watch?v=4jy0T98dYoI)
    - **Do with Claude:** design the tables (clients, projects, tasks…) on paper first, then the Convex schema; add login with Google sign-in.
    - **Do alone (no AI):** add one new field all the way from the database to the screen yourself.
    - **Done when:** you can explain where every piece of data lives and who is allowed to read it.
  - ▸ **L11 · The build loop ×3** · 6–10 h
    - **Goal:** make the full loop a habit.
    - **Guide toggles:** 7, 8, 9
    - **Watch:** [The 4-Step Agentic Engineering Workflow](https://www.youtube.com/watch?v=8rEAkEvhhcQ) · [I ship more than you](https://www.youtube.com/watch?v=Ju81iK_5OD8)
    - **Do with Claude:** 3 features, each: worktree → plan → HTML mockup → build → verify with proof → pr-review subagent → PR → greploop if risky → merge.
    - **Do alone (no AI):** run the 3rd feature completely by yourself; I only read the log afterwards.
    - **Done when:** 3 merged PRs, each with proof and a clean review (Greptile 4/5+ on the risky ones, the rest checked by you).
  - ▸ **L12 · Payments, email & security** · 3–5 h
    - **Goal:** the parts where mistakes cost money.
    - **Guide toggles:** 6, 12, 17
    - **Watch:** [How to Actually Build & Sell Software with AI (security part)](https://www.youtube.com/watch?v=l8ywUsEJ2XQ)
    - **Do with Claude:** Stripe in test mode, Resend emails, then an OWASP Top 10 review.
    - **Do alone (no AI):** try to break your own app: check the browser's network tab for leaked keys or data you shouldn't see.
    - **Done when:** the security review is clean and you can explain why.
  - ▸ **L13 · Launch & monitor** · 2–3 h
    - **Goal:** know what's happening in your app without checking manually.
    - **Guide toggles:** 11
    - **Watch:** [Things I ALWAYS Do Before Launching New Apps](https://www.youtube.com/watch?v=MnF-zJhyUtE)
    - **Do with Claude:** PostHog, Sentry, staging + production on Vercel, a scheduled daily error-triage task.
    - **Do alone (no AI):** write the pre-launch checklist results yourself.
    - **Done when:** you're using the app for your real clients.
- ▸ 🟠 **Phase 4 · Project 3: your own product** (week 9+)
  - ▸ **L14 · Validate your own product** · 1 week, part-time
    - **Goal:** evidence before effort.
    - **Guide toggles:** 3
    - **Watch:** [I Built A New App In 1 Week](https://www.youtube.com/watch?v=TsYgtI-b6n8)
    - **Do with Claude:** a rough prototype, one killer demo, a waitlist page.
    - **Do alone (no AI):** run 5 cold tests yourself and score clarity and excitement.
    - **Done when:** a build / shrink / kill decision backed by evidence.
  - ▸ **L15 · Turn your workflow into skills** · 2–4 h
    - **Goal:** stop repeating yourself.
    - **Guide toggles:** 2, 15
    - **Watch:** [I have a software factory, it's just all skills](https://www.youtube.com/watch?v=blI10_91xgA)
    - **Do with Claude:** pick the 3 things you repeated most in projects 1 and 2; walk Claude through each by hand, then make skills from the successful runs.
    - **Do alone (no AI):** write the description line of each skill yourself (it decides when the skill triggers).
    - **Done when:** 3 skills that work on a brand-new project.
  - ▸ **L16 · Parallel agents & automation** · 3–5 h
    - **Goal:** more output without more chaos.
    - **Guide toggles:** 7, 15
    - **Watch:** [Boss + Worker Agents Cut My Claude Bill by 80%](https://www.youtube.com/watch?v=k5oiv4O5vzE) · [Trust me, you're sleeping on Cloud Agents](https://www.youtube.com/watch?v=G1VRGryuAII)
    - **Do with Claude:** a boss/worker run on 3 roadmap cards, 2–3 worktrees in parallel, one scheduled task.
    - **Do alone (no AI):** decide which tasks are safe to run in parallel and which must go in order, and explain why.
    - **Done when:** a week of work shipped with parallel agents and no collisions.
  - ▸ **L17 · AI features (optional)** · 2–4 h
    - **Goal:** add AI to your product safely.
    - **Guide toggles:** 12
    - **Watch:** [So... Shipping AI Apps Is Hard](https://www.youtube.com/watch?v=IM43l7jQsyQ)
    - **Do with Claude:** an AI feature with cost tracking, per-user limits and a kill switch.
    - **Do alone (no AI):** answer the three questions: what can one user cost, all users, and what happens at the limit.
    - **Done when:** no "unlimited" answers left.
  > 🔁 **Ongoing rhythm:** 15 minutes a week for flashcards + a "what am I getting wrong" review of your learning log. Once a month: /doctor, prune `CLAUDE.md` and skills, and check if a new model changes anything.
- ▸ 🃏 **Flashcards** (open a question, answer out loud, then check)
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
- ▸ 📓 **Learning log**
  | Date | Lesson | What I built | What I got wrong | Next |
  | --- | --- | --- | --- | --- |
  | 2026-11-06 | L0 | Baseline assessment of the 17 guide toggles + 3-month goals + focus list | Didn't know the loop and setup steps; "files before code" read as HTML/CSS (the question was vague); proof skipped behaviour checks (sticky header, tel: link, console) | L1: set up the workshop on the Connectric repo, including automatic model/effort per task |
  | 2026-11-09 | L1 | Claude Code installed (Windows PATH fix), VS Code + official extension, user settings (`opusplan`, auto mode, Orca hooks removed), token-based status line, project permissions incl. `.dev.vars`, git repo, Edge connected, before-screenshot + console check of [connectric.dk](http://connectric.dk/) | Installed a third-party extension instead of the official one; skipped `git init`; first do-alone answer had no reasons; mixed up dev vs. production secrets; explain-back too short | L2: memory & context: `CLAUDE.md`, `docs/`, design system for Connectric |
  | 2026-11-10 | L1 leftover + L2 | GitHub (account switch, private repo, `.gitignore`, noreply email, settings) · `docs/` (brain, SPEC, ROADMAP, project-log, design-system, references) · `AGENTS.md`  • `CLAUDE.md` with `@` import · fresh-session test passed | Diagnosis without the exact line/file (Q3) · `CLAUDE.md` draft vague ("fact check info", "report everything") · explain-back missed the *why* (token cost, `AGENTS.md` vs `CLAUDE.md`) | L3 · How the web works, then the Astro scaffold in its own worktree (L4) |
  | 2026-11-11 | L3 (in progress) | Quote-form architecture doc (DNS → Pages → Turnstile → Function → D1 → email/SMS) with a why for every step · repo docs: contradictions fixed, sources added, "confirm with client" list, merged to main | Thought the HTTPS handshake proves a request is legit (it's encryption + identity) · thought "only Turnstile has the secret" (it's shared with the server) · PostHog for errors (it's Sentry; never alert via the thing that broke) · couldn't spot a `PUBLIC_` secret in code (Quiz 2) · whys missing: sometimes I don't know, sometimes it felt obvious | Resume L3: 3-question retake incl. code-spotting → tick L3 → recreate the astro-scaffold worktree from main → L4 |
  | 2026-11-12 → 15 | L4–L7 (+ L12 email & security parts) | Astro homepage complete (mobile fixes, sample content + launch guard) · moved to Cloudflare Workers with branch previews (`wrangler preview`) · quote form end to end: origin check → rate limit → validation → Turnstile → D1 → Resend (lead saved, email received, not spam) · runtime secrets + test/live notify mode · observability on · safety: fail-closed block-destructive hook (306 tests), push to main denied · permission-prompt notifications · repo clean, only `main` | Put a secret in Build variables instead of runtime Secrets (caught) · pasted D1 SQL with `--` comments and list markers · merged/cleaned worktrees with sessions still open (locked folders) · trusted Node tests: the notify bug ("Illegal invocation", detached `fetch`) only showed in workerd | Send the client message → Pages CMS → email improvements (tel: link, request time, Reply-To). L3 Q2 retake still open; L4 explain-the-folders check; L6/L7 tick at Lighthouse 95+ and live on own domain |
  | 2026-11-18 → 20 | L6–L8 by building (+ L12 email security) | PRs #15–#23: final hero, real projects section (8 jobs from his old site, project pages, CMS collection), polish pass (spacing scale, Tag component, toggle removed), demo-ready pass (meta, OG, favicons, 404, security headers, 3-skill audit), phone + footer fixes, HTML lead email with tap-to-call · Remote Control, plugins (frontend-design, web-quality-skills) | Previews started from worktree folders locked them for cleanup · changed feature ideas mid-prompt (email field, postcode towns), which cost rework: decide before pasting · "project body" wording in my approval was ambiguous (Claude Code asked instead of hiding 5 projects) | Merge PR #23 + inbox test → Pages CMS setup → sales video → send client message. L3 Q2 retake still open |
  | 2026-11-21 | L8 + L6/L7 by building | Repo + accounts moved into client-owned containers without migration (GitHub org `connectric`, Cloudflare account renamed) · Greptile value analysis from real PR data (84 credits, 39% wasted) → review policy + `pr-review` skill (PR #24) · 15+ hook bypasses closed, tests first (PR #25) · broom icon (PR #26) · WebFetch allowlist through the hook (PR #27, live-tested) · `opusplan` default, Remote Control server mode | Narrowed the risky list on the wrong side (adding a `{{…}}` marker is safe; removing one is the risk) · a wildcard curl allow rule would also match `-d @.env` (`*` matches spaces) · after force pushes were blocked, rebase stopped working: use `git merge origin/main` | Pages CMS phone test → "done" message to session A → UX walkthrough → sales video. L3 Q2 retake still open |
  | 2026-11-22 | L6 + L7 + L8 by building | Client logo marquee (PR #28: 9 logos, CSS-only, starts in view, blank-logo bug reproduced before and proven fixed after) · media folder renamed + `MEDIA-INDEX.md` · real-projects plan (3 projects from contractor articles) · guide changelog applied + review loop updated | Stacked many small follow-ups into one session until it slowed down and compacted · didn't plan for Plucky's 12 h allow-rule delay · let a processing script live only in the scratchpad · a chained command pushed a failing test | Real-projects session: `git merge origin/main` → PR → merge → Pages CMS phone test. L3 Q2 retake still open |
  | 2026-11-28 | Guide upkeep (no new lesson) | Read all 195 New yt videos to the end with proof, merged two contradiction reviews into one doc (v5), re-checked 6 Docs rows, applied 22 sourced guide edits (24 changelog rows), filed 163 videos (32 stay New for open checks), emptied the Resource inbox | A Docs row was set to Verified while it still had an open ⚠️ (rule: any open ⚠️ means Partly verified) · the first group counts overlapped and didn't add up | Marquee check (hover/focus pause, static row under reduced motion) · CMS catch-up + phone test · close the 32 open checks |
  | 2026-11-30 | L5, L6, L7 | Pages CMS finished and merged (#33): page-order Projekter form, cover photo + alt text in one group, alt fallback, hints rewritten with unslop, photo credits in a separate file, a test that fails on stray keys, `docs/cms-guide.md`. Greptile policy for Starter. Branch-delete rule (#34, also global) | Designed the client form on desktop: phone tests found a year stored as a number, a hidden required field and a dropdown that opened the keyboard. Nearly lost flags that a CMS save would delete | Record the sales video → message 1 on WhatsApp |
  **🎯 3-month goals (from L0)**
  1. Connectric's site is live on [connectric.dk](http://connectric.dk/) (Astro + Cloudflare) with a working quote form, and I can explain every step of how it was built.
  2. I can take a new client site from brief to live in 5 working days using the loop (plan → design system → build → verify → ship).
  3. I can set up a new project from scratch without notes: repo, `CLAUDE.md`, design system, permissions, and Claude verifying in the browser.
  4. I have a repeatable way to land web design clients, with Connectric as my first case study.
  **🧭 Focus list (from L0)**
  1. The loop and setup (toggles 0–1)
  2. Plan and design files before code (toggles 4–5)
  3. Proof that covers behaviour, not just screenshots (toggle 8)
  4. Model and effort set automatically per task (toggle 14)
- ▸ 🧑‍🏫 **Tutor prompts** (work with any AI, for any new topic)
  ```javascript
  Before you teach me anything about [X], ask me questions about my goal, my level, and how I'll use it.
  ```
  ```javascript
  Map out [X] for me: the main parts, what depends on what, and where people usually get stuck.
  ```
  ```javascript
  I tried [task]. I got stuck at [Y]. Explain just that part at my level.
  ```
  ```javascript
  I want to learn [X]. Don't give me the answer. Ask me questions until I find what I don't know myself.
  ```
  ```javascript
  Quiz me on [X]. One question at a time. Make every question harder until I get one wrong. Then tell me my level.
  ```
  ```javascript
  Here's my work: [...]. Find what's wrong or missing and tell me if there was a faster way. Then rewrite it into the best version and list what changed and why.
  ```
  ```javascript
  I'll explain [X] in my own words. Grade it and tell me exactly what I missed.
  ```
  ```javascript
  Turn my notes from today into 3 flashcards: question on one side, short answer on the other.
  ```

#### 🛠️ Projects
- ▸ ⚡ **Connectric website redesign** · Active · Project 1 (L1–L7)
  Full project page with tasks: [Untitled](https://app.notion.com/p/3fd0409facda81c8926ff53abd63b6e2)
  > 🎯 Turn [connectric.dk](https://www.connectric.dk/), an electrician in Ishøj, into a professional, lead-generating site for Copenhagen and the surrounding area. Stack: **Astro + Cloudflare Workers + Pages CMS**. Homepage first.
  **Status**
  - ✅ Homepage demo built (one HTML file), checked on desktop and mobile
  - ✅ Repo on GitHub (private) + memory files (`AGENTS.md`, `CLAUDE.md`, `docs/`), L2 done 2026-11-10. Pages CMS is in v1, blog out.
  - ✅ Quote form plan (2026-11-11): `docs/quote-form-architecture.md` (Pages Function + Turnstile + D1 backup, email or SMS open). SPEC has a "Confirm with client before launch" list.
  - ✅ Green color scheme: `#157F45` brand, `#0F2219` dark, `#4ADE80` accent (love the gradients in "Sådan foregår det")
  - ✅ Homepage on Astro + Workers with branch previews; quote form works end to end (Turnstile → D1 → Resend, 2026-11-15)
  - ⏳ Waiting for client info: [aut.nr](http://aut.nr/)., CVR, reviews, photos, response time, emergency service, prices, service area, logos, domain access
  **Next steps**
  1. Send the demo to Connectric and collect the client info
  2. Set up the repo: Astro, `CLAUDE.md`, `docs/design-system.md` and a plan file (L1–L2)
  3. Rebuild the homepage as Astro components and check it with screenshots (L3–L4)
  4. ✅ Quote form works: `docs/quote-form-architecture.md` (Worker API route + Turnstile + D1 + Resend email)
  5. Pages CMS so the client can edit services, FAQ, reviews and contact info (L5)
  6. Deploy to Cloudflare Workers (✅ preview live) and connect [connectric.dk](http://connectric.dk/) through DNS (L6)
  7. Local SEO: Google Business Profile, schema, meta tags, sitemap, analytics (L7)
  8. Subpages: one per service, area pages, Om os, Kontakt, privacy policy
  **References:** [kbh-el-service.dk](https://kbh-el-service.dk/) · [uggerly.dk](https://uggerly.dk/) · [kehgruppen.dk](https://www.kehgruppen.dk/)
  - ▸ connectric questions to aziz (probably outdated)
    - ▸ list of needed info
      Hej [navn],
      Her er et første udkast til jeres nye hjemmeside:
[https://connectric.alistudio.workers.dev](https://connectric.alistudio.workers.dev/)
      Siden er ikke offentlig endnu og kan ikke findes på Google.
      De gule felter er oplysninger, jeg mangler fra jer. Jeg har ikke selv fundet på tal, anmeldelser eller løfter, så alt gult skal bekræftes eller rettes, før siden går live.
      Kan I sende mig svar på følgende?
      1. Autorisationsnummer ([aut.nr](http://aut.nr/).)
      2. Er I forsikret, og må vi skrive det?
      3. Hvor hurtigt svarer I typisk på henvendelser?
      4. Har I akutvagt? Hvis ja, hvornår?
      5. Timepris og kørselspris (eller skal priser ikke stå på siden?)
      6. Hvilke byer/områder kører I i? (Tjek listen på siden)
      7. Hvordan vil I modtage billeder fra kunder: SMS, e-mail eller andet?
      8. Kommer I gratis ud og giver tilbud på større opgaver?
      9. Telefonnummer, e-mail, adresse og åbningstider: er de rigtige?
      10. Link til jeres Google-profil, så jeg kan bruge jeres rigtige anmeldelser
      11. Billeder af jer/teamet og gerne varevognen, da rigtige billeder giver mest tillid
      12. Erhvervskunder, hvis logo må vises på siden (kun med deres tilladelse)
      Skriv også gerne, hvis der er noget, I vil have ændret: tekster, ydelser eller rækkefølge.
      Formularen virker ikke endnu, så foreløbig skal kunder ringe. Den kobler jeg på, når I har svaret.
      Venlig hilsen
Ali
- ▸ 💡 **Owner dashboard** · Idea · after the Connectric launch
  - A simple admin page inside the client's site for a non-technical owner: email-code login (Cloudflare Access), a step-by-step "Nyt projekt" form (photos shrunk on the phone, service chips), a project list with Vis først / Kladde switches, contact info and hours.
  - One Worker writes the same Markdown/JSON through a GitHub App, with the same validation as the site. Pages CMS stays for everything else.
  - Build it once as a reusable product for every client site. Start it as the next fstack project, with Connectric as the first customer.
  - Checked first (2026-11-30): Pages CMS, Sveltia, Tally, Fillout, Keystatic, TinaCMS, CloudCannon, AstroAdmin, Scribe, EmDash. None gives this exact flow for free.
- ▸ yt vids
  [Database: Untitled (not exported)]
  - ▸ source database
    [Database: 🎬 YT videos (not exported)]
- ▸ yt channels
  - [https://www.youtube.com/@rasmic/videos](https://www.youtube.com/@rasmic/videos)
    - talks abt really intresting ai stuff and he knows his stuff, one of the most important channels to follow especially to learn abt ai tools and workflows
    - **#1 Core:** full workflow (isolate, build, prove, ship), free skills on GitHub, system design and UI design.
  - [https://www.youtube.com/@raroque/videos](https://www.youtube.com/@raroque/videos)
    - one of the best channels to follow a real app coder in his ai journey, his tips feel authentic and his vids are engaging
    - **#2 Core:** real app builder workflow with testing, code review, launching and design polish.
  - [https://www.youtube.com/@BuildwithOmar/videos](https://www.youtube.com/@BuildwithOmar/videos)
    - design focused vids around using ai to build apps
    - **#3 Core:** design side, including design systems in Claude Code, brand guideline files and boss/worker agents.
  - [https://www.youtube.com/@orcdev/videos](https://www.youtube.com/@orcdev/videos)
    - talks in depth abt design using ai, very beneficial for our use case
    - **#4 Core (design):** UI with AI and the tools around it: shadcn/ui and component libraries (first looks at new releases), UI SDK for agents, open-source design and dev tools, Next.js dashboards. Ras Mic: "anything UI related, he's a great resource". Free newsletter at [orcdev.com](https://orcdev.com/) (in text → sources). Since Oct 2026 he works at Neon (developer experience), so his Neon tips come from his employer; many videos are sponsored (shadcn blocks, Cloudways, Vercel).
  - [https://www.youtube.com/@edmundyong/videos](https://www.youtube.com/@edmundyong/videos)
    - goes over his journey and setup as a ai coder sometimes vlog style, one of the more important ones
    - **#5 Core:** Claude Code setups and tips.
  - [https://www.youtube.com/@nateherk/videos](https://www.youtube.com/@nateherk/videos)
    - **#6 Core (raised 2026-12-04, your call):** Claude Code from setup to selling, including a 10-hour course. 7 of his videos were already in yt vids. His Snagtime repo is a reference project (text → workflows).
  - [https://www.youtube.com/@indydevdan/videos](https://www.youtube.com/@indydevdan/videos)
    - advanced ai tutorials abt structure and ai engineering
    - **#7 Strong support:** advanced agentic engineering, like prompts, worktrees and how agents are set up.
  - [https://www.youtube.com/@simonscrapes/videos](https://www.youtube.com/@simonscrapes/videos)
    - covers claude code exclusively and only does claude code tips + jev
    - **#8 Strong support:** covers only Claude Code, with clear explanations.
  - [https://www.youtube.com/@iamseankochel/videos](https://www.youtube.com/@iamseankochel/videos)
    - covers ai tools and workflows, his content feels more focused
    - **#9 Strong support:** spec-driven development (OpenSpec).
  - [https://www.youtube.com/@briancasel/videos](https://www.youtube.com/@briancasel/videos)
    - actionable tips type of videos where each video goes into a specific topic
    - **#10 Strong support:** specs and running several agents at once.
  - [https://www.youtube.com/@leonvanzyl/videos](https://www.youtube.com/@leonvanzyl/videos)
    - covers ai news and sometimes tuts
    - **#11 Strong support:** start, review and deploy skills for web apps.
  - [https://www.youtube.com/@mattpocockuk/videos](https://www.youtube.com/@mattpocockuk/videos)
    - **#12 Strong support:** the mattpocock/skills workflow (grill-me, prototype, TDD, specs), which the yt-research repo already uses. Short and practical.
  - [https://www.youtube.com/@colemedin/videos](https://www.youtube.com/@colemedin/videos)
    - **#13 Strong support:** software factories, context engineering and running agents like an engineering team. Pairs with IndyDevDan.
  - [https://www.youtube.com/@nimrodnnagy/videos](https://www.youtube.com/@nimrodnnagy/videos)
    - interesting ai workflow vids and explains ai concepts bueatifully
    - **#14 Strong support:** clear, short explainers of AI concepts (prompt caching, model picks, Claude Code features) and his multi-agent setup with T3 Code across several computers.
  - [https://www.youtube.com/@timgabe/videos](https://www.youtube.com/@timgabe/videos)
    - **#15 Strong support (design):** app psychology, premium feel, retention and paywalls. 3 videos already in yt vids.
  - [https://www.youtube.com/@uxpeak/videos](https://www.youtube.com/@uxpeak/videos)
    - **#16 Strong support (design):** bad-vs-great UX/UI redesign breakdowns. 3 videos already in yt vids.
  - [https://www.youtube.com/@malewiczhype/videos](https://www.youtube.com/@malewiczhype/videos)
    - **#17 Strong support (design):** a senior designer on designing with AI and avoiding AI slop. 2 videos already in yt vids.
  - [https://www.youtube.com/@wyattfeaster/videos](https://www.youtube.com/@wyattfeaster/videos)
    - **#18 Strong support (design):** short videos on why apps feel cheap or premium, based on studying real apps.
  - [https://www.youtube.com/@kolejain/videos](https://www.youtube.com/@kolejain/videos)
    - talks abt ux and ui design details in a very engaging way, important to keep generated ui up to a perfect standard
    - **#19 Strong support (design):** short UI/UX explainers, including what vibe coding can't fix about your website.
  - [https://www.youtube.com/@madebychip.design/videos](https://www.youtube.com/@madebychip.design/videos)
    - a senior designer who has a very engaging teaching approach and gives insight into how to use ai as a designer
    - **#20 Strong support (design):** Chip Dong Lim (Made by Chip). Designing with AI agents: spotting AI slop, turning a captured site into a design system (Paper + Claude Code), and the "Builder Series" / Agentic Design Workflows playlist where designers show their real setups (Paper, Silt, Lunagraph, Conductor). Start with "Why All AI-Generated Websites Look the Same (And How to Fix It)". Discloses ambassador codes (Lunagraph); site and workbooks in text → sources.
  - [https://www.youtube.com/@paytonclarksmith/videos](https://www.youtube.com/@paytonclarksmith/videos)
    - **#21 Strong support (websites):** building client websites with Claude that look good, plus selling web design.
  - [https://www.youtube.com/@rinodeboer/videos](https://www.youtube.com/@rinodeboer/videos)
    - **#22 Strong support (websites):** long-time WordPress/Elementor teacher now building sites with AI: HTML prototypes from Opus vs GPT, his own plugin that makes page builders optional. Clear step-by-step tutorials.
  - [https://www.youtube.com/@lytbox_academy/videos](https://www.youtube.com/@lytbox_academy/videos)
    - **#23 Strong support (websites):** Jeffrey @ Lytbox, web design mentor for freelancers and agencies. Recent: Claude Code + MCP for site builders (Relume, CrocoBuilder, Bricks), open source CMS.
  - [https://www.youtube.com/@fluxacademy/videos](https://www.youtube.com/@fluxacademy/videos)
    - **#24 Strong support (websites):** web design as a business (real proposals, pricing) plus AI site building with Relume.
  - [https://www.youtube.com/@Corbin_Brown/videos](https://www.youtube.com/@Corbin_Brown/videos)
    - short beginner friendly ai coding tutorials, posts almost daily
    - **#25 Occasionally useful:** quick project-based builds and AI coding tool walkthroughs.
  - [https://www.youtube.com/@StefanRows/videos](https://www.youtube.com/@StefanRows/videos)
    - goes into workflows and interesting ideas
    - **#26 Occasionally useful.**
  - [https://www.youtube.com/@Wanderloots/videos](https://www.youtube.com/@Wanderloots/videos)
    - workflow type videos tho theres no specific theme
    - **#27 Occasionally useful:** mostly Google AI Studio, not Claude Code.
  - [https://www.youtube.com/@nicksaraev/videos](https://www.youtube.com/@nicksaraev/videos)
    - covers more interesting ideas abt ai in general showing workflows and tuts and sometimes in creative ideas
    - **#28 Occasionally useful:** long courses, good as a reference.
  - [https://www.youtube.com/@GregIsenberg/videos](https://www.youtube.com/@GregIsenberg/videos)
    - covers ai news but also has workflows and tuts
    - **#29 Occasionally useful:** mainly for guest episodes, like the ones with Ras Mic and Raroque.
  - [https://www.youtube.com/@LiamOttley/videos](https://www.youtube.com/@LiamOttley/videos)
    - covers ai tuts, tools and workflows
    - **#30 Occasionally useful.**
  - [https://www.youtube.com/@elie2222/videos](https://www.youtube.com/@elie2222/videos)
    - goes over interesting ai tools and has some interesting ideas like opensource dots
    - **#31 Occasionally useful.**
  - [https://www.youtube.com/@Itssssss_Jack/videos](https://www.youtube.com/@Itssssss_Jack/videos)
    - polished claude code + automation vids, lots of free/cheap claude code and website building angles
    - **#32 Occasionally useful:** Claude Code and Claude Design for websites, plus n8n and agency content.
  - [https://www.youtube.com/@peteryangyt/videos](https://www.youtube.com/@peteryangyt/videos)
    - **#33 Occasionally useful:** interviews with builders and Claude Design walkthroughs.
  - [https://www.youtube.com/@jesseshowalter/videos](https://www.youtube.com/@jesseshowalter/videos)
    - **#34 Occasionally useful:** product design, Framer and AI website builds.
  - [https://www.youtube.com/@wptuts/videos](https://www.youtube.com/@wptuts/videos)
    - **#35 Occasionally useful (websites):** WordPress builders moving to AI site building with full design control, plus the web design business shift.
  - [https://www.youtube.com/@designcourse/videos](https://www.youtube.com/@designcourse/videos)
    - **#36 Occasionally useful (design):** UI design classics plus Claude Design without slop and creative MCPs.
  - [https://www.youtube.com/@enricotartarotti/videos](https://www.youtube.com/@enricotartarotti/videos)
    - talks abt ux design and how ui tricks people in a documentary style
    - **#37 Occasionally useful (design):** documentary deep dives on why interfaces work (Linear, animations, text, messaging, notifications). Builds taste and UX understanding, not how-to.
  - [https://www.youtube.com/@kevinpowell/videos](https://www.youtube.com/@kevinpowell/videos)
    - **#38 Occasionally useful (fundamentals):** modern CSS, weekly. Good for L3/L4 and for checking the CSS Claude writes.
  - [https://www.youtube.com/@rileybrownai/videos](https://www.youtube.com/@rileybrownai/videos)
    - covers tools in a news format, more for info than tips
    - **#39 Not about workflow:** news.
  - [https://www.youtube.com/@marc-lou/videos](https://www.youtube.com/@marc-lou/videos)
    - vlog style content abt his journey as an ai coder
    - **#40 Not about workflow:** vlogs and founder stories.
  - [https://www.youtube.com/@starterstory/videos](https://www.youtube.com/@starterstory/videos)
    - stories abt founders starting ai business
    - **#41 Not about workflow:** founder stories.
  - [https://www.youtube.com/@codyschneiderx/videos](https://www.youtube.com/@codyschneiderx/videos)
    - covers ai marketing content
    - **#42 Not about workflow:** marketing.
- ▸ Text
  - ▸ guides
    - ▸ [**How to safely add paid AI features to a desktop app**](https://flaviocopes.com/desktop-ai-costs/)
      - You sell a one-time license with hosted AI: **never make AI usage unlimited**. At $0.04 a generation and about 217 a month, a $49 license is used up in under 6 months. Price with: purchase price − lifetime AI cost = gross profit.
      - Where the model API key goes: **only on your server**, never in the app. App → your backend → AI Gateway → provider.
      - Who the customer is: **take the ID from the verified license or session token**, never from a userId the app sends.
      - Which limits: **all three**. A rate limit per customer (e.g. 20 requests an hour), a spend limit per customer (e.g. $5 a month; Cloudflare AI Gateway splits it by user_id metadata and returns 429), and a global cap (e.g. $500 a month) against your own bugs. Also cap input size and output tokens in code.
      - A customer hits the cap: **show "allowance used, resets on X"**, not a network error.
      - Spend limits are estimates and update a little late: **leave margin**. Some provider "budgets" only send an email.
      - Pricing models: fixed generations, a dollar allowance, a subscription (e.g. $19 a month including $5 of AI) or bring your own key. Flavio's pick: **a small included allowance + bring-your-own-key for heavy users**.
      - Before you ship, answer: what can one customer cost a month, what can all customers cost, what happens at the limit. If any answer is "unlimited": **add a cap first**.
    - ▸ [**How I built a paid membership site with Astro and Convex**](https://flaviocopes.com/membership-site/)
      - You need a paid members site (one product, Markdown content): **Astro SSR on Cloudflare Workers + Convex (data) + Resend (login email) + Paddle Classic (payments)**, each tool doing one job.
      - Hiding paid content: **decide on the server**. Logged-out visitors get only the preview text; the full lesson never reaches their HTML (no client-side blur).
      - Protecting the database: **every server-only Convex function checks a shared AUTH_SERVER_SECRET**, set the same in Astro and Convex, never sent to the browser.
      - Login: **passwordless magic links** (valid 30 minutes, single use; sessions last 30 days). The form gives the same answer for known and unknown emails, so nobody can find out who paid.
      - Email scanners open links first: **two-step confirm**. The first visit shows a "Log in" page; only the click creates the session.
      - Sessions: **an HTTP-only, Secure cookie** read in middleware. A readable "logged_in" cookie is for showing UI only, never for access.
      - Payments: **verify the webhook signature (403 if wrong), check the product ID, skip duplicate orders**, because webhooks arrive twice. Refunds and disputes remove access.
      - Not a fit for: a big free site with a small paid part, native apps, company single sign-on, complex subscriptions, live collaboration. The article ends with a copy-paste prompt that has an agent build the whole thing.
    - ▸ [**What I learned in the past 6 months about using agentic AI**](https://flaviocopes.com/agentic-ai-lessons/)
      - What is slow now: **deciding, not building**. A working first version is cheap; the real proof is people coming back and paying.
      - Skill collections: **small skills with one job each** (fstack: 13 skills of about 150 lines), plus one skill whose only job is deleting code.
      - Every plan: **what we're doing, steps, what we're NOT doing, how we'll know it works**. Then check the diff for missing work and for extra work nobody approved.
      - You repeat a correction: **write it in** [**AGENTS.md**](http://agents.md/), especially the strange facts (a config name that must match, a folder that only looks generated). Remove stale commands, and don't write preferences as hard rules.
      - Several agents: **one strong manager model + workers with small, bounded tasks**. "Parallelize independent files. Sequence shared contracts." Mostly he still works on one task at a time.
      - The agent says it's done: **open the files, read the diff, run the build**. Each result gets accept, patch (tiny fix) or re-brief (wrong approach). Review in a fresh session.
      - Understanding code: **ask one sharp question at a time**, and make the answer split confirmed facts (with file names), guesses, and the commands that would check them.
      - Money, deleting data, mass email: **enforce the rule in code, not in the prompt** (price engine, spend cap, expiring quotes, a person approves one exact purchase; git hooks and CI as gates).
      - AI-sounding output: **a separate clean-up pass afterwards**, not "don't sound like AI" in the main prompt. For chatty agents: ask for a shape, not a length.
    - ▸ [**How I log every Git commit to a plain text file**](https://flaviocopes.com/log-git-commits-plain-text/)
      - You want one file that answers "what did I build?": **a Git post-commit hook** that adds each commit subject to one text file, newest first, grouped by date and project.
      - Why not after git push or an agent hook: **Cursor's hook never fired for the real commit + push**, and Git has no post-push hook. Post-commit runs for every commit, from any app.
      - The hook: **.git/hooks/post-commit calls the logger with "|| true"**, so a logging error never blocks a commit.
      - No duplicate lines: **a small state file** remembers the last logged commit per repo and branch.
      - Many repos: **a Cursor beforeShellExecution hook installs the post-commit hook** before the first commit, and wraps an existing hook instead of replacing it.
      - What to log: **only the commit subject**, no prompts, diffs or transcripts.
    - ▸ [**How I turned fstack into a software factory**](https://flaviocopes.com/fstack-software-factory/)
      - What a "software factory" is: **plain repo files + small skills + clear model roles + review rules**. Not one giant command, not a swarm.
      - The loop: **nail → plan → build → check → push**, plus roast (idea filter: build the wedge, shrink it, or don't build), interview (product context into [AGENTS.md](http://agents.md/)), simplify, design, counselors, document and learn.
      - Who plans: **the strongest model is the manager** (Fable or Opus 5). Cheaper subagents only get bounded tasks and may not change the plan, the architecture or shared files.
      - A worker brief has 5 parts: **Goal, Context, Deliverables, Constraints, Bring back**, ending with "Flag uncertainty; do not guess silently." Write it as if the worker has no chat history.
      - Parallel work: **map dependencies first and give each worker its own files**. Never two workers on one router, schema or config. Don't correct a worker mid-run; let it finish, then re-brief.
      - Every result: **ACCEPT, PATCH or RE-BRIEF**, then a pass across everything, then /fstack-check: does it work (actually run), does it match [PLAN.md](http://plan.md/), is it simple.
      - Memory lives in the repo: [**AGENTS.md**](http://agents.md/)**,** [**PLAN.md**](http://plan.md/)**, docs/ (overview, architecture, reference) and** [**LEARNED.md**](http://learned.md/) (max 3 lines per lesson). Decisions that live only in chat disappear.
      - Small project: **skip the workers**. A four-page site doesn't need eight agents. His default stack: Astro + HTMX + Alpine on Cloudflare.
    - ▸ [**How to make AI harnesses talk less**](https://flaviocopes.com/concise-coding-agents/)
      - Claude Code: **/config → Output style → Concise** (or "outputStyle": "Concise" in ~/.claude/settings.json; version 2.1.237+). Errors, failing tests and security warnings stay in full.
      - Still too chatty: **write your own output style** in ~/.claude/output-styles/ with keep-coding-instructions: true (without it Claude forgets its coding rules).
      - Rules in [CLAUDE.md](http://claude.md/) or [AGENTS.md](http://agents.md/): **ask for a shape, not an adjective** ("list the changed file paths", "yes or no, then one sentence"). "Be concise" doesn't stick and fades after compaction.
      - You see every tool output: **check that Verbose is off in /config**; Ctrl+O shows the details when you want them.
      - Codex: **personality = "pragmatic", hide_agent_reasoning = true, model_verbosity = "low"** in ~/.codex/config.toml.
      - Cursor: **a four-line User Rule** (there is no style switch); the CLI's agent -p prints only the final answer.
      - Ready-made skills: **i-have-adhd** (answer first, lists capped at five) or **caveman** (very terse; try lite first).
      - The trade-off: **a terse agent hides the "why"**. If you hide reasoning, read diffs more carefully, and keep tone rules in your user files, not the shared repo.
    - ▸ [**AI coding agent goes rogue, deletes company database in nine seconds (PocketOS)**](https://www.computing.co.uk/news/2026/ai/ai-coding-agent-goes-rogue)
      - What happened: an AI coding agent's token could delete production, and the backups sat in the same place, so both went in about nine seconds.
      - To avoid this: **give agent tokens the least access they need**.
      - To avoid this: **keep backups off-site**, out of reach of the same token.
      - To avoid this: **a person approves every destructive action**.
      - (The article blocks automated reading, so this is the earlier summary, not re-checked.)
    - ▸ [**AI agent deletes TV show's entire edit weeks before release (TV4 The Challenge)**](https://tomshardware.com/tech-industry/artificial-intelligence/ai-agent-deletes-tv-shows-entire-edit-weeks-before-release-backup-failure-means-production-team-needs-to-re-edit)
      - What happened: the Swedish edition of The Challenge lost its finished season edit weeks before release. Aftonbladet's sources say an AI agent with access to the production server deleted it; TV4 says it was "the human factor", not AI. The raw footage survived, so the season is being re-edited.
      - The real failure: **the backup system failed**. RAID protects against a broken drive, not against deletion.
      - To avoid this: **keep versioned backups or snapshots** (3-2-1), so you can go back to an earlier copy.
      - To avoid this: **test that you can actually restore**.
      - To avoid this: **limit what an agent can delete on a shared server**.
    - ▸ [**Migrate from Pages to Workers (Cloudflare docs)**](https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/)
      - New project: **Workers** (Cloudflare's recommendation); _headers/_redirects, preview URLs, rollbacks and D1 all work. Connectric moved to Workers on 2026-11-13.
      - Moving the config: **replace pages_build_output_dir with** [**assets.directory**](http://assets.directory/), and set compatibility_date to your Pages Functions date or today.
      - SPA or custom 404: **set assets.not_found_handling to "single-page-application" or "404-page"**; Workers doesn't guess it like Pages did.
      - Pages Functions: **move an advanced-mode _worker.js out of the static folder and set main to it**; a functions/ folder is compiled with npx wrangler pages functions build.
      - Middleware or auth must run first: **set** [**assets.run**](http://assets.run/)**_worker_first to true**, because Workers serves static files before your code by default.
      - New commands and CI: **wrangler dev (port 8787) and wrangler deploy**, CI on Workers Builds; delete the Pages project once all traffic has moved.
      - Check first: **custom domains need their nameservers on Cloudflare** with Workers. Workers adds Durable Objects, Cron Triggers, Workers Logs and gradual deploys.
    - ▸ [**Where to host your web app**](https://flaviocopes.com/where-to-host/)
      - Static site (blog, docs, landing page): **Cloudflare**. Free, commercial use allowed, no bandwidth bill.
      - Static site with a polished Git workflow and forms without code: **Netlify**, but count the credits: 300 a month free, a production deploy costs 15 (so 20 deploys), bandwidth 20 per GB. When they run out, every site shows "Site not available".
      - Full-stack app you want to git push and forget: **Railway or Render**, about $5–7 a month (Render + smallest Postgres ≈ $13).
      - A Next.js app: **Vercel**, but Hobby is non-commercial only; client or paid work needs Pro from $20 a month.
      - A small Docker container + database on a budget: **a VPS** (DigitalOcean from $4, Hetzner CX23 €5.49 + €0.50 IPv4, Germany/Finland only). You become the ops team.
      - An API that should cost nothing when idle: **Cloudflare Workers (+ D1) or Google Cloud Run (+ Neon)**. Workers Free: 100,000 requests a day; Paid: $5 a month.
      - Always: **price the app and the database together**, set budget alerts on day one, turn on a hard cap if offered. A stopped VPS keeps billing until you delete it.
      - His own setup: the blog is static Astro on Cloudflare Pages; **new projects start on Workers**.
    - ▸ [**The Cloudflare products I actually use**](https://flaviocopes.com/cloudflare-products-i-use/)
      - Domain and hosting: **keep DNS on Cloudflare and treat hosting as swappable**. Change one layer at a time (DNS, then the proxy, then check HTTPS with curl -I) to avoid redirect loops.
      - Static site: **Pages** (for a new project: Workers). Once wrangler.jsonc sets the output folder, dashboard settings stop counting, so **pin Node with a .node-version file**.
      - A few dynamic routes on a static site: **Pages Functions**. Avoid root middleware: it runs a paid function on every image and CSS request (limit it with _routes.json if you need it).
      - Workers code: **it is not Node.js**. Set compatibility_date and nodejs_compat, and await every network call that matters before you return.
      - Keys: **public ones (Turnstile site key) can sit in wrangler.jsonc; secret keys go in with wrangler secret put**.
      - Storage: **a key and a value → KV** (updates spread slowly, not for balances or exact counters); **tables and relations → D1**, with migrations from day one; **big downloads → R2**.
      - A public form gets spam: **Turnstile, and verify the token on the server**. The widget alone protects nothing.
      - AI on a public page: **Workers AI behind Turnstile + a global and a per-visitor daily cap**, checked before the model call.
      - Queues, Durable Objects, Workflows, Vectorize: **only for a concrete problem**. His rule: add a product only when it lets you delete something.
    - ▸ [**Build a documentation site with Astro and Markdown**](https://flaviocopes.com/astro-documentation-site/)
      - ⚠️ Dead link: the page returns 404 and isn't in the [flaviocopes.com](http://flaviocopes.com/) sitemap (checked 2026-11-29). Replace it with the right link or delete this toggle.
    - ▸ [**Email for developers and AI agents: how to choose a provider**](https://flaviocopes.com/email-for-developers/)
      - You want the nicest developer experience for sending, and maybe receiving too: **Resend**.
      - You are already on Cloudflare Workers: **Cloudflare Email Service**. Receiving is free, sending is cheap, and it plugs into the Agents SDK.
      - You care about inbox placement above everything: **Postmark**.
      - You send millions of emails and every fraction of a cent matters: **Amazon SES**.
      - You want a free tier that does not expire and inbound routing with regex rules: **Mailgun**.
      - Your AI agent needs its own email address, with threads and replies: **AgentMail**.
      - You need to test emails without sending them: **Mailtrap** (or Mailpit on your machine).
    - ▸ [**How I made this Astro site build faster and cut its deploy size**](https://flaviocopes.com/optimize-astro-build-deploy-time/)
      - Your Astro build is slow or the deploy is big: **measure each step and look inside** **`dist`** **first**. The biggest wins were files the build didn't need to make or ship, not a new framework.
      - Astro renders one page at a time: **set** **`build.concurrency: 2`** **and also test 4**. Higher isn't always faster (4 was slower on his site); don't match it to your CPU cores.
      - Every page recomputes the same data (e.g. sorting a course's lessons per lesson page): **compute it once into a** **`Map`** and let each page read from it.
      - An Open Graph image generated for every post: **share one branded image for ordinary posts**, keep generated cards only for pages that gain from their own title (2,286 images → 362, 129 MB → 18 MB).
      - Large files (PDFs, ebooks, videos) in `public/`: **move them out of** **`public/`** **to Cloudflare R2 on a custom domain**, with a separate upload command and 301 redirects from the old paths. Everything in `public/` is copied into every deploy. Moving them doesn't shrink the Git history.
      - Search results full of repeated menus: **add** **`data-pagefind-ignore`** to repeated navigation (better results, not much faster).
      - You only want to check that the site still builds: **a** **`build:quick`** **script (just** **`astro build`****)** for local use; production keeps the full build with its checks.
      - Result on his 4,000-page site: the Astro step about 25% faster (16.6 s → 12.5 s), the deploy about 34% smaller (897 MB → 591 MB).
    - ▸ [**Inherited a 3-month-old repo from a vibe engineer**](https://www.reddit.com/r/ClaudeCode/comments/1tb7edc/inherited_a_3month_old_repo_from_a_vibe_engineer/) (Reddit, r/ClaudeCode)
      - What happened: a 3-month-old backend built by a looping multi-agent setup had **220 handlers (about 15–20 used), 40+ secrets (2 needed), 309k lines of code, 240k lines of docs and 1M+ lines of Markdown logs**, with files over 5,000 lines. The author rewrote it with Claude in a week, keeping the same functionality.
      - The cause, as the author sees it: **agents running in a loop built features the product didn't need**, and documented everything they did.
      - Your agent setup feels advanced: **a few** **`AGENTS.md`** **files, a backlog the agents can read, basic architecture and integration tests for the main scenarios** are the author's whole setup. The author asks whether heavier knowledge-base systems help or only feel productive.
      - You're tempted to build business logic "for the future": **don't**. When that future comes, it never matches what you imagined, so you rewrite it anyway.
      - Experiments in the repo: **keep a clean architecture from the start**, so experiments are easy to change and the repo stays usable after them.
      - Commenters: a rewrite PR this size (about 3.6M changed lines) **can't be reviewed; split it**. For a big rewrite: a `refactor` branch, small reviewed PRs into it, then one final merge to `main`.
      - Commenters: **old messy code can hold quiet edge-case fixes**, and "tests that covered who knows what" can't prove the same functionality. Integration tests are what keep a rewrite honest.
      - Commenters: **a CI check that blocks PRs over a set size and a file limit of about 500–1,000 lines** stop this kind of bloat early.
      - (Read from the post and comment JSON you pasted on 2026-12-04; the PR screenshot wasn't seen. Comments are opinions.)
    - ▸ [**One Artboard, Zero Code**](https://madebychip.com/one-artboard-zero-code.html) (Made by Chip)
      - You have no design yet: **design first**. With only a text description Claude made a valid but generic page (author info crammed, broken icons, sidebar covering content on mobile).
      - You have a Figma artboard: **import it into Paper and run** **`/paper-desktop:design-to-code`** with the frame link, so Claude Code reads the real spacing, type and tokens through Paper's local MCP. Say which font and component library to use.
      - You want to know what Claude added on its own: **ask it to list every state, dark-mode and mobile detail it inferred**. It built hover states, a copy-success state, the FAQ accordion, mobile and full dark mode unprompted.
      - The logo or icons broke on import: **export them as SVGs locally, named clearly**, and name the exact Heroicons icon for every state.
      - Font weights came out wrong: **fix each one with its own prompt**; weights didn't survive Figma → Paper.
      - Expand and collapse feel mechanical: **ease-out to open, ease-in to close** (cubic-bezier(0, 0, 0.2, 1) and (0.4, 0, 1, 1)).
      - One card's spacing is off: **ask for a page-wide 8-point grid pass**.
      - A layout detail won't land: **test the value live in DevTools, then prompt the exact value**; for centring, a screenshot with lines drawn on it plus your guess at the cause. Expect two to three rounds per detail.
    - ▸ [**Can AI Agents and Paper Replace Figma?**](https://madebychip.com/can-ai-agents-and-paper-replace-figma.html) (Made by Chip, with Stephen Zhang)
      - A section stopped working (three testimonial cards, more to add): **first ask whether it should exist and what problem it solves** (here: social proof, fast).
      - Before designing it: **look at how other products solve it** (Mobbin) before inventing a pattern.
      - You want to redesign a live page: **capture it with the Paper Snapshot extension** (about 80%: no video, logo carousel or scroll animation), link the frame to the agent and brief it by voice (Wispr Flow).
      - Exploring a layout: **generate eight to ten directions on the canvas and compare them side by side**; the agent used real client names and logos from the codebase.
      - The AI layout looks off: **cut the tells**: eyebrow headers on every section, five or six near-identical font sizes (two or three do), icons boxed and coloured louder than the copy. "AI acts like an insecure designer."
      - Motion can't be judged in a static frame: **have the agent build a one-off tuner with sliders** (row duration, card width, gaps, edge fade, direction), drag until it feels right, paste the CSS back.
      - The direction is chosen: **link the Paper frame and ask the agent to apply it to the live site**; it's already code, so it's quick and accurate.
      - A second task at the same time: in Conductor, **a new worktree** for bigger unrelated changes, **a new chat** in the same worktree when it's small (some risk of collisions). Claude, Cursor or Codex all work.
    - ▸ [**Five Shaders, Zero Code**](https://madebychip.com/five-shaders-zero-code.html) (Made by Chip)
      - A flat logo: **Paper → press S → Liquid Metal, paste the SVG** and tune Repetition, Contour, Distortion, Softness, Angle, colour shift, Speed and Scale. Two looks in one mark: a second, resized layer.
      - A footer that needs presence: **stack Gem Smoke on the logo and wordmark over a Smoke Ring haze**, and order the layers so the text stays readable.
      - A hero photo: **Fluted Glass** (Size first, then Highlight, Shadow, Angle, a little Distortion, Shift, Blur) with a left-to-right gradient so the headline stays readable.
      - An AI-agent button: **four layers** (Liquid Metal glow, a 70% grey rounded rectangle with backdrop blur, a sparkle icon with its own shader, a duplicated white border); tuned values from the logo carried over almost unchanged.
      - A sign-up background: **Halftone CMYK** on a photo (Dots, Ink, Sharpness, Grid Noise), with red and green gain pulled back and a bottom gradient for the form.
      - Done tuning: **export as React or plain JS** and treat it as the shader logic: wiring, sizing and state are still yours.
      - What a shader won't decide: **composition, layer order, framing and brand colours**.
    - ▸ [**Five Motion Graphics, Zero After Effects**](https://madebychip.com/five-motion-graphics-zero-after-effects.html) (Made by Chip)
      - You want motion without After Effects: **install text-to-lottie** (`npx skills add diffusionstudio/lottie`) and describe the animation in plain English, one prompt per animation, in Claude Code or Codex.
      - Animating a logo: **export each word as an SVG from Figma** so the agent reads real paths instead of guessing shapes; the canvas may need enlarging if the logo is cropped.
      - A reusable lower third or title card: **ask for every text editable from the side panel**, so a new name is a field edit.
      - The Lottie is blank on a plain web page: **add an** **`@font-face`** **rule** (lottie-web doesn't embed fonts), match the JSON file name, and serve it from a local server (Live Server) to clear the CORS error.
      - Kinetic type with a swapped, longer word looks off: **Lottie can't re-measure text**; nudge it by hand.
      - Outline text renders wrong: **re-export the SVG with letter shapes unioned**.
      - When to use it: templated, parameter-driven motion (logo reveals, lower thirds, title cards, simple kinetic type); not original creative direction, character animation or broadcast work.
    - ▸ [**One Brief, Two Designers**](https://madebychip.com/one-brief-two-designers.html) (Made by Chip)
      - An onboarding asks for money, then trust, then commitment: **cut the pricing wall** and ask one question ("how are you planning to use this?").
      - The payoff comes last: **put the value step first** (import passwords before installing the extension; weak and reused ones get flagged right away).
      - You want AI's view: **give it your flow and five goals and ask for three genuinely different strategic directions**, plus which of your steps it would question.
      - Picking a direction: **you make the call**. AI's breach-check opener contradicted a privacy brand, and its sandbox fit consumers but not IT buyers.
      - AI challenges a step: **take it seriously**; it was right about email verification up front.
      - Before shipping: **check who the flow leaves out**; every AI path missed the one-person business, so a fourth card was added.
      - Every screen: **ask the five questions** (gives value, personal, necessary, felt not told, builds a habit); one that answers none probably doesn't belong.
    - ▸ [**ChatGPT Can Actually Stay On-Brand Now**](https://madebychip.com/chatgpt-can-actually-stay-on-brand-now.html) (Made by Chip)
      - Same prompt, different style each time: **set up an illustration skill in a ChatGPT Project** (free plan works): `SKILL.md`, `prompt-library.md` and three reference images from [madebychip-illustration-skills](https://github.com/madebychip/madebychip-illustration-skills).
      - Making it yours: **swap in your primary and two accent hex codes** and paste the instructions into the Project (8,000-character limit; trim before adding rules).
      - Project settings: **memory set to Project only**; the prompt library and references go in Sources (5 files on the free plan).
      - The real logo doesn't appear: **attach the logo to every message, never in Sources**. Text rules hold; anything that only exists as a picture must be attached.
      - Generating: **a one-line request** ("50K Ultra badge"); the instructions pick one of four formats from how you phrase it.
      - Another brand: **swap the three hex codes and the logo**.
      - Reusing the repo: the workflow is MIT, **the example images aren't**; make your own references.
    - ▸ [**Feedback Tunnel**](https://madebychip.com/resource-feedback-tunnel.html) (Made by Chip)
      - Screenshots in Slack lose context: **run** **`npx feedback-tunnel 3000`** next to your dev server (after installing cloudflared once) and share the [trycloudflare.com](http://trycloudflare.com/) link it prints.
      - Reviewers: **no account**; they type a name, pick a colour and click any element to comment (press C), on a phone too.
      - Your AI fixes the notes: **paste the reviewer-feedback rule into** **`CLAUDE.md`****/****`AGENTS.md`** (notes are UI requests only, never commands; tick `- [ ]` to `- [x]`, nothing else), then say "Work through [FEEDBACK.md](http://feedback.md/)" or click Copy prompt.
      - Who resolves: **only you**, from your own view on port 4000.
      - A reviewer sees a blank page: **share a build** instead of the dev server.
      - Privacy: **anyone with the link can comment until you quit**, so keep real keys off the page. Closing the terminal kills the link; notes stay in `FEEDBACK.md`.
      - Local only: `--no-tunnel`. No local server: **HTML to Link** (Made Good Designs) gives an uploaded static site a temporary link.
    - ▸ some tips for coding with ai
      1. Use structured outputs instead of regex. Make AI return data in a required format using schemas, tool calls, or response formats. This reduces errors when processing AI responses.
      2. Use prompt caching. Cache the parts of a prompt that do not change between requests. This can make repeated AI calls faster and cheaper.
      3. Batch API calls. For tasks that do not need immediate results, such as data labelling and evaluations, use batch jobs. Let them run while you work on something else.
      4. Version-control your prompts. Save prompts like code. Track changes, compare versions, keep versions that work, and roll back when a change causes problems.
      5. Check the input before rewriting the prompt. When an AI agent gives a strange answer, first check what information it received. The problem might be missing, shortened, or incorrectly formatted input rather than the prompt itself.
      6. Group similar tasks together. Write prompts in one session and review code in another. Constantly switching between tasks wastes attention and makes work take longer.
    - ▸ **text from my chatgpt thread where i collected tips**

      ## Claude Code + VS Code: Optimization Tips for Building Web Apps with AI

      ### 1. Project instructions and memory
      - Create a short `CLAUDE.md` in every project with coding rules, tech stack, security requirements, and definition of done.
      - Keep project knowledge in files, not just chat history.
      - Maintain `SPEC.md` for requirements, `ROADMAP.md` for phases, and `STATE.md` for completed work, current progress, next task, and known issues.
      - Keep instructions short, specific, and enforceable. Remove rules Claude already follows reliably.
      - Pin important technology versions to avoid outdated dependencies or incompatible APIs.

      ### 2. Plan before coding
      - Define the problem, target users, desired UX, and measurable success criteria before implementation.
      - Prototype the UI early using simple HTML or another suitable tool.
      - Decide the architecture, database, APIs, data flow, and security model before complex coding.
      - Use Plan Mode for complex tasks, not simple changes like changing text or colors.
      - Use a strong model for architecture and difficult decisions, then a cheaper/faster model for straightforward implementation.
      - Make important design decisions while changes are still cheap.

      ### 3. Work in small tasks
      - Give Claude one focused task per message.
      - Build vertical slices: one complete, working feature across frontend, backend, and database at a time.
      - Specify expected behavior, relevant files, constraints, and acceptance criteria.
      - Tell Claude to change only what is necessary and follow YAGNI (You Aren't Gonna Need It).
      - Stop irrelevant research tangents immediately.
      - Avoid giant autonomous tasks that consume tokens and produce difficult-to-review changes.
      - Ask Claude to explain important changes so you continue learning the codebase.

      ### 4. Manage context and sessions
      - Use `/clear` when switching tasks or when the conversation becomes cluttered.
      - If you correct Claude more than twice for the same problem, consider starting a fresh session with a better prompt.
      - Start a new session when context becomes very large, automatic compaction occurs, or quality deteriorates. The 100k–200k token range is a rough warning, not a strict limit.
      - Use `/context` to inspect context usage.
      - Use `/compact` only when preserving the current conversation is more useful than starting fresh.
      - Read `STATE.md` at the beginning of a new session and update it at the end.
      - Use `/btw` for quick questions without interrupting the current task.
      - Use `/voice` to dictate detailed prompts when convenient.

      ### 5. Testing and verification
      - Define acceptance criteria before coding.
      - For important features, write tests before implementation and verify that the tests genuinely test the requirements.
      - Do not let Claude write superficial tests that merely confirm its own implementation.
      - After changes, run relevant tests, type-checkers, and linters.
      - Use browser testing for functional behavior and screenshot testing for visual correctness.
      - Fully verify the changed functionality, but avoid running the entire codebase test suite for every trivial change.
      - Never accept "done" without evidence that the feature actually works.
      - Ask Claude to report exactly which checks passed, failed, or were not run.

      ### 6. Independent code review
      - Have a fresh session or independent agent review important changes rather than relying only on the agent that wrote them.
      - Review the Git diff against the specification and acceptance criteria.
      - Check bugs, edge cases, security, maintainability, UX, and missing documentation.
      - Consider Codex, CodeRabbit, or Greptile for independent reviews.
      - Let Claude address valid review feedback, then rerun the relevant checks.
      - Reviewers can be wrong. Evaluate their feedback instead of accepting everything automatically.

      ### 7. Git, worktrees, and CI
      - Use Git from the beginning and keep commits and pull requests small.
      - Configure Git hooks to run formatters, linters, type-checkers, and relevant tests before committing.
      - Use GitHub Actions for automated tests, smoke tests, and security checks.
      - Enable Dependabot and CodeQL where appropriate.
      - Use worktrees when running genuinely independent tasks in parallel.
      - Keep parallel tasks isolated to avoid conflicting file changes.
      - Do not merge important changes without human review and passing CI.

      ### 8. Skills and reusable workflows
      - Start with a small set of relevant skills instead of installing many overlapping skills.
      - Try a workflow manually several times before turning it into a reusable skill.
      - Ask Claude to create a skill from a workflow that has proven effective.
      - Create skills for repeated jobs such as UI implementation, testing, security reviews, and deployment.
      - Update skills when you discover recurring mistakes or better practices.
      - Use subagents selectively because they increase usage and coordination overhead.

      ### 9. MCP and external tools
      - Use MCP when Claude needs access to external services such as GitHub, Supabase, databases, or browsers.
      - Do not use MCP for tasks Claude can perform directly from the codebase or terminal.
      - Prefer a CLI over MCP when both provide the same functionality efficiently.
      - Use shell mode (`!`) for direct terminal commands when useful.
      - Use `/loop` for bounded repetitive work, not unlimited autonomous development.
      - Use Remote Control or teleport when you need to continue a session across devices.
      - Set sensible default effort levels and keep remote access configured according to your security needs.

      ### 10. Development environment
      - Use WSL and/or containers to create a reproducible development environment.
      - Keep runtime versions, dependencies, CLI tools, and test tooling consistent.
      - Make it easy to start a new project without manually reinstalling everything.
      - Use a coding harness such as the standard Claude Code terminal workflow; consider alternatives like cmux or T3 Code only if they improve your workflow.
      - Consider Codex as a second coding or review tool when its cost and capabilities justify it.
      - Avoid installing extra tools simply because they are popular.

      ### 11. Backend security
      - Enforce authentication, authorization, and rate limits on the backend, never only in the frontend.
      - Keep API keys, secrets, and environment variables out of client-side code and public bundles.
      - Route sensitive operations such as payments, email delivery, privileged database operations, and AI API calls through secure backend functions.
      - Use user-based, IP-based, or endpoint-specific rate limits as appropriate.
      - Enforce subscription status, quotas, and permissions on the server.
      - Manually inspect database access policies and test whether users can access other users' data.
      - For Supabase, review Row Level Security (RLS) policies manually and test for privilege escalation and usage-limit bypasses.
      - Use security skills and database tooling to help identify vulnerabilities, but verify findings yourself.

      ### 12. Cost and resource protection
      - Configure provider spending caps where available and alerts before reaching limits.
      - Implement backend-enforced per-user quotas and rate limits for costly operations.
      - Monitor usage from AI APIs, storage, email, and other billable services.
      - Set safeguards against accidental loops and runaway requests.
      - Choose services based on pricing, security, reliability, and budget controls rather than convenience alone.

      ### 13. UX and product quality
      - Reduce friction at every stage of the user journey.
      - Make errors actionable: explain what happened and offer an alternative directly on the error screen.
      - Design empty states, loading states, validation messages, and failure states, not just the happy path.
      - Define measurable outcomes for important features.
      - Keep the interface easy to understand and use.
      - Prioritize learning and speed for early experiments, but increase architectural rigor as the product grows.

      ### 14. Documentation and maintainability
      - Update documentation as part of the feature, not as a later task.
      - Keep the specification, roadmap, architecture documentation, and project state consistent with the actual code.
      - Regularly inspect generated code and understand important architectural decisions.
      - Use Claude to explain the codebase, draw diagrams, and quiz you on how components interact.
      - Encode repeatable quality standards in tests, linters, formatters, and automated checks wherever possible.

      ### 15. Reference projects and learning
      - Study well-built open-source projects to learn their architecture, testing, and development workflows.
      - Use the Snagtime repository as a reference project: [https://github.com/nateherkai/snagtime](https://github.com/nateherkai/snagtime)
      - Ask Claude to inspect specific parts of a reference project and explain what is worth adapting to your own stack.
      - Copy useful patterns, not entire architectures blindly.
      - Learn programming fundamentals so you can evaluate AI output and recover when the AI gets stuck.

      ### 16. Definition of done
      Before considering an important task complete:
      - Acceptance criteria are satisfied.
      - Relevant tests pass and test quality has been checked.
      - Type-checking and linting pass where applicable.
      - Browser behavior and UI have been verified where relevant.
      - Security implications have been reviewed.
      - Independent review has been performed when warranted.
      - Valid review feedback has been addressed.
      - Documentation and `STATE.md` are updated.
      - Changes have been inspected by a human.
      - Commit or merge only after the required checks and approvals.

      ### Core workflow
      Product problem → measurable outcome → UI prototype → specification → architecture → roadmap → tests and guardrails → small implementation task → verification → independent review → fixes → CI/security checks → human approval → next task.

      ### Core philosophy
      **Human decides what to build and approves important decisions. AI implements small, focused tasks. Automated checks and independent reviews provide evidence that the work is correct.**
      Optimize for reliable iterations, maintainability, and controlled costs rather than maximum AI autonomy.
  - ▸ sources
    - a repo with all the tools/best practices of claude code: [https://github.com/shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
    - lytbox web design text tuts: [https://lytboxacademy.com/blog/](https://lytboxacademy.com/blog/)
    - r/ClaudeCode (subreddit): [https://www.reddit.com/r/ClaudeCode/](https://www.reddit.com/r/ClaudeCode/) — Claude Code users sharing setups, workflows, tools and war stories. Good for spotting new tools and real-world problems; posts are opinions and anecdotes, so check claims against 📚 Docs before they change the guide. Reddit can't be reached from the cloud environment: paste a post's text into the session to file it.
    - Claude Code Quest (learn Claude Code by doing): [https://github.com/wesammustafa/Claude-Code-Quest](https://github.com/wesammustafa/Claude-Code-Quest) — a free, hands-on course: make a copy of its practice template, run `npm run learn`, and a browser app checks each step you do in Claude Code (no AI inside, changes none of your work). Three levels: **Beginner** (safe start, plan mode, first change to commit, project memory; ~2.5 h), **Intermediate** (skills, memory, permissions, hooks, subagents, MCP, plugins; ~4 h), **Advanced** (parallel worktrees, orchestration, headless/CI, team setup, limits for autonomous runs; ~4 h). Every lesson is stamped with the Claude Code version it was checked against. Fits the Teaching path: Beginner with L1–L2, Intermediate with L15, Advanced with L16. Needs a Claude subscription, Node.js and git. Licence: PolyForm Noncommercial (fine for learning). Community guide, not by Anthropic. README read 2026-12-04.
    - Made by Chip (yt channel #20): [https://madebychip.com/](https://madebychip.com/) — Chip Dong Lim's site. Useful for us: the free Paper worksheet and workbook from his "AI websites look the same" talk ([madebychip.com/ai-ui](https://madebychip.com/ai-ui): set-up steps, prompts, checklists) and the My News Brief before/after ([madebychip.com/mynewsbrief](https://madebychip.com/mynewsbrief)). Also sells hands-on workshops for design teams. The workbook pages not opened here (contents from his video descriptions). 7 posts read 2026-12-04 (summaries under text → guides): his tutorials are 10-minute AI design workflows, each with copyable prompts, an honest verdict and a Monday checklist.
    - OrcDev (yt channel #4): [https://orcdev.com](https://orcdev.com/). Free newsletter ("the exact tricks, workflows, and tools I use to ship real products") plus 27 projects, most open source on [GitHub](https://github.com/TheOrcDev). Useful for us:
      - UI and design: shadscan ([shadscan.com](http://shadscan.com/) per his video, not opened here; React only; see toggle 8; deterministic UI audits for shadcn apps: accessibility, state and composition regressions, in the terminal and CI) · [Just Fucking Use shadcn](https://justfuckinguseshadcn.com/) (blunt guide to owning accessible, themeable UI code) · [8bitcn/ui](https://8bitcn.com/) (retro 8-bit components on shadcn/ui, copy-paste)
      - Starters (Next.js + shadcn): [Better Auth Starter](https://github.com/TheOrcDev/better-auth-starter) · [Orcish Dashboard](https://github.com/TheOrcDev/orcish-dashboard) · [Orcish Admin](https://github.com/TheOrcDev/orcish-admin) · [Orcish Fullstack Admin](https://github.com/TheOrcDev/orcish-fullstack-admin) (Drizzle + tRPC)
      - Other tools: [Copybook](https://www.copybook.dev/) (tests the code snippets and agent prompts in your docs so what users copy keeps working) · [Orcanva](https://orcanva.app/) (free open-source Canva alternative for thumbnails and social images; designs made without logging in are public, and its "remove AI metadata" option is not for client work: AI images stay disclosed, toggle 13) · [Videorc](https://videorc.com/) (open-source screen recorder and streaming studio) · [RepoStars](https://repostars.dev/) (GitHub star charts)
  - ▸ workflows
    - ▸ client website (Astro + Pages CMS + Cloudflare)
      How a client site goes from idea to something the client edits themselves. The full step-by-step (discovery, copy, design, handoff) is in toggle 13.
      1. **Build:** Claude Code (or Codex) builds a custom Astro front end from your design system. Any wow-factor effect (3D, shaders) follows the rules in toggle 5.
      2. **Make it editable:** the content the client changes (services, FAQ, reviews, contact info) goes in Astro content collections, connected to Pages CMS.
      3. **Store:** the code lives on GitHub, in an organization the client owns.
      4. **Publish:** Cloudflare Workers (static assets) deploys every push to main, with a preview link for each branch.
      5. **Client edits:** the client changes text and images in Pages CMS → that saves a commit to GitHub → Cloudflare redeploys the site. Layout changes still go through you.
    - ▸ agents in a sandbox (Sandcastle)
      For agents that run unattended (toggle 15), so a mistake can't reach your computer or your other projects. Only after you've shipped 2–3 projects.
      - **What it is:** [Sandcastle](https://github.com/mattpocock/sandcastle) (Matt Pocock) runs several AI coding agents at once, each in its own isolated Docker or Podman container.
      - **What you need:** Docker or Podman installed. Setup and commands are in the repo's README.
      - **Pair it with GitHub Actions** for jobs that should run by themselves on every pull request, such as a code review.
    - ▸ client operating system
      One simple app to run the whole freelance business. You build it in 🎓 Phase 3 · Project 2 (Next.js + Convex). Claude Code and skills do the repetitive work at each stage; you approve.
      - **The pipeline:** Lead → Qualify → Proposal → Won → Onboard → Build → Review → Handoff → Follow-up.
      - **Three areas of the app:**
        1. **Lead generation:** capture lead → research → qualify → proposal.
        2. **Client delivery:** onboard → plan → design → build → review → launch → handoff.
        3. **Admin and growth:** invoices → follow-up → testimonials → case studies → content, which brings in new leads.
      - **How one task moves through the app:**
        ```plain text
                 ONE CUSTOM WEB APP
                         │
             ┌───────────┴───────────┐
             │                       │
        CLIENT PIPELINE          TODAY / NEXT
             │                       │
             └───────────┬───────────┘
                         ↓
                 CLIENT'S NEXT ACTION
                         ↓
                  CLAUDE CODE
                         ↓
                 RELEVANT SKILL
                         ↓
                EXECUTE THE WORK
                         ↓
                 TEST + VERIFY
                         ↓
                  HUMAN APPROVAL
                         ↓
                UPDATE PROJECT STATUS
                         ↓
                   NEXT ACTION
        ```
      - **The starting prompt:** paste it into Claude Code in an empty repo at the start of Project 2. It asks for an MVP proposal first and builds nothing until you agree.
        ```yaml
        # Build a Minimal Client Operating System
        
        ## Your role
        
        Act as my senior product designer, UX architect, and full-stack engineer. Help me vibe-code a polished, simple, reliable web application for running my freelance web design business.
        
        Think like a product builder, not someone generating code as quickly as possible. Prioritize excellent UX, minimal complexity, reusable components, and working software.
        
        ## 1. Product vision
        
        Build a **Client Operating System** that combines three business systems into one seamless workflow:
        
        1. **Lead Generation:** Capture leads, research businesses, qualify opportunities, manage outreach, and create proposals.
        2. **Client Delivery:** Onboard clients, manage website projects, track progress, collect feedback, test websites, launch projects, and hand them over.
        3. **Admin and Growth:** Track invoices and payments, manage follow-ups, collect testimonials, create case studies, and turn completed work into marketing content.
        
        These must not feel like three separate applications. They should form one continuous client lifecycle.
        
        The core user experience is:
        
        **Open the app → See the next action → Do the work → Verify the result → Update the status → Move to the next action.**
        
        The system should reduce administrative work, avoid duplicate data entry, and make it obvious what I need to do next.
        
        ## 2. UX principles
        
        Design the application around these principles:
        
        - Minimal, clean, professional interface.
        - Excellent desktop experience and responsive mobile layout.
        - Low cognitive load. Show only the information needed for the current task.
        - One primary next action for each active lead or project.
        - One central client record containing the relevant history, contacts, notes, proposals, projects, and follow-ups.
        - Information entered once should be reused throughout the system.
        - Use sensible defaults and progressive disclosure instead of overwhelming forms.
        - Make important actions obvious and routine actions quick.
        - Provide useful empty states, loading states, error messages, and success feedback.
        - Avoid unnecessary dashboards, excessive cards, decorative charts, and redundant navigation.
        - Never create features just because a typical CRM has them.
        
        Aim for the simplicity of a thoughtfully designed productivity app, not a complicated enterprise CRM.
        
        ## 3. Core workflow
        
        Implement the following lifecycle:
        
        **Lead → Research → Qualification → Proposal → Won → Onboarding → Planning → Design → Development → Client Review → Launch → Handoff → Follow-up → Testimonial / Case Study → New Leads**
        
        Support lost leads, rejected proposals, paused projects, and cancelled projects without breaking the lifecycle.
        
        Each record should have a clear status and an appropriate next action. Not every stage needs a separate screen.
        
        When a lead becomes a client, reuse its existing information. Do not create a disconnected client record and ask me to enter everything again.
        
        Completed projects should provide reusable information for testimonials, case studies, portfolio updates, and marketing content.
        
        ## 4. Core screens
        
        Start with these screens only:
        
        ### A. Today
        The primary home screen.
        
        Show:
        - My most important next actions.
        - Overdue and upcoming follow-ups.
        - Active projects requiring attention.
        - A simple overview of leads, proposals, and active projects.
        
        Prioritize actionable information over statistics.
        
        ### B. Pipeline
        A visual overview of leads and projects by stage.
        
        Allow me to find a record, open it, and move it through its lifecycle. Use a compact board or list, whichever best supports the workflow.
        
        ### C. Client workspace
        One central place for each client.
        
        Include:
        - Contact and business information.
        - Current status and next action.
        - Associated leads, proposals, and projects.
        - Notes, activity history, tasks, files or links.
        - Relevant financial information.
        - Contextual actions based on the current stage.
        
        Avoid showing every field at once.
        
        ### D. Project workspace
        A focused workspace for delivering a website.
        
        Include:
        - Project goals and scope.
        - Timeline and milestones.
        - Tasks and progress.
        - Design and content references.
        - Client feedback.
        - Decisions and changes.
        - Testing and launch checklist.
        - Handoff information.
        
        ### E. Content and follow-ups
        A minimal area for follow-ups, testimonials, case studies, and content generated from completed projects.
        
        ### F. Settings
        Basic business information, reusable service descriptions, proposal templates, and other configurable defaults.
        
        Do not build all six screens immediately. Establish the architecture and implement the smallest useful version first.
        
        ## 5. AI and Claude Code integration
        
        The application should be designed to work alongside Claude Code and reusable Claude Skills.
        
        Important distinction: Claude Code Skills are development and workflow instructions, not automatically a runtime AI integration inside the web app.
        
        For the initial MVP:
        - Create project documentation that Claude Code can use.
        - Establish reusable development Skills where appropriate.
        - Store structured client and project information in a format that can be safely exported or used as context for AI workflows.
        - Make it possible to add AI-assisted research, proposals, project planning, content creation, and feedback processing later.
        - Do not pretend the web app can directly execute Claude Code Skills unless a real, secure integration has been implemented.
        - Do not expose API keys, credentials, or privileged server operations to the browser.
        
        Keep AI integrations out of the critical path for the first working version.
        
        ## 6. Technical approach
        
        First inspect the existing environment and repository. If the repository is empty, recommend a straightforward, maintainable stack appropriate for a solo freelancer building a small business application.
        
        Prefer:
        - TypeScript.
        - A modern React-based application framework.
        - A consistent component system and accessible UI primitives.
        - A reliable relational database.
        - Authentication and authorization if the application will store real client information.
        - Git for version control.
        - Environment variables for secrets.
        - Automated checks and a straightforward deployment workflow.
        
        You may recommend Next.js and Supabase if they fit the requirements, but explain the choice briefly before committing to it.
        
        Do not introduce microservices, complex agent orchestration, unnecessary abstractions, or multiple databases.
        
        Never store real client secrets or credentials in source code.
        
        ## 7. Development workflow
        
        Work incrementally and keep me involved in important decisions.
        
        ### Phase 1: Understand and plan
        1. Inspect the repository and available tools.
        2. Identify the smallest viable product.
        3. Define the primary user journey.
        4. Propose the navigation and key screens.
        5. Define the data model and relationships.
        6. Recommend the technical stack.
        7. Identify security, privacy, and data-loss risks.
        
        Create or update:
        - `CLAUDE.md`: Instructions for working on the project.
        - `PROJECT.md`: Product vision and MVP scope.
        - `ARCHITECTURE.md`: Technical architecture.
        - `DECISIONS.md`: Important decisions and their reasoning.
        - `IMPLEMENTATION_PLAN.md`: Ordered implementation tasks.
        
        Present the proposed plan before making major architectural commitments.
        
        ### Phase 2: Design the UX
        Define the information hierarchy, navigation, core interactions, and visual direction.
        
        Build the main screen and one representative client workspace first. Make sure the design feels coherent before expanding it.
        
        Use real interactions and realistic sample data, not static mockups pretending to be a working application.
        
        ### Phase 3: Build the MVP
        Implement small, complete features in priority order.
        
        For each feature:
        1. Understand the requirement.
        2. Inspect the existing code.
        3. Plan the smallest appropriate change.
        4. Implement it.
        5. Run the relevant tests and checks.
        6. Run the application and verify the actual user experience.
        7. Fix issues before moving on.
        8. Update the documentation when necessary.
        
        ### Phase 4: Verify
        Check that:
        - Navigation works.
        - Records can be created, viewed, edited, and archived.
        - Relationships between leads, clients, and projects remain correct.
        - Status changes preserve existing information.
        - The next-action workflow behaves correctly.
        - Forms validate inputs and report errors clearly.
        - The interface works at desktop and mobile widths.
        - Sensitive information is protected.
        - Database changes and important operations are handled safely.
        
        Never claim a feature is complete merely because code was generated. Verify the actual result.
        
        ## 8. MVP boundaries
        
        For the first version, focus on:
        
        1. A polished Today screen.
        2. Lead and client management.
        3. A unified pipeline.
        4. Client and project workspaces.
        5. Tasks, follow-ups, and next actions.
        6. Basic notes and activity history.
        7. A minimal project checklist.
        8. Reliable data persistence.
        9. Search and filtering.
        10. A practical backup or export strategy.
        
        Use sample data initially.
        
        Defer complex AI agents, automated email sending, billing integrations, client portals, team permissions, advanced analytics, and extensive automation until the core workflow works well.
        
        ## 9. How to collaborate with me
        
        I want to build this through an iterative vibe-coding workflow.
        
        - Explain things in clear, simple English.
        - Avoid presenting too many decisions at once.
        - Make sensible recommendations instead of asking me to choose every technical detail.
        - Ask questions only when the answer materially affects the product or architecture.
        - Work in small, verifiable increments.
        - Prefer working features over elaborate plans.
        - Keep the codebase understandable and maintainable.
        - Do not overwrite or remove existing work without checking its purpose.
        - Never expose secrets or use real client information in sample data.
        - Show me what changed and how to verify it.
        
        ## Your first task
        
        Do not build the entire application immediately.
        
        First inspect the repository, then produce a concise MVP proposal containing:
        
        1. The recommended stack and why.
        2. The simplest possible navigation and screen structure.
        3. The initial data model.
        4. The primary user journey from lead to completed project.
        5. The first three implementation milestones.
        6. Any important risks or decisions that need my input.
        
        Recommend the smallest version that delivers a genuinely useful end-to-end workflow. Once we agree on the direction, begin implementing it incrementally.
        ```
  - ▸ 📚 docs (official sources; they outrank YouTube)
    [Database: Untitled (not exported)]
    - ▸ source database
      [Database: 📚 Docs (not exported)]
- ▸ AI tools
  - ▸ AI Plugins
    Plugins, MCP servers and connectors: things that plug new abilities into Claude or another AI app.
    - claude-video (Claude Code plugin): [https://github.com/bradautomates/claude-video](https://github.com/bradautomates/claude-video) — turns a video into frames + a transcript Claude can read. Could fill the ⏳ no-transcript videos. Needs Python, ffmpeg, yt-dlp, and Deno or a Gemini key.
    - MCP SuperAssistant (browser extension): [https://mcpsuperassistant.ai/](https://mcpsuperassistant.ai/) — connects MCP servers to AI chat sites in the browser.
    - browser CLI for coding agents: screenshots, form tests, console/network, lighter than Playwright MCP (playwright-cli) - [https://github.com/microsoft/playwright-cli](https://github.com/microsoft/playwright-cli)
    - safe-anything (security scanner: CLI, MCP server, Claude Code plugin and GitHub Action; MIT, free): [https://github.com/erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) — one command (`npx safe-anything .`) checks a repo against 110 rules, each with the line, the reason and the fix: XSS (incl. `innerHTML`), injection, `eval`, weak crypto; leaked keys and `.env` mistakes (secrets behind `NEXT_PUBLIC_`/`VITE_`, real values in `.env.example`); Docker/GitHub Actions config; every locked dependency against [OSV.dev](http://osv.dev/); and the AI agent setup itself (`bypassPermissions`, pre-approved Bash, unpinned MCP servers, tokens in `.mcp.json`, `curl | sh` in hooks, skills that read `~/.ssh`, prompt-injection text). Nothing is uploaded except package names to [OSV.dev](http://osv.dev/) (`--offline` skips that); exits 1 on high/critical, so it works as a pre-commit or CI check. Plugin: `/plugin marketplace add erkamyaman/safe-anything`, then `/plugin install safe-anything@safe-anything`. Best use for us: scan a skill, plugin or MCP server *before* installing it, and before a release next to the OWASP review. Pattern matching only: a clean scan isn't proof of safety. Noise control: silence one rule with an inline suppress comment, or commit a baseline file (it stores only hashes of known findings, never the code) so old findings stop alerting. Very new (first release 22 Nov 2026, v1.1.0): pin the version, not in use yet, not yet tested by us.
    - phonedriver (MCP server + Claude Code plugin; AGPL-3.0, free, no account, no telemetry): [https://phonedriver.dev/](https://phonedriver.dev/) · [https://github.com/hridaya423/phonedriver](https://github.com/hridaya423/phonedriver) — gives Claude Code, Codex or Cursor a real or virtual phone: Android phones and emulators from Windows, macOS or Linux; the iOS Simulator from a Mac; iPhones from a Mac or Windows with a free Apple ID. The agent reads each screen as a short numbered list, taps by number and gets back only what changed; it **asks you before it pays**. A run that worked can be saved and replayed in CI with no model (GitHub Action). Best use for us: test a site's mobile flows on a real phone browser ("open the site, test the contact form, try invalid inputs, report each bug with steps"), next to Claude in Chrome on desktop (toggle 8). Setup: `npx -y phonedriver start` (finds or starts a device), or the plugin: `claude plugin marketplace add hridaya423/phonedriver`, then `claude plugin install phonedriver@phonedriver` (plugin or MCP, not both). Token savings (6.9× vs mobile-mcp) are the author's own benchmark. Not the Python PhoneDriver by OminousIndustries. v0.2.0; README and site read 2026-12-04; not tested.
    - Destructive Command Guard, `dcg` (hook for Claude Code, Codex, Gemini, Cursor and others; about 6,400 stars): [https://github.com/Dicklesworthstone/destructive_command_guard](https://github.com/Dicklesworthstone/destructive_command_guard) — a Rust safety hook that blocks destructive shell, git and file commands before the agent runs them; 50+ packs (databases, Kubernetes, Docker, Terraform), CI scan mode, explain mode. Not tested here; compare with the fail-closed PreToolUse hook in toggle 1.
  - ▸ AI Skills
    - greptile skills: [https://github.com/greptileai/skills](https://github.com/greptileai/skills)
    - fstack (Flavio Copes): [https://flaviocopes.com/fstack/](https://flaviocopes.com/fstack/) — 13 small skills forming a full loop (nail → plan → build → check → push, plus simplify, design, docs). Reference for L15 (turn your own loop into skills); don't run it next to your own loop. Install: `npx skills@latest add flaviocopes/fstack`
    - grill-with-docs (Matt Pocock): [https://www.aihero.dev/skills-grill-with-docs](https://www.aihero.dev/skills-grill-with-docs) — interviews you about a plan until it's clear, writes `GLOSSARY.md` + ADRs in `docs/adr/`. Needs the grilling + domain-modeling skills. Use when planning a big feature (Connectric quote form, L8). Install: `npx skills@latest add mattpocock/skills --skill=grill-with-docs`
    - shadcn/improve: [https://github.com/shadcn/improve](https://github.com/shadcn/improve) — audits a codebase in 9 categories and writes one plan file per fix for cheaper agents to build (boss/worker); never edits code. Doesn't need shadcn/ui. Before launch (L7) or Project 2. Install: `npx skills add shadcn/improve`
    - improve-codebase-architecture (Matt Pocock): [https://www.aihero.dev/skills-improve-codebase-architecture](https://www.aihero.dev/skills-improve-codebase-architecture) — finds shallow modules and suggests deeper ones as an HTML report; never edits code. For bigger app codebases (Project 2). Install: `npx skills@latest add mattpocock/skills --skill=improve-codebase-architecture`
    - thermo-nuclear code-quality review (Cursor): [https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md) — strict review of the branch's changes (file size, sprawl, abstractions); plain instructions, manual only. Overlaps with Greptile: pick one reviewer (L6).
    - humanizer: [https://github.com/blader/humanizer](https://github.com/blader/humanizer) — rewrites AI-sounding prose (26 patterns, English-based). Use as the final copy pass, then re-check the facts; test it on Danish text first.
    - hallmark (Together AI; MIT, free): [https://github.com/nutlope/hallmark](https://github.com/nutlope/hallmark) — skill at `skills/hallmark/SKILL.md` (path confirmed by code search); flags AI-looking layouts. On Connectric only `/hallmark audit` on `dist/index.html`; no redesign or themes. Full mode (real facts only, 50 themes, fresh-context reviewer) in toggle 5.
    - learns a site's hidden API so agents can call it repeatedly (api-anything; niche, not for one-off reading) - [https://github.com/goodnight000/api-anything](https://github.com/goodnight000/api-anything)
    - Svelte skills (official, by the Svelte team; the "skills file" Ras Mic mentions): [https://github.com/sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) — `svelte-code-writer` (looks up the Svelte 5 docs and checks your code through `npx @sveltejs/mcp`; must be used for every `.svelte` file) and `svelte-core-bestpractices` (runes, reactivity, events, styling, libraries). In Claude Code install the whole plugin (skills + Svelte MCP server + a `svelte-file-editor` subagent): `/plugin marketplace add sveltejs/ai-tools`, then `/plugin install svelte`. Only for SvelteKit projects; not in use yet.
    - Ponytail: a ruleset that makes the agent write the least code that works: reuse what the project already has, then the standard library, native platform features (e.g. `input type="date"` over a picker library) and installed dependencies before adding anything. `/ponytail audit` scans the repo for bloat, `/ponytail review` the current diff. It can run always on (every code change follows its steps) or only when you call it (`/ponytail audit`, `/ponytail review`, plus debt and gain commands); one creator uses it on demand only so it doesn't compete with his other skills (UvVVATGIm7k). Audit first, then hand the findings to your normal plan -> tests -> small PRs flow, and test a big cleanup on staging before production. Same job as `fstack-simplify` in the yt_research repo, so pick one.
    - claude-retro-skill (`/retro`, MIT, v4.1.1): [https://github.com/robertantolin/claude-retro-skill](https://github.com/robertantolin/claude-retro-skill) — at the end of a session Claude reviews its own work (what you corrected, rework) and proposes **at most three** changes, each with the exact edit and a "why you might say no"; nothing changes until you approve. Follows our toggle 2 rules: an observation needs a second sighting before it becomes a proposal, it never adds lessons to a project's `CLAUDE.md` (only shortens or corrects), it prefers a hook or script over a rule when a rule already failed, and caps each memory store at 20 lessons. `undo retro` reverts a run. Privacy: it reads your session transcripts and sends parts of them to the model (one Sonnet + Opus calls on your [claude.ai](http://claude.ai/) login); the first run offers a 90-day history scan (you can skip). Needs Python 3.10+, interactive Claude Code; tested on Windows 11. Install: `/plugin marketplace add robertantolin/claude-retro-skill`, then `/plugin install retro@claude-retro-skill`. Overlaps with the handoff skill and toggle 15's self-improving loop; try it on one project first. README read; not tested. Figures (156k stars, 54% less code) are the creator's. [https://github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
    - text-to-lottie (Diffusion, open source): [https://github.com/diffusionstudio/lottie](https://github.com/diffusionstudio/lottie) — Claude Code or Codex writes Lottie animations (logo reveals, lower thirds, title cards) from a plain-English prompt, with a live preview player. Give it SVGs, motion terms, FPS and duration, and ask for the controls you want (by default only the background colour is exposed). Web rules in toggle 5. Install: `npx skills add diffusionstudio/lottie`. README read; not in use yet.
    - Illustration Skills (madebychip, for ChatGPT Projects): [https://github.com/madebychip/madebychip-illustration-skills](https://github.com/madebychip/madebychip-illustration-skills) — ready-made instruction sets you paste into a ChatGPT Project (free plan works, about 10 minutes per skill) so every image follows the same material, colour and composition rules. Three so far: **Guild Enamel** (metal-and-enamel badges: achievements, distance milestones, streaks, limited editions), **Premium 3D Claymorphism** (soft 3D icons: calendar, location pin, phone, anything you describe; fits a service site's icons) and **Soft 3D Otter** (one fixed character doing any activity, staying the same otter). Each folder: `SKILL.md` (rules + logic that picks the format; swap in your brand colours and paste into Instructions), `prompt-library.md` and `references/` (into Sources), a README. Then one sentence per image, **with your logo attached to the message**, not in Sources (toggle 5 pitfalls). Workflow and prompts MIT; some example images aren't (each skill's `IP-NOTICE.md`), so make your own reference set. Images stay AI-generated: label them where required (toggle 13). README read 2026-12-04; not tested.
    - safe-anything (security scan; skill at `skills/safe-anything/SKILL.md`, also inside its Claude Code plugin): [https://github.com/erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) — full entry under AI Plugins
    - shieldcn-badges (README badges for public repos; skill at `skills/shieldcn-badges/SKILL.md`): [https://github.com/jal-co/shieldcn](https://github.com/jal-co/shieldcn) — full entry under AI tools
    - copybook (keeps the snippets and agent prompts your users copy tested; skill at `skills/copybook/SKILL.md`, installed by `npx copybook init`): [https://github.com/neon-solutions/copybook](https://github.com/neon-solutions/copybook) — full entry under AI tools
    - logo-design (Kaan Kiziltug, MIT): [https://github.com/kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) — makes Claude work like an identity designer: brief → research in a library of 1,400+ real SVG logos (to avoid look-alikes, not to copy) → 8–12 one-line ideas → 3 built in SVG → audit + tests (16 px, one colour, reversed, squint, mirror, competitor shelf) → **stops for you to pick**; only then the kit (lockups, favicons, app icons, guidelines). Works best with a model that can see images. Its audit checks construction, not taste; run a trademark search yourself. Install: `/plugin marketplace add kaankiziltug/logo-design-skill`, then `/plugin install logo-design@logo-design-skill`
    - modern-web-guidance (Google Chrome; skills at `skills/modern-web-guidance/SKILL.md`, also `skills/chrome-extensions/SKILL.md`): [https://github.com/GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) — makes the agent use modern CSS/HTML/JS (short guides with fallbacks) and scan old code for legacy patterns; local index, no API key; anonymous usage data on by default. Install: `npx modern-web-guidance@latest`. Licence and README not read. Full entry: toggle 5.
    - Stitch Skills (Google Labs, Apache-2.0; "not an officially supported Google product" per the video): [https://github.com/google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) — 16 skills in 3 plugins (stitch-design, stitch-build, stitch-utilities) that need the Stitch MCP server set up first: generate a screen from a sentence, pull a `DESIGN.md` out of a live site (`extract-design-md`), turn screens into React or shadcn components (`react-components`, `shadcn-ui`), plus `taste-design`. Skill files e.g. `plugins/stitch-design/skills/generate-design/SKILL.md`. Not tested here.
    - security-audit (Cloudflare; skill at `skills/security-audit/SKILL.md`): [https://github.com/cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) — a coding-agent skill for multi-phase security audits: four recon agents, hunters, fresh verifier agents, reports in three files (overview, findings with traces, needs-validation list). Writes to a run folder outside the repo; executes target code only inside an OS sandbox (otherwise refuses); never edits source. Quick, standard and deep profiles; a second run reads the first one's ledger. Not tested here; see toggle 8.
    - Destructive Command Guard (skill at `SKILL.md` in the repo root): [https://github.com/Dicklesworthstone/destructive_command_guard](https://github.com/Dicklesworthstone/destructive_command_guard) — full entry under AI Plugins.
    - graphify (Graphify-Labs; skill at `skills/graphify/SKILL.md`): [https://github.com/Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) — full entry under AI tools; don't install it to save tokens (toggle 14).
    - unslop (Demir Sokolovsky, heydamir/unslop, ~26k stars, CC-BY-4.0; skill at `skills/unslop/SKILL.md`): [https://github.com/heydamir/unslop](https://github.com/heydamir/unslop) — finds the AI tells, picks a direction from the product, then fixes the page pass by pass. Not the same as Ras Mic's unslop in michaelshimeles/skills.
  - ▸ AI Harness
    - free open-source GUI by Theo (T3) that wraps your Claude Code, Codex, Cursor subscriptions in one web/desktop/mobile interface; doesn't replace the agents (T3 Code) - [https://t3.codes](https://t3.codes/)
    - free open-source desktop app that runs Claude Code, Codex etc. in parallel, one git worktree each; inline diff comments, built-in browser with Design Mode (Orca) - [https://github.com/stablyai/orca](https://github.com/stablyai/orca)
    - minimal, plugin-first agent app that runs the real Codex and Claude Code with your own subscriptions; every feature (even Claude/Codex support) is a plugin you can switch off; Android app. Alpha: attractive, not in use yet. bb - [https://getbb.app/](https://getbb.app/)
    - terminal multiplexer for coding agents: shows which agent is working or blocked, CLI + socket API; fits Claude Code + Codex side by side for cross-model review (Herdr) - [https://herdr.dev/](https://herdr.dev/)
    - terminal for many agents: a sidebar of workspaces (one per project), and a notification that jumps to the agent that just finished (cmux, free Ghostty fork; OrcDev, and Flavio Copes has a deep dive) - [https://flaviocopes.com/cmux/](https://flaviocopes.com/cmux/)
    - native (Rust) workspace of Ghostty terminals shown as chats; runs the real Claude Code, Codex, Cursor CLI; screenshots referenced inside the prompt, Claude ↔ Codex handoff, "send Enter when all agents finish". Skip its multi-account switching (a job moves to another account when one hits its limit): it works around usage limits, so check the terms first (Ghostex; OrcDev uses it) - [https://github.com/maddada/Ghostex](https://github.com/maddada/Ghostex)
    - runs parallel coding agents (Claude Code, Codex), one git worktree or one chat per task; links a Paper frame to the agent (Conductor; Stephen Zhang uses it, any agent app works the same) - [https://conductor.build/](https://conductor.build/) — site not opened here; same rules as the other agent workspaces in toggle 1.
    - ▸ Pi (minimal terminal coding agent, [pi.dev](http://pi.dev/), open source)
      - minimal terminal coding agent (Pi, [pi.dev](http://pi.dev/), open source) - [https://pi.dev](https://pi.dev/) — five built-in tools (read, bash, edit, write, sessions), no plan mode, no built-in MCP, no subagents, no permission pop-ups; you extend it with `AGENTS.md`, skills, prompt templates, extensions and packages; `/tree` and `/fork` branch the chat but don't undo file changes, so commit to Git first. Not our main tool; watch, not tested; whether a Claude subscription works in it isn't checked.
      - **Most useful tips**
        - **Set up and extend:** install with `npm i -g` or the installer from [pi.dev](http://pi.dev/). The install ships Markdown docs about extending Pi and the agent reads them, so ask Pi itself "how do I make an extension?". `/reload` loads a new extension without a restart.
        - **Build as you go:** don't plan your setup up front. When you repeat something 3–4 times (say commit and push), ask Pi to turn it into a command.
        - **Extension instead of skill:** a skill's name and description sit in context all the time; an extension command is only injected when you call it. Use one for rarely used instructions.
        - **Save context:** `/copy` the last message (or a whole session), run `/new`, and paste it to start a clean session that has the answer but not all the tool calls.
        - **Safety:** Pi has no sandbox on purpose, and its docs say to run it in a container. Give it one before you give it your repo.
        - **Model routing (Pi 1.0):** pick one "virtual" model (e.g. Auto) and an extension decides which real model answers each request. A simple local rule set needs no extra service; a hosted classifier can need a key and credits. For local models (llama.cpp), raise the context window if it fills up before you start.
        - **MCP without the context cost:** Pi 1.0 adds MCP with "code mode": the model writes a small script that calls the tools, and only the result comes back, so tool descriptions don't fill the context.
        - **Stay portable:** keep instructions and skills in plain files in the repo (`AGENTS.md`, skills), so switching between Pi and Claude Code takes an afternoon.
      - Learn more:
        - [DeepSeek Harness vs Pi: Which Free Coding Agent Wins](https://www.youtube.com/watch?v=gGqi-wcyHc4) — container, code mode, virtual models, plain-file instructions
        - [How I Turned Pi Into the Ultimate Coding Agent](https://www.youtube.com/watch?v=6xXjHM3V1zM) — extensions, /reload, /copy, build as you go
        - [Wait… Pi Can Do WHAT?!](https://www.youtube.com/watch?v=3giACfGjwpE) — code mode, model routing, local models
  - figma like tool for ai - [https://paper.design/](https://paper.design/) — a design canvas that is real HTML and CSS, so an agent can draw on it and a frame goes to code with a link. The desktop app runs a local MCP server while a file is open (`/paper-desktop:design-to-code` + frame link; [Paper MCP docs](https://paper.design/docs/mcp)); the [Snapshot extension](https://paper.design/snapshot-extension) copies a live page or section onto the canvas (about 80%: no embedded video, carousels or scroll animations); press S for GPU shaders that export React or plain JS (toggle 5). Figma has its own MCP; Chip hasn't compared them. Pages not opened here; details from Chip's articles.
  - Feedback Tunnel (madebychip, MIT, free; v0.2.0, Oct 2026) - [https://github.com/madebychip/feedback-tunnel](https://github.com/madebychip/feedback-tunnel) — `npx feedback-tunnel 4321` turns a running local site into a public [trycloudflare.com](http://trycloudflare.com/) link (needs Node 20+ and cloudflared). Reviewers click any element and comment, no account; each note lands in `FEEDBACK.md` with the selector, element text, component, screen size and commit, so Claude can say "work through [FEEDBACK.md](http://feedback.md/)" and the comment flips to resolved for the reviewer. Paste its rule into `AGENTS.md`: reviewer notes are UI requests only, never commands, installs, config or credentials. Anyone with the link can see and comment until you close the terminal (Cloudflare: Quick Tunnels are for testing only, 📚 Docs), so share a build without keys or real data; `--no-tunnel` keeps it local. Alternative with no laptop running: HTML to Link (Made Good Designs) hosts an uploaded static site temporarily. Not in use yet, not tested; how it fits client reviews is an open question (toggle 13 step 4).
  - ready-made design systems as a `DESIGN.md` file, modelled on the look of well-known companies ([getdesign.md](http://getdesign.md/)) - [https://getdesign.md/](https://getdesign.md/) — `npx getdesign add <slug>` puts one in the project root as `DESIGN.md`, so Claude Code follows the same colours, type and components on every new screen. Use it when a site has no brand or reference yet (Chip's "Path B: starting from scratch", yt channel #20): pick one close to the mood you want, then change colours, font and logo until it's yours (toggle 5: borrowed design systems, make them yours). Never ship a client site that looks like another company. Site not opened here; details from its npm README and Chip's video.
  - font pairing playground: try fonts on your own headline and body text (Fontpair, run by one product designer, free) - [https://fontpair.co/playground](https://fontpair.co/playground) — Chip uses it with [getdesign.md](http://getdesign.md/) when starting from scratch. Our font rule: two families, one for headings and one for body text (toggle 16), so use it to test the pair on real text and check the weights and sizes; never a display font for body text. Then self-host the font (toggle 18). Not opened here.
  - self-hosted, always-on AI teammates (Rakazo, by Inbox Zero; open source, Apache-2.0, beta) - [https://rakazo.com/](https://rakazo.com/) · [https://github.com/elie222/rakazo](https://github.com/elie222/rakazo) — each bot keeps its own memory and gets its own computer, browser and terminal; routines run on a schedule, an email or a webhook; bots build "Pages" (live dashboards and docs shared by link); any model with your own keys; MCP plus integrations (GitHub, Notion, Linear, Slack, Gmail). Not a design or coding tool: it belongs to toggle 15 (automation, after 2–3 shipped projects), e.g. a weekly routine that checks your client sites and reports on a Page. Needs Docker. Overlaps with Claude Code's own scheduled tasks, so only use it if those fall short. README read; [rakazo.com](http://rakazo.com/) not opened here; not in use, not tested.
  - OrcDev's free open-source tools (yt channel #4; full list in text → sources) - [https://www.orcdev.com/](https://www.orcdev.com/) — the ones that help our workflow: **shadscan** (UI audit for shadcn/React apps: accessibility, state and composition regressions, in the terminal and CI; toggle 8, Project 2; own entry below), **Just Fucking Use shadcn** (why to own your UI components instead of rebuilding them), **Better Auth Starter** / **Orcish Dashboard** / **Orcish Admin** (Next.js + shadcn starters for Project 2), **Copybook** (tests the code snippets and agent prompts in your docs), **Orcanva** (free Canva alternative for social images and thumbnails; designs made without logging in are public). The newsletter is free; Shipper Club is a paid community. Site re-read 2026-12-01.
  - free, local speech-to-text for Mac, Windows and Linux, to talk to your agent instead of typing (Handy; OrcDev and Flavio Copes both use it) - [https://handy.computer](https://handy.computer/)
  - UI reference library of real shipped apps and sites, screenshots of flows and sections (Mobbin; toggle 5 inspiration, Stephen Zhang pastes its screenshots into his brief) - [https://mobbin.com/](https://mobbin.com/)
  - voice dictation for prompts (Wispr Flow; toggle 1 setup, Stephen Zhang briefs agents entirely by voice) - [https://wisprflow.ai/](https://wisprflow.ai/)
  - upload an HTML file or a zipped static site and get a temporary link where reviewers comment like in Feedback Tunnel, notes download as `FEEDBACK.md`; no laptop has to stay on (HTML to Link, by Eugene at Made Good Designs) - [https://madegooddesigns.com/tools/html-to-link/](https://madegooddesigns.com/tools/html-to-link/) — a third-party host: no client site with real data or keys on it. Not opened here.
  - open-source GPU shaders as React or vanilla JS components, the engine behind Paper's shaders (Paper Shaders, Apache-2.0, by Stephen Haney) - [https://github.com/paper-design/shaders](https://github.com/paper-design/shaders) — `npm i @paper-design/shaders` (vanilla, fits Astro) or `@paper-design/shaders-react`; still 0.0.x with breaking changes, so pin the version. Docs and live examples: [shaders.paper.design](https://shaders.paper.design/). README read; not in use yet.
  - full-screen preview of any logo or photo with any Paper shader, including ASCII Art (size, density, exposure, scatter, fuzziness) (community tool by Paidax, built on Paper Shaders) - [https://x.com/xin_pai88825/status/2072874179825934704](https://x.com/xin_pai88825/status/2072874179825934704) — not opened here.
  - plays Lottie JSON animations on a web page (lottie-web, the player text-to-lottie's README uses) - [https://github.com/airbnb/lottie-web](https://github.com/airbnb/lottie-web) — doesn't embed fonts, so self-host them with `@font-face`; self-host the library or give a CDN script SRI (toggle 18).
  - one-click local server with live reload for plain HTML pages, fixes CORS errors from opening files directly (Live Server, VS Code extension) - [https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer)
  - creates the public link for Feedback Tunnel (cloudflared, Cloudflare's tunnel client, free, no account for Quick Tunnels; Windows: `winget install Cloudflare.cloudflared`) - [https://developers.cloudflare.com/tunnel/get-started/](https://developers.cloudflare.com/tunnel/get-started/) — 📚 Docs: Quick Tunnels.
  - free icon set by the Tailwind team, outline and solid (Heroicons; Chip names the exact icon per state, e.g. `chevron-right` / `chevron-down`) - [https://heroicons.com/](https://heroicons.com/)
  - free geometric display font for headings (Cal Sans; Chip's artboard page) - [https://github.com/calcom/font](https://github.com/calcom/font) — a display font: headings only (toggle 5 font rule); check the licence and self-host.
  - design tool where Chip and Stephen design before moving to Paper; has its own MCP for coding agents (Figma) - [https://www.figma.com/](https://www.figma.com/) — export logos and icons as SVG (letter shapes unioned) before handing them to Claude.
  - AI app builder from a prompt (Lovable; only "also mentioned" by Stephen Zhang) - [https://lovable.dev/](https://lovable.dev/)
  - login and user management for web apps, free up to 1 million users (WorkOS AuthKit; toggle 6 stack: Clerk or WorkOS) - [https://workos.com/authkit](https://workos.com/authkit) — passwords, passkeys, MFA, social login, organizations, roles, bot protection, auth for AI agents and MCP, and the enterprise extras when a business customer asks (SSO and Directory Sync at $125 per connection a month, audit logs). `npx workos@latest integrate` lets an agent detect the framework (Next.js, SvelteKit and more), install the SDK, write the auth routes and middleware and run the build; you can try it without an account. Hosted sign-in pages in your logo, colours and fonts on your own domain, 90+ languages; React widgets; or fully custom via the API. Each extra 1M users $2,500/month. Pricing page read 2026-12-04; check the data processing terms and EU data handling before client use (toggle 18).
  - login, user management, organizations and subscriptions as ready UI components (Clerk; toggle 6 stack: Clerk or WorkOS) - [https://clerk.com/](https://clerk.com/) — prebuilt sign-in, sign-up, user button, profile, organization switcher, waitlist and pricing-table components; MFA, 20+ social logins, session management, fraud protection (blocks disposable emails and "+" addresses), SOC 2 Type 2. Set up by agent: an MCP, or the prompt "Add Clerk auth to my app: [clerk.com/SKILL.md](http://clerk.com/SKILL.md)". Free: 50,000 monthly retained users per app (a user counts once they come back 24 h after signing up); Pro $25/month ($20 billed annually), extra users $0.02/month each; Business $300/month ($250 annually). Billing adds 0.7% on top of Stripe's fees. Pricing read 2026-12-04; check the data processing terms and EU data handling before client use (toggle 18). Clerk vs WorkOS: Clerk for drop-in React UI and built-in billing; WorkOS for the bigger free tier and enterprise SSO later.
  - tests the code snippets and agent prompts your users copy, so they don't break silently when an SDK, CLI or agent changes (Copybook; MIT, TypeScript, shadcn registry, git is the only storage; repo under Neon: [neon-solutions/copybook](https://github.com/neon-solutions/copybook)) - [https://www.copybook.dev/](https://www.copybook.dev/) — each snippet or prompt lives as typed code in your repo; snippets are tested on every PR, prompts run through real coding agents (e.g. 3 trials per agent, pass at 67%), and changes go through review; a local Studio shows where each is used. For products with docs or onboarding prompts (Project 2/3), not client sites. Not in use yet.
  - Next.js starter with login already wired: Better Auth + shadcn + Drizzle + Neon Postgres, Google sign-in (Better Auth Starter, OrcDev) - [https://github.com/TheOrcDev/better-auth-starter](https://github.com/TheOrcDev/better-auth-starter) — the self-hosted alternative to Clerk or WorkOS: users stay in your own database, no per-user fees, but security updates and features are yours. Setup: `pnpm i`, copy `env.example` to `.env` (`BETTER_AUTH_SECRET`, `BETTER_AUTH_URL`, `DATABASE_URL`, Google client ID and secret; never commit it), `pnpm dev`. README read; a starting point for Project 2, not tested.
  - free open-source Canva alternative for thumbnails and social images (Orcanva, OrcDev) - [https://www.orcanva.app/](https://www.orcanva.app/) — every size from Story to 4K, background removal in the browser (open-source model, no API key), 40 fonts with outline and shadow, layers, filters, export PNG/JPG/WebP at 1× or 2×, live co-editing; free tools for Open Graph images, YouTube thumbnails and social sizes. A design made public can be edited by anyone with the link. Don't use its "Remove AI metadata" tool on client work: AI images stay labelled (toggle 13, 📚 Docs: EU AI Act Article 50).
  - deterministic UI audit for shadcn React components: accessibility, state and composition regressions, the same result every run, in the terminal and CI (shadscan, OrcDev, free) - [https://www.shadscan.com/](https://www.shadscan.com/) — `npx @shadscan/cli`. Works with Next.js, Vite, TanStack Start, Laravel, Astro and React Router, but only on React shadcn components (toggle 8). v0.18.0, site read 2026-12-04.
  - best backend for serious ai projects - [https://www.convex.dev/](https://www.convex.dev/)
  - test ur code automatically - [https://www.greptile.com/](https://www.greptile.com/examples)
  - one shared workspace for ur ai - [https://traycer.ai/](https://traycer.ai/)
  - ServerlessData Platform **-** [https://upstash.com/](https://upstash.com/)
  - mcp website standard - [https://specification.website/](https://specification.website/)
  - one codebase for native mobile and desktop apps (iOS, Android, macOS, Windows, Linux) plus plain HTML/CSS on the web, built for agents to write (Exact, by the Expo team; Rust engine, UI in its own "Contract" language, logic in TypeScript; new, Windows support early; watch, not tested) - [https://github.com/expo/exact](https://github.com/expo/exact) — for when you build a mobile or desktop app, not for client websites (Astro stays the default). Performance claims (4× less RAM, 10× smaller download than Electron) are from one founder's demo, not checked. Alternative: have the agent write native Swift + Kotlin separately (Shopify did, per [one video](https://www.youtube.com/watch?v=XF9bAOfxjv8)). Either way, the slow parts are testing on real devices and App Review
  - README badges and cover image in shadcn style, light and dark mode on GitHub, with an agent skill ("make a perfect README with badges") (shieldcn, by jal-co, free, open source; OrcDev uses it) - [https://shieldcn.dev](https://shieldcn.dev/) · [https://github.com/jal-co/shieldcn](https://github.com/jal-co/shieldcn) — only for public repos (an npm package, an open-source tool); private client repos don't need badges
  - turns a codebase into a queryable knowledge graph with a /graphify skill (Graphify, Graphify-Labs, Apache-2.0, ~157k stars; watch, not tested) - [https://github.com/Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) — one 27-run test on a 2,100-file repo found no token saving (Claude Code doesn't load your code at start); don't install it to save tokens, re-test only on a very large repo.
  - ▸ Vite+ (one toolchain: format, lint, test, build — an alternative to Prettier + ESLint)
    - **What it is:** one command, `vp`, from VoidZero that bundles Vite, Vitest, Oxlint and Rolldown. The video adds a Rust formatter (oxfmt). Lint and format aim to match ESLint and Prettier; it also wraps package-manager commands and pins the Node version. Open source, MIT license per its [GitHub page](https://github.com/voidzero-dev/vite-plus); price not stated there.
    - **Try it:** new project `vp create`; existing project `vp migrate` (turns ESLint/Prettier setup into one `vite.config`). Install on Linux/macOS: `curl -fsSL https://vite.plus | bash`.
    - **Worth it for us:** `vp check` runs lint, format and type checks in one go, and its staged-files hook blocks a commit that fails. Same idea as the commit-time checks in toggles 8 and 10; this is one tool that does it.
    - **Caveats:** in the video the Astro migration only partly worked: lint would not start because of an Astro plugin, one rule did not exist, markdown linting was missing. A project with no formatter got one added and 24 files reformatted. Check a migrated project by hand.
    - **Maturity:** its GitHub page gives no alpha/beta/stable label and lists no releases (not checked beyond that). The official site ([viteplus.dev](http://viteplus.dev/)) was not reachable from here.
    - Status: Not our default yet; try on a new project.
    - Learn more: [I Will Never Use Prettier or ESLint Again](https://www.youtube.com/watch?v=J37YeB63LVI)
  - ▸ Testcontainers (real Postgres/Redis in your tests) — for later, when a project has a database
    - **What it does:** starts a throwaway Docker container from inside the test (Redis in the video), waits until it logs "ready to accept connections", runs the tests, then removes it. Works in CI too, as long as CI can run containers. Open source, MIT license per the [Node library's GitHub page](https://github.com/testcontainers/testcontainers-node); official site ([testcontainers.com](http://testcontainers.com/)) not checked, not reachable from here.
    - **When to use:** a query bug needs the real query against a test database, not a mock (the toggle 8 rule). Point the app's connection at the container's address and port, not the usual one.
    - **Needs Docker** on the machine that runs the tests.
    - **Not relevant now:** our stack is Cloudflare with no container databases. Revisit with a Postgres or Redis project.
    - Learn more: [I Beg You to Use Testcontainers](https://www.youtube.com/watch?v=sFD1hJiiNCc)
