# Guide slim-down proposal (2026-12-05)

Fresh read-only audit of `guide/` (517k chars) by 3 Sonnet workers. Replaces the stale Notion-era proposal on branch `ccr-75734cbb-gp3doj`. **Nothing in `guide/` has been edited.** Savings are the workers' estimates (about ±20%).

| Slice | Files | Now | After | Saved |
|---|---|---|---|---|
| 1 | changelog, README, workflow 00–08 | 199k | ~142k | ~57k (excl. Learn-more move, Hallmark merge) |
| 2 | workflow 09–18, teaching, projects, channels, AI tools | 168k | ~137k | ~31k |
| 3 | resources/01-text.md, sources.md | 150k | ~115k | ~35k (about 15k is moved, not deleted) |

## Decisions for the user
1. Changelog: move rows dated 2026-11-30 and older (~36.7k) to `guide/changelog-archive.md`, and cap the rest at ~300 chars? (recommended)
2. "Learn more" video lists (28.9k in toggles 1–8): keep as they are. 358 of 534 Filed videos have an empty `note`, so the lists are the only video→toggle link.
3. `teaching/08-learning-log.md` rows 5–14 (~3.5k): archive? It is the user's personal history.
4. "Top 10" blocks in toggles 13 and 18: is it a required convention? (~2.3k)
5. Move the Client OS starting prompt (12.2k) out of `01-text.md` into its own file?
6. Separate fixes, no saving: `teaching/00` still says Notion; two files say "17 toggles" (guide has 0–18); `sources.md` line 42 vs 566 disagree about Cloudflare Web Analytics.

---

# Slice 1 report

# Slim-down audit, slice 1 (read-only; no guide file edited)

Files: guide/changelog.md, guide/README.md, guide/workflow/00 to 08 (incl. 05). Sizes from `wc -c`. Savings are measured from the line ranges named (sum of `wc -c` of those lines, minus a stated target size), not guessed. "~" = target size is my estimate of the rewrite.

| File | Now (chars) | After if all non-optional proposals applied |
|---|---|---|
| changelog.md | 54,647 | ~9,300 |
| README.md | 4,318 | ~3,870 |
| 00 whole workflow | 2,735 | 2,735 |
| 01 setup | 16,515 | ~14,270 |
| 02 memory | 13,421 | ~12,520 |
| 03 idea | 3,009 | 3,009 |
| 04 planning | 5,190 | ~4,890 |
| 05 design | 68,138 | ~62,000 |
| 06 architecture | 9,750 | ~8,400 |
| 07 building | 7,787 | ~7,490 |
| 08 testing | 13,661 | ~13,160 |
| **Total** | **199,171** | **~141,700 (about -57,400, -29%)** |

Plus two optional items not counted above: Learn-more move (-28.9k, decision needed) and 05 Hallmark merge (-1.65k, needs a diff check).

## Findings that change the old (stale) proposal

1. Learn-more lists cannot just be cut. 358 of 534 `status: Filed` videos have `note: ""`, so the Learn-more list in each toggle is the ONLY trail from a video to the toggle it fed. AGENTS.md "Filing a batch" also requires the video to be added to the toggle's Learn more list. Learn-more sizes: 01 3,216; 02 2,145; 03 823; 04 1,154; 05 16,027; 06 1,419; 07 1,517; 08 2,582 (total 28,883). Only no-note or generic entries are safe to cut (see per-file items, about 0.9k in total).
2. Changelog catch-up: the latest dated row in guide/teaching/08-learning-log.md is 2026-11-30, so the last known Connectric session is 2026-11-30 or later. Rows dated 2026-11-30 and older (rows 36 to 118) are older than any known session and are safe to archive. Rows 2026-12-01 and newer (rows 7 to 35) must stay in the main file.
3. Top-list lines (toggles 1, 2, 5) are required by README "Top lists", so they stay and no proposal touches them.

## guide/changelog.md (54,647)

- [MOVE] Lines 36-118 (83 rows, dated 2026-11-30 and older, 36,732 chars; 49 of these rows say Lessons "None", 36 name lessons) to a new `guide/changelog-archive.md`, unchanged. Leave one pointer line under the table: "Rows up to 2026-11-30: changelog-archive.md". Saves ~36,550. Risk: catch-up in the Connectric project must read the archive if its last session is older than 2026-12-01 (cannot happen on current evidence, but state it in the pointer line). The Rule line, header and top-of-table order stay, so "newest row at the top" and the "list rows whose Lessons affected include a done lesson" step still work for every kept row. Needs the archive file to be inside `guide/` so Connectric can read it. AGENTS.md "Where the guide is updated" needs no change; add to the Rule line: "when you add a row, move rows older than 14 days to the archive".
- [SUMMARISE] Lines 7-35 (rows 2026-12-01 to 2026-12-05, 17,547 chars, longest 2,942 at line 13): cap each row's "What came in" cell at about 300 chars total per row (counts of Filed / On hold / deleted, topic, one clause). Drop video titles, 11-char IDs and worker names. Measured saving for rows 7-33 at a 300-char cap: 8,818. Risk: AGENTS.md says unchecked claims that were left out and the reason a video was deleted must be named in the changelog row. Keep those two clauses (one short phrase each) and drop only titles and IDs, which also live in `videos/<id>.md`. Medium risk if the cap is applied blindly, so apply it to the three biggest rows first (lines 7, 13 and 32 are over 1,300 chars each).
- Keep untouched: Rule line (lines 1-3) and table header.

## guide/README.md (4,318)

