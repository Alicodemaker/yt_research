# PLAN: Start skill for client websites

## What we're doing

One skill, `new-client-site`, that takes a client from the intake files (call transcript and business overview, plus logo, photos, old site and a reference screenshot when they exist) or a filled-in `client.md` to a site that is ready to launch. You write "new client site" (no skill name needed) and it runs phases 2 to 7 itself: plan, text, design, build, polish and check. It uses Rino's two fixed skills and the four blocks in toggle 17 (first prototype, prototype to Astro, site-launch check, `HANDOVER.md`).

It does not run `fstack-nail`, `-plan`, `-build`, `-check` or `-design`, because each of them stops for you. It does their work itself: `website-plan.md` replaces `PLAN.md`, and a fresh checker replaces the review stop.

| Moment | What the skill does |
|---|---|
| Facts missing or in conflict after reading the intake files, `client.md` and the old site | **Stops once**: every question in one message |
| Site plan (pages in stages, toggle 13), search topic for each page, content model, homepage design | **Stops once**: you approve all of it together |
| Design clean-up, page-by-page building, code review, fixing what the checker finds | Passes by itself, and writes it in a log |
| Form tests | Passes with a test database and your own address |
| A test mail to the client's inbox, going live, domain or DNS | **Stops** |
| Costs money, deletes data, writes to real people, or changes the approved design | **Always stops** |

## Steps

1. Write `new-client-site/templates/client.md`: the draft fields plus those in the intake form (toggle 17, "Client intake"), each marked "needed to start" or "needed to launch", with one filled-in example. The skill fills it from the intake files and marks each fact with its file; internal data stays out.
2. Write `new-client-site/SKILL.md`, first half: the start check (files, Rino's skills, private repo), reading the old site, the one question message, and the single approval with a homepage preview.
3. Write the second half: build page by page, the fresh checker, the stop table above, and a `progress.md` so a new session can continue where the last one ended.
4. Copy the four toggle 17 blocks into `new-client-site/references/`, and add a test that fails if they and the guide drift apart.
5. Dry run with an invented business, marked as test data and never published. A fresh checker compares the result with this plan. Fix what it finds.
6. Send you the zip with install steps, and run it on one real client that you choose.
7. After the real run: fix the skill, then add the final map and the skill to the guide.

## What we're NOT doing

- No launch by itself, and no automatic DNS, payments or mails to customers.
- No client data in this public repo. It stays in the client's private repo.
- No WordPress, and no rebuild of Rino's other five skills.
- No CRM, booking, login or calculator inside the skill. Those get their own plan.
- No changes to the fstack skills or to Rino's skills.
- No claim that it works before the real client run.

## How we'll know it works

1. In a fresh session with only a `client.md`, "new client site" starts the skill, and it stops exactly twice before the launch check: once for facts, once for approval.
2. With a review and a price left out of `client.md`, the site shows `[MISSING: ...]` in both places and the verdict is no-go.
3. The launch check ends in one table with proof for each point, and nothing went live.
