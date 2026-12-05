---
title: "I've changed how I build software"
link: https://www.youtube.com/watch?v=jKSsUUHIDqg
status: Filed
note: "Guide: 09-code-review — the forgotten-auth story, cross-model plan check"
added: 2026-11-24
---

I've been shipping a lot lately. It
finally feels like I have a solid
workflow that takes me from idea to an
actual finished polished product. In the
next month and a half, I'm going to be
launching four products, three of which
I'm going to be sharing with you today,
but I'm also going to be sharing with
you the tech stack that I'm using now.
Yes, the tech stack has changed. I know,
another tech stack video. Mike keeps
changing his tech stack. It is what it
is, and it is for the better. I'm also
going to be sharing with you the tools
that I use, the AI harnesses that I use,
and I'm going to show you how I use my
favorite models. GPT 5.4 and Slope is
4.6. So, you're going to know the
products, the tools, the tech stack, the
model usage. You're going to get all of
that in today's video. So, before we get
started, ladies and gents, a quick word
from today's sponsor. Ladies and gents,
we're at the Greptile office, and if
you're a fan of my channel, you've been
watching my videos, you know I love
Greptile. Greptile's the reason I ship
quality code. AI slob gets eviscerated
when I use Greptile. So, I flew all the
way to SF to their office again to thank
them personally. Let's go do it.
All right, well, I got a nice office.
You see, big white space.
Let's meet the team.
Thank you, team.
Tough crowd, but here's a quick example
of how Greptile saved the day. So, I was
working on a feature and I removed
authentication on my endpoints
purposefully just so I can test quickly
without having to worry about auth. As I
continued to work on the feature, I
completely forgot about auth and I made
this PR. Now, while I was testing this
locally, it was working perfectly fine.
So, there was this part of me where I
was like, maybe I should just merge this
to main, but I was like, no, I'm going
to follow my workflow. I made a PR. And
in making the PR, the Greptile bot
caught the fact that I did not
authenticate my endpoints and therefore
gave me a confidence score of one out of
five. Cloud code did not remind me of
this, Codex did not remind me of this,
but Greptile caught this in the review
process. That's why, ladies and
gentlemen, if you haven't already,
you're going to click the link in the
description and check out Grim Tide.
They have a generous free tier and once
you get started, believe me, you won't
stop. Check them out down below at
rasmike.link/grim
tide. First things first, let's talk
about the products that I'm building.
I'm going to share with you three of
them cuz one of them is super top
secret. The first one is feedback AI.
Now imagine you have an amazing web app
that you really really like and you want
to suggest feedback or you want features
built and the developer team, maybe they
don't care, maybe they're too busy,
maybe they're overwhelmed, maybe they're
on vacation. Feedback allows the users
to build features and then the user can
submit that feature as a feedback. So,
instead of just a PR, imagine it was a
PR, it was a preview build and the app
builders, the the the ones who made the
web app, got also the back and forth
prompts that you had, that you made with
the AI. Better I show you than tell you,
right? So, let's say I have an app
called React 19 demo. This is my app and
I've set up this app on feedback.
Basically, what it looks like is as an
app owner, I can add a slack bot or a
discord bot in my community that you my
user can interact with or I can set up
this script and this widget will
basically live in my web app. And I'll
just give you an example what this would
look like. So, notice on this app, I see
this lightning bolt widget. I can share
my feedback for my React 19 demo app.
Assume it was this app right here. I can
enter my name and my email and I can
type in my feedback. When a user types
in their feedback, I'm just going to
show you what it looks like. When a user
types in their feedback, it's going to
take them to a page that looks like
this. And this page, basically, you can
think of this as a vibe coding platform.
What's going to happen is my project
repo is going to be forked in a sandbox.
Shout out to Daytona, amazing sandbox
platform. And then all like the packages
are going to be installed, etc. etc. And
then it's going to also install an
agent, and you can select whether you
want open code, pie, cloud code, or
codex. I think for this app I selected
open code. And then once all of that is
set up, the user can go back and forth
with the agent, build out the feature,
and once the feature's built out, once
the feature is ready, then they can
submit feedback. So, instead of just
getting PRs on your app, you're going to
get a PR, you're going to get prompts,
you're going to get an actual build, and
you're going to get a preview. So, to me
this is like PR 2.0. Now, this might not
make sense for every product. I think
your users have to love your product so
much for them to go out of their way to
build out features, but I had an idea
and I wanted to build it. So, let's say
we have our app here. I'm going to say,
"Add a nav bar." Right? I'm going to hit
enter, and basically what happens is the
architecture of the app, the way this
works is there is an agent that I'm
chatting with, like a chatbot that I'm
chatting with, and that chatbot
communicates with the open code agent.
Now, what the chatbot does is it
actually formulates the prompt. So, I
said add a prompt, but really what the
chat agent did is it has access to the
files, so it reads the code base, it
identifies what needs to get changed,
and then it writes out a thorough
prompt, then sends it to the coding
agent. And the reason behind this or the
methodology behind this is I'm assuming
that the people who would use this,
users who are requesting features, going
to be lazy promters. So, why not give
the agent more umph so it can do the
right job faster. And there you have it.
I have my beautiful nav bar here. I also
have a preview here. I have like the
file system here. I can see all the
folders to my code base. I have a
terminal here where I can type in LS
-LA, and I also have a diagnostics tab
where I see all the things that are
happening in the sandbox. That was app
number one. Let me know in the comments
down below what you think. App number
two, this one is a bit more silly. This
one's actually live right now. You can
mess with it. There's a free tier. And
basically what PassKit does is it allows
you to create Apple passes that you can,
you know, send to people to download and
then you can send a message. So, let's
create a quick pass. We're going to call
this the Ross Mike Pass. It's going to
have my website URL. Let's say this is
for my cafe. And I'm just going to leave
this dummy data here. I'm just going to
upload a logo. Let's say we want to have
the Convex logo. I'm going to upload
that. And then for the main image, let's
just have this picture of me and the
homies. I'm going to upload that and you
can see like what the pass is going to
look like once it's generated. I'm going
to click on create pass. Now, here's the
thing. Generating Apple passes are
actually pretty difficult because Apple
specification with how the images have
to be. So, there's a lot of image
processing that happens and I'm using
ImageKit under the hood. But, I have my
pass created. Now, I'm going to click on
share. And this is basically like a
share page where you can send this to
people. So, I'm going to take my iPhone
and I'm going to download this pass. And
what you're going to see is I'm taken to
the same page. And if I scroll down, I
should see a download pass. It should
probably be up top, but it's download
for below. And then I can see my pass
there. I'm going to add my pass. Now,
I'm going to show you the cool part of
this app. So, now that I have my pass
downloaded, first and foremost, I have
an API so your agent can create the
passes for you. I also have like an
analytics dashboard. We can see one pass
was created, one was installed, but no
messages have been sent. We're going to
go to notifications and I'm going to put
my phone I'm going to show you in a
second. I'm going to type in yo
and hit send.
And you're going to see the notification
in just a few There you go. Boo-ya. You
can see the notification there. Now, why
did I build this up? A friend shared an
idea, we started working on it, it fell
off, and then I remember the code base
was pretty large, and I had a lot of
cool tools that I used, and I use like
GPT 5.3 codex to migrate this to use
convex and autumn for payments. I'm
actually using autumn for payments. And
in terms of payments, your first pass is
free, 15,000 notifications a month free,
and if you want to pay me, it's $29 a
month for three passes. Again, this is
one of those random idea apps that I
just wanted to get out there. So, Pass
Buddy is live. And the third one, I
won't talk too much about it. There's
actual customers using this right now,
so it's early beta stage, but this is
basically an app for you to deploy voice
agents that people can call. Now, with
all this out the way, what tech stack is
powering all these tools? I've changed.
Ladies and gents, I've changed. The
React guy, the Next.js guy has finally
been Svelte-pilled. I've been using
Svelte and convex a lot lately, and
majority of the Svelte code is generated
by AI. I'm actually writing none of it.
But by using it so much, I kind of have
a good understanding of how Svelte
works, and every app I've just been
building with Svelte is just performant.
It's fast, it's snappy, it it feels
good, and the agents, I don't know if
this is a recent thing, but they seem to
be really good with Svelte in
combination with convex. Now, some of
you are probably already saying, "What
are you using for auth and payments?"
And here is one pro to using convex. And
I know some of you are probably going to
be like, "Oh, you work at convex. Of
course, you're going to shill convex."
First and foremost, go to my repo, go to
my GitHub, and look at every project
I've shipped in the last couple months.
All I've been using is convex, and
there's a reason why. If you go on
Google and search convex components, we
have a component system. Now, component
might not be the best name, to be
honest, it should be named plugins, but
say I wanted to use Stripe with convex,
right? Stripe payments. There's a
component. And basically, what a
component is, it's literally code. Code.
I can just copy the code. I can NPM
install the code. The code will live in
my Convex directory, and I have Stripe
payments out the box done for me. In
this case, I wanted to have usage-based
billing. I want to use Autumn. Autumn
has a component. Let's say I wanted to
do emails. Resend has a component. And
for auth, I wanted to use the big league
auth, WorkOS. WorkOS has a component.
And guess what? All I did was NPM
install. I copy the link to the docs. I
pass it to the agent and say, "Set this
up." And every time, it one-shots it.
So, my tech stack, ladies and gents, is
SvelteKit,
Convex, WorkOS, and between Stripe and
Autumn. If I need usage-based billing, I
will use Autumn. It's actually a pretty
good wrapper of Stripe. And yes, this
has changed, and this might change in
the future. But right now, ladies and
gents, I have been enjoying SvelteKit
and Convex with Convex components.
Again, the reason why I'm such a big
proponent of Convex is the component
system allowed me to integrate
third-party software easily. And here's
the thing, it's maintained by somebody
else, right? In this case, the WorkOS
auth component is maintained by the
Convex team, right? If you go to the
Stripe component, heck, that's my job.
I'm supposed to make sure the Stripe
component works always, right? So, you
have other people maintaining this code
for you, making sure it's the best
possible code to exist. And all I have
to do is NPM install it. So, it it's a
no-brainer for me to use this stack, to
work with this stack. And the last three
products that I showed you, except
Passbuddy. Passbuddy does use Next.js,
Feedback Biscuit, and this other app I'm
working on, the top-secret one, they're
all using SvelteKit, and we love it.
Now, for tools, ladies and gents, I've
left Ghostie. I'm using Cmux. And the
reason why I'm using Cmux is I was at
Theo's house when I was in SF, hanging
with him and Ben, and I saw Ben using
Cmux, and I had like eight different
ghosty tabs, and my man had a sidebar on
what looked like a ghosty terminal. I'm
like, "What's that?" And he's like,
"This is tmux." And then I started to
see all the cool hot keys you can set
up, and like I can like close the
sidebar, I can create something new.
Tmux has literally changed how I use
both Claude Code and Codex. It is my
main driver. And like I tried to use
tmux alone, but sometimes when I want to
edit code, I like I use Vim, but I'm not
really big fan of Vim, to be honest. And
this is where a cursor is still
beautiful. I still love Cursor. Now, I
know the Cursor team probably wants to
kill the IDE and wants to go fully
agentic Codex-style app, but I really
enjoy this editor. And here's the thing,
I don't I It's not like I have to pick
between editor and the agentic
development experience. Cursor was
actually one of the first ones to have
just the agent tab, and then you can
have the code on the right or the diff
on the right. So, it's not like I'm
missing anything. But the one con with
Cursor is Cursor is pretty expensive, if
I'm going to be honest with you. And I
don't have any stats to back this next
point up, but I almost feel like I get a
better result when I'm using the Codex
CLI versus when I'm using Codex on
Cursor. Again, this is purely vibes. I
could be wrong, I could be biased, but I
do love using Cursor, especially when I
need to read the code, review the code,
or heck, I feel like writing some code
like a boomer. It just feels great. So,
between tmux and Cursor, I'm not going
to lie, I'm a bot, man. I can ship
really fast. And lately, I've been
working on four or five apps
simultaneously, and it just feels like
I'm in flow state. But I'm still part of
the camp where I really, really miss
writing code by hand. Now, finally, the
models. I'm using both Slop as 4.6 and
GPT 5.4. I will say I've been using 5.4
a lot more for any sort of functionality
and 4.6 gets used for front-end. What's
interesting is I had this pretty big
feature that I wanted to work on. So, I
told both GPT 5.4 and Opus 4.6 to
generate a plan. And then, I looked at
GPT's plan and it was much better, but I
wanted to confirm with Opus if it
thought the same way. So, I copied the
plan over and I told Opus, "What do you
think of this plan?" And Opus said,
"This is a better plan. Cleaner
separations, proper run life cycle, and
insight about replacing SSH on dispatch
side, too." So, like, it admitted that
the Codex plan was better. And I'm not
going to act like Codex is not the
better model, or should I say sorry, GPT
5.4 it is the better model. But, I will
say in terms of usage, Opus, I think
it's cuz it's faster or what it is, I
don't know what it is, but Opus is
funner to use. Like, I can keep going
back and forth with Opus. Codex is a
little boring. Again, I don't know how
to quantify fun and boring. I'm just
telling you my personal experience, but
I use both. So, I have them side by side
on tmux. I'll have Cloud Code on the
left, Codex on the right. I'll have my
terminal down below. And then, like,
again, if I really want to look at some
code, then I'll pop Vim open and then I
can read the code here, but I usually
prefer to use Cursor, if I'm going to be
honest. But, yeah, that's pretty much
it. You know the products I'm launching,
you know the tech stack I'm using, you
know the tools that I'm using, and you
know how I'm using the models. I'm
curious to hear how you're using all
these things. Have you been shipping a
lot? Have you been shipping less? What
are your thoughts? Let me know in the
comments down below. Thank you so much
for watching this video. I've been Ross,
you've been awesome. I'll see you in the
next one. Peace.
