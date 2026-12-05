# 🚀 **10 · Ship & deploy**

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
- After merge: delete the worktree, then the branch. After a squash merge `git branch -d` refuses (the commits differ), so `git branch -D` is expected once the PR shows merged. Force pushes are blocked by your hook, so update a pushed branch with `git merge origin/main`, not rebase. After merging on GitHub your local `main` is still the old version: switch to it and `git pull origin main` (or ask the agent). Delete merged branches on GitHub too; agents leave dozens of dead branches and PRs behind. A worktree with untracked files: check `git status --porcelain --ignored` first, then `git worktree remove --force`.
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
  - [How To Use GitHub Pull Requests For Beginners](https://www.youtube.com/watch?v=Dt8ghM0SR9U) — Corbin Brown: PR basics, pull main after merge, delete branch
