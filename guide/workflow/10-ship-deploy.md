# 🚀 **10 · Ship & deploy**

> 🎯 **Goal:** merging is boring and safe. Push → checks → deploy happens automatically.
- **Git:** a private GitHub repo from day one. Before the first push, create `.gitignore` (`.env*`, `.dev.vars`, `node_modules/`, `dist/`, `.astro/`, `*.log`: logs can contain keys) and prove it with `git check-ignore -v .env .dev.vars`. Protect main (only merges through PRs); on the Free plan branch protection doesn't work on private repos, so until you upgrade the habit is the rule. Turn on "Automatically delete head branches" and Dependabot alerts. Small commits and small PRs.
- **Flow:** worktree branch → PR → Greptile → merge → auto-deploy (Vercel or Cloudflare). SaaS gets a staging environment too.
- **Deploy a hello-world page first.** Before any feature, push a one-line page through the whole path (git → GitHub → host). You learn early whether your stack fits the host (agents like SQLite, which doesn't deploy to Vercel or Netlify, so name the host in the first prompt) and you get the live domain that sign-in setup and legal pages need. Per the video, Google's sign-in consent screen can't be published without a privacy-policy URL (Leon van Zyl).
- **Checks in layers:** fast checks on commit (format, lint) → full tests on push → GitHub Actions as the final gate. Turn on Dependabot and CodeQL.
- **First GitHub Actions workflow by prompt:** ask the agent "add a GitHub Actions workflow that installs dependencies (`npm ci`), lints and builds every pull request targeting main; show me how to fail lint, then fix it in the same PR". The first run goes red on purpose, the fix turns it green, and every later PR gets the same checks. Start with this one general workflow and add specific ones later (one creator runs 16–17 on production, some taking 30 minutes). The video doesn't cover branch protection; to make a red check block merging you also need a rule requiring it.
- **Secrets:** environment variables per environment (local, staging, production). `.env` is never committed; commit a `.env.example` with placeholders.
- **Let Claude do the ops:** ask *"can you do all this for me?"* — it can set env vars, create the database, configure DNS and click through dashboards with Claude in Chrome. You handle logins, payments, legal and tax steps.
- **Ask for a deployment sheet:** what was set up, where, and what it costs per month.
- **Budget alerts and hard spending caps on day one**, for hosting, AI APIs and email. Set a spend limit on every AI provider API key. When a host reports an incident, rotate all keys stored there (Railway, 21 Oct 2026: environment variables were decrypted and the attacker searched for AI provider keys).
- **Hosting cheat sheet:** static and client sites → Cloudflare Workers with static assets (Cloudflare now recommends Workers over Pages for new projects) · apps → Vercel (Pro for anything commercial) · always-on servers, bots, workers → Railway.
- After merge: delete the worktree, then the branch (and the merged branch on GitHub). After a squash merge `git branch -d` refuses, so `git branch -D` is expected once the PR shows merged. Your local `main` is still old: switch to it and `git pull origin main`. Force pushes are blocked by your hook, so update a pushed branch with `git merge origin/main`, not rebase. A worktree with untracked files: check `git status --porcelain --ignored` first, then `git worktree remove --force`.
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
