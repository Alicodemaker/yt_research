# PLAN: Move the "Build with AI" guide from Notion to this repo

## What we're doing

The guide, the 🎬 YT videos database and the 📚 Docs database move out of Notion into plain Markdown files in this repo, so sessions read and edit one small file at a time instead of fetching a ~110k-token page through the Notion MCP. You keep the Chrome extension: `yt_notion.py` becomes `yt_inbox.py`, which saves each copied video straight to the repo through the GitHub API (no git needed on the PC). After the move, Notion, the MCP and the nightly sync are no longer used. (The finished sync plan is in `docs/plans/2026-12-notion-sync.md`.)

## Steps

1. ✅ One-time export: `tools/notion_export_all.py` saves (deleted after use) **every** 🎬 YT videos row (not only New) as `videos/<id>.md` with front matter (`title`, `link`, `status`, `note`) and the transcript below it, and the 📚 Docs rows as one table in `guide/sources.md`. Run once through the sync Action, with a fresh `docs/guide.md`.
2. ✅ `tools/split_guide.py` (one-time, deleted after use): split `docs/guide.md` into one file per top-level toggle (`guide/00-changelog.md`, `guide/workflow/05-design-ui.md`, `guide/teaching/…`, `guide/projects/…`) plus a `guide/README.md` index. The test checks that no line is lost.
3. ✅ `yt_inbox.py` (replaces `yt_notion.py`) + tests: same clipboard flow and window, but writes `videos/<id>.md` with `status: New` through the GitHub contents API, using a `YT_GITHUB_TOKEN` env var (not `GITHUB_TOKEN`, which other tools such as `gh` also read) (fine-grained token: this repo only, Contents read/write). It skips videos already in the repo. Standard library only.
4. ✅ Remove the Notion parts: `.github/workflows/notion-sync.yml`, `tools/notion_api.py`, `tools/guide_snapshot.py`, `tools/yt_export.py`, `yt_notion.py`, their tests, `docs/guide.md`, `inbox/` and the Notion permissions in `.claude/settings.json`.
5. ✅ Rewrite the Notion rules in `AGENTS.md` for files: filing = edit `status`/`note` in the video file + a row in `guide/00-changelog.md`; `Remove` files are deleted in the same commit (git keeps them); Sonnet workers get file paths. Update README (setup for the GitHub token, how to read the guide in the GitHub app).
6. ✅ Freeze Notion: one last MCP edit puts a "Moved to GitHub, read-only" note at the top of the "Build with AI" page. You point the Connectric claude.ai project at this repo (I'll give the steps).

## What we're NOT doing

- No Obsidian, website, GitHub Pages or other viewer: you read files in the GitHub app.
- No change to the Chrome extension, and no automatic transcript fetching for intake.
- No rewrite of the guide's content while splitting it: the text moves as it is.
- No fix of `tools/update_yt_batch.py` / `yt_batch.py` (only when you ask for a batch script).
- No deletion of the Notion page or its databases (you can do that later).

## How we'll know it works

1. `pytest` passes offline.
2. On your PC: double-click `yt_inbox.py`, copy a video with the extension, and `videos/<id>.md` with `status: New` shows up in the GitHub app within a few seconds. Copying it again doesn't make a duplicate.
3. In a fresh session, "file the New videos" finishes with no Notion calls, edits only small files, and leaves no `status: New` behind.
