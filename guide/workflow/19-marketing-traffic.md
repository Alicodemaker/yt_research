# 📣 **19 · Marketing & traffic**

> 🎯 **Goal:** bring the right people to your site or app and turn them into customers, and know which source does it.
**Scope:** SEO and AI search, content and short-form video, YouTube as a funnel to your site, launch platforms, email, analytics. Growing a creator channel for its own sake is out.
**Already in the guide (don't repeat here)**
- Validate demand and study how competitors get customers: toggle 3 (waitlist, "seen" vs "guessed").
- Conversion on the page (CTA, pricing, onboarding, share loop): toggle 5 "Conversion psychology" and toggle 13 "One or two actions per page".
- SEO basics, analytics events, launch emails, scheduled SEO agent: toggle 11. Google's own SEO rules: `sources.md` "Google: SEO starter guide".
- Local trust, Google Business Profile, reviews, AI crawlers, `llms.txt` (unverified): toggle 13.
- Cookie consent for analytics and marketing, newsletter opt-in: toggles 13 and 18.
**Steps**
1. **Pick one goal, one audience, one measure** before any content: who are you trying to reach, what should they do, how will you measure it. Reach (awareness) and depth (signups, meetings) trade off; optimise one (Victor Gao).
2. **Find the format before you make the content.** Look for outliers in your niche: videos with many views from a small account (the video, not the audience, was the reason). Pick a format with high demand and few good videos. The window closes once everyone copies it, so move early.
3. **Three ways to win a format:** make the best video in it (the best is what your audience prefers, not the highest production), take a proven format into your own niche (for example "$1 vs $X" turned into "$1 vs million-dollar engineer"), or scale it through many creators.
4. **Run an outlier finder weekly with Claude:** a watch list of about 30 small accounts in your niche; it scrapes their reels, scores each by views against that creator's median, explains why it worked and rates the fit out of 10. You pick, script and test. Claimed cost about 10 cents a run; audit the list monthly.
5. **Study winners on the paid side too:** in the Meta Ads Library, filter to video ads and take the longest-running ones (still running means it is making money). Have an agent break each video into hook, situation, problem, proof, offer, risk reversal and CTA, and store them as a folder database, ads and YouTube kept apart, plus a "why it worked" note each. Don't trust it until you have 10–20 of each; the tool misjudged some things (a real voice called AI, confidence 0.54), so check its findings.
6. **YouTube as a funnel to your site** (for experts who want clients, not entertainment channels). Order: topic → packaging → script → record → extras → edit.
   - **Topic first** (about 80% of success): connect a YouTube research tool (VidIQ) to Claude; ask for the best topics your exact clients search for, with searches, competition and what ranks. Use a thinking model, give it a goal, and override what doesn't fit.
   - **Title and thumbnail before the script:** if you can't write a title and thumbnail you'd click, the idea isn't ready. Keep the title almost word for word on the search phrase; ask for five thumbnail concepts from what works in the niche.
   - **Bookend rule for the script:** you give the first 10% (stories, results, contrarian takes; dictate, then let Claude interview you for a unique angle), the AI writes the middle 80%, you rewrite the last 10%. Run a proofreading skill in between to remove repeated ideas and AI phrasing.
   - Put the visual effort in the first 30 seconds, where most viewers leave: B-roll, motion graphics, soft music. Optional.
   - Editing the reel or Short with an agent: Nate Herk's Herk Edit Kit ([github.com/nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit); full entry in AI tools → AI Skills). Optional; not tested.
7. **Short-form creator program** (Composio's, as Gao describes it): inexperienced, cheap creators, each on a new account made only for the product, 1–3 videos a day, base pay per post plus performance bonuses. You supply scripts, references and overlays so they only film. Creators own the accounts. Referral bonuses recruit more creators. Cheaper than paid ads for reach; other creators then post about you unpaid.
8. **Launch platforms** (Elie Steinbock's order):
   - Organise the Product Hunt launch like a campaign: a launch on X, your email list, friends who have older accounts. Aim for the day's top 5 early; organic votes follow if the product is interesting.
   - Listing on a directory or "alternatives" site that people already browse drove traffic, email signups and sponsor income for him.
   - Open-source plus a GitHub star base brings attention; a fast, simple product that shows a clear trend can be built in a day, but selling (distribution) is the hard part.
   - Paid promotion of videos bought views but not good viewers; his organic videos did better.
9. **Measure what brings traffic and what converts.** Organic video can't carry a link, so tracking is weak. Pull the creator-tracking tool and PostHog into Claude each morning for 30 days / 7 days / yesterday: views, posts, creators active, signups per day, activation. Add "how did you hear about us?" to signup. Views up and signups flat → look at which formats bring empty views; a creator named in the survey → pay them more; a format under test → watch signups for a few days. Decide, then double down or kill the format.
> ⚠️ **Not checked:** all numbers (350 million views, about $1 CPM, signups per day, costs) are the creators' own claims. Product Hunt's vote rules (older accounts) are not in 📚 Docs.
- ▸ ⚠️ Pitfalls
  - Views that don't convert: a viral format for the wrong audience.
  - Picking the topic by guessing, or letting AI write the whole script with none of you in it.
  - Copying a competitor's ad without checking why it ran long.
  - Buying promoted views and reading them as real interest.
