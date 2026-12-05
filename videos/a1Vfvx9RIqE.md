---
title: "I don't use my macbook anymore"
link: https://www.youtube.com/watch?v=a1Vfvx9RIqE
status: Filed
note: "Guide: 10-ship-deploy, 15-advanced-automation — worktree per feature, auto-deploy"
added: 2026-11-24
---

I built my own cloud. Here's why. I got
tired of my beefy MacBook crashing every
time because Mac OS sucks at memory
management for agents. I got tired of
not being able to do any work when the
Wi-Fi is bad. And finally, I got tired
of this. Yeah, you know what I'm talking
about. My agentic development setup has
completely changed and I'm going to show
you how I use it, how it works, updates
to my workflow, and how I plan on
running local AI. This one is a
certified hood classic. You're going to
want to watch this. Let's get into it.
So, on my screen we see a ghosty
terminal and ladies and gents, I'm using
Herder. If you guys are not familiar
with Herder, Herder is a terminal
multiplexer, an alternative to tmux, and
I really like it. Partly because of how
it looks and how it feels. I'm kind of a
bopper when it comes to these things. I
will switch over to something else if it
looks better. But, a couple things I
want to show you here. I have tabs right
here called spaces and each space is its
own project. So, for example, I have a
bezel old tab which is a project that
I'm working on. I'll share with you guys
in the details in a second. I have a
Ruth tab, Pluto V2, another bezel old
tab. We can actually close this because
this is doing nothing here. And then I
have a health tab. This is basically
monitoring my machine. And then I have
my network tab. This is where I
configure my network at my new place.
Now, here's what's awesome about this
new setup. It's not running on my
MacBook. My MacBook is usually where I
did all my work. It's not running on my
MacBook. It's running Here is where the
terminal multiplexer Herder is running.
I have this Linux box right here, this
mini PC. It has 32 gigs of RAM, 1 TB of
storage. I also have a Synology NAS over
here. I have a switch. I also have my
beautiful MacBook M1 Pro Max. This right
here is Gosha and Cloud. I'm going to do
a whole video on this setup. It kind of
looks ghetto right now. That's why we're
just just to focus on this machine right
here. And this is where that instance is
running. So, I'm working on this
MacBook, but all the agents are running
on this Linux machine. And on this Linux
machine, I am running every agent under
the sun. I'm running cursor, I'm running
codex, I'm also running cloud code. I
just hit my fable limits. I also have a
Hermes agent set up so I can just type
Hermes in my terminal and in just a few
seconds, my Hermes agent is here, all
these skills. And here's the best part.
This is the beautiful thing for me. I
have this agent running right here. It's
doing some work. And let's say I'm
tired. I close my tab. No!
The work
it's gone. No, it's not. All I have to
do is go to my terminal, SSH into my
machine, and then I type Herder, and the
work continues on. So, I have different
tabs for different projects. I'm running
all the agents, and trust me, early on I
was running all of them in parallel.
I've been using Workspaces a lot to
manage parallel work for the same
project. And the best part is my machine
is barely breaking a sweat. All this
work, if I was doing it on my Mac,
things would start to get slow and
sometimes it would have crashed. Trust
me, I have a beefy MacBook Pro. Now, the
question that we have to answer is why I
have a Linux machine. Let's talk about
some pros. First, it's better at
handling memory. Now, I don't know the
specifics. The way memory is handled
with Agentic work, after a certain
amount of agents, things just start to
poop. Let alone one of these harnesses
with a bad memory leak, it just shuts
down and it's over. Number two, I can
close my machine and I can have work
running. I don't need to leave my laptop
cracked up open like that. Number three,
I can do parallel work like a champ
because again, Linux, the way it handles
memory for Agentic work is just amazing.
I'm going to do a dedicated video on
this. Make sure you subscribe. And
finally, I get to work from home. I have
my phone set up as well with Tailscale.
And let's say yesterday was my brother's
birthday. At the restaurant, I was
sending out prompts and work was being
done on the Linux machine here with my
really fast internet connected via an
internet cable. Now, there are some cons
and the big con is cost, right? I have
to, you know, buy a new machine, I have
to boot Linux into it, I have to, you
know, buy a bunch of stuff, get really
fast internet, I have a switch, I have a
UPS to make sure when power goes out,
it's still running. There's a lot of
costs associated with it, but the way
you can have the same experience I'm
having without breaking the bank is by
using today's sponsor. I know this is
weird, but I'm about to share with you
my bedtime routine. First, I brush my
teeth. Second, I drink a nice cold glass
of 2% milk. If you drink 3% you're
weird. Third, I run Cursor Cloud Agents
right before I go to sleep and dream
about my football dreams. And then by
the time I wake up, I have PRs ready to
go. Let me show you how I work in my
sleep. Right here I have an issue, a
ticket on Linear talking about an open
claw leak context message from one chat
thread into another. We're building an
open claw wrapper and the messages are
leaking between the chats. This is
horrendous. Now, there's a detailed
summary, steps to reproduce, all the
gnarly stuff that in the old days I
would look through, look at the code and
try to fix myself. I ain't doing that
anymore. It's 2026. This is what I'm
going to do. You see this issue is
assigned to me. What I'm going to do is
I'm going to assign it to my Cursor
Cloud Agent. Click. And as soon as I
assigned it, a new thread was created on
the Cursor Cloud Agent platform and it's
already dissecting and working on the
issue. You can see to the right that
there's a full-on computer that the
Cloud Agent has access to that it can
use computer use to test the app. It can
even reproduce the bug. It can even
deploy fixes and record a video of the
fix for me. You're going to see that in
just a second. I built a feature one
time and I wanted to test out the
feature in action. So, I told Cursor
Cloud Agent to do it. Now, here's video
proof created by the Cloud Agent showing
me that the onboarding flow I asked it
to create actually works. And here's the
thing, the Cursor Cloud Agent platform
can run for literally hours. You can set
a 3-hour limit, 5-hour limit, 10-hour
limit, or you can do grind until it's
done. And personally me, because that's
how I am, that's what I select. Okay, so
check this out. It worked on this
problem for 2 hours. It went on and on
and on and guess what I got as a result.
I got video proof that the fix that the
agent made works. And as you can see
this PR has been merged. If you want to
be like me and turn on your cloud agents
before going to bed and wake up to PRs
ready to merge, make sure to check out
Cursor's Cloud Agent platform. The link
is in the description. Thank you so much
Cursor for sponsoring the video. Let's
get back to it. So, part of my workflow
now is I use Work Trees heavily. Now,
I'm going to explain how it works. And
the best way to explain this is by
sharing with you how I've been using it
on my project of Bezell. Now, Bezell is
basically what I call a capability
plane. I noticed that every time I use
some sort of new agentic framework like,
whether be Open Claw or Hermes or Eve or
whatever new agent framework works or
Cloud Code Codex, I end up doing the
same setup always, right? There are
specific set of tools that I always use.
There's a specific set of providers that
I always use. It would be nice if I
could have all these under one MCP and
every time I switch an agent, I just
give it that MCP server and it has
access to all my tools. That's what
Bezell is, right? In order to connect my
agent, I just copy this one prompt, give
it to an agent and it's as simple as
this. I asked my Codex agent, "Tell me
my last email was from", okay, broken
English, "and what it said." And it
called the Bezell MCP and it says, "Your
latest email was from Mickey and subject
what is Bezell?" And it explained what
Bezell was. Right? So, I can give
different agents the same set of tools
and with Bezell, I can basically swap
agents but still have the same set of
tools running, right? So, I have a
thousands of connectors. I give my agent
its own email. I It even has its own
computer running right now, its own
sandbox, its own memory, even a credit
card. I can give my agent a card so it
can spend money for me. It can buy stuff
on the computer. I I wait for y'all to
see Pluto V2. And then, I can connect my
bank account, do some financial
management, and I can even set up
iMessage and communicate with whatever
agent has the bezel MCP setup. So, that
being said, there's a lot of stuff I'm
going to be working on on Parallel.
Here's how I use work trees. So, on
GitHub, bezel has a main branch, right?
Every time something a change gets
pushed to the main branch, what happens
is deployment happens, right? There's a
trigger to Vercel, and there's a trigger
to Railway, right? Railway is where the
MCP server's hosted, and Vercel is where
the dashboard is hosted. So, whenever my
agent or I push a change to main on
GitHub, GitHub basically triggers Vercel
and Railway, and a new deployment
happens. A new version is deployed. So,
the way I use work trees is every time I
work on a new feature, what happens is a
new work tree off main is created. So,
what happens is we're going to take a
snapshot of main. I'll have main here,
and we're going to call this main work
tree one. And what happens is my AI
agent, my coding agent, works on this
specific new work tree. It does not work
on main, it doesn't work on another
branch, it works on this work tree. The
reason why I have this is I don't know
if you've ever experienced an issue
where, let's say you have an agent,
right? You tell the agent, "Hey, I want
to build a new feature that does X, Y,
and Z." What the agent will do, and like
most agents do this automatically, is
they will spin a new branch off of main,
let's call it new feature one, and it
will start to work on said feature. But,
you want to maximize these harness
subsidies, these AI model subsidies,
before they run out. So, you want to
work on new feature number two. But, the
problem is it can't be on two branches
at the same time. So if you have another
coding agent, what's most likely
happening, it's going to add, you know,
the second feature into the first
feature branch. And now you have a
bloated PR with two sets of features.
It's hard for you to test. It's hard for
your, you know, review agent if you have
one. I use Greptile. It's going to get
confused. This is just a mess. But what
I have is every new feature, right, is
its own work tree. So if I wanted to
work on another feature, we have main
work tree number two, and then we have a
coding agent working on it, right there.
And then three, four, five, you can see
how long this can go. And once the agent
is done and the PR is merged, it cleans
up the work tree, deletes the work tree,
and we're good. Now I do have a custom
skill for this. I'm going to do a
dedicated video on the skills that I
have, so make sure you're subscribed for
that. But this is a big change to my
workflow. Another big addition to my
workflow, especially now that I'm using
an external machine, is whenever like
it's done building a project and I pnpm
run dev or bun run dev or whatever, I'm
getting a localhost. That localhost runs
on the machine, not on this machine. So
if I go to localhost, it's not going to
work. So what I've been using is
Cloudflare Tunnel. And setting it up is
so simple, like you literally just tell
your agent to set it up. But basically
what Cloudflare Tunnel does, it tunnels
my local server in the machine so that I
can use it on whatever machine that I
have the link to, right? So whenever I
do pnpm run dev, I will get like a dot
try Cloudflare tunnel, whatever, some
weird URL. And what this basically does
means even though I'm working on another
machine, I can have a dev server
running, and I can see the changes that
the agent makes live. Now you might be
wondering, you know, this is cool. You
can do all this work on a Linux machine.
You can have all these agents running.
But the one benefit of having a Mac is
that you can do iOS development, right?
You can build mobile apps, desktop apps,
and you can use the simulator to run
these things. How can you do that on a
Linux machine? Wait. And that's why we
have this very old, but very capable,
MacBook Pro M1 Max, right? You can see
that it has its own ethernet connection
to the switch. I also have it charging
at all times. And this basically I have
it configured so that whenever I'm
building any sort of mobile app or I
need to use Xcode or I need to run
whatever iOS thing, it runs on the
MacBook Pro. So, I get the power and the
usefulness of Linux, but I also get the
Apple ecosystem because if you're
building an Apple app, you know, iOS or
desktop, you're going to need simulator.
You're going to need Xcode. That's what
that MacBook is for. Another big thing
that I do is I will tell my agents to
use computer use to test if the app is
actually working and to send me
screenshots. Now, you might be wondering
if the screenshots are going to be filed
locally, how do you get the screenshots
to be shared to you for you to be able
to view? And that I use again Cloudflare
R2. So, I can give you an example. Let's
open up my Hermes agent and I'm going to
say, "Can you take a screenshot of the
desktop, just the screen, and can you
send me the image, upload it to
Cloudflare R2 so I can view it?" A
little fun fact while that's running,
the Codex CLI also gives you access to
computer use, right? So, you can use
your computer with the Codex CLI. They
also have the Codex desktop app. And
push comes to shove, I can always view
my Linux machine remotely and I can use
the GUI if I want to. And as you can see
right here, it says done. I've captured
the existing desktop screen and uploaded
the PNG. So, I'll copy this link right
here and then paste it and that is a
screenshot of my desktop. So, I have my
coding agents to do work. I'm using all
the CLIs, Cursor, Codex, Claude, using
all of it, even running pie. I use
Hermes for random things on my Linux
machine to set up my network, this,
that, and the third. I've never had a
memory issue, even when running a bunch
of parallel agents, like and I'm talking
like agents spinning sub-agents. Like
the machine has stayed calm and cool.
And finally, if I need to do iOS
development, I'm just going to use my
MacBook that is connected to my network.
And again, accessing my Mac machine is
as simple as SSHing in and I'm currently
logged in my Mac machine. So, if I
wanted to use Codex here, I can use
Codex here. The intelligence of AI has
got to a point where we can really build
awesome things. The only thing that's
kind of lacking, and we can see major
improvements on, is our environment, the
harnesses we use, and everything around
the model. And this environment change,
buying that machine, has totally changed
how I work and the speed at which I
deliver. And one last thing, the reason
why I even built all this is not so I
can just run agents on my Linux machine,
but I'm setting up my network in my home
lab so I can get ready to run local
models. I'm actually going to be
ordering two DGX Sparks very, very soon,
and I plan on running local models. And
I want to see how far I can take local
models with my own machines connected to
a super-fast internet with a UPS so
power outage doesn't go off. Can I
really be my own cloud? That's the
question I want to answer. That's the
problem I want to solve. That's the
thing that I want to build. I hope
you're subscribed because the next
couple of videos are going to be insane.
Thank you so much for watching. You've
been awesome. My name is Mike. I'll see
you in the next one. Peace.
