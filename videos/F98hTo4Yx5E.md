---
title: "My Agentic Workflow with GPT 6 Astra"
link: https://www.youtube.com/watch?v=F98hTo4Yx5E
status: Filed
note: "Guide: 08-testing-verification — performance + security audits"
added: 2026-11-24
---

It's been 24 hours since the normies
like you and me have gotten access to
GPT6 Astra. Unlike the other
influencers, I literally got my hands on
it yesterday. But in the last 24 hours,
I've been going max prestige on this
model. I mean, I've been going so hard
that I blew through my usage on a $200 a
month plan. But that being said, today's
video, I got a couple cool things for
you. I'm actually going to show you what
real work looks like on GPT6 Astra. So,
if you've watched the 3D demos, if
you've watched the game demos, if you've
watched the different random demos that
are cool but not really useful to you
and me, then this video is for you. Sit
back and relax. We're going to talk
about a general overview. I'm going to
show you some of the things that I did
like a performance update, security
audit, helping me set up analytics for
some of my apps, building a hardware
startup. This idea that I had yesterday,
I started to work on it with Astra and
it actually might come to life. How is
it with UI? Is it any good? Is it bad?
Also, I'm going to show you what I did
with experimenting with different
architecture and running tests. I'm also
going to show you how its computer use
capabilities are. What about Faval 5.1?
How does it compare? And what the
permanent underclass will be like
because most of us did not get access to
the model until yesterday. Today's video
is jam-packed. Get your popcorn, get
your snacks, sit down. Let's get into
it. So, first things first, a general
overview. This model is incredible,
right? It's incredible. If you just
search GPT6 Astra on Twitter, you see
all these crazy demos of all the crazy
things people are doing with Blender,
with CAD, like you know, like all these
games that they're making. It's
incredible. So, no doubt as a general
purpose model, this thing is amazing.
Now, when it comes to pricing, we've
entered state-of-the-art pricing. We've
entered big boy pricing. $10 per million
tokens in, $50 per million tokens out.
same pricing as Fable, but I will say
this, you're getting you're getting your
money's worth with the $200
subscription. If you watched my previous
one of my last few videos, I said the
Codex sub is the best sub for your buck.
And with Astra now, it really is the
best value for your money. But that
being said, how did the model perform?
There's a couple PRs I'm going to open
for you. First, let's talk about
performance updates. So, there's this
app that I've been working on called
Bezel. I'm probably going to rename it
soon cuz a lot of you have been roasting
me for the name. And bezel is basically
a way to connect your agents to memory,
email, money, texting, a computer,
sandbox, and connectors. But you can
connect multiple agents to the same
account. So if I have memory from
communications with my one agent, my
other agent can access it. If I have
given my agent access to a credit card
on cloud code, guess what? I don't have
to set it up again on my open claw or my
Hermes or my Eve agent. Right? So you
set this up one time. It's one MCP
server. Give it access to your agents.
You can do a whole bunch of stuff. Now,
the performance updates that we made is
the loading of the pages was pretty
slow. And that's because there's a lot
of things going on, right? Like when I
click on memory, cards, finance, chest,
there's a lot of stuff here going on.
Now, this is snappy. If you notice, like
we're going through it right now. It was
not like this. It was actually pretty
terrible. And I asked Astra to do a
performance audit and to see if it can
make my navigation faster. And it worked
on it. It worked on it for some time.
And look at the difference it made. The
page before was it took 815 milliseconds
for it to load. Now it's 60
milliseconds. Email took 817
milliseconds to load. Now it's 61.
Skills page took 893 milliseconds to
load. 74. Literally 90% drops, right?
And I even have a before and after
screenshot. You can see here before.
This is the first thing that you see
after. It's pretty instant. So, this was
one prompt, right? It not only delivered
on what I said, but it proved with tests
that the speeds were exactly that it
guaranteed. So, my app is pretty snappy
right now. Look, I'll I'll I'll tell you
what I'm about to click. Click
click
click click click click
click. So, pretty snappy. So that's one
of the first things that I tried using
the model for is making my apps more
performant. So I encourage you. I even
ran a test on Pluto and it's made things
again much snappier. Like these used to
take a long time to load and now they're
very quick and snappy. So if you have
any web apps that you're building, one
of the first things I would do is get it
to update the performance. Get it to
make it faster. Look, that's the guy who
uses his agent's native search tool and
not firecrawl.
[laughter]
>> It's embarrassing in the great age of AI
to be using the agents web fetch tool
when firecrawl exists. Literally, every
agent that I set up uses firecall and
it's this simple. You go to
firecrawl.dev, dev. You click this
button, you copy the prompt
automatically, and then you literally go
to your agent of choice, paste, and hit
enter, and firecall is going to be set
up instantly. Or you can set up the
plug-in on codeex. Now, why is firecross
search really good? First and foremost,
you're getting structured and ranked
results. But the most importantly, you
can pull from the web, you can get news,
you can get image results with sources
cited. Now, there's this benchmark
called AA omniscience benchmark score.
And it's a score that basically checks
the reliability, the accuracy of an AI
model recalling facts and avoiding
making things up. When it comes to that
benchmark, guess who ranks first?
Firecrawl search. Just look how fast
this is. I'm going to ask any news on
now stock today. This stock I've been
holding for some time. I click search
and look how quickly not only did I get
web results, but I got news results as
well. And if I look at how the data is
structured, this is easy for an agent to
digest. But that's not all. If you're a
developer or a fellow agentic engineer,
then their specialized developer index
is the thing to sweeten the deal. What
this essentially is is 70 plus million
artifacts across readings, pull
requests, and issues. Basically, you
give this to your coding agent, and it's
going to start performing better. It's
literally 2026. I beg you, stop using
the native web fetch tool. set up fire
call with just a few clicks. You can
check them out. The link is in the
description. Tell them Mike sent you.
Let's get back to the video. Second
thing I worked on was a security audit.
I asked it to review my app and to find
all the security things that can be
fixed and it found a couple of things.
One of the things that it did was a
dependency audit. It found one high-risk
one and two moderate packages. Another
one was concurred reminder claims. Both
workers claimed the same role. This
could have been bad at scale, but
instead now it's been fixed, right? So,
it took some time with the security
audit, but I'm very surprised with the
results and some of the things that it
caught was a lifesaver. So, I recommend
when using Astra, run a security audit
on all your apps. Now, this is
something, by the way, you can't really
do with Fable cuz Fable is going to flag
this and say, "No, use Opus 5 and Opus 5
is garbage, right?" So, this is a big
win for Astra. Another thing that I did
last night that was pretty incredible
and this is because I literally it
literally set up everything for Ruth. I
wanted to have post hog analytics traces
all that type of stuff like the whole
nines. I wanted multiple dashboards. I
wanted a full bird's eye view on usage
of my app things failing and all that
stuff. And I'm using Verscell as the
deployment platform. And Verscell has
these integrations. If you've ever used
Verscell, highly recommend you look at
the integrations cuz you can set up Post
Hog, Clerk, Brain Trust, Neon, thousands
of other like okay, I don't know if it's
actually thousands, but a bunch of other
cool integrations and I don't even have
to leave uh the platform for billing,
right? So, I told my agent that and
basically it set up Post Hog for me. It
created all the dashboards. It created
all the events. It wrote all the code.
Gave me a PR. I merged it and it gave me
a URL. I opened the URL and I have
analytics. I have dashboards. I have
very important information for my app.
It even set up web analytics, product
analytics, all these different things,
right? And this is all one prompt. To
me, this is more impressive than the 3D
game stuff because the game stuff is
cool, but it's not useful to me. We
about to have GTA 6. I don't need, you
know, first-person shooter. But what I
do need is analytics set up the right
way. And as someone who's works as an
engineer who's written code by hand,
this stuff is kind of annoying to do,
but it did it so flawlessly. Okay,
number five, building my hardware at a
startup. Now, don't judge me for this. I
know every single week I have a new
startup idea. I'm about to share, you
know, my dreams. So, please do not make
fun of me. Let me open up Codex here.
The Codex guy. I want to build like a
HomePod speaker, but the speaker runs
Pluto, right? I really like the HomePod
look. I I love like I would love to have
like that Siri glow as it talks. So, I
just, you know, I wanted to mess around
and see what this look like. And I told
it to create a HomePod like speaker and
it used Blender and this is what it
created. But then I asked it, I'm like,
"Oh, what would it look like to run
Pluto on an actual speaker and it gave
me a mini architecture diagram?" And it
told me the parts I can buy to actually
work on this. And then I asked it, okay,
can you find Amazon.ca link so I can set
this up? Budget $500. I could get
something to work. And then I asked it,
can you use Blender to show me how the
setup works? and he used Blender and it
laid it out for me. And if I were to
open Blender right now, you would see
this is the beginning of my hardware
startup. Like this is so impressive to
me. This is going to allow me to start
taking hardware seriously. Like this has
given me the confidence. I I bought a
bunch of these things. I I feel like I
could actually build this. I could
actually get a prototype working. And
who knows, this could be a startup, a
business. I could get some investment. I
could raise money. Like this was not
something that I would think was
possible for someone who's just been in
software, but like I now have the
confidence to dillydally in hardware and
it's all because of Astra, right? And I
even asked what code changes would I
need to make to make it work. And it's
giving me some examples. And guess what?
I even have a PR ready for this to work
on my speaker. So, make sure you're
subscribed, by the way, cuz I will do a
video on me building this out. But I
want to encourage you to really think
bigger, right? Like, and that's a video,
a separate video I have coming up. But
like, with this level of intelligence
accessible to us now, I really encourage
you to think bigger. If you're just
making slop landing pages, it's really a
sad use of intelligence, right? Like, I
think you should push to learn new
things. You should push to try new
things. It really is a great time to be
alive if you are a builder at heart. And
this is one of the things where I'm
going to be using Astra with Blender a
lot, but not just to, you know, make me
a a train. No, I'm going to actually use
it to build stuff. Now, number six, UI.
I have mixed feelings when it comes to
UI. I'm just going to open a couple
pages for us to look at. So, I'm in the
process of rebranding Bezel and I wanted
to create a cute character for Bezel. By
the way, one thing that Codex is great
at with the new model and the image gen,
I asked Astra to animate these
characters I've generated using chat
GBT. And look how cute this is. And this
is all code, by the way. This is
literally all code. And I want to do a
rebrand with bezel with these
characters. And I asked it to create a
landing page. And it created this. Now,
this is pretty good. Like for an open AI
model to create UI like this, this is
not too bad. But it has that OpenAI
smell. What do I mean by that? It loves
these all caps text headers at the top.
It just loves it. Like it does it here.
It does it here. It does it here. It
just It loves It loves It loves It does
it here. It does it here. So, and and
like the button and the border, it's a
little ah it's better. It's much better.
And then this was a second prompt where
I was like, "Use this font and do these
things and clean this up." And you could
see like it it looks a tad bit better.
But then this was one shot generated.
This is actually beautiful. Now I found
that when I give Astra a reference,
meaning whether it's an image or some
colors or some inspo, it actually does
pretty well. So this is it doing it
itself. This is with the info and
ultimately this is the refined version,
right? So, Astra is definitely leaps
ahead of Soul and all the other OpenAI
models when it comes to UI. I don't know
if I would say it's the best or it's
better than Fable, but if I had to pick
between Astra and Fable and I can only
use one model for everything, UI is not
the big thing that's going to make me
shift over to Fable cuz Astra is decent
at it. There's still like certain things
that it does wrong, but you just have to
clear it up yourself. Another thing like
I said like these character animations
were done by Astra and this is really
cute right so I think with a little bit
of guidance and leading Astra is a good
enough model for when it comes to UI now
this is an open PR I have where for
those of you again who don't know bezel
it's an MCP server and I wanted to
experiment what it would look like if we
added code mod into our MCP but I didn't
want to just make the switch. I wanted
it to do tests. So, it did a bunch of
tests at first, right? It did a direct
cost versus code mod cost. And we
noticed that, okay, in some places code
mod was actually cheaper, but in other
cases it was much more expensive. Then I
asked it to do like a hybrid, like maybe
sometimes we do code mod, sometimes we
just do a direct call and that seemed to
be the better option. Right? Here's the
thing. I just had this hypothesis. I go
to the Codex agent and I'm just telling
it my thoughts and I'm asking it to run
experiments. It did this all by itself.
Gave me a PR with results to review to
think about. Even right here, I have a
report. If I click on full report,
there's a full report for me to read and
understand the experiment that it run
and if it makes sense to make this
switch. So from an engineering
perspective, from an architecture
perspective, if I've built my app a
certain way and it's not really good for
scale or costs are not, you know, the
costs are really high or whatever it is,
like there's just some change I want to
make, this model is great to discuss
with. Now, I definitely think it helps
when you have domain knowledge, but if
you do have domain knowledge, this is
one of the best agents to peer program
with, the best models in my opinion to
peer program with. So, I encourage you
if you've built your app another way, a
certain way, and you wanted to migrate
to a different architecture, Astra is
the one. It's making me really think I
don't know if I'm ready to make the
switch just because the cost savings and
even the latency savings are not high
enough for me to have to switch the
architecture and then wait if there's a
new class of bugs. But, nonetheless,
this is something I have in my mind and
maybe I do make the switch sometime.
Next, computer use. Now, there was this
one tweet that I saw that was actually
incredible. I'm just going to play the
video. He prompts, "Can you find a piano
online and play Yurum's uh Yuruma's
reverse reverse flow in your computer?"
I I apologize. I just I That was really
bad, wasn't it?
Look at that.
This is computer use.
Yeah, Astra is just in a league in a
league of its own. Another thing that I
want to try out and I saw someone do
this on Twitter, but I want to try this
live. So, what we're going to do is
we're going to go on Canva. So, I asked
it to do the following. I gave it
picture of myself and I said, "Paint me
on Canva. It's open on Helium browser."
And I just want you to see what's about
to happen. So, a little confusion was
made where it actually generated a
picture, a painting of me, and then I
told it, "No, I want you to paint using
Canva on Canva." I probably should have
just said painting using Canva, but
anyway, it understood that it's now
changed the background and it's
literally about to start painting. Oh,
it's painting. It's painting.
Okay, let's see. Let's see what it does.
Now, while this is working, let's talk
about the next thing, which is what
about Fable 5.1? And to be honest, it
doesn't dictate a full-fledged video, so
I'm just going to tell you here. I think
there's still a place for Fable 5.1. I
do still think it writes cleaner code,
if that makes sense. It's still very
capable, but in terms of overall model
performance, Astra is just in a league
of its own. OpenAI has definitely done a
huge leap of Enthropic is now
unfortunately not in the lead when it
comes to coding models. I can genuinely
just live off of Astra, but I still
think there's a place for Fable 5.1. I
think it writes mergeable, better,
cleaner code. But but again, Astra is
just the more capable, the better model.
And again, you're not going to get the,
"Oh, I flagged the security risk. Use
Opus 5 instead." You're not going to get
any of that. But finally, I want to talk
about this permanent underclass thing. I
know it was a meme, but the one thing I
realized was when the model quote
unquote dropped, only a certain people
had had access to it. majority of us did
not have access to it. And that kind of
makes you question like we might live in
a world where intelligence only belongs
to a certain amount of people. Even
right now the subsidies we're getting
are not going to last very long. I think
this is why I'm extremely hopeful and
supportive of open source models,
openweight models, models that are small
enough that we can run on our own
machines. That's why I'm building my own
home lab, starting to buy some DGX
sparks. I genuinely do believe, you
know, intelligence is very important.
Model intelligence is very very
important and we don't want it to be in
the hands of just a few companies, a few
people. Now you might say this is you
being salty because you didn't get early
access and it probably is but at the
same time I'm very much bullish on
intelligence that is controlled by
myself that's running on my own hardware
and yes it's expensive but I do think we
will get to a place where we can run
models on our machines that are at least
effective for knowledge work. I think
coding models are different. I think the
coding models need to be big, need to be
powerful, need to be RL a specific way.
But for knowledge work and like you know
tasks that we do on a day-to-day, I
think local models can shine, the quens
can shine, the GLMs can shine, the
smaller ones especially. I really think
I'm bullish on that. So expect videos on
that as well. But that's pretty much it
for my GPT 6 Astro review. No 3D and
game demos generated from me. But let's
continue to look back at our painting.
Um, you know what?
I see the vision. [laughter]
You've been awesome. My name is Ross.
Thank you so much for watching this
video. Make sure to like, comment,
subscribe, hit the notification bell. I
will see you in the very next one.
Peace.
