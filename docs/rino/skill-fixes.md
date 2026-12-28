# Rino's 7 skills: fixes to make

**Changed by the user on 2026-12-28:** Rino's own methods stay as he wrote them. These proposed fixes are undone: labels in normal case, only the used spacing classes, a stricter rule for coloured words, softer rules for orphan words and multi-step forms, the hero exception on phones, keeping the slogan as H1. Fixes that fill a gap stay (contrast check, focus, form fields, no invented proof, self-hosted fonts). The user also set the multi-step form limit at more than 6 fields (Rino: 4).

From the blind check of 2026-12-28. Skill line numbers refer to the files in `original-skills/`. S1 = design principles, S2 = CSS framework, S3 = SEO, S4 = speed. "L10" = lesson 10, "X2" = the ideas section of the course page. The user's decisions in `../plans/2026-12-rino-course-comparison.md` come first (speed: pass Core Web Vitals, preferably up to 99).

## Attached vs installed (diff run)
- **Principles:** bodies identical except one typo: attached :90 "Design multi step forms is there are", installed "if there are". Rest: quoting in frontmatter, final newline.
- **CSS framework:** bodies identical. Only the description differs: installed says "building a **new** HTML prototype or website" and adds that in a project with its own design system you use only the variable names and token method, no utility classes unless asked. Don't overwrite it with the Notion file (report 2 is right).
- So report 1's "installed skills contain the same problem lines" is correct.

## Recomputed numbers
| Item | Result |
|---|---|
| #E06E1C (the orange in the client logo PNG, pixel 224,110,28) vs white | **3.27:1** (needs 4.5:1) |
| #FF6B00 vs white | **2.86:1** |
| Near-white | The CSS skill defines **no near-white hex** (light-1 is chosen per project, :55). Samples #FDFCFB / #FAF8F6: #E06E1C 3.19 / 3.09; #FF6B00 2.79 / 2.70. Report 2's 2.73 fits a near-white of about #F9F9F9, which it doesn't state |
| Dark text instead | black: 6.42 (#E06E1C), 7.36 (#FF6B00). A warm near-black #2D2926: 4.40 and 5.05, so "use dark text" still needs a check |
| Type scale | Worked example (1.2/1.25) reproduces all six clamps exactly. 1.333 gives 89.8px ("about 90px"). 1.618^6 × 16 = **287.1px**, so "about 287px" is right |
| Spacing classes | 15 sizes × 3 = **45** |
| Ranges | Spacing clamps run about **375-1440px**; title clamps **360-1120px**. Report 1 right |

## 5. Missed by both (skills)
1. **Rino's own contrast fix goes the wrong way.** L10.md:4: he changes button text from dark to light on the brand colour. On the logo orange, black is 6.42:1, white 3.27:1. btn-solid default, css:217, (light-1 on brand-1) has the same result. (The prototype's exact brand token is not visible.)
2. **S3 and S2 clash:** seo:54 keeps the slogan as a styled paragraph and says "It looks the same"; with a title class it gets the body font unless `use-heading-font` is added.
3. **Old-site redirects fall between skills:** launch:40 delegates redirects to SEO; seo:10 says moving/rebuilding is the "Migration Playbook", which is not provided. seo:66 only covers removed or renamed pages.
4. **Rino agreed the CSS skill should handle contrast better** and said he would look at updating it (X2.md:142). Check for a newer download before editing.
5. **security:13 says "No attack tests"**, so the two-user access test (report 1) needs an explicit exception for your own test accounts.
6. **L36.md:42 shows the run checking the 404 page**, but the launch file has no 404 item, so add it explicitly (both say it is missing from the file, which is right).

## 6. Merged fixes per skill (correct points only)
Phases are from the plan's table (1 Discover ... 9 Maintain).

**S1 design principles: phase 2** (also 3, 4)
- Never invent proof or facts; mark what is missing and block launch.
- Pages in stages (matches 13): services as home page sections first; a page per service only with paid SEO.
- Hero exception to "image on top": headline and button first.
- Sideways rows: don't rely on a hidden scrollbar; visible controls, keyboard access.
- Accessibility numbers: 4.5:1 normal text (3:1 large), targets 24px minimum / 44px touch, pause for motion over 5 s.
- Softer wording: orphans (balance wrapping, check key headings), "more than 4 fields" (rule of thumb). Coloured words: keep only when they carry meaning.
- Optional: urgent-job visitors may arrive cold; phone number high on mobile.
- Fix the typo at :90 (already fixed in the installed copy).

**S2 CSS framework: phase 4** (used in 5)
- Script-check every text/background pair, including solid button and outline hover; pick light or dark text, or the darker brand tone, by ratio. Also check the dark choice.
- Add focus, pressed, disabled; form fields with label, help, error, success; reduced motion; mobile stacking/breakpoints.
- Say that styled non-headings (slogans) add `use-heading-font`.
- Self-host fonts before any public site (18:108).
- Eyebrow: normal case by default, or only where it informs.
- Generate only used classes; in Astro keep the variables and use component styles.
- Optional: cap the ratio; one viewport range. Keep the installed description's extra rule.

**S3 SEO: phases 2 (terms), 3 (titles/text), 5 (markup), 7 (check)**
- Keep the headline as the real H1 and make it name the service; no eyebrow-as-H1.
- Lengths and "one H1" are habits, not Google rules.
- Local basics: Business Profile, LocalBusiness and services, same name/address/phone; breadcrumbs already covered.
- FAQ only with real customer questions (no FAQ rich result since May 2026).
- AI bots: match 13 (also Claude-User, PerplexityBot; check Cloudflare bot settings).
- Add old-site redirects (the referenced Migration Playbook and After-publish check don't exist here).
- Outside WordPress: drop plugin/theme paths and the sitemap point.

**S4 speed: phase 7** (again in 9)
- Lighthouse locally, 3 runs, median; a free API key as backup (keyless call failed today).
- Stop at passing Core Web Vitals (18:14); update 08:40's "goal to 100" if you agree.
- Delayed analytics can lose visits and is not consent.
- Drop caching/PHP advice on static hosting; keep image, font, lazy-load rules.

**Launch checklist: phase 8**
- Require the result file and date, not "yes".
- Add: 404 (made-up URL), thank-you, legal pages, consent, company name/address/CVR, old-site redirects, mail records before a DNS move, backup and rollback, account owners, privacy covering forms/embeds/retention/data agreement.
- Put "run again after the domain move" in the file; give one go / no-go verdict.

**Security check: phase 7, again in 9 and at takeover**
- One backup outside the provider and one tested restore.
- AI access: own least-rights user, end date, revoke at handover.
- Two test accounts, A tries B's records (state the exception to "no attack tests").
- Every finding needs shown proof.
- Without WordPress: keep the method (ask, look only, one fix at a time), take the content from 18.
- Do **not** act on report 2's plugin-scan doubt.

**Handover: end of 8, updated in 9**
- `docs/HANDOVER.md` in the client's private repo (not a page on the site).
- Add run, deploy, roll back, restore, hosting, DNS, backups, account owners ("Unknown" if unanswered; no secrets).
- Add date, known problems, own notes that survive updates; one table per content/field type.
- Drop the `pcl-` prefix.

**Merge: recommendation**
- Keep S1 and S2 separate; send fixed versions as files.
- Don't port S3-S7 one by one. Write one non-WordPress launch check (launch + SEO checks + speed + security; report only, one verdict, evidence) and one HANDOVER.md template.
- SEO writing work and speed fixing rules go into the guide (13/19 and 08), since a report-only check doesn't do them.

