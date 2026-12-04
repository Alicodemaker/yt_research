# AGENTS.md

This is the only rules file for this repo. `CLAUDE.md` points here, and rules must not be added anywhere else.

## Project brief

- **App:** `yt-research`, an Agent Skill that lets Claude Code and Cowork look up YouTube channels and videos and return JSON.
- **For:** one person doing research, mostly from a Claude Code cloud session started on an Android phone, with a Windows PC as fallback.
- **Main problem:** getting channel video lists, video metadata and plain-text transcripts into Claude without manual copying.
- **Version 1 must:** provide `channel_videos.py` (latest / popular videos) and `video_info.py` (metadata, chapters, transcript). Cloud backend first (YouTube Data API + Supadata), local backend as fallback (yt-dlp + youtube-transcript-api). Clear JSON errors.
- **Version 1 must NOT:** see "What we're NOT doing" in `docs/plans/2026-11-yt-research-skill.md`.
- **Budget:** 0 kr/month at up to 50 videos a month (free tiers only).
- **Data:** nothing is stored. Keys come from environment variables.

## General rules

- **YouTube questions: intended sources first.** For anything about YouTube channels or videos, use the `yt-research` skill (`yt-research/SKILL.md`) first. Its scripts use the YouTube Data API (`YT_API_KEY`) and Supadata transcripts (`SUPADATA_API_KEY`), with yt-dlp and youtube-transcript-api as fallback. Use other sources (web search, news, summary sites) only for what the skill can't provide, or after it fails with an error it can't recover from. When you do, say which facts came from them. For what a video says, its transcript beats any article or summary.

