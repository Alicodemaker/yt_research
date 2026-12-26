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
The user has 6; 2 were readable here (`rino-design-principles`, `lwpr-css-framework`). The other 4 will come later. This repo is public: don't commit Rino's skill files. Send improved versions to the user as files.

Fixes proposed, none made:
1. LWPR: near-white button text on the brightest brand colour can fail contrast. Require a check.
2. LWPR: no keyboard focus style, though the principles require one.
3. Principles: services as sections on one page. (However, toggle 13 gives each service its own page and title, so the risk is weaker local SEO.)
4. Principles: image on top on phones. In the hero this can push the headline and button down; make the hero an exception.

## Still open
- The user's second review of this process.
- The other 4 Rino skills: overlaps, fixes, place in the table.
- Write and test the start skill on one real client site.
- Connectric's codebase size and existing skills: not checked, repo not reachable from here.
- Then add the final map to the guide.
