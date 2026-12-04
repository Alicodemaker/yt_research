# PLAN: Notion sync (guide snapshot + New-video export)

## What we're doing

Two standard-library scripts, run by a GitHub Action every night and from a "Run workflow" button, copy Notion content into the repo so sessions and Sonnet workers read local files instead of fetching through the Notion MCP (one fetch of the guide was ~381k characters). `tools/guide_snapshot.py` saves the "Build with AI" page as clean Markdown in `docs/guide.md`; `tools/yt_export.py` saves every 🎬 YT videos row with Status `New` as `inbox/<video id>.txt`. The Action commits only those files. (The finished yt-research skill plan moved to `docs/plans/2026-11-yt-research-skill.md`.)

## Steps

1. ✅ Archive the old plan to `docs/plans/` and point AGENTS.md and README.md at it.
2. ✅ `tools/notion_api.py`: the shared Notion helper (token from `NOTION_TOKEN`, paging through block children and database queries, retry on 429). Clear one-line error on a bad token or a page not shared with the integration.
3. ✅ `tools/guide_snapshot.py` + tests: walk the page's blocks recursively and write Markdown (headings, lists, to-dos, toggles as indented lists, callouts, quotes, code, tables, links, bold/italic/code). Child databases and unknown blocks become a one-line placeholder. The first line records when the page was last edited in Notion (not the run time, so an unchanged page makes no commit).
4. ✅ `tools/yt_export.py` + tests: query rows with Status `New`; for each, write title, link and the transcript (the page's code blocks) to `inbox/<id>.txt`; delete inbox files for rows that are no longer `New`, so `inbox/` always mirrors New.
5. ✅ `.github/workflows/notion-sync.yml`: nightly (about 03:00 Copenhagen) + `workflow_dispatch`; runs both scripts with the `NOTION_TOKEN` secret and commits `docs/guide.md` and `inbox/` to main only if they changed.
6. ✅ AGENTS.md: the filing rule and the Sonnet-worker brief read `docs/guide.md` and `inbox/` first (check the snapshot date; if older than a day, ask the user to tap Run workflow). README: the one-time setup (add the secret, share the page with the integration).

## What we're NOT doing

- No channel watcher (#3), no Remove-row cleanup, no Docs-due list.
- No writing back to Notion: both scripts only read.
- No snapshot of the 📚 Docs or 🎬 YT videos database rows inside `docs/guide.md` (placeholders only); no images or attachments downloaded.
- No exports of Filed, On hold or Remove videos.
- No PC version; the scripts can run locally, but there's no double-click wrapper.

## How we'll know it works

1. `pytest` passes offline with saved sample Notion responses for both scripts.
2. After you add the `NOTION_TOKEN` secret, tapping Actions → Notion sync → Run workflow in the GitHub app produces a commit with `docs/guide.md` (readable, the toggles all there) and one `inbox/` file per New video.
3. Running it again with nothing changed in Notion makes no new commit.
