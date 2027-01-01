```javascript
Check this website before launch. Report only: change nothing and fix nothing. The one exception is form tests: tell me first and wait, because they reach the client's inbox and lead list, and mark them "TEST" so they can be told from real leads.
Site: [URL]. Client's lead address: [email]. Old site, if there is one: [URL].

Check each point on the whole site:
1. Forms: each one stores the lead in the database, the owner mail goes to the client's address (not mine) and arrives, the visitor mail arrives, and both come from the client's own domain.
2. Content: broken links (run `npx linkinator <url> --recurse`), typos, test or sample text, stock or AI faces shown as staff, links to a preview or staging address.
3. Pages: favicon, own 404 page (open a made-up address), thank-you page, legal pages, share preview (image, title, description).
4. Search: public pages can be indexed; thank-you, internal and other utility pages are noindex; Search Console is set up and the sitemap submitted.
5. Old site: every old address still works or redirects.
6. Before any DNS move: every mail record (MX, SPF, DKIM, DMARC) is listed and will be copied.
7. Safety: how we roll back the site, where the backup is, and when a restore was last tested.
8. Legal: company name, address and CVR are shown; no non-essential cookie or tracking runs before consent; the privacy text matches what the site really does.
9. Quality: Core Web Vitals pass (run Lighthouse locally 3 times and take the middle score: LCP 2.5 s or less, CLS 0.1 or less; Lighthouse can't measure INP, so ask me to click through the site, or use real-visitor data for the 200 ms limit), text and button contrast, and the site works in Safari, Firefox and on an iPhone.

Answer with one table: point, pass / fail / not checked / does not apply (say why), and the proof (result file, screenshot, command output or URL) with its date. What you can't test yourself (inboxes, a real iPhone, Search Console) is "not checked": tell me exactly what to do and what to send you. Then one verdict: go or no-go. Any fail or not checked means no-go. List the fixes in order of damage, and wait for my OK.
```
