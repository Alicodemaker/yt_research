---
title: "How I get my apps to fix themselves overnight (short)"
link: https://www.youtube.com/watch?v=aBkrvImmGyQ
status: Filed
note: "Guide: 11-launch-monitoring — short"
added: 2026-11-24
---

Is it possible to make a truly bug-free
app? Probably not, but you can get
really, really close. Here's the setup I
use to proactively fix bugs before users
even report them. I'm using Sentry for
all my crash logs. Every time an app
crashes, Sentry shows me what the user
was doing, which device they were on,
and the exact line that broke it. But
instead of waiting for support emails, I
automated it. I have a daily automation
in Code X that pulls all the new crash
logs from Sentry, identifies the issues,
fixes it, and opens a [music] PR for me
to review. And I review the PR at the
end of the day and deploy the fix. Now I
don't have to wait for the users to
email me that the app crashed. [music]
I'm already ahead of it because of this
workflow. Workflow automations like this
are the future of debugging, and if you
don't have something like this set up,
there's no reason [music] not to. I
build productivity apps and share
everything I'm learning here, so follow
along for more tips like this.
