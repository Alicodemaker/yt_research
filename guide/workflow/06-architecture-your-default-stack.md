# 🏗️ **6 · Architecture & your default stack**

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