- **Layout.** The skill lives in `yt-research/` (`SKILL.md` + `scripts/`). Tests live in `tests/`. The `yt-research/` folder must stay self-contained so it can be zipped and uploaded as a skill.
- **Python 3.10+, standard library first.** The cloud backend uses only the standard library (`urllib`). `yt-dlp` and `youtube-transcript-api` are imported lazily, only by the local backend, so a missing package becomes a `MISSING_DEPENDENCY` error, not a crash.
- **Self-installing scripts.** Each script lists its dependencies at the top of the file, so `uv run` installs them with no setup. `pip install -U yt-dlp youtube-transcript-api` is the documented fallback.
- **JSON only on stdout.** Success prints JSON and exits 0. Failure prints `{"error": {"code", "message", "hint"}}` and exits 1. Never print a traceback.
- **Stay inside the free tiers.** Never call the YouTube `search` endpoint (100 units).
- **Existing captions only.** Supadata must only fetch a video's existing captions (`mode=native`), never AI-generate a transcript. This applies to every route: these scripts, a Supadata connector or direct API calls. Don't use or offer `--ai-transcript` or Supadata's `auto` / `generate` modes unless the user explicitly asks for an AI-generated transcript.
- **Notion: new videos go to the 🎬 YT videos database.** When adding YouTube videos for the user's "Build with AI" Notion page, add one row per video to the `🎬 YT videos` database on that page. First check that its Link isn't already there. Set Name, Link (always `https://www.youtube.com/watch?v=<ID>`) and Status: `New` with the transcript in a code block in the page body, or `No transcript` for a title-only video, with an empty body (`yt_notion.py` fills it in when the user copies the video with the extension). Never add videos to the page's old toggles.
- **🎬 YT videos database.** `yt_notion.py` (run on the user's PC) files videos copied with the "Copy YouTube Transcript" Chrome extension into the `🎬 YT videos` database on the "Build with AI" page, with Status `New`. Filing them means reading the transcript for the guide, logging it in the guide changelog and setting Status to `Filed`. A video you read but don't add to the guide gets Status `On hold` with the reason in its `Note` column, so `New` always means "not read yet". A video with nothing worth keeping (off-topic, added by mistake) gets Status `Remove` with the reason in `Note`. Never delete 🎬 YT videos rows yourself: the user deletes `Remove` rows. Never copy their text into the page's toggles: that re-sends every transcript and is what this database avoids. Whenever you send `yt_notion.py`, say to save it on the Desktop and double-click it to start, and also give the command, in its own code block: `python "%USERPROFILE%\Desktop\yt_notion.py"`.
- **Batch script (fallback).** `yt_batch.py` fetches many transcripts at once on the user's PC. Make one only when the user asks. Its list builder, `tools/update_yt_batch.py`, still reads the old ⏳ toggle, so first change it to read the database's `No transcript` rows. When you send `yt_batch.py`, also give the command in its own code block: `python "%USERPROFILE%\Desktop\yt_batch.py"`.
- **Build with AI scope.** The guide covers building websites and web apps with AI and web design itself. A video or article about one tool (Framer, Webflow, WordPress, Elementor) still belongs when its technique carries over (for example shaders for a wow factor): file the technique, not the tool.
- **Articles under "text".** Each article toggle under text → guides gets a bullet summary with no intro line that maps each situation to what the article says to do (the email-provider article is the model). Only what the article says. Note a dead link instead of guessing its content.
- **Where the guide is updated.** New videos, articles and channels are filed in this repo's Claude Code sessions (transcript tools, these rules). In the claude.ai Connectric project, "continue" only catches up: read the changelog rows since the last session, apply what changes Connectric, and list rows whose Lessons affected include a done lesson.
- **Local copies first: `docs/guide.md` and `inbox/`.** The Notion sync Action (`.github/workflows/notion-sync.yml`, nightly and on demand) saves the "Build with AI" page as `docs/guide.md` and every `New` video as `inbox/<id>.txt` (title, link, Notion page, transcript). For filing and any other guide work, `git pull` and read and search these files instead of fetching through the Notion MCP; Sonnet workers get the file paths in their brief. Freshness check: `gh api "repos/Alicodemaker/yt_research/actions/workflows/notion-sync.yml/runs?per_page=1" --jq '.workflow_runs[0] | .status, .conclusion, .created_at'` gives the last sync. (The "last edited" time in the first line of `docs/guide.md` is not reliable: Notion doesn't update it for edits inside toggles.) If the last successful run is older than the user's latest Notion edits, or more than a day old, or `inbox/` doesn't match the `New` rows, ask the user to run Actions → Notion sync → Run workflow in the GitHub app (or trigger it with `gh api -X POST repos/Alicodemaker/yt_research/actions/workflows/notion-sync.yml/dispatches -f ref=main` when they agree), wait for it to finish, then pull. Edits still go to Notion through the MCP (the copies are read-only).
- **Filing a batch of videos** ("file the New videos"). List every 🎬 YT videos row with Status `New`, group them by topic, and read each transcript in full (for very long ones, read the first two thirds and search the rest for key topics). Save one copy of the "Build with AI" page to a scratchpad file and search it instead of re-fetching. After each video, append to a scratchpad notes file: id, title, verdict (file in toggle N, or skip with the reason), the new points, and any conflict with the guide or 📚 Docs. Only new, better or outdated points change the guide: the smallest edit in the right toggle, plus the video in that toggle's Learn more list. Creator disagreements go into toggle 16. Leave out claims you can't check, and name them in the changelog row. Then add one changelog row, and set every video to `Filed` (Note: what changed where), `On hold` (Note: why not) or `Remove` (Note: why), so no `New` rows remain. Give a one-line update after each topic. End with a summary: how many were Filed and how many are On hold; every contradiction listed one by one (what the video says, what the guide or Docs say, what you decided); every On hold video with its link and reason; and anything that needs the user's decision.
- **Tools with a skill file go under AI Skills too.** When a tool added to the guide's AI tools or AI Plugins lists ships a `SKILL.md` (check the repo), also add a short line under AI Skills with the skill's path, pointing to the full entry.
- **Hand content work to Sonnet workers.** For filing videos, re-reading On hold rows, reviewing articles or channels, or any similar batch task, don't do the reading or the Notion edits in the main session. Start subagents with the Agent tool: `subagent_type: general-purpose`, `model: sonnet` (Sonnet 5.5), `effort: medium`. Give each worker about 15 videos (fewer when transcripts are long: a 1-hour+ video counts as 3). Run workers in parallel and give them all the same written brief (the filing rules above, where to save notes, what to return). The main session only lists the rows, splits the batches, starts the workers, checks their results, asks the user what only the user can decide, and reports back. A one-off question about a single video can stay in the main session.
- **📚 Docs database outranks YouTube.** The `📚 Docs` database on the "Build with AI" page holds the official sources behind the guide: one row per source, with Status and Last checked. When a guide rule taken from a video conflicts with a Docs row, the Docs row wins. A row last checked more than 90 days ago is due for a recheck: re-read the official page, then update its rules, Last checked and Status. Guide section 18 (the pre-launch checklist) links to these rows.
- **Secrets.** Never commit API keys. They come from `YT_API_KEY`, `SUPADATA_API_KEY` and optionally `YT_PROXY`.
- **Tests run offline.** `pytest` uses saved sample responses and never touches the network.
- **Small commits.** Make one logical change per commit, with a plain one-line message. Push often.
- **Keep it simple.** Add no dependency, abstraction or feature that the current plan doesn't need. When in doubt, leave it out.
- **Watch pull requests.** After opening a pull request, follow it through: fix failing CI (`.github/workflows/ci.yml` runs `pytest` on every pull request) and address review comments, and push until CI is green.

## Skill map

The fstack loop is the backbone. Other skills plug in only at the points below. Never use two skills for the same job. If a skill mentions a skill that isn't on this map (for example, a skill mentions `code-review`), use the mapped skill for that job instead (`fstack-check` for review, `fstack-simplify` for cleanup).

| When | Use |
|---|---|
| Each feature | `fstack-nail` (only if the request is unclear) → `fstack-plan` → `fstack-build` → `fstack-check` → `fstack-push` |
| Inside `fstack-build`, for logic that must be correct (parsing, sorting, language selection, error mapping) | `tdd` |
| Writing or changing code that calls Claude or another AI model | `claude-api` (built into Claude Code), loaded before touching that code |
| Bug found by `fstack-check` or testing, with a cause that isn't obvious | `diagnosing-bugs` |
| Trying an idea | `prototype` on a separate throwaway branch (`prototype/<name>`). Never merge it. If it works, plan it properly with `fstack-plan` |
| Understanding the code | `zoom-out` (read-only, changes nothing) |
| Cleaning up | `fstack-simplify` first. Use `improve-codebase-architecture` only when asked, or when simplify isn't enough. Its changes go through `fstack-plan` before any code changes |
| Ending a session | When a session is long or the user says they're stopping, run `handoff` |
| Starting a session | Read the latest handoff in `docs/handoffs/` if one exists |

Helper skills: `grilling`, `domain-modeling` and `codebase-design` are installed only because `grill-with-docs`, `tdd` and `improve-codebase-architecture` load them. Don't invoke them on their own.

### Project overrides for skills

- **handoff:** cloud sessions are thrown away when they end, so save handoffs to `docs/handoffs/YYYY-MM-DD-HHMM.md` in the repo, not the OS temp folder, and commit and push them.
- **prototype:** there is no issue tracker. Record the prototype branch name and the verdict in `PLAN.md` or a commit message.
- **Locally edited skills:** the skills in `skills-lock.json` have project sections added (When to use, Output template, and sometimes a Worked example) plus small fixes. Don't reinstall or update them from upstream without re-applying these changes.
- **Asking questions:** when a skill asks the user something, ask and wait. Never answer for the user.
