# Draft: client data in, website out

Status: draft, saved 2026-12-26 for another review. Not approved, not tested on a real project, not in the guide yet.

## Goal (the user's words, shortened)
As automated as possible: the user only puts in the client's data. The user won't remember skill names, so nothing may depend on typing `/skill-name`.

## The phases and their skills
| Phase | What happens | Skill |
|---|---|---|
| 1. Discover | Client call; facts, photos, reviews | none; `fstack-nail` if the brief is vague |
| 2. Plan | Style, pages, sections per page | `rino-design-principles` |
| 3. Write | Real text before design | Rino, then `unslop` |
| 4. Design | Colours, fonts, homepage mockup | Rino + `lwpr-css-framework` |
| 5. Build | One page or feature at a time | `fstack-plan`, `fstack-build`; `tdd` for forms and prices |
| 6. Polish | Fix what looks off | `fstack-design` |
| 7. Check | Phone, speed, accessibility, form test | `fstack-check`, `/security-review` |
| 8. Launch | Merge gate, go live, move the domain | `fstack-push`, then toggles 9, 10, 13 and 18 |
| 9. Maintain | Fixes, new pages | `diagnosing-bugs`, `fstack-simplify`, or back to phase 5 |

Rino's plan (`website-plan.md`) covers the whole site; `fstack-plan` (`PLAN.md`) covers one piece of it.

## Decisions and why
- **Which interview:** business website → Rino's plan step. A complex part (calculator, booking, login) → `grill-with-docs` for that part only. The user's own product → `fstack-roast`, then `grill-with-docs`. Small unclear task → `fstack-nail` (max 5 questions).
- **fstack as the everyday loop, plus Matt Pocock's skills** for deep planning, testing, bugs and architecture. Not proven best: never tested side by side.
- **Architecture:** `fstack-simplify` for bloat, `improve-codebase-architecture` when small changes touch many files (toggle 6).
- **Skill names:** in the prompts (toggles 3-9) and in the "Skills" block of the starter `CLAUDE.md` (toggle 17).

## Proposed automation (idea, to review)
1. The user fills in one file, `client.md`. Claude reads the client's old site first and asks once, in one message, for what's missing.
2. One start skill (to be written, e.g. `new-client-site`) runs phases 2-7 and calls the skills above itself.
3. It stops only for: (a) approval of the plan and homepage design, in one go; (b) launch and anything that can't be undone (domain, payments, messages to real customers, deleting data).
4. Never invent facts, reviews, prices or photos. Missing data is marked and blocks launch.

`client.md` draft fields: business name, CVR, contact details and opening hours; services and prices; towns covered; ideal customer; the one action a visitor should take; who receives leads and how; real reviews with source; photos and logo; authorisations; 2 sites they like and why; words to avoid; old site and who controls the domain; languages. Client data goes in the client's private repo, never in this public one.

Problem to solve: `fstack-nail`, `fstack-plan`, `fstack-check` and `fstack-design` each stop for the user, and Rino's skill waits for plan approval. The start skill must say which stops it may pass by itself. `grill-with-docs`, `improve-codebase-architecture`, `handoff` and `unslop` can't be started by Claude (`disable-model-invocation: true`); `grilling` + `domain-modeling` replace the first.

## Rino's skills
The user has 7, all attached to the Notion page. All 7 are reviewed: see section 8 of `2026-12-rino-course-comparison.md`. His files may be committed (rule changed 2026-12-28, see below).

Fixed versions of the design principles and CSS framework: `docs/rino/fixed-skills/` (2026-12-28). The four fixes first proposed, all included:
1. LWPR: near-white button text on the brightest brand colour can fail contrast. Require a check.
2. LWPR: no keyboard focus style, though the principles require one.
3. Principles: services as sections on one page. (However, toggle 13 gives each service its own page and title, so the risk is weaker local SEO.)
4. Principles: image on top on phones. In the hero this can push the headline and button down; make the hero an exception.

## Future task: Rino's course (don't start until the user asks)
**Status 2026-12-28:** both reports are made, checked and combined in `2026-12-rino-course-comparison.md`. The user approved all 16 changes and they go into the guide. Next: the skill fixes (section 8).

