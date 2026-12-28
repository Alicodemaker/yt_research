# Rino's course: report A and report B compared

Status: 2026-12-28. **All 16 changes approved by the user**, with two decisions that override the text below:
- **Leads:** stored in the client's own database. A CRM is an option: a handmade front end on that database, with automations. (However, 18 says a custom CRM is your responsibility.)
- **Speed:** Core Web Vitals must pass, and preferably a score up to 99.

**How it was checked:** the reports got neutral names, swapped order and no clues about who wrote them. Five fresh checkers read all 37 transcripts, the ideas section, the brief and PDFs, the 7 skill files, the guide passages and official web pages. The main session looked up the passages behind some of the disputes itself.

L06 = lesson 6. 13:34 = toggle 13, line 34 (today's line numbers). "Ours" = advice from the reports or checkers, not from Rino.

## 1. Result
| | A | B |
|---|---|---|
| Claims that held (approx.; some counted twice) | 293 of 318 | 343 of 393 |
| Clearly wrong | 1 | 5 |
| Strongest at | Accuracy, risk (leads, backups, access), legal wording | Building steps, content structure, SEO gaps, concrete prompts |

Neither report invented a lesson. Most flagged claims were overstated, had the wrong lesson, or lacked the label "ours".

## 2. Mistakes
**Wrong in B**
1. "Rino's two-step form *silently* became one step." The build output said why: no multi-step feature in the free version (L16).
2. "Git CMS access covers the whole repo." Pages CMS Pro ($29 per project a month) can limit people by collection. It has no documented limit per record, so B's conclusion still holds.
3. "The guide has no check for forgotten test text." It does (13:14, 13:79).
4. "The design skill forbids coloured and italic words; make it a default." It already is a default.
5. L13's transcript sits under the wrong heading. Trivial, and not so.

**Wrong in A**
1. "Doubtful that all four free security plugins scan files." The skill says "file *or* malware scan", and that holds (confirmed on three of the plugin pages; the fourth, AIOS, scans for file changes free and for malware only in the paid version).

**Overstated, worth knowing**
- A: CloudCannon is $55 a month ($49 paid yearly), not "$10-55".
- A: WordPress per-author editing "out of the box" did not cover Rino's agents; it needed a custom role, code and a fix (L27).
- A: "pick light or dark text by ratio (L10)". Rino judged by eye.
- B: the field-change steps leave out "make a backup first" (L19).
- B: "every change can be undone" with Git and `wrangler`. True for code, not for data or secrets.
- B: "store the lead before mailing", redirects and rollback are listed under Rino's lessons in its top 10. They are ours.
- B: "no cookie banner for cookieless statistics" is listed as wrong. It is unsettled; no official Danish answer was found.

## 3. Only in A
- Remove internal fields before the AI reads client files, then search the output for them (the internal commission column is in the L06 attachment).
- Ask the owner what the AI can't see: backups, who logs in, open sign-ups (L29).
- One tested restore, and a copy outside the provider (ours).
- Consent wording: statistics cookies need consent *before*; Rino says "opt out" (L32).
- Switch search indexing back on at launch (L16, L36).
- Same name, price and address everywhere; mentions on other sites (L30, L31).
- Copy the prototype before each feedback round (L09). Mark replaced files "don't use" (L07).
- A "no matches" state and keyboard use for filters (ours).
- The Claude Design line in 05:27 is out of date. Confirmed: the site closed on 14 December 2026.

## 4. Only in B
- **No structured data anywhere in the guide** (L30, L31). Confirmed.
- **No recipe from HTML prototype to Astro** (L04, L16). Confirmed; only the WordPress route exists (13:48).
- **The emergency plan is named but never written** (13:14, 13:73). Confirmed; A says "extend" it.
- A complete first-prototype prompt with a start check: "list the files and skills you found" (L02, L08; the check is ours).
- "Client said → site needs" (L06).
- Count items against the source, click every category, drag the window slowly (L16, L18).
- Two test addresses, and the client's own verified domain at launch (L22).
- "Will see / won't see" list for login areas; name+test@ for a second test user (L27).
- Run the launch check again after the domain move (plugin notes, L36).
- Keep title and heading readable; Google sets no title length. FAQ results in Google ended on 7 May 2026.

## 5. Where they disagree
| Topic | A | B | Who is right |
|---|---|---|---|
| Internal client facts | Remove before the AI reads | Mark them | **A.** Marking still gives them to the AI. |
| Pages CMS rights | By collection, not record | Whole repo | **A** |
| Emergency plan | Extend it | Write it | **B** |
| Order after a hack | Offline, restore, change keys, investigate | Offline, change keys, find the way in, restore | **B.** Restoring first can leave the door open. |
| Lead list | Ready-made CRM | Own small page first, CRM for several salespeople | **Judgement, leaning A:** matches 18:104 and Rino's own principle. B keeps data in the client's account. |
| Filtering as a reason for WordPress | Yes, when it is core | T13 needs correcting | **A.** 13:47 already says "a core part". |
| Sticky footer effect | Fine | Skip, touch users miss it | **A.** It follows scrolling. B is right about hover-only images. |
| Homepage directions | Allow one when the brief is very clear | Found pictures, then one full design | **Compatible.** Extend the row at 16:25. |
| Speed target | Passing Core Web Vitals | A set limit | **A**, more concrete. 08:40 now says 100. |
| Skills 1 and 2 | Keep apart | Merge | **A.** One says what, one says how. |
| Skills 3-7 | One launch check + handover template | Four rebuilt skills | **Mostly A.** SEO writing steps must then go in the guide. |
| Browsers to test | Safari, iPhone | Safari, Firefox | The source clearly names only Safari. Test all three. |
| Most important change | Never lose a lead | Launch check | **Judgement.** Combined below by damage if missing. |

## 6. Missed by both
1. **Rino's own contrast fix probably makes it worse.** In L10 he changes orange buttons to light text. On the logo's orange (#E06E1C), white is 3.27:1 (4.5:1 needed) and black is 6.42:1. The prototype's exact colour could not be seen.
2. **Pages CMS deletes fields its form doesn't describe** when someone saves (18:44). This matters for the content steps below.
3. **Free Pages CMS can already switch off create, delete and rename per collection.** Try that before paying for roles.
4. **In a data breach you must tell the client without undue delay.** The 72 hours is the client's deadline to the authority.
5. Ask for a plan before building sections: it exposed a wrong model before any code (L24).
6. Look for extras the AI added unasked: three forms instead of one (L16).
7. Keep thank-you, privacy and internal pages out of search (L31, L36).
8. Stock faces used as "staff" in the prototype must block launch (L08).
9. Buyers wanted to reach the agent directly, not fill in a form (L06 call). Decide the contact route per audience.

## 7. The combined list of guide changes
Best first. Each number can be approved or dropped by itself.

| # | Change | Where | From |
|---|---|---|---|
| 1 | **Never lose a lead.** Store it before mailing (ours). A form is done after three proofs: owner's mail, visitor's mail, stored entry. Two test addresses. It goes to the client's address, not yours. L22, L36 | 13:34, test line in 08 | A+B |
| 2 | **Ask "who edits what?" before quoting.** One editor: Pages CMS. Limit delete and rename first; Pro roles limit by collection. Several people with only their own records: one editor in between, WordPress or a real app. L06, L27 | 13:16, 13:52 | A+B |
| 3 | **Content model step before building.** B's table: collection, list, category, block, link. One settings file for phone, address and hours. Changing a field: backup, find uses, move, compare, delete last. Warning about dropped fields. L15, L18, L19, L24 | 13, before step 6 | A+B+checkers |
| 4 | **Write "Backups, and if hacked".** Copy outside the provider, one tested restore, lead database included. After a hack: offline, change keys, close the way in, restore, check for leaked data, tell the client. Mostly ours; L28, L29 | 18, linked from 13:73 | B's order, A's backups |
| 5 | **One launch check, one verdict, changes nothing.** Links, typos, favicon, 404, thank-you, legal, share preview, indexing on, Search Console, redirects, rollback, company details and CVR, Safari, Firefox and iPhone. Asks for proof. Runs again after the domain move. L21, L36 | 11, prompt in 17 | A+B |
| 6 | **Recipe: HTML prototype → Astro.** Tokens, layout, one component per section, collections. Then compare: item counts, every interaction, every category, fixed text moved to data, unasked extras. The recipe is ours; the checks come from L16, L18 | 13 steps 4-5, prompt in 17 | B+checkers |
| 7 | **Fill the SEO gap.** Structured data per page type, one approved topic per page, links in the text, utility pages out of search. L30, L31 | 13:42, 19 | B, order from A |
| 8 | **Work through the client call first, and clean the files.** Goal, problems, gaps, usable quotes, "client said → site needs". Remove internal fields and check the output. L06 | 13:16-17 | A+B |
| 9 | **Settle contrast and states with the colours.** Script-check every text and background pair, buttons included. Focus, error and disabled styles. Rino's L10 method gets a "(However, ...)" alert. L10, skill 2 | 05:31 | A+B+checkers |
| 10 | **Fence AI access to live client sites.** Own limited user, test copy first, end date, removed at handover. Mostly ours; L13, L29 | 18:36, `02-ai-tools.md` | A+B |
| 11 | **Reword "cookie banner"** to consent before non-essential cookies. Cookieless still needs a privacy text. L32 | 11:10, 13 | A |
| 12 | **First-prototype prompt with a start check.** Each file named with its job, home page plus one detail page, the contact route per audience, what photos to use and avoid. L02, L08 | 17, linked from 05 | B+A |
| 13 | **`HANDOVER.md` in the client's private repo.** Run, deploy, roll back, restore, DNS, account owners, unknowns, date. L37 | 13:73, 17 | A+B |
| 14 | **Check for stray colours and sizes,** plus a style guide page. A script, not a promise from the AI. L16, L35 | 05, 08 | B |
| 15 | **Small corrections.** Remove `llms.txt` from 11:11 (Google Search ignores it; 13:42 already calls it optional). Claude Design has closed: 05:27 and `sources.md:609`. Add "one direction, after good preparation" to 16:25. Speed goal at 08:40: pass Core Web Vitals instead of 100. | 05, 08, 11, 16, sources | A+B |
| 16 | **Small design and work tips.** Numbered feedback with numbered screenshots; copy the version first; card details line up; menu button inside the mobile menu; filters with active pills, Apply on phones and a "no matches" state. L09, L10, L16, L17, L20 | 05 | A+B |

**Leave out:** WordPress setup and plugins, approvals switched off, repairing a live site directly, newsletters from your own account, 50% image quality, bought links, his unsourced figures.

## 8. The 7 skills
- **Keep 1 (design principles) and 2 (CSS framework) apart** and fix them. Fixes for 1: never invent proof, own page per searched service, hero exception on phones, accessible sideways rows. Fixes for 2: contrast of button pairs, focus/pressed/disabled, form fields, reduced motion, self-hosted fonts. (Replaced: pages in stages, toggle 13.)
- **Don't rebuild 3-7 one by one.** Write one launch check (change 5) and one handover template (change 13). SEO and speed rules go in the guide (changes 7 and 15).
- Don't copy skill 3's advice to make the small label the H1 when the headline is a slogan. Rewrite the headline so it names the service.
- The installed CSS skill has a useful extra rule that the Notion copy lacks. Don't overwrite it.
- Rino said he would look at improving contrast in the CSS skill. On 2026-12-28 the published version was still the same as the user's copy.
- Phases: 1 in 2-4, 2 in 4-5, SEO in 2, 3, 5 and 7, speed in 7 and 9, launch in 8, security in 7 and 9, handover in 8-9.

## 9. Not checked
- Anything shown only on screen, and Rino's own scores and prices.
- Nothing was built or tested, and no skill was run.
- Prices for shop, community, Basin and Tally.
- Whether cookieless statistics need consent in Denmark: no official answer found.

**Checked later, after the user allowed the blocked sites (2026-12-28):** all 7 published skill files match the Notion copies (design principles differs by one line). HubSpot free: 2 users and 1,000 contacts on seat-based pricing, but its newer pricing says up to 3,000 records. OpenFreeMap: commercial use allowed, credit required, no uptime guarantee.
