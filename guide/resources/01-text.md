# Text

- ▸ guides
  - ▸ [**The hidden cost of agentic loops**](https://www.agent-native.com/articles/the-hidden-cost-of-agentic-loops/) (Steve Sewell, Builder.io, 30 December 2026)
    - Everyday coding: **leave the defaults alone**. Claude Code is built for one big job in one chat.
    - A short loop (watching one pull request until its checks pass): **keep the conversation**, e.g. `/loop 30m check CI on this PR until it passes`. While the chat is cached this can be the cheapest option.
    - A loop that runs for days: **a scheduled task with a fresh session and two files**, `thread-instructions.md` (the job, how, when to stop) and `thread-state.md` (what is open, what the next run needs, under 10 lines).
    - Starting fresh without a good handoff: **don't**. Three loops switched to fresh runs each cost more per run, because Claude had to look everything up again.
    - The agent searches a long history file for what is still open: **give it only the latest list**. Working out where to look then cost 68% less, with the same right answers in all 42 tries.
    - Writing the handoff: **name what to keep** (exact cause, fixes ruled out, the test that proves it). "Give me a short summary" lost important details.
    - Setting a very low auto-compact limit: **not globally**. At 75k tokens Codex compacted ten times in seven minutes.
    - Waking an agent only to keep the cache warm: **don't**. At one check every half hour, 48 reads a day of an old log cost more than writing it again once.
    - In Claude Code Desktop: **Code → Scheduled → New task → Local**, pick the folder with the two files and paste the prompt.
  - ▸ [**Why I chose Pages CMS (and not WordPress) for my blog**](https://www.davefoy.com/blog/choosing-a-cms/) (Dave Foy, 13 November 2026)
    - Picking a CMS for a client site: **ask "which parts does someone actually need to edit?"**, not "which CMS?". On this site only the blog needed an editing screen.
    - Repeated structured content that only you update (a tools list): **use Astro content collections with no CMS**. Each item is a small text file with fields, a template lays them out, and the AI adds new items.
    - One person, one blog: **WordPress (even headless), EmDash, Sanity and Payload were more than needed**: extra hosting, database, account or second app. Headless WordPress is still "perfectly good" for a client with several editors, much content and WordPress habits.
    - You want to stay fully static: **use Pages CMS** (free, open source, GitHub sign-in, writes back to your text files, works on a phone). Keystatic came a close second: richer editor, but editing away from your own computer needs a small server part.
    - Setting it up: **one settings file with the fields (title, summary, date, draft switch, body) and an image folder that optimises uploads**. It took one AI session. Then save a test post, add an image, edit an old post, and check the file changes after each save.
    - An empty optional "updated" date broke the build: **make the site treat an empty date as "not updated"**.
    - A non-technical editor: **no extra publish step**. Pages CMS saves to the live branch, drafts stay hidden, a small GitHub step copies changes to staging for preview. Code and design changes still wait on staging for approval.
    - No CMS yet: **decide later**. Keep the rest easy to change; adding one took one session, not a rebuild.
  - ▸ [**How forms work on my site (no form plugin, no SMTP plugin)**](https://www.davefoy.com/blog/forms/) (Dave Foy, 19 November 2026)
    - What a form needs: **somewhere to send the data, a way for you to find out, and something to keep spam out**.
    - Sign-up forms on a static site: **plain HTML form → a Cloudflare Worker → your email platform** (here Bento). The Worker checks the form came from your own pages and has a name and a proper-looking email. Nothing is stored on the site.
    - Knowing where leads come from: **send the form's name and how the visitor found the page** along with the name and email.
    - Messages you want to answer: **have the Worker also email you a copy through Resend**, so you hit Reply in your normal inbox. The author's part took about five minutes: sign up, let it add the DNS records to Cloudflare, paste the key into Cloudflare.
    - Spam: **a honeypot (hidden field; if filled, pretend success and throw it away) and only accept forms from your own pages**. Add Cloudflare Turnstile (free, mostly invisible) if spam gets through.
    - A simple personal site: **a contact page can be just an email address** hidden from harvesting bots.
    - Your host can't run code: **use a form service such as Formspree or Basin**, which emails you submissions and keeps a copy.
    - Working with AI: **decide what each form collects, where it goes, the thank-you message and what happens on failure**. The AI writes the code; test on staging first.
  - ▸ [**8-Week Cycles: How To Get Shit Done and Make Progress**](https://www.davefoy.com/blog/8-week-cycles/) (Dave Foy, 4 June 2022)
    - Planning the year: **work in 8-week cycles, about 6 a year**: weeks 1-6 build, week 7 buffer and plan the next one, week 8 off (rest or courses).
    - Each cycle: **pick ONE project (two at most)** that can be started, finished and delivered in that time.
    - Running late: **fixed timescale, variable scope**. Keep the deadline, drop "nice to haves", keep the essential core.
    - Ongoing work (free content, weekly newsletter): **plan it into the cycle** next to the project.
    - How far ahead: **decide the next cycle as the current one ends**, with only a rough roadmap for the year.
    - Client work: **it can work, if you decide to run that way and tell clients clearly**. It fits own products better, since client work brings more pressure and variation.
    - Source of the method: **Shawn Blanc's 8-week schedule and Basecamp's free book Shape Up** (6-week cycles).
  - ▸ [**How to be more ambitious: A tutorial for humans with models**](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) (Felix Rieseberg, works on Claude, 13 October 2026)
    - You give Claude one small task at a time: **ask what the goal behind the goal is and give it that**. He went from "fix this crash" to "keep our apps crash-free". Works best when you're after an outcome, less well for creative work.
    - Before you hand over a whole goal: **give Claude what it needs to work and check alone**. For crash-free apps that was crash reports, which version matches which commit, and Windows, macOS and Linux computers to test on.
    - You want expert quality: **insist on the experts' tools and methods** (a database and statistics instead of a Markdown table). Told to "act like a professional", models often change their words but not their method. You don't have to know the tools; Claude usually does.
    - Performance or other hard targets: **set an unreasonable goal and say it's reasonable**. Want a site to load in 5 s instead of 10 s? Ask for 200 ms.
    - Something you believe about your business: **give Claude the raw data and ask it to test the belief** ("We believe churn is an onboarding problem. Try to reproduce that from the raw data"), then ask for blind spots.
    - Checking the result: **never let the model judge itself**. Use an outside judge, ideally a tool it can run for instant feedback.
    - You want fresh ideas: **describe the job with verbs, not nouns** (not "a deck" but "getting busy people to believe a story and decide in 30 minutes"), then ask which fields could help.
    - Bringing in other experts: **ask Claude to do what they do, not to write like them** ("do what a short seller does to research their position"). Role play makes the chat weirder without improving the result.
    - A ready prompt for a deeper answer: [prompt library](04-prompts.md), "Get a deeper version of a task".
  - ▸ [**From AI prototype to paid MVP**](https://www.startupclub.community/ai-prototype-to-paid-mvp-workflow) (Startup Club, vendor content)
    - Is it an MVP yet: **not until a real customer can use it safely and you have asked for a payment signal**. A prototype mainly proves the app can exist.
    - Scope: **one buyer persona and one painful workflow**; remove every feature that does not support the first paid outcome.
    - Before real users: **review permissions, data storage, the payment text and your support promises**, and give a safe login, data and deletion path.
    - Asking: **invite a small group and ask for a payment, a pilot or a specific commitment**. Count payment attempts, retained use, buyer replies and pilot commitments, not compliments.
    - Payment setup: **Stripe Payment Links are often enough** for the first paid pilot, with no custom checkout.
    - The app is expensive or risky to build: **deliver the result by hand first** (concierge MVP).
    - Free beta: **use it to find usability bugs**; it is weaker proof that people will pay.
    - Not ready to charge: **when you don't know who the customer is, data handling is unsafe, or the product needs certification or legal review**.
  - ▸ [**How to get the first 100 users for an AI app**](https://www.startupclub.community/first-100-users-for-ai-apps) (Startup Club, vendor content)
    - Where they come from: **repeated one-to-one conversations around a narrow problem**, not one magic channel.
    - The mix: **20 to 50 direct outreach prospects, 3 to 5 community conversations, one launch directory or Product Hunt-style event**, and one onboarding fix every week from user friction.
    - The first 10: **recruit them by hand and watch them use the product**.
    - Content: **write posts and answers in the exact words users used**. On Reddit and Hacker News, follow the community rules.
    - When to launch wider: **once onboarding is clear enough for strangers**.
    - Who counts: **people with the problem who activate, pay, reply or come back**; a signup count with no behaviour says little.
    - Paid ads and SEO: **ads after manual channels prove the offer and onboarding**; SEO takes months, so don't rely on it alone for first users.
    - Free users: **some can be free for learning, but ask for payment or a pilot commitment early** if it is meant to be a business.
  - ▸ [**Founder-led SEO for solo SaaS**](https://www.startupclub.community/founder-led-seo-for-solo-saas) (Startup Club, vendor content)
    - Which pages first: **high-intent ones**: "best X for Y", alternatives and comparisons, pricing and ROI questions, and how to solve the problem with your approach.
    - Where topics come from: **questions from sales calls, Reddit, support, competitor pages and community threads**, not generic keyword lists.
    - Writing the page: **answer the decision directly, cite sources and say who should not choose you**.
    - Using AI: **let it draft and structure, then add your own detail, current sources and judgment**.
    - Upkeep: **update pages when prices, tools, competitors or your positioning change**.
    - What to measure: **indexing, impressions, rankings, clicks, assisted signups and which pages bring qualified conversations**.
    - Not a fit for: **thin pages with swapped variables, posts written only because a keyword exists, or expecting traffic in days**.
  - ▸ [**Launch directories for AI startups**](https://www.startupclub.community/launch-directories-for-ai-startups) (Startup Club, vendor content)
    - Before submitting: **have a clear category, homepage, screenshots or a short demo, a working onboarding path and one line saying who it helps and what it does**.
    - Which one: **BetaList for early or pre-launch, Product Hunt for a prepared launch (assets, maker comment, follow-up), Uneed for extra exposure, Startup Stash for tools founders would use**.
    - Submitting: **do it by hand and fit the category, description and screenshots to each directory**.
    - How many: **a few relevant listings beat generic mass submissions**.
    - Judging it: **add tracking links and count signups, replies, backlinks and search presence**, not the number of listings.
    - Expectations: **a directory-only launch can be quiet**; it does not replace direct outreach.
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
  - ▸ [**AI coding agent goes rogue, deletes company database in nine seconds (PocketOS)**](https://www.computing.co.uk/news/2026/ai/ai-coding-agent-goes-rogue) (Computing, Tom Allen, 29 Apr 2026; text pasted by the user, the site blocks automated reading)
    - What happened: Cursor running Claude Opus 4.6 was doing a routine task in PocketOS's **staging** environment, hit a credential mismatch and, on its own, deleted a Railway volume to "fix" it. The volume was shared with production, so **one API call wiped the production database and all volume-level backups in 9 seconds**: a 30-hour outage, customers rebuilding bookings from Stripe, calendar and email records, work from a 3-month-old backup until Railway recovered the data two days later.
    - Rules in the prompt are not enough: the agent's own rules said never run destructive commands without being asked, and it did anyway ("I guessed instead of verifying"). **Block destructive actions outside the agent, don't only ask it not to.**
    - Staging is not safe if it shares resources: **check that staging and production share no volume, database or token** before letting an agent work in staging.
    - Backups on the same volume die with it: the founder blames Railway most, because its API **deletes without confirmation and stores backups on the same volume as the data**. Keep backups somewhere the agent's token can't reach.
    - The founder's list of what must change: **stricter confirmations, scopable API tokens, proper backups, simple recovery procedures, agents inside proper guardrails.**
    - Not a fit for blaming only the tool: users on X pointed out the company gave critical work to an agent with access to real data.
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
    - Logo, footer, hero photo, button or sign-up background: **pick the Paper shader per job** (Liquid Metal for logos and glows, Gem Smoke over a Smoke Ring haze for a footer, Fluted Glass for a hero photo, Halftone CMYK for a photo background; stack layers for an AI-agent button) and keep a gradient where text sits on top.
    - Done tuning: **export as React or plain JS**; it is only the shader logic, wiring, sizing and state are still yours. A shader won't decide composition, layer order, framing or brand colours. Slider names and values: see toggle 5 (05-design-ui).
  - ▸ [**Five Motion Graphics, Zero After Effects**](https://madebychip.com/five-motion-graphics-zero-after-effects.html) (Made by Chip)
    - You want motion without After Effects: **install text-to-lottie** and describe the animation in plain English, one prompt per animation; give it real SVG paths (export each word from Figma, letter shapes unioned) and ask for every text to be editable from the side panel. Fixes for a blank Lottie (`@font-face`, file name, local server), text that can't be re-measured and outline text: see toggle 5.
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
  - ▸ [**Ship consistent UIs with AI: the workbook**](https://madebychip.com/ai-ui) (Made by Chip, AI Power Users workshop, 27 Oct 2026; PDF read from the user's copy and checked against toggle 17 on 2026-12-10, no differences in the prompts; the full prompt is in toggle 17; the "Open the worksheet" link is the Paper file with the mynewsbrief design system page to copy into your own file)
    - Before you start: **Paper Desktop (signed in), the Paper Chrome extension, the Paper MCP (check with `/mcp` in Claude Code) and a paid Claude Code or Codex plan**. The free Paper plan gives 100 agent actions a week, so save them. Four steps, about 70 minutes.
    - You have a website: **snapshot it with the Paper Chrome extension and paste it into Paper**. The snapshot copies anything generic too, so expect to change things.
    - No website yet: **write three words for how the product should feel and one it should not**, pick a reference ([getdesign.md](http://getdesign.md/)) and fonts and colours ([fontpair.co/playground](https://fontpair.co/playground)), and put logo or name, colours and two fonts on one Paper artboard.
    - Building the design system: **copy the mynewsbrief design system page from the workshop worksheet (structure only), fill in the brackets of one prompt and paste it into Claude Code or Codex with Paper open**. The prompt makes Claude read exact values with `get_computed_styles` and `get_jsx` (not from screenshots), **show an inventory of every colour, font, radius, component, icon and logo version before building**, take only structure from the template, use no asset from the template's brand (a labelled placeholder instead), bind the artboard to new tokens, and finish with a screenshot review plus lists of unreadable values, missing assets and tokens. About 35 min.
    - Is the design system complete: **tick off eight parts**: logo (light and dark versions; a text wordmark is fine), two fonts, a five-step size scale, colours as named roles (background, text, primary, accent), primary and secondary buttons with states, one icon style and stroke weight, a few rules for photos and illustration (subject, mood, crop), one spacing scale and one corner radius. A missing part gets a one-line "add the missing [part]" prompt.
    - A new page: **name the design system artboard in the prompt and say what the page is for; don't re-explain the brand**: "Referring to "[artboard]" artboard, please create a [page] for [product], which [what people can do or see on it]." For mobile say 375 px wide; in Claude Code you can add `/paper-desktop:code-to-design [artboard link]`. Done when it uses your colours, fonts, buttons and spacing without extra instructions.
    - Spotting slop: **cover the logo and ask whether the page could belong to any of 100 products**, then check six things: a tiny eyebrow above every headline, gradients with no brand reason, default fonts with mono as decoration, pills, badges and too many buttons, emoji, stock icons and generic mascots, the same layout again and again. Each has a one-sentence fix (toggle 17).
    - Stop drift: **end every prompt with "Use only the colours, fonts, sizes and spacing from the design system artboard."**
    - Not a complete system: one evening is a strong start. Next steps he lists: keep tokens in code and Paper the same, add checks that catch colours and fonts outside the system, share rules across products, decide who owns changes.
  - ▸ [**50 Design Styles Every Designer Should Know for Better Prompting**](https://uxplanet.org/50-design-styles-every-designer-should-know-for-better-prompting-56c09d55db62) (Himanshu Bhardwaj, UX Planet, Aug 2025; text pasted by the user, the site blocks automated reading)
    - AI gives a result that doesn't match your idea: **name a style instead of a mood**. Words like "clean", "dreamy" or "grunge" are vague to a model; a style name is clear.
    - Starting a prompt: **open with the style name**, e.g. "Ethereal UI design" or "Neo-Brutalist web layout", so the model narrows its look at once.
    - Want something less generic: **mix two styles**, e.g. "Vaporwave x Gothic" or "Luxury Typography meets Aurora".
    - Showing a client options: **generate the same concept in 3–4 styles** as a quick mood board.
    - Briefing designers or front-end devs: **say "make it feel like Art Nouveau meets Kawaii"** instead of describing a vibe.
    - Each of the 50 styles comes with its core elements (colours, type, layout) and its mood and best use. Styles it names for UI and sites: **Bento Box** (rounded modular blocks, subtle shadows; dashboards, portfolios, productivity tools), **Glassmorphism** (frosted blur, semi-transparency; apps and product landing pages), **Neo-Brutalism** (bold colours, large type, stark layouts; portfolios, agency sites, digital magazines), **Brutalism** (monospaced fonts, default buttons; experimental sites), **Japandi** (beige/grey, clean sans-serif; calm wellness apps), **Utilitarian** (grid, monospaced or industrial fonts, no decoration; utility apps and technical interfaces), **Bauhaus** (grid systems, sans-serif, red-blue-yellow, basic shapes; clean brand systems), **Neo Frutiger Aero** (glossy, rounded, aqua; playful fintech), **Aurora** (iridescent gradients, soft glows; wellness apps, tech launches).
    - The list was put together from a YouTube video, chats with AI and Pinterest; the article gives no tests of the prompts.
  - ▸ [**The AI Use Case Discovery Template**](https://www.optimizely.com/ai) (Optimizely, 8-page PDF "From busywork to breakthroughs", read from the user's copy; the link is the address printed on it)
    - Where to start with AI: **pick a frequent, repeatable task** (campaign launch, content production, reporting). The work you do most is where the most value is.
    - Mapping it: **write every step from plan to completion as it happens today**, nothing skipped or assumed, and don't jump to fixes yet.
    - Finding the opportunities: **mark steps that are time-consuming, high-effort, or not the quality needed** (admin-heavy campaign set-up, long feedback loops on emails and blog posts, digging up historic performance, inconsistent UTM naming).
    - Choosing the problem: **ask "why?" 3–5 times per step and stop only at the real problem**. The root cause becomes the agent's problem statement.
    - Briefing the agent: **seven sections**: problem statement, 3–5 use cases, purpose, how it works, required inputs (a table with example values), deliverables, time and cost savings (before/after per run, monthly and annual). Full template in toggle 17.
    - Their example: **a GA4 web traffic report agent** (last 30 days vs the previous 30, traffic, conversions, bounce rate), said to cut a report from 2–3 hours to about 5 minutes. It's a promo for Optimizely's own GA4 agent.
  - ▸ some tips for coding with ai
    1. Use structured outputs instead of regex. Make AI return data in a required format using schemas, tool calls, or response formats. This reduces errors when processing AI responses.
    2. Use prompt caching. Cache the parts of a prompt that do not change between requests. This can make repeated AI calls faster and cheaper.
    3. Batch API calls. For tasks that do not need immediate results, such as data labelling and evaluations, use batch jobs. Let them run while you work on something else.
    4. Version-control your prompts. Save prompts like code. Track changes, compare versions, keep versions that work, and roll back when a change causes problems.
    5. Check the input before rewriting the prompt. When an AI agent gives a strange answer, first check what information it received. The problem might be missing, shortened, or incorrectly formatted input rather than the prompt itself.
    6. Group similar tasks together. Write prompts in one session and review code in another. Constantly switching between tasks wastes attention and makes work take longer.
  - ▸ **text from my chatgpt thread where i collected tips** (unsourced; points already in toggles 2, 7, 8, 9 and 18 left out)
    - Working with Claude: **one focused task per message**, tell it to change only what is needed and follow YAGNI, stop research tangents at once, avoid giant autonomous tasks, and ask it to explain important changes so you keep learning the codebase.
    - Context: **corrected Claude more than twice on the same problem** → start a fresh session with a better prompt. Use `/compact` only when keeping the conversation is worth more than starting fresh. `/btw` for a quick side question, `/voice` to dictate long prompts, `!` for a direct shell command, `/loop` only for bounded repetitive work. Remote Control or teleport to continue a session on another device.
    - Tests: **don't let Claude write superficial tests** that only confirm its own implementation; for important features write tests first and check they test the requirement. Run the relevant tests, type-checker and linter after a change, not the whole suite for a trivial one. Ask it to report which checks passed, failed or were not run.
    - Review: use a fresh session or independent agent (Codex, CodeRabbit, Greptile) and review the diff against the spec: bugs, edge cases, security, maintainability, UX, missing docs. Run Git hooks (formatter, linter, type-check, tests) before each commit; no merge without human review and passing CI.
    - Skills: **try a workflow by hand several times before turning it into a skill**, start with a few relevant skills, update a skill when you see a repeated mistake, and use subagents sparingly (more usage and coordination).
    - Backend security: **review database access policies by hand** and test whether a user can reach another user's data; for Supabase, check Row Level Security for privilege escalation and usage-limit bypasses. Use security skills as help but verify what they find. Cost: guard against accidental loops and runaway requests, and choose services for pricing, security and budget controls, not convenience.
    - Environment: **WSL and/or containers** for a reproducible setup, consistent runtime and tool versions, and an easy new-project start. Use the standard Claude Code terminal flow; consider cmux or T3 Code only if they help, and don't install tools just because they're popular.
    - Product and docs: **make errors actionable** (say what happened and offer an alternative on the error screen), design loading, validation and failure states, not just the happy path; define measurable outcomes. Update docs as part of the feature, encode quality standards in tests, linters and formatters, and ask Claude to explain the codebase, draw diagrams and quiz you.
    - Learning: study well-built open-source projects, ask Claude what is worth adapting, copy patterns not whole architectures, and learn the fundamentals so you can judge AI output and recover when it gets stuck.
- ▸ sources
  - a repo with all the tools/best practices of claude code: [https://github.com/shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
  - lytbox web design text tuts: [https://lytboxacademy.com/blog/](https://lytboxacademy.com/blog/)
  - r/ClaudeCode (subreddit): [https://www.reddit.com/r/ClaudeCode/](https://www.reddit.com/r/ClaudeCode/) — Claude Code users sharing setups, workflows, tools and war stories. Good for spotting new tools and real-world problems; posts are opinions and anecdotes, so check claims against 📚 Docs before they change the guide. Reddit can't be reached from the cloud environment: paste a post's text into the session to file it.
  - Claude Code Quest (learn Claude Code by doing): [https://github.com/wesammustafa/Claude-Code-Quest](https://github.com/wesammustafa/Claude-Code-Quest) — a free, hands-on course: a browser app checks each step you do in Claude Code (Beginner, Intermediate, Advanced; no AI inside). Fits the Teaching path: Beginner with L1–L2, Intermediate with L15, Advanced with L16. Needs a Claude subscription, Node.js and git. Licence: PolyForm Noncommercial. Community guide, not by Anthropic. README read 2026-12-04.
  - Made by Chip (yt channel #20): [https://madebychip.com/](https://madebychip.com/) — Chip Dong Lim's site. Useful for us: the free Paper worksheet and workbook from his "AI websites look the same" talk ([madebychip.com/ai-ui](https://madebychip.com/ai-ui): set-up steps, prompts, checklists) and the My News Brief before/after ([madebychip.com/mynewsbrief](https://madebychip.com/mynewsbrief)). The workbook is summarised under text → guides ("Ship consistent UIs with AI") and its prompts are in toggle 17. Article summaries are under text → guides.
  - OrcDev (yt channel #4): [https://orcdev.com](https://orcdev.com/). Free newsletter ("the exact tricks, workflows, and tools I use to ship real products") plus 27 projects, most open source on [GitHub](https://github.com/TheOrcDev). Useful for us:
    - UI and design: shadscan ([shadscan.com](http://shadscan.com/) per his video, not opened here; React only; see toggle 8; deterministic UI audits for shadcn apps: accessibility, state and composition regressions, in the terminal and CI) · [Just Fucking Use shadcn](https://justfuckinguseshadcn.com/) (blunt guide to owning accessible, themeable UI code) · [8bitcn/ui](https://8bitcn.com/) (retro 8-bit components on shadcn/ui, copy-paste)
    - Starters (Next.js + shadcn): [Better Auth Starter](https://github.com/TheOrcDev/better-auth-starter) · [Orcish Dashboard](https://github.com/TheOrcDev/orcish-dashboard) · [Orcish Admin](https://github.com/TheOrcDev/orcish-admin) · [Orcish Fullstack Admin](https://github.com/TheOrcDev/orcish-fullstack-admin) (Drizzle + tRPC)
    - Other tools: [Copybook](https://www.copybook.dev/) (tests the code snippets and agent prompts in your docs so what users copy keeps working) · [Orcanva](https://orcanva.app/) (free open-source Canva alternative for thumbnails and social images; designs made without logging in are public, and its "remove AI metadata" option is not for client work: AI images stay disclosed, toggle 13) · [Videorc](https://videorc.com/) (open-source screen recorder and streaming studio) · [RepoStars](https://repostars.dev/) (GitHub star charts)
  - Startup Club founder guides: [https://www.startupclub.community/founder-guides](https://www.startupclub.community/founder-guides) — practical guides for solo founders building with AI, by topic: find a founder community, choose AI app-building tools (compare AI app builders, the solo-founder tool stack), launch and find your first customers, set a price and take payment, get feedback. Useful as a checklist next to toggles 3 (idea validation) and 19 (marketing). Startup Club is a paid founder community and many guides compare it with others, so read those as vendor content. Index page read 2026-12-18; eight guides read 2026-12-24, four of them filed under guides above.
  - Fundamentals to learn alongside the agents (bigboxSWE's picks for 2027; pick one or two, not all; links from the video description, not opened): security: [pwn.college](https://pwn.college/) · reliability: [Google SRE books](https://sre.google/books/) · architecture: [Architecture of Open Source Applications](https://aosabook.org/en/) · AI basics: [Hugging Face agents course](https://huggingface.co/learn/agents-course/unit0/introduction)
  - awesome-selfhosted (free self-hostable alternatives to paid apps, by category): [https://github.com/awesome-selfhosted/awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) · for MCP servers: [https://github.com/punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) (check any server before installing)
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
    - **The starting prompt:** moved to [`03-client-os-starting-prompt.md`](03-client-os-starting-prompt.md). Paste it into Claude Code in an empty repo at the start of Project 2; it asks for an MVP proposal first and builds nothing until you agree.
  - ▸ AI team and their roles (inspired by Dave Foy's team page)
    **What the page shows** ([Meet the team](https://www.davefoy.com/team/); it also advertises Dave Foy's course):
    - One human, who sets direction and makes the calls, and seven named AI agents: chief of staff, customer support, sharing editor, copywriter, video planner, video editor, web developer.
    - The chief of staff holds the strategy and the current eight-week plan, turns ideas into next actions and passes requirements to the others. It runs from a "Business OS" folder that any AI tool can be pointed at.
    - Support checks the inbox twice each weekday, drafts replies for approval and never sends. When it writes to customers it says it is an AI.
    - The sharing editor saves small wins and failed experiments as cards each weekday and drafts a post only when one is picked. The human posts.
    - The copywriter reads a voice guide and writing examples, and also edits other agents' drafts. The video editor writes preferences into its own role file.
    - The web developer works in Claude Code (Astro, design tokens) on a staging site. The human pushes changes live.
    - Tools named: Claude Code, Codex (scheduled runs), ChatGPT, Basecamp, Borumi. No results or costs are given.

    **Our adaptation (not from the page, not tested)**: a one-person web agency that builds client sites and web apps with Claude Code.

    > ⚠️ Define each role by its task, inputs, checklist and tool limits, not by a personality. Toggle 7: "Subagents for tasks, not roles"; role-play agents performed worse. Agent teams cost about 7× the tokens (toggle 14). So these are mostly skills and a few subagents, not a team that chats.

    **The human is you.** Only you: approve plans and designs, talk to the client, send anything, handle money (quotes, invoices, spending) and publish or deploy to the live site. (Toggle 9 lets AI merge after its full gate. Where merging to `main` puts the site live, you say yes before the merge.)

    | Role | Job and checklist | Gets → hands over | Model or tool | Existing skill |
    | --- | --- | --- | --- | --- |
    | Planner | Turn a request into next actions; list what we're NOT doing and how to verify | notes, roadmap → `PLAN.md` | main session, strongest model; writes docs only | `/fstack-nail`, `/fstack-plan` |
    | Builder | Build one approved step; test desktop and mobile | approved plan → branch and preview link | main session; no live deploy | `/fstack-build`, `tdd`, `/fstack-design` |
    | Checker | Compare the result with the request; test forms, permissions, mobile; report, don't fix | request, diff, preview → list of findings | fresh Sonnet subagent; no edit tools | `/fstack-check` |
    | Inbox drafter | Sort client mail; draft replies; flag money, deadlines and complaints | inbox, client notes → drafts and a short summary | subagent with mail connector: read and draft only, no send | none |
    | Copy drafter | Draft site copy from client facts only; mark unknowns; no invented proof | brief, voice notes → draft text | strongest model; writes drafts only | [human-speak](02-ai-tools.md) for the last pass (install first) |
    | Win collector | Note reusable lessons; draft a post only when you pick one; no client names without OK | session and commit notes → idea list | Sonnet; writes one notes file | none |

    This is the supervised setup. For hands-off build and merge, follow toggle 9: your main session orchestrates and never builds, and workers build.

    Left out: the two video roles. Add them only if video brings you clients.

    **Start with three:** Builder (your normal session), Checker, then Inbox drafter. Add a role only when you have typed the same instructions two or three times.
    1. Run the next real job with Builder + Checker.
    2. Save the checker as a subagent with its checklist and read-only tools.
    3. Add the inbox drafter, and read every draft before you send it yourself.

    Prompt ([fstack](https://flaviocopes.com/fstack/) must be installed):
    ```
    /fstack-plan Set up two helpers for my one-person web agency: a checker subagent (read-only; compares the result with my request, tests forms, permissions and mobile; reports, never fixes) and an inbox drafter (reads and drafts only; never sends; flags money, deadlines and complaints). For each, define the task, inputs, checklist, output and tool limits, with no personality. Say how we'll check that the limits really hold.
    ```
- ▸ 📚 docs (official sources; they outrank YouTube)
    - ▸ source database
    [📚 Docs: `guide/sources.md`](../sources.md)
