---
title: "AI is destroying software"
link: https://www.youtube.com/watch?v=MgRynDGk-4Y
status: Filed
note: ""
added: 2026-11-24
---

software is dead and there's no denying
it. I shared this on Twitter and a lot
of people were pissed off. But just look
at this here. People are putting
Minecraft in GTA 5. People are running
Super Mario Bros. on PC. The best one is
someone was running GTA 5 on a freaking
iPhone. And it's not just games, it's
software. For example, I built my own
screen studio called Glide. I built my
own trading view called Terminal. And I
also built my own paper alternative
called PayPal-R. All of this built-in
Rust. All of this built UI, fully
functional. Even the software that I'm
using to record the video is a software
I built using AI. Now, it wasn't just AI
that allowed me to build this. There's
this one super powerful GitHub repo
called Rea,
reverse engineer anything. If you take
this GitHub repo and give it to your
favorite coding agent, every single
software out there essentially becomes
open- source to you. In today's video,
I'm going to show you how REA works, how
I've been using it so you can use it,
too. And finally, if you're building
software, what the true moat really is
because it's no longer code. Let's get
into it. So, REA stands for reverse
engineer anything. And on a high level,
how this works is you are going to
prompt your agent, how does feature X
work? build it for me. An example that
I'll show you later on, a live example
is I wanted to copy a feature that
Grockbot had into my app Pluto. So I
asked my agent with REA, how does
feature X work? Build it for me. My
coding agent then used REA. And REA is
basically a local MCP plus a CLI. And
this local MCP essentially exposes all
these tools, Hopper, GEDRA, and IDA.
These tools have exist for a couple of
years and they've been used to reverse
engineer software. But this is a very
timeconuming thing. But now with AI,
people are using these tools via REA.
It's incredibly easy for the AI to run
loops and build out the software it's
been told to reverse engineer. But I
want us to understand this. So I have a
diagram that's going to explain it to
you as if you were five. Let's say you
write some code, right? And you can
think of this as a recipe to bake a
cake. The compiler takes this code,
right, and bakes it. The compiler turns
this recipe basically and bakes the
cake. But what really is happening is
this code is being turned into binary.
And this file that's generated is what
the computer runs. And this file just
contains ones and zeros. And this is
basically machine code that the computer
is running. You and I, when we download
an app, we're not getting the actual
source code. We're getting the ones and
zeros. We're getting the machine code.
We're getting the actual cake. I am not
getting the recipe. I am getting the
recipe baked and ready to eat. So that's
what you and I get. So when you download
an app, understand this. You're getting
the machine code. You're getting the
compiled code. You're getting the cake.
You're not getting the recipe. Basically
what REA with our coding agent, what it
allows us to do, what it does is the
following. Imagine this. The cake's
already made, right? You're taking a
bite. You're tasting the cake and you're
trying to figure out what ingredients
are in the cake, what the recipe is by
tasting it and then you're going to bake
a cake with some guesses that you've
made, some educated guesses. You're
going to taste it and you're going to
see if it aligns. So, here it says Rea
hands your AI the tools. Rea lets your
AI agent use those tools. It follows one
feature and writes down what it finds.
Basically, by testing the cake, guessing
what ingredients it could be, building a
version, and testing and running this
loop again and again, what eventually
happens is you're going to have your own
cake. The AI writes its own recipe that
does the same thing. Then tests it
against the original and until it aligns
with the original, it keeps on going.
Now, for a human to do this is very time
consuming. You can get tired, you have
to sleep, you got a family, you got to
go get diapers. But for an AI agent,
there's no motions. There's no tired
unlimited tokens. It's just going to
keep on building. Now, to kind of
understand this compile, decompile thing
cuz I use these words multiple times.
Source code is the code that humans
write. Well, used to write now we let
our agents write code. But source code
is the code that humans write. This is
readable to us. This is TypeScript. This
is Rust. This is all that you know the
good stuff. And you can see here it says
example if score greater than 100 run
the win function. The compile stuff
basically compiler coming and compiling
this source code is turning it into
binary. This is the code that the
computer runs and this is just ones and
zeros. So my code, my slop is then
converted to ones and zeros and then
these ones and zeros are what the
computer runs. Decompiling is taking the
ones and zeros and then through
iteration figuring out what the source
code is. Now here's the thing. You're
not going to get the exact same source
code. Let's say the source code is 4 + 1
equals 5 and then you get you know your
binary in zeros and ones and then by
running the coding agent might come to
the conclusion that 3 + 2 equals 5. Now
the result is the same. How it got to
the result is different. So you're not
getting the exact source code but you
will get similar results. And this is
what's so powerful about REA. And just
to clear up confusion, REA is a local
MCP plus CLI that connects to all these
tools. You know what else is an awesome
tool? Today's sponsor. This product is
literally a lifesaver. I got invited to
speak at the MCP Dev Summit in Toronto
October 5th to 6th. I'm going to be
talking about how I'm tired of switching
personal agents and I built an MCP
server called Bezel, which is a product
that over 700 people use and they wanted
me to talk about it. Here's the thing
I'm kind of embarrassed to admit. I AI
slobc can in the entire thing but I
don't really understand fully how it
works but that's where scribba's explain
plugin on codeex works with cloud code
as well saved my life I prompted saying
here can you use explain video generator
and you literally just search scribba
and plugins and it works and look at the
video it generated
>> better connects your existing AI agents
to tools you control
>> we're not going to watch the entire
thing but I just want you to know it
broke down the entire project it broke
down the architecture
It broke down how it works in a 3inut
video, all AI, but it explained it so
well. I'm basically ready to speak now.
You could literally go to the Scrimbo
website, scribble.com/explain,
and you can prompt it here. You can
either download their codeex plugin, you
can either go to their website, or you
can choose to suffer by reading code
generated by AI. The choice is yours.
Make sure to click the link in the
description. Check out Scribba. Let's
get back to the video. Now, I'm going to
show you how I've been using Grockbot
and Claude Code to spin up all these
open- source alternatives of apps I've
been using. For example, Trading View. I
gave my coding agent the rea GitHub
repo, right, which I will link in the
description. It's actually number one
right now on GitHub, so it'll be easy
for you to find it. And then I used
Grockbot and I basically told Grockbot
to spin up Cloud Code sessions on my
network and to rebuild Trading View,
Screen Studio, OBS, and Paper. And I'll
just show you one example. This is the
Trading View alternative. Very nice.
Fully built with Rust. All these apps
have been fully built with Rust. And
it's just so fast. It's so snappy. It's
so fluid. Like I love this, right? I
would not pay for Trading View anymore
because I have this and this is
investing is something I'm passionate
about and this is something I will
actually maintain. Another app is Glide.
Someone on Twitter was like, "Can you
build a screen studio but with Rust?"
And I was like, "Sure." And literally
with a couple prompts using Grockboard
and Claude, and I'll show you exactly
how I do it. I built Screen Studio
alternative fully built with Rust. The
UI is not as pretty, but it's fully
functional and it works just the same.
And one of the apps, Rec W, short for
recording, I'm actually using right now
to record this video. And the last one
is paper. And this is basically a paper
alternative, fully built on Rust with an
MCP server that my agent can connect to
to make designs. So, here's the exact
prompt I used. I said, "I want you to
use rea and reverse engineer screen
studio. I want there to be feature
parody. I want a fully open- source,
super fast built using Rust, using Rust
version." Even the prompt was terrible.
Use cloud code opus extra high and use
/co to get it done. Now, one cool thing
about my setup, I'm going to do a video
on this is I have multiple machines
running in my network. You can see I
have a VPS running here. I have a
MacBook Pro. I have a TV. I have a
framework laptop. I have a Linux machine
here. I have another MacBook. And I
basically run Grockbot on my personal
MacBook. And I told Grockbot to spin up
a cloud code session. Now, there's a
skill that tells it that it has access
to my network and it can use whatever
idle machine or whatever machine has the
most memory or is not doing any work.
And so what Grockbot did is it spun up a
cloud code session in one of my
machines. You can see here it says I'm
setting up this on Mac machine. It's
free and the build needs needs a Mac.
And then it says, "Cloud code will map
out every screen studio feature first,
including auto zoom, cursor smoothing,
backgrounds, the camera overlay, the
timeline editor exports, and then build
it in Rust on top of RC's fast recording
engine. I'll tell you when the session
is up and running. So when you combine
your coding agents with the rea GitHub
repo, it can essentially turn any
software product, any desktop app, any
website, any software that you use, you
can build an open-source alternative
easily. And all these apps are open
source on my GitHub. The link will be in
the description down below. Now, just to
make it clear, I don't use rockwalk and
claw to build all software that I'm
building. I generally use this to spin
up slash goals for one-off products that
I want to build and test for anything
that's actually serious that I need to
be heads down focused on what needs to
get built. I'm using T3 code and I used
REA recently in two products that both
have customers. The first one being
Pluto, the second one being Bezel. Both
of these products have users. Bezel is
actually making money which is
fantastic. and I built features from
other software products into a
production product that people are using
and it was all thanks to Rea. For the
first one, it was Grockbot. Grockbot has
beautiful just the way it handles chat,
the streaming and all that stuff. Now,
you're going to see I'm going to send
hi, how are you? And you're going to see
how quick the agent responds and it's
not even going to stream the message.
It's just so quick, right? And I wanted
that for Pluto. So, I used Rea to
reverse engineer how Grockbot works. And
this is the merged PR. You can see that
this is merged. And you can see here how
much time was saved by the before and
after test right from 50 to 117
milliseconds to 17 to 33. Like this
reduction is insane. And that's because
reaver reverse engineer how Grockpot
does it and I implemented it in Pluto.
Now to do this I used my favorite meta
harness called T3 code. This is actually
built by Theon Julius and this is
fantastic. I have a whole video coming
on T3 Code. Make sure you're subscribed.
But the reason why I'm sharing this is
Rea is not just for fun little apps and
games and putting Minecraft and Elden
Ring. You see a feature you like from
another app and you want to reimplement
it or you want to figure out how it
works and how they did it. The rea
GitHub repo is a must. And the final
thing I copied is there's a feature I
built on Pluto that was really cool and
I just copied over to bezel. I probably
could have just given my agent access to
both repos to do it, but it was fun and
it worked. Now what is the mode? If
software itself is no longer the mode,
what is the mode? And I genuinely
believe the mo is caring because here's
the thing. I built all these apps. I'm
going to keep it above 50 with you. I'm
probably going to get over them in the
next 2 to 3 weeks, right? I'm not going
to maintain them. I'm not going to
polish them. If an app is really super
important in my life, then yes, I will
do that. But I'm not going to open
source every single piece of software
that I use. So when I say software is
dead, I'm not saying software as a whole
and we're all going to use our own
vibecoded versions. That's not what I'm
saying. But what I'm saying is the days
are gone of you launching your to-do
list app and you actually getting users
because apps like that are done. Most
apps can be open- source. Now, who
stands out? The people that actually
care. The people that actually spend
time polishing. The people that actually
spend time with the UI and the UX and
making it such an immersive and
beautiful experience that I just want to
pay you my money. Care matters. Polish
matters. How it looks and feels matters.
And this is the moat. So, if you're
building something, I hope you actually
care. If not, if you don't care, me and
the boys and the girls are coming with
the Rea GitHub repo and our coding
agent, and we're going to open source
your app.
>> It is a great time to be alive. I know
for some people, especially developers,
it's a stressful time. It's an identity
shock. But if you look at the glass,
half empty versus half full, you'll
start to see all the opportunities in
front of you. I, for one, I'm super
excited. You've been awesome. My name is
Ross. Thank you so much for watching
this video. I'll see you in the next
one. Peace.