- [MERGE] "How this guide works" bullets Scope and Videos (the 2 bullets starting `**Scope:**` and `**Videos:**`, about 660 chars) repeat AGENTS.md "Build with AI scope" and "Videos: one file each". Shorten each to one line pointing to AGENTS.md. Saves ~450. Risk: the Connectric claude.ai project may read README but not AGENTS.md, so keep one clause each (the file-the-technique-not-the-tool idea; the status chain). Low value, low risk.
- Keep: the whole index, "Top lists", "Every guide edit gets a row", "Who does what" (this is the catch-up rule, must stay).

## guide/workflow/00 (2,735)

- No proposal. It is the front door and already short. Note for consistency, not size: step 7 says Greptile "aim for 5/5, 4/5 + your own review is OK", 08 Definition of done says "Greptile 4/5+"; same meaning, no edit needed.

## guide/workflow/01-setup-environment.md (16,515)

- [MERGE] Deny-rule bullets, lines 17, 18, 19, 20, 21 and 35 (3,910 chars): the same four points (deny is text match, hooks read the whole command, deny is checked before auto mode, a child process can still read .env, `CLAUDE.md` is only a request) recur in 17, 19, 20, 21 and 35. Merge into one "Permissions, deny rules, hooks" block of ~2,500 chars; keep the exit-code-2 bullet (line 18) as is. Saves ~1,400. Risk: low if every distinct fact stays (`.dev.vars`, `.env.example` readable, no curl allow rule, `/rewind` limit, sandbox scope, cloud-session facts, the 14% / 89% figures marked "not checked").
- [CUT] Creator/source tags with no unique fact: "(Claude Code safety video)" line 20, "(Lydia Hallie, Anthropic)" lines 21 and 35 (keep the "figures from the talk, not checked" note), "per Cole Medin's Nov 2026 video" line 31, "Even Boris ... reportedly doesn't use it" line 40. Saves ~250. Risk: source trail, but each is already in Learn more (lines 59, 66, 67).
- [MERGE] `/doctor` lines 32 and 36 (469 chars) into one bullet. Saves ~140.
- [SUMMARISE] Agent workspaces, line 13 (1,121 chars) to ~650: keep the "no best one" ranking, the one-plan advice, the permission and Tailscale caution and the Anthropic-terms warning; shorten the artifact-install sentence. Saves ~450. Risk: low.
- [CUT] Learn more entries with no unique note: line 51 "My NEW Claude Code Setup For Coding" (no note) and line 48 (generic, same video is in 08). About 230. The other 21 entries each carry a unique fact (30-day history, mods, docs links), keep.

Estimated total for file: ~2,240.

## guide/workflow/02-project-memory-context.md (13,421)

