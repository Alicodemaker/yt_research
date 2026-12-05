# Text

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
    - ▸ source database
    [📚 Docs: `guide/sources.md`](../sources.md)