The user is taking Rino de Boer's course on building WordPress sites with AI. Saved by the user: a Notion page with transcripts of almost all the videos, the downloaded skills, and copied texts such as audience questions.

**Checked 2026-12-28 from a `yt_research` session:** the page opens in full, about 84,000 words: 37 course videos (10 on YouTube, 27 course-only), 7 skill files (design principles, CSS framework, SEO, speed, launch checklist, security check, handover) and an "ideas" section. One attached skill file was opened as a test. It is too big for one reading: split it over about 5 workers, by lesson.

**Task:** read all of it and put what's useful in the guide, for websites built **without** WordPress.

**Rino's method, as the user describes it (not checked against the course):** design the HTML with AI and his skills → connect it to WordPress with his plugin Pencilino → perhaps Novamira for the rest. He went back from pure AI sites to WordPress because its key parts (forms, CRM, shop, community, e.g. the Fluent plugins) existed before AI and are battle-tested.

**The user's view:** prefers no WordPress, because of the maintenance and the security risk.

**How to do it:**
1. Sort each lesson: works anywhere (design, copy, prompts, client work) / needs a non-WordPress replacement / WordPress only (skip, or one line under the WordPress route in toggle 13).
2. For each WordPress part he relies on, find a proven replacement (form, CRM, shop, community, client editing). Keep his point: don't let AI write critical parts from scratch when a proven service exists. Compare cost, upkeep and who owns the data.
3. Say honestly when WordPress is the better choice (toggle 13 already has a "decide per site" rule).
4. Creator's method first, with a "(However, ...)" alert where we differ.
5. Update the phase table and the Rino fixes above with all 7 skills.

**Rules:** (changed by the user 2026-12-28) Rino has said in his community that his course material may be published, so transcripts, copied texts and skill files may be saved in this public repo. No names of students or commenters. The Notion link stays out. This Notion page is not the old guide page, so AGENTS.md's "never fetch the old Notion page" doesn't cover it; the user will point to the page. Workers read the transcripts, not the main session.

### Prompts: run the course in two chats and compare
The user wants the full course done twice, in a new `yt_research` session and a new Connectric project chat, then compared. Both only write a report; neither changes the guide. Use the same model in both if possible, and paste the Notion link yourself (it stays out of this public repo). If the Connectric chat can't open the page, export it from Notion and attach the same file in both. No skill name: none fits.

**1. Paste in both chats**
```text
Go through ALL of Rino's course: every lesson and copied text in my Notion page [link], plus the 7 skill files attached inside that page and the "ideas" section at the end. First read "Future task: Rino's course" in https://raw.githubusercontent.com/Alicodemaker/yt_research/main/docs/plans/2026-12-website-automation.md and follow its rules.

I build websites without WordPress. First list every lesson, then work through them one by one and tick each off. If you can't finish in one go, stop and tell me which lesson is next. Never skip or guess.

Give me one downloadable report, in your own words:
1. Checklist: every lesson, marked read, partly read or couldn't open.
2. What works on any website, and which part of the guide it belongs in.
3. What needs a replacement outside WordPress, and which one you suggest.
4. What to skip, and why.
5. Where Rino disagrees with the guide.
6. The 7 skills: overlaps, mistakes, suggested fixes, and the phase each belongs in.
7. Your 10 most valuable changes to the guide, best first.

Name the lesson behind each point. Say what you couldn't check. Don't change the guide, and don't commit or save anything to a repo.
```

**2. Then in a third session, in `yt_research`** (attach the reports as `report-A` and `report-B`)
```text
Compare these two reports on Rino's course. Use a fresh checker that doesn't know who wrote which. Check the claims against the transcripts in my Notion page: [link]. Show me what only A found, what only B found, where they disagree and who is right, and any mistakes. Then combine the best of both into one list of guide changes. Don't change the guide until I approve.
```

## Still open
- The user's second review of this process.
- Rino's course and the other 5 skills (section above). Best done before the start skill is written, since it can change phases 2-5.
- Write and test the start skill on one real client site. Plan: `PLAN.md` (waiting for approval).
- Connectric's codebase size and existing skills: not checked, repo not reachable from here.
- Then add the final map to the guide.