- [SUMMARISE] Line 20 "Across projects" (649 chars, optional, only for several client sites) to ~250. Saves ~400. Risk: low; the video stays in Learn more (line 65).
- [CUT] Duplicates: line 27 "Add a rule only when ... 2-3 times" (same as Top 5 #3), line 38 "Read other people's skills" (same as lines 30 and 53), pitfalls at lines 57 and 58 (same as lines 11/22 and 00 rule 1). Combined about 500. Risk: low.
- [CUT] Learn more lines 64 and 70 (no useful note), about 200.

Estimated total: ~900 (+200 optional).

## guide/workflow/03-idea-validation.md (3,009)

- No proposal. Every step is distinct and the file is small.

## guide/workflow/04-planning-specs.md (5,190)

- [SUMMARISE] Lines 17-19 (876 chars: how much to plan, OpenSpec, Spec Kit) to ~580: keep "write the what before the how", the 4 phases of each tool in one clause. Saves ~300. Risk: low.

## guide/workflow/05-design-ui.md (68,138)

Section sizes (chars): Top 20 rules 2,223; design-system loop (25-38) 6,515; shaders/wow-factor (39-63) 6,311; page anatomy 5,368; craft checklist 6,414; app screens 2,900; conversion 3,863; prompting tips incl. skills (141-166) 7,608; Inspiration library (167-240) 10,761; pitfalls + Learn more (241-346) 16,027.

- [CUT] Lines 195-213 (1,796): "Trends to use as inspiration (2024-25)", "Effect styles", "Designer habits". The section is labelled "ideas, not rules", dated, and decorative; none of it is referenced from the Top 20 or checklist. Saves ~1,796. Risk: loses a few CSS recipes (clay, metallic, mesh gradient). If wanted, move to `guide/resources/` instead of deleting (same guide saving for the toggle).
- [CUT] Generic entries in the Resource list (lines 214-240): Design Spells, Unsectioned, UX of AI, uiverse.io, Fontjoy/Font Trio, Shopify Burst, Endless Tools, Logoipsum, Excalidraw, Shark, Obsidian (826 chars measured by grep). Keep the ones with an agent angle (icons0 MCP, Shoogle, interior.dev, Remotion/remocn, UI SDK, shadcn Typeset). Saves ~800. Risk: low, these are "not tested" names.
- [CUT]+[SUMMARISE] Micro-interactions, lines 168-176 (nine animation recipes, 1,134 chars) cut, keep the two CSS-replaces-JS lines 177-178; "A sidebar done well" and "Desktop-app patterns" (lines 180-194, 1,855 chars) to ~700. Total saves ~2,300. Risk: low to medium, they are design ideas from one Figma tutorial and one macOS app video; the principles are already in the craft checklist (shared edges, undo, one thing unique).
- [SUMMARISE] Paper shader per-effect settings, lines 43-50 (1,868 chars; Liquid Metal, Gem Smoke, Smoke Ring, Fluted Glass, Halftone, shader-in-shape, ASCII) to ~600: keep the workflow, "always your call" and "export is the shader logic only" (lines 51-52). AGENTS.md scope says file the technique, not the tool, and these are slider values for one tool. Saves ~1,250. Risk: loses tuned values for one product.
- [MERGE] Hallmark in full + One-run test of four design skills, lines 164-165 (2,065 chars) vs the `Hallmark` entry in guide/resources/02-ai-tools.md (1 hit; I did not read it). If the AI tools entry already holds the facts, keep a 400-char lesson here (name it in the first request, strongest on landing pages, check invented numbers) and a pointer. Saves ~1,650. Conditional: needs a diff of the two entries first, so not counted in the totals above.
- [SUMMARISE] Line 27 (design system from a screenshot, 1,625 chars: Path A / Path B and Paper Snapshot limits) could lose ~500 of tool-specific detail. Low confidence, not counted.
- Not recommended: cutting the Top 20 (README requires top lists) or the craft checklist even though ~12 of its items restate Top 20 rules; the checklist carries the numbers (4/8 px, 44 px, easing curves) that the Top 20 omits.
- Learn more (lines 241-346, 16,027 chars, 104 entries, 3 without a note): see optional item below.

Counted total for 05: ~6,150 (1,796 + 800 + 2,300 + 1,250).

## guide/workflow/06-architecture-your-default-stack.md (9,750)

- [SUMMARISE] "Svelte notes", lines 13-20 (2,287 chars): keep the decision (line 14, Next.js stays default; websites stay Astro). Cut line 17 "AI and Svelte" (403; the plugin and skills are already in AI tools, `svelte-code-writer` appears there once), line 20 "When not to use it" (199; says the video gave no reasons), the unchecked "130,000 lines" claim in line 15 (~140), trim shadcn-svelte line 18 by ~400. Saves ~1,150. Risk: low; the decision is a Connectric choice, keep it.
- [CUT] Lines 25 and 28 (212 chars): "A leaked key works perfectly" (also in toggle 8, line 10) and "Login, permissions, rate limits and paid-plan checks happen on the server" (already 00 rule 9 and lines 26-27). Saves ~210.
- No change to the stack table, or to lines 10-12 (they carry the why).

Estimated total: ~1,360.

## guide/workflow/07-building-with-agents.md (7,787)

- [CUT] Line 44 "Two agents in the same folder/branch" and line 49 parallel dev-server ports restate rule 6 (one agent per worktree) and line 46 (shared ports). Saves ~200. Line 43 (206, scratchpad script) is a project-specific pitfall; keep.
- Learn more: lines 54 and 56 have vague notes; cutting them saves ~250 but costs the video trail. Not counted.

Estimated total: ~200 (+100 optional).

## guide/workflow/08-testing-verification.md (13,661)

- [CUT] Line 46 "Reproduce before you fix" (restates Bugs steps 1-5, lines 16-20 and the first prompt), line 40 "Full-app QA" (restates the third prompt-to-copy and line 39), and merge line 12 into line 6. Saves ~450 (measured 389 for lines 46+47, 750 for 40+39+47+46+12; I would cut only 46, 40 and the repeated half of 12).
- Do not cut the Definition of done checklist (lines 49-56): duplicates "Every task" but it is the copyable gate that 00 and AGENTS rely on.

Estimated total: ~500.

## Optional, needs a decision

- [MOVE] Learn-more lists out of the toggle files into each video's own front matter (`note: "toggle 5: what it gave"`), then delete the lists (28,883 chars across 01-08, of which 16,027 in 05). Nothing is lost only if a script first writes the toggle number and the "what it gave" phrase into the 358 empty `note` fields, and AGENTS.md "Filing a batch" is changed from "plus the video in that toggle's Learn more list" to "put the toggle in the video's note". That is a rule change in AGENTS.md and a bulk edit of `videos/`, outside this slice. Biggest single saving after the changelog; the user decides.

## Top order by saving

1. changelog [MOVE] rows 36-118 to archive: ~36,550
2. optional Learn-more move: up to ~28,900 (decision, touches AGENTS.md and videos/)
3. changelog [SUMMARISE] rows 7-35: ~8,800
4. 05 inspiration, shader and sidebar/desktop cuts: ~6,150
5. 01 deny-rule merge + trims: ~2,240; then 06 Svelte/rules ~1,360

---

# Slice 2 report

# Slim-down audit, slice 2 (read-only, no guide file edited)

Scope: guide/workflow/09-18, guide/teaching/, guide/projects/, guide/resources/00-yt-channels.md, guide/resources/02-ai-tools.md.
Sizes are `wc -c` bytes today. Savings are estimates from line lengths (±20%). Line numbers are current line numbers.

## Totals

Before: 167,762 chars. Proposed saving: about 31,000 (-18%). After: about 136,700.
If the "keep Top 10 blocks" convention (see risk notes) is confirmed, subtract about 2,300 from the saving.

| Area | Now | Saves | After |
|---|---|---|---|
| workflow 09-12 | 18,512 | 2,450 | 16,060 |
| workflow 13 | 22,621 | 5,500 | 17,120 |
| workflow 14-17 | 24,235 | 3,700 | 20,535 |
| workflow 18 | 10,968 | 1,450 | 9,520 |
| teaching/ | 31,593 | 4,550 | 27,040 |
| projects/ | 4,395 | 2,600 | 1,795 |
| resources/00-yt-channels | 10,996 | 2,400 | 8,600 |
| resources/02-ai-tools | 42,955 | 8,750 | 34,200 |

## Per-file sizes (wc -c)

09 6,116 · 10 5,849 · 11 2,754 · 12 3,793 · 13 22,621 · 14 7,175 · 15 5,374 · 16 7,864 · 17 3,821 · 18 10,968
teaching: README 339 · 00 787 · 01 1,420 · 02 638 · 03 3,124 · 04 2,488 · 05 3,679 · 06 2,419 · 07 9,468 · 08 7,688 · 09 1,031
projects: 00 3,622 · 01 773
resources: 00-yt-channels 10,996 · 02-ai-tools 42,955

## Proposals, by file

### workflow/09-code-review.md (6,116)
1. [CUT] Learn more, lines 27-33 (805): drop the 2 entries whose note repeats a bullet above (`kLEM58wpbmo` "Raroque's Greptile setup" = line 7; `jKSsUUHIDqg` "forgotten-auth story" = line 4). Keep the Subagents docs link. Saves ~350. Risk: low; the video rows in `videos/` still hold the trail.
2. [MERGE] Line 15 last two sentences (Anthropic review rule and "Our decision stays you merge") repeat row 21 of workflow/16. Keep one sentence plus "see toggle 16". Saves ~250. Risk: low. The disagreement text stays in 16, as AGENTS requires.
3. [SUMMARISE] Lines 7-8 (Greptile setup and cost, ~1,100): trim the pricing detail ("the page doesn't say if the trial drops...") to 2 lines. Saves ~300. Risk: medium, pricing is dated (Nov 2026) and may be stale anyway.

### workflow/10-ship-deploy.md (5,849)
1. [CUT] Learn more, lines 28-35 (1,005): keep the 3 with a unique fact (deploy-an-app skill, www redirect, hello-world first). The two Corbin Brown beginner-GitHub entries and "macbook" are covered by lines 4 and 13. Saves ~450. Risk: low.
2. [SUMMARISE] Line 13 (~850, branch and worktree cleanup): cut to the 3 gotchas (`-D` after squash, pull main after merge, `--ignored` check). Saves ~400. Risk: low-medium, this is hard-won detail.
3. [CUT] Pitfalls lines 26-27 (privacy policy, temp domain): duplicate line 6 and line 11 context. Saves ~150. Risk: low.

### workflow/11-launch-monitoring.md (2,754)
1. [CUT] Learn more, lines 21-29 (942): 8 entries to 4. Drop the 3 with no note or a one-word note (`oNRrjbKiF04`, `cXIWx1eYA9w`, `MnF-zJhyUtE`, which is also in teaching L13). Saves ~450. Risk: low.
2. [MERGE] The checklist at lines 4-12 is the canonical copy; cut the duplicates in workflow/17 (below) and point 18 at it. No saving here.

### workflow/12-ai-features-inside-your-apps.md (3,793)
1. [CUT] Learn more, lines 18-24: drop `ndDhl1gszi8` (America.gov, the point is already line 15/16) and trim notes. Saves ~350. Risk: low.
(Rest is dense and unique. No other cuts.)

### workflow/13-client-website-playbook.md (22,621, biggest guide file in the slice)
1. [CUT] Learn more, lines 73-97 (3,500, 25 entries): keep about 8 (Pages CMS docs, the CMS comparison, knowledge catalog, copy before design, Squoosh, one WordPress-free build, price outcomes, one lead-gen). Merge the rest into a one-line "Sources: ..." with names only. 16 entries already repeat a bullet above (e.g. `c1OvCXXqU9Q` appears here and in toggle 10). Saves ~2,000. Risk: low-medium, loses source trail but not rules.
2. [CUT] "Top 10" lines 4-14 (1,278): every item restates steps 1-10 or the rules below. Saves ~1,200. Risk: medium. README mentions "Top lists" as a convention, so confirm the convention before removing. Alternative: keep Top 10 and cut the overlapping bullets instead.
3. [MERGE] "Client owns, you operate" appears 5 times: line 12 (Top 10 #8), 54, 55, 56, 59. Merge 54-56 and 59 into one "Accounts and ownership" bullet. Saves ~900. Risk: low, keep the handover-call line 61.
4. [CUT] Lines 57 (WordPress with an agent, "one creator, sponsored demo") and 44 (Framer MCP flaky) and 43 (plain HTML beats WordPress): low-value or one-off remarks. Saves ~600. Risk: low.
5. [MERGE] Lines 66-71 (sample content, Google reviews, own-site testimonials, Places API, AI images, newsletter): three review bullets (67-69) overlap in basis; merge into two. Saves ~500. Risk: medium, legal wording; keep the legal citations.
6. [SUMMARISE] Lines 29-32 (motion rules, 4 bullets) duplicate workflow/18 lines 74-75. Keep them here (the full rule) and shorten 18 (below). No saving here.
7. [CUT] Lines 46 and 41-42 (pointer to client OS, anti-slop, template repo): weak one-liners. Saves ~250. Risk: low.

### workflow/14-models-cost.md (7,175)
1. [CUT] Learn more, lines 24-39 (1,944, 16 entries): keep 6 (Fable workflow, Stop Hitting Limit, Pocock, 27-run Graphify test, RTK, subscription worth). The others have notes that repeat bullets. Saves ~1,100. Risk: low.
2. [MERGE] Lines 11, 19, 20: cache lifetime rule stated 3 times ("5 minutes on credits" repeated at 20 with "matches the cache-lifetime rule above"). One bullet. Saves ~300. Risk: low.
3. [MERGE] Lines 16 and 18: `/usage` named twice. Saves ~150. Risk: low.
4. [SUMMARISE] Line 21 (Graphify, ~900) and 18 (RTK): both are also in workflow/16 rows 29-30 and in 02-ai-tools lines 34/97. Keep numbers in one place (16, where disagreements live) and make 14 a 1-line "skip code-graph tools, see toggle 16". Saves ~500. Risk: low-medium, keep the 27k-token fact once.

### workflow/15-advanced-automation.md (5,374)
1. [CUT] Learn more, lines 19-30 (1,495): drop `a1Vfvx9RIqE` (no note, also in toggle 10), `QoQBzR1NIqI` (4-hour course, "reference") and trim long notes on `djB-2L5STiA` and `IsWEWB-Ownk`. Saves ~700. Risk: low.

### workflow/16-where-the-creators-disagree.md (7,864)
Do not move rows out (AGENTS: creator disagreements live here).
1. [SUMMARISE] Rows 29-30 (Caveman, Graphify) are long and duplicate 14 lines 18 and 21. Shorten to the decision plus one fact each. Saves ~500. Risk: low.
2. No other cuts. Rows 23, 25, 26 are long but each holds a unique conflict.

### workflow/17-templates-checklists.md (3,821)
1. [MERGE] Pre-launch checklist, lines 80-90 (599): it repeats workflow/11 lines 4-12 and workflow/18. Replace with a 1-line pointer to 11 and 18. Saves ~450. Risk: low-medium. AGENTS says guide section 18 is the pre-launch checklist and links sources.md, so 18 is the keeper, 11 holds the launch items, and 17 is the redundant copy.
Keep the CLAUDE.md, plan, ticket, brain.md templates (unique and copy-paste).

### workflow/18-security-privacy-accessibility.md (10,968)
1. [CUT] Top 10, lines 4-14 (1,059): restated in the body. Saves ~1,000. Risk: medium, same "Top lists" convention question as toggle 13.
2. [SUMMARISE] Lines 74-75 (motion and hover rules): replace with a pointer to workflow/13 lines 29-32. Saves ~250. Risk: low.
3. [MERGE] Lines 69-71 plus line 25 (dependencies and pipeline) and line 22 vs Top 10 #1: small overlaps. Saves ~200. Risk: low.
Keep the sources.md links (AGENTS: section 18 links to Docs).

### teaching/
1. [MOVE] 08-learning-log.md rows 5-14 (about 6,700): keep the last 3 rows and the goals and focus list; move older rows to `docs/learning-log-archive.md` or one summary row per week. Saves ~3,500. Risk: medium, it is the user's personal history; ask first.
2. [MERGE] 07-flashcards.md: merge near-duplicate cards ("Why `.dev.vars` needed its own deny rule" with "Why is Read safe to allow..."; "Why keep CLAUDE.md short" with "What belongs in CLAUDE.md vs skill vs docs"; the two Greptile-credit cards). Saves ~600. Risk: low. Do not otherwise trim cards: they are unique Q&A.
3. [MERGE] 00-how-to-start-a-lesson.md "other openers" (quiz, check-my-work) repeat prompts in 09-tutor-prompts.md lines 15-19. Keep them in 09 only and link. Saves ~450. Risk: low.
4. [NOT A CUT, needs a fix] 00 lines 3, 5, 15 still say "Notion connected" and "my Notion page 'using Ai'"; AGENTS says Notion is no longer used. 03 line 7 and 08 line 5 say "17 guide toggles" but toggles are 0-18. Rewrite those lines. Net saving about 0.
5. Leave 02-progress-tracker, 03-06 lessons, 01 method, README: small, unique, structured. (Their "Watch" video links repeat toggle Learn more lists, but they are the lesson content.)

### projects/
1. [CUT] 00-connectric-website-redesign.md lines 22-45 (~1,550): the Danish client email draft already marked "probably outdated". Risk: low. Move to git history.
2. [CUT] line 3 (172): Notion project-page link (Notion no longer used).
3. [MERGE] Status (5-11) and Next steps (12-20) overlap: five of the eight next steps are the same items as the checked status lines. One list. Saves ~900. Risk: low.
4. 01-owner-dashboard.md: leave (773).

### resources/00-yt-channels.md (10,996)
1. [CUT] The old free-text sub-bullet under about 22 channels (e.g. lines 4, 7, 10, 13, 16, 21, 24 ...) repeats the `**#N ...**` line right under it, in worse words and with typos. About 1,950 chars. Keep only the ones that add a fact (line 4 "one of the most important", line 51 "keep generated UI to a perfect standard"). Saves ~1,700. Risk: low-medium: they are the user's own words. Keep the `#N` numbers (02-ai-tools line 70 refers to "yt channel #4").
2. [SUMMARISE] #39-42 "Not about workflow" (lines 101-112, ~700) and empty #26, #30, #31 entries: merge to one line listing names and handles. Saves ~450. Risk: low.
3. [SUMMARISE] "N videos already in yt vids" notes (lines 19, 43, 45, 47): drop, they go stale. Saves ~250. Risk: low.

### resources/02-ai-tools.md (42,955, 112 lines, about 40% of the slice)
AGENTS rule respected: every tool with a SKILL.md keeps its short line under AI Skills (lines 26-28, 33-34, 41; those stubs are only about 1,000 chars total and stay). Pi is under AI Harness.
1. [SUMMARISE] The 8 longest entries (lines 8, 9, 23, 25, 36, 37, 66, 98: 981-1,490 chars each, ~9,500 total). Keep what it is, license, install line, one best-use sentence and the "not tested" flag; cut the feature enumerations (e.g. safe-anything's rule list, phonedriver's device matrix, retro's privacy detail). Target 600 each. Saves ~4,500. Risk: medium, installs and caveats are why the entries exist; keep those.
2. [CUT] Pi, lines 50-64 (2,715): line 50 header duplicates line 51; keep 4 of the 9 tips (lines 53, 54, 57, 60) and one video. Saves ~1,300. Risk: low-medium.
3. [SUMMARISE] Vite+ lines 99-106 (1,516) to 4 lines (what, try, status Not default, link): saves ~1,000. Testcontainers lines 107-112 (1,026) to 2 lines ("for later, needs Docker, not relevant to Cloudflare stack"): saves ~650. Risk: low, both say "not our default / not relevant now".
4. [CUT] Low-value entries: 83 Lovable "only also mentioned" (128), 76 Paidax x.com ASCII tool (316), 77 lottie-web (299), 78 Live Server (295), 92 traycer and 93 upstash (no explanation, 153), 91 Greptile duplicate of toggle 9 (93), 82 Figma (249). About 1,500. Saves ~1,500. Risk: low; grep other guide files for each name first.
5. [FIX] Line 23 ends with a stray `https://github.com/DietrichGebert/ponytail` URL that belongs to Ponytail (line 22). Formatting bug, about 0 chars.
6. [MERGE, optional] AI tools entries that duplicate a toggle's own text: Graphify (97) and Feedback Tunnel (66, repeats workflow/13 step 4 and 16 row 25). Shorten to a pointer. Included in item 1/3 totals.

## Top 5 by size
1. 02-ai-tools: shorten the 8 longest entries, trim Pi, Vite+, Testcontainers and low-value entries (~8,750 total).
2. workflow/13: cut Learn more to 8, merge the 5x "client owns" repeats, drop Top 10 (~5,500).
3. teaching/08: archive older learning-log rows (~3,500, ask the user first).
4. workflow Learn-more lists 09-15 (~5,450 across 7 files, folded into the per-file numbers above).
5. projects/00 (outdated email draft, Notion link, Status/Next steps overlap, ~2,600) and 00-yt-channels (drop duplicate old descriptions, ~2,400).

## Open questions
- Is the "Top 10" block in 13 and 18 a required convention (README "Top lists")? Saves ~2,300 if not.
- May the learning log history be archived?
- Not in my slice but noticed: workflow/14 and 16 repeat Graphify and RTK; Caveman is listed in "AI tools text".

---

# Slice 3 report

# Slim-down audit, slice 3: guide/resources/01-text.md and guide/sources.md

Read-only. No guide file was edited. Dates relative to 2026-12-05. Sizes are characters (`wc -m`). Savings are estimates from line sizes I measured.

Stale audit (docs/slim-proposal.md on origin/ccr-75734cbb-gp3doj) was not re-used beyond its three ideas: trim "Learn more" lists (n/a here, 01-text has none), summarise long article entries, remove duplicated text.

## Totals

| File | Before | After (all proposals) | Saved | Of which only moved elsewhere |
|---|---|---|---|---|
| guide/resources/01-text.md | 59,007 | ~34,000 | ~25,000 | ~11,900 |
| guide/sources.md | 91,207 | ~80,700 | ~10,500 | ~3,150 |
| Slice | 150,214 | ~114,700 | ~35,500 | ~15,050 |

## Facts found while auditing

- sources.md has 49 `##` rows. Oldest Last checked is 2026-11-26 (9 days). **No row is stale** (90-day cut-off is 2026-09-06), so nothing to cut or recheck on age.
- 31 distinct `../sources.md#...` anchors are used. They come from only two files: `guide/workflow/18-security-privacy-accessibility.md` and `guide/workflow/13-client-website-playbook.md` (line 21 links all six CMS rows). Every anchor resolves to an existing heading. These 31 rows (74.4k chars) must keep their headings and the rules those lines cite.
- **17 rows (16,775 chars) have no anchor link**: Google SEO starter; Astro images; EU AI Act Art. 50; Anthropic prompting best practices; MCP tool search; Cloudflare Web Analytics; Google spam policies; harnesses for long-running agents; Claude Code memory; Claude Design; Code Mode; skills; model config and prompt caching; Google Maps reviews; WCAG motion and hover; Claude Code legal and compliance; Quick Tunnels. By grep for distinctive facts, these have no trace in guide/ outside changelog.md and sources.md: Astro images, prompting best practices, harnesses, memory, Claude Design (the 14 December closing date), skills, Maps reviews (Rekom), spam policies by anchor (only "doorway" appears in workflow/13), and model config by anchor (opusplan is in 01, 14). I do NOT propose deleting them: AGENTS.md says sources outrank videos, so unlinked rows are the conflict-check store when filing. I propose only trimming them (S7). Owner may decide to drop the ones with zero guide trace (about 6k).
- One inconsistency (not a saving): sources.md line 42 (Turnstile row) quotes the Cloudflare developer docs saying Web Analytics "does not collect or use your visitors' personal data". Line 566 (Web Analytics row) says "The developer docs don't say anything about cookies or IP addresses." Both cannot be right. Resolve when deduplicating S2.

## guide/resources/01-text.md (649 lines)

### A. [MOVE] Client OS starting prompt, lines 394-646 (12,169 chars) -> new file, e.g. guide/projects/02-client-operating-system-prompt.md
- It is a pasted 250-line prompt inside a bullet list, 21% of the file, and it is not an article summary. It is the only thing in the file that is a deliverable of its own.
- Keep in 01-text.md a 2-line pointer (about 250 chars) under "client operating system" (line 394 intro sentence stays). Update `guide/teaching/05-phase-3-project-2-your-client-operating-system-saa.md` line 3, which sends the learner to "text -> workflow: client operating system" and so needs the new path.
- Net saved in this slice: ~11,900. Risk: low. Before moving, `grep -rn "client operating system" guide/` (teaching/03, teaching/README, workflow/06, 12, 13, README all mention the project; check none quote the prompt location).

### B. [SUMMARISE] "text from my chatgpt thread where i collected tips", lines 190-337 (10,694 chars) -> ~3,200
- No source, raw 16-section paste. AGENTS.md says every entry under guides gets a short situation -> action bullet list; this one does not follow it.
- Sections already covered in the guide (keyword grep over workflow/ and teaching/): section 4 context/sessions (workflow/02, 04, 07, 09, 14, 15 "fresh session", `/context` in 01, 02, 04); section 3 vertical slices (07); section 5/16 definition of done (08 has the same checklist, line 48 onward); section 6 review (09); section 7 worktrees and Dependabot (07, 10, 18); section 11 backend security (18); section 13 empty states (05); section 15 Snagtime (06); section 8 skills, section 9 MCP (15, 01).
- CUT outright: section 16 "Definition of done" 319-330 (~870) and "Core workflow / Core philosophy" 332-337 (589). They restate workflow/08 and the thread's own earlier sections.
- KEEP as short bullets only the points with no grep hit in the guide: `/btw` and `/voice` (225-226), YAGNI instruction (213), "correct Claude more than twice -> fresh session" (220), 100k-200k token warning as a rough signal (221), CLI over MCP (266), manual review of Supabase RLS and privilege escalation (286-287), CodeRabbit/Greptile as independent reviewers (242; Greptile is in 08), tests that confirm the implementation (231), cost cap items not in the Flavio entry (292-294).
- Saved ~7,500. Risk: medium. My overlap evidence is grep by keyword, not by reading each target file. Have a worker check each kept/cut line against workflow/02, 07, 08, 09 before cutting.

### C. [CUT] Redundant intro under "client operating system", lines 364-393 (1,098 chars)
- 364-367 "Three areas of the app" (321) and 368-393 ASCII flow chart (777) repeat the prompt's section 1 and 3 and the pipeline line 363. If A is done they duplicate text that now lives in the prompt file.
- Keep line 363 (pipeline) and 362 (intro). Saved ~1,100. Risk: low. Only the ASCII chart is "unique" (loop Claude Code -> skill -> verify -> human approval); if wanted keep it as one text line.

### D. [SUMMARISE] Chip entries that copy toggle 5, lines 143-158 (2,513 chars) -> ~1,350
- "Five Shaders, Zero Code" 143-150 lists per-shader slider names and values. workflow/05-design-ui.md lines 40-49 already holds the same per-shader parameter lists (Liquid Metal, Gem Smoke, Smoke Ring, Fluted Glass, Halftone CMYK, shader-in-a-shape, nearly word for word). Reduce the entry to: situation -> which shader, plus "parameters: see toggle 5". ~1,257 -> ~550.
- "Five Motion Graphics" 151-158: install line, `@font-face`, SVG union and "when to use" are repeated in workflow/05 line 62. ~1,256 -> ~800.
- Saved ~1,150. Risk: low (AGENTS.md rule is satisfied: one bullet per situation, only what the article says).

### E. [MERGE] Overlap between the two flaviocopes agent articles, lines 22-31 and 39-47 (3,373 chars)
- Both state: manager model + bounded workers (27, 42); accept / patch / re-brief (28, 45); AGENTS.md / PLAN.md as memory (26, 46); small single-job skills (24, 47); plan shape (25, 45).
- Keep each point in the entry where it is the article's main point (agentic lessons: lines 25-28; factory: 40-44) and drop the repeats from the other (about lines 45 partly, 46, 47 first sentence).
- Saved ~650. Risk: medium. AGENTS.md says "only what the article says": cutting from one entry makes it understate that article. Do this last, or skip.

### F. [SUMMARISE] "sources" block, lines 338-347 (3,935 chars) -> ~2,500
- Claude Code Quest 342 (958): drop hour counts, level breakdown and licence prose; keep what it is, who it is for, link, needs. ~450.
- OrcDev 344-347 (1,562): 27 projects listed; keep the 4 relevant to us (shadscan, shadcn guide, Copybook, Orcanva warning on AI metadata). ~750.
- Made by Chip 343 (697): "7 posts read 2026-12-04 (summaries under text -> guides)" and the tutorial description repeat the article entries and README. ~350.
- r/ClaudeCode 341 (426): keep "can't be reached from cloud: paste the post". ~300.
- Saved ~1,400. Risk: low.

### G. [SUMMARISE] Reddit "vibe engineer" entry, lines 115-124 (1,909) -> ~1,400
- 121-123 are three separate "Commenters:" bullets (534 chars). Merge into two situation bullets (rewrite too big to review -> small PRs into a refactor branch; stop bloat with CI size limits; keep integration tests). Saved ~500. Risk: low.

### H. [SUMMARISE] "some tips for coding with ai", lines 183-189 (1,115) -> ~500
- Unsourced numbered list, not an article. Only item 2 (prompt caching) exists elsewhere (workflow/12). Compress to 5 one-line bullets or move items 1, 3, 4 to workflow/12. Saved ~600. Risk: low-medium (no source to re-check).

### I. Minor duplicates (not worth their own change, fold into other edits)
- "New projects start on Workers" appears in lines 70, 85 and 88 (~250 chars repeated). Keep 70 only.
- PocketOS 57-62 and TV4 63-68 share "least access / backups / human approval" bullets. They are separate articles; leave them, shorten TV4 "What happened" (402 chars) by ~150 if wanted.
- Workflow entries 349-360 (client website, Sandcastle) are short and point to toggles 13 and 15; leave.

## guide/sources.md (894 lines)

### S1. [SUMMARISE] Datatilsynet US-transfer row, lines 323-354 (7,080 chars) -> ~5,000
- Same claims appear several times inside the row and again in the cookie row: statistics need consent (340, and cookie row 118-119); third-party content needs consent (338 vs 345); embeds and fonts (342 vs 345-347); IP / identifiers as personal data (341, 349, 352, 353). Line 353 also mixes the EU Commission DPF confirmation into the Breyer bullet.
- Do: merge 338+345, 342+346/347, 341+349+352+353 into one "identifiers and IP addresses" bullet that keeps the GDPR recital 30 and Breyer cites; delete 340 (cookie row has it); move the Commission sentence next to line 333/337. Keep one Danish quote per distinct rule.
- Saved ~2,000 (about 3,000 chars of the row are overlapping bullets). Risk: medium. Row is linked twice from workflow/18 (cookies, US transfer). Legal text: do not paraphrase quotes that the guide's rules rest on.

### S2. [CUT] Duplicate Web Analytics text in the cookie row, lines 123-124 (864 chars) -> ~350
- Line 123 repeats the Web Analytics row (564-567) almost verbatim: the same Cloudflare quote, the ctrl.blog cookie warning and the DevTools check. Replace with "See the Web Analytics row." Compress 124 to one clause. Resolve the line 42 vs 566 contradiction at the same time. Saved ~500. Risk: low.

### S3. [MOVE] Sveltia setup and Additions how-to, lines 762-778 (3,159 chars)
- Install steps and Astro gotchas (`public/admin`, no pinned version, `omit_empty_optional_fields`, ClientRouter) and the Additions setup and security checklist. They are how-to, not an official-source rule; workflow/13 only cites Sveltia for "Git-based CMS keeps content in client repo". Keep lines 736-761 (what it is, sign-in, security, where it fits).
- Move to a new `guide/projects/` or `docs/` note only if the owner wants to keep it (Sveltia is "watch, don't adopt"). Net slice saving 3,159 if moved, ~2,000 if left as a 1,100-char summary. Risk: medium, this was hard-won setup knowledge (changelog 2026-11-29). Keep it somewhere.

### S4. [SUMMARISE] Detail in the other four non-default CMS rows (Sanity 4,665; Payload 4,409; Keystatic 3,253; Strapi 3,045) -> save ~1,800
- Sanity: Free-plan limit list 804 (documents, API request counts, GB) to seats / roles / public-only / no overage; keep 808-809 and 813-817 (the guide cites Administrator-only on Free and public datasets). ~500.
- Payload: Node and Next.js version ranges 862 and Cloudflare/Vercel note 863 (~700 chars) change monthly and are in the install docs; keep "needs a database, storage, email" and Payload Cloud paused, access-control rows. ~600.
- Keystatic: install command line 728 and env var list 731. ~350.
- Strapi: five secret names 841 and token detail 839. ~300.
- Risk: medium-low. Guide line 21 cites only: Sanity Free = public + Administrator, Growth $15, Payload Cloud closed; keep those exactly.

### S5. [SUMMARISE] Cloudflare DNSSEC "Plan check", lines 220-223 (908) -> ~350
- Three sub-bullets of evidence for one conclusion ("both work on Free"). Keep the conclusion, the pricing-page check date, the "DNS available on all plans" quote and the 2019 "made it free for all users" quote. Saved ~550. Risk: low. Row is linked from workflow/13.

### S6. [SUMMARISE] Repeated citation links (all rows): 40 URLs are repeated, 3,926 chars of repeats
- Largest: GitHub Actions "secure use" link x6 (600), Datatilsynet (448), Sveltia sveltia-cms-auth x8 (430), Keystatic (370), Payload access-control x3 (331), Dependabot (285), Cloudflare Workers (204), DNSSEC x3 (170).
- Cite a page once per bullet group (state "same page" in a section header or the first bullet). Realistic saving ~1,700 (GH Actions, Sveltia, Keystatic, Payload, DNSSEC only). Risk: medium-low. It weakens per-claim traceability, so do not apply to legal rows (Datatilsynet, WCAG/EAA).

### S7. [SUMMARISE] Verbose bullets in unlinked rows -> ~600
- Claude Code legal and compliance 699-703 (999 chars): five stacked quotes, keep the ones for OAuth and third-party sign-in, shorten the rest. ~400.
- Google Maps reviews 673-675: three overlapping bans (paid, conflict of interest, incentives) in one bullet. ~200.
- Risk: low.

### S8. [CUT] Duplicated cross-pointers, ~250
- Line 466 ("Cloudflare recommends Workers over Pages", already line 68 and workflow/18 line 17), the closing clause of line 497 (repeats the Gmail row and 480). Risk: low.

### Not recommended
- Collapsing the six metadata lines per row (10,215 chars across 49 rows): AGENTS.md names Status and Last checked as fields the recheck process reads; saving is about 1,200 chars. Not worth it.
- Deleting unlinked rows by age or by link alone: none is stale and they are the conflict-check store.

## Suggested order
1. A (move prompt) and C (cut intro): biggest and safest, ~13k.
2. B (ChatGPT thread) with a worker diff against workflow/02, 07, 08, 09.
3. D, F, G, H on 01-text; S2, S5, S7, S8 on sources (all low risk, ~4.5k).
4. S1, S3, S4, S6 (medium risk, legal and CMS rows) last, one commit each.

---

