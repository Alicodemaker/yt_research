# PLAN: Start skill for client websites

Status: approved by the user on 2026-12-29. Steps 1-5 done.

## What we're doing

One skill, `new-client-site`, that takes a client from the intake files (call transcript and the client's answers from the intake form, plus logo, photos, old site and a reference screenshot when they exist) or a filled-in `client.md` (a complete one is enough without a transcript) to a site that is ready to launch. You write "new client site" (no skill name needed) and it runs phases 2 to 7 itself: plan, text, design, build, polish and check. It uses Rino's two fixed skills and the four blocks in toggle 17 (first prototype, prototype to Astro, site-launch check, `HANDOVER.md`). The blocks are copied word for word; `SKILL.md` lists what it overrides: their own waits (not the launch check's wait before form tests that reach the client), the `/fstack-plan` start and the stop on a missing transcript.

It does not run `fstack-nail`, `-plan`, `-build`, `-check` or `-design`, because each of them stops for you. It does their work itself: `website-plan.md` replaces `PLAN.md`, and a fresh checker replaces the review stop.

| Moment | What the skill does |
|---|---|
| Facts missing or in conflict after reading the intake files, `client.md` and the old site | **Stop 1**: every question in one message, including the accounts you must create. It also stops here when only an account is missing |
| Design direction, site plan (pages in stages, toggle 13) with the sections of each page, search topic for each page, content model, homepage design | **Stop 2**: you approve all of it together. One homepage direction when the brief and reference are clear, otherwise two |
| Homepage preview link | **Stop 3**: the client approves it, with up to 2 feedback rounds. Their changes pass unless they change the design direction or the page plan |
| Design clean-up, page-by-page building, code review, fixing what the checker finds | Passes by itself, and writes it in a log |
| Form tests | Passes with a test database and your own address |
| A test mail to the client's inbox, going live, domain or DNS | **Stops** |
| Costs money, deletes data, writes to real people, or changes the approved design | **Always stops** |

**Defaults the skill uses**

- Pages CMS, unless nobody will edit the site.
- A client who needs WordPress: the skill stops and points to `guide/resources/05-wordpress-route.md`.
- Database, mail and hosting accounts are per client, under your login. The verdict stays no-go until the client's inbox is tested.

## Steps

1. Write `new-client-site/templates/client.md`: every field of the intake form (`docs/client-intake/index.html`) and of the draft fields in `docs/plans/2026-12-website-automation.md`, plus language, whether SEO is bought, who edits, who receives leads and who owns the domain. Each is marked "needed to start" or "needed to launch", with one filled-in example. The skill fills it from the intake files and marks each fact with its file; internal data stays out.
   Done when every intake form field is in it and every field is marked.
   **Done** (2026-12-29).
2. Write `new-client-site/SKILL.md`, first half: the start check (files, Rino's skills in their current version, private repo), reading the old site, the one question message, your approval, and the client's approval of the preview.
   Done when a test folder gives one question message, then one preview to approve.
   **Done** (2026-12-29): tested by a fresh worker on an invented folder; skill gaps it found are fixed.
3. Write the second half: build page by page, a launch guard that blocks placeholders, sample and test content from the live site (previews still build), a `[MISSING` search added to the launch check outside the copied block, a security check of the forms, the fresh checker, the stop table above, and a `progress.md`.
   Done when a new session continues from `progress.md` without asking again.
   **Done** (2026-12-29): a fresh worker resumed from `progress.md` with no questions; launch guard has tests.
4. Copy the four toggle 17 blocks into `new-client-site/references/`, and add a test that fails if they and the guide drift apart.
   Done when the test fails after one line in a copy is changed.
   **Done** (2026-12-29): `tests/test_skill_references.py`; changing one line in a copy fails it.
5. First you upload the current Rino skill zips (`docs/rino/fixed-skills/`) on claude.ai. Then a dry run with an invented business, marked as test data and never published. A fresh checker compares the result with this plan. Fix what it finds.
   Done when all three tests under "How we'll know it works" pass.
   **Done** (2026-12-29): dry run on an invented business ended at no-go, nothing published; "new client site" started the skill in a fresh session; a fresh checker re-checked the fixes. Not tried: a real Cloudflare preview, real mail, Turnstile, and the transcript, old-site and photo inputs.
6. Send you the zip with install steps, and run it on one real client that you choose at this step.
   Done when the launch table is filled in and nothing went live.
7. After the real run: fix the skill, then add the final map and the skill to the guide.
   Done when the guide has a changelog row and the tests pass.

## What we're NOT doing

- No launch by itself, and no automatic DNS, payments or mails to customers.
- No client data in this public repo. It stays in the client's private repo.
- No WordPress, and no rebuild of Rino's other five skills.
- No CRM, booking, login or calculator inside the skill. Those get their own plan.
- No changes to the fstack skills or to Rino's skills.
- No claim that it works before the real client run.

## How we'll know it works

1. In a fresh session with only a complete `client.md`, "new client site" starts the skill, and before the launch check it stops only for your approval and the client's (plus one question message if facts or accounts are missing).
2. With a review and a price left out of `client.md`, the site shows `[MISSING: ...]` in both places, the launch check looks for that text, and the verdict is no-go.
3. The launch check ends in one table with proof for each point, and nothing went live.
