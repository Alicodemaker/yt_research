# ⚡ **Connectric website redesign** · Active · Project 1 (L1–L7)

Full project page with tasks: [Untitled](https://app.notion.com/p/3fd0409facda81c8926ff53abd63b6e2)
> 🎯 Turn [connectric.dk](https://www.connectric.dk/), an electrician in Ishøj, into a professional, lead-generating site for Copenhagen and the surrounding area. Stack: **Astro + Cloudflare Workers + Pages CMS**. Homepage first.
**Status**
- ✅ Homepage demo built (one HTML file), checked on desktop and mobile
- ✅ Repo on GitHub (private) + memory files (`AGENTS.md`, `CLAUDE.md`, `docs/`), L2 done 2026-11-10. Pages CMS is in v1, blog out.
- ✅ Quote form plan (2026-11-11): `docs/quote-form-architecture.md` (Pages Function + Turnstile + D1 backup, email or SMS open). SPEC has a "Confirm with client before launch" list.
- ✅ Green color scheme: `#157F45` brand, `#0F2219` dark, `#4ADE80` accent (love the gradients in "Sådan foregår det")
- ✅ Homepage on Astro + Workers with branch previews; quote form works end to end (Turnstile → D1 → Resend, 2026-11-15)
- ⏳ Waiting for client info: [aut.nr](http://aut.nr/)., CVR, reviews, photos, response time, emergency service, prices, service area, logos, domain access
**Next steps**
1. Send the demo to Connectric and collect the client info
2. Set up the repo: Astro, `CLAUDE.md`, `docs/design-system.md` and a plan file (L1–L2)
3. Rebuild the homepage as Astro components and check it with screenshots (L3–L4)
4. ✅ Quote form works: `docs/quote-form-architecture.md` (Worker API route + Turnstile + D1 + Resend email)
5. Pages CMS so the client can edit services, FAQ, reviews and contact info (L5)
6. Deploy to Cloudflare Workers (✅ preview live) and connect [connectric.dk](http://connectric.dk/) through DNS (L6)
7. Local SEO: Google Business Profile, schema, meta tags, sitemap, analytics (L7)
8. Subpages: one per service, area pages, Om os, Kontakt, privacy policy
**References:** [kbh-el-service.dk](https://kbh-el-service.dk/) · [uggerly.dk](https://uggerly.dk/) · [kehgruppen.dk](https://www.kehgruppen.dk/)
- ▸ connectric questions to aziz (probably outdated)
  - ▸ list of needed info
    Hej [navn],
    Her er et første udkast til jeres nye hjemmeside:
[https://connectric.alistudio.workers.dev](https://connectric.alistudio.workers.dev/)
    Siden er ikke offentlig endnu og kan ikke findes på Google.
    De gule felter er oplysninger, jeg mangler fra jer. Jeg har ikke selv fundet på tal, anmeldelser eller løfter, så alt gult skal bekræftes eller rettes, før siden går live.
    Kan I sende mig svar på følgende?
    1. Autorisationsnummer ([aut.nr](http://aut.nr/).)
    2. Er I forsikret, og må vi skrive det?
    3. Hvor hurtigt svarer I typisk på henvendelser?
    4. Har I akutvagt? Hvis ja, hvornår?
    5. Timepris og kørselspris (eller skal priser ikke stå på siden?)
    6. Hvilke byer/områder kører I i? (Tjek listen på siden)
    7. Hvordan vil I modtage billeder fra kunder: SMS, e-mail eller andet?
    8. Kommer I gratis ud og giver tilbud på større opgaver?
    9. Telefonnummer, e-mail, adresse og åbningstider: er de rigtige?
    10. Link til jeres Google-profil, så jeg kan bruge jeres rigtige anmeldelser
    11. Billeder af jer/teamet og gerne varevognen, da rigtige billeder giver mest tillid
    12. Erhvervskunder, hvis logo må vises på siden (kun med deres tilladelse)
    Skriv også gerne, hvis der er noget, I vil have ændret: tekster, ydelser eller rækkefølge.
    Formularen virker ikke endnu, så foreløbig skal kunder ringe. Den kobler jeg på, når I har svaret.
    Venlig hilsen
Ali
