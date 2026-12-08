# 📈 **11 · Launch & monitoring**

> 🎯 **Goal:** know what users do, catch errors before they report them, and keep them coming back.
**Before launch checklist**
- [ ] PostHog analytics with the key events (signup, onboarding done, the main action)
- [ ] Sentry error tracking (send a test error to check it works)
- [ ] Emails: welcome, a nudge after 7 inactive days, a few feature-tip emails over the first 2 weeks (Loops or Resend)
- [ ] Feedback board with upvotes, easy to find inside the app
- [ ] Google + Apple sign-in (Raroque's signups went from 40–60% to about 100% after adding them)
- [ ] Legal pages + cookie banner (you're in the EU, so GDPR applies) — reviewed by a human
- [ ] SEO basics: titles, meta descriptions, OG images, sitemap, robots.txt, llms.txt
- [ ] Landing page that sells the outcome
**After launch**
- **North-star metric: week-1 retention.** Judge every feature and onboarding change by whether it moves this number.
- Launch out of beta when testers keep coming back for several days.
- **Daily automation:** a scheduled agent pulls new Sentry errors, fixes the ones it's confident about and opens PRs for you to review.
- **SEO as a scheduled agent:** give it one goal (more search clicks) and a measuring tool (Search Console, Bing Webmaster Tools, analytics) so it keeps what moves the number and drops the rest; a short daily report.
- Find the moment users already come back for on their own, and make that moment the best part of the product.
- Retention comes from removing friction and fixing small annoyances. New features are optional and off by default.
- **Close the loop on requests:** link every feature request and bug report to its ticket (the support thread or email URL). When it ships, message each person who asked, before any wider announcement.
- **Getting the right traffic** (content, short-form video, launch platforms, YouTube funnel, what converts): see [19 · Marketing & traffic](19-marketing-traffic.md).
