---
title: "I ship more than you"
link: https://www.youtube.com/watch?v=Ju81iK_5OD8
status: Filed
note: "Guide: 07-building-with-agents — loops done right"
added: 2026-11-24
---

I shipped over 75 PRs using Fable 5 and
loops. Now, it's been 8 days since Fable
5 came back to us finally. We thank the
Lord for this and it's been extended. As
you can see here, Fable 5 came back July
1st and then on July 7th, they extended
it to July 12th. Now, the sad
unfortunate thing for me is I've maxed
out my weekly limits. I either have to
wait 17 hours for it to reset or I have
to get a new subscription. But, what I'm
going to be sharing with you in this
video is how I shipped over 75 PRs and
I'm going to break down the entire loop
or loops that I used to make this
happen. Now, originally, I wasn't really
a big fan of loops, especially the way
it was explained. But, after building
out my own loops in areas that make
sense and combining them with other
loops, I finally have a workflow where I
can literally go to bed with a defined
loop and wake up with a finished PR
ready to get shipped. I'm going to break
that down in its fullest detail. I'm
going to show you all the tools I use.
I'm going to explain the loop and I'm
going to even show you the features that
we built. Sit back, relax, let's get
started. So, actually, before I show the
entire loop, I tweeted this at June 19th
and quite a lot of people had questions
and today I have answers. Now, first
things first, the beginning of the loop
starts with you describing a feature.
Now, I'm going to use a platform I'm
using a platform that I can place not
only feature requests, but I can also
place bug reports. And the tool I'm
using, some of you might roast me for
this, is I'm using Linear. Now, there
was someone who said to me, "Why don't
you use GitHub issues?" And that's
because it's GitHub. So, I use Linear as
a place to track feature requests, as a
place to write uh bug reports and all
that type of stuff. And a great example
here is I can maybe click on this right
here and this is an issue, a bug
actually. UI flicker between connecting
to ChatGPT and waiting for response
during model provider connect. I see a
summary. I see steps to reproduce. Now,
this will be very important later. We
see the expected behavior, what the
actual behavior is, impact analysis,
suggested next steps. Now, I didn't
write this. My business partner, Muso,
wrote this, and I'm sure he used AI to
write this, and this is great. So, this
is where it starts. Linear is where we
write our feature request or the bugs
that we catch. Now, through MCP, what
happens is we can assign an agent to
work on the specific feature or bug. And
in this case, I'm using either Cursor
Cloud or Devin. And the reason why I'm
using either Cursor Cloud or Devin is
because I need a cloud agent. The reason
why I need a cloud agent is I want an
agent to have full access to a computer.
So, not only can it reproduce the bug,
but it's going to fix the bug, it's
going to record a video of the bug being
fixed, it's going to test it out, and
then it's going to make a PR in order to
do all this autonomously, but not also
fry my computer, I need to use a cloud.
I actually got this mini PC so I can
build my own cloud at home. That's a
separate video. Make sure you're
subscribed. If we're going to be honest
with ourselves, most agents suck at
design. I'm talking Cloud, Code, Cursor,
and Codex. And even paired up with the
best models, you're really getting
something basic. Oh, if only there was a
platform that had an agent that we could
use to create beautiful websites,
beautiful and saucy websites. If only,
if only, if only.
Oh. Well, ladies and gentlemen, call me
Santa Claus because that exists, and
it's called Framer agent. Using the
Framer agent is pretty simple. I go to
framer.com, and then I have my agent tab
on the right side, I have my chat box
down below, and I dropped a screenshot
asking it to create a clone of this
site. I really like this site, and I
asked it to create the exact clone. And
in one prompt, it created a perfect
clone. That's how you know the AI
agent's really good. But not only did I
want it to create a clone, I really like
the style of this site. I wanted to
create a design system so I can use this
for other projects. And guess what it
did? It created a design system for me.
Now, you might think that's luck, but
then I got it to clone Vercel's hero
section, which I absolutely love. And
all I did was again, ask it to build an
exact clone, attach a screenshot, and it
did it in one prompt. But not only does
Framer give me access to a powerful
agent, I also have the full power and
ability to make changes myself. I could
change the gap here as you can see. So,
now you know how to build saucy websites
using Framer and its new agent. So,
don't make the same mistake others are
making. Click the link in the
description, go build something
beautiful with Framer. I'll see you back
in the video. But in order for this loop
to successfully work, I'm going to need
to use a cloud agent. Now, the way I set
everything up is as follows. Let's say I
wanted to fix this right here. I have
this chat error right here. Now, forgive
me, the way this ticket is explained is
pretty bad cuz I hand wrote this. I
would use AI to make this better.
Forgive me for that. But how I would go
from linear ticket to cloud agent or
Devin running is as follows. I click on
my name, and then I assign it to an
agent. In this case, for example, we'll
assign it to Cursor. And what's going to
happen here is you're going to see it
says Cursor started by Michael Shemeles
examining issue PLO216,
and I can see the Cursor agent working.
Now, if I go to my Cursor dashboard, you
can see here that the agent picked up
the linear ticket and is starting to
work on it. Now, this is on the cloud. I
could close this tab, I can open my
computer, I could do whatever I want.
So, you could see here the agent is at
work. Now, this is the first part of our
loop. We haven't even got to the loop
part, but the build phase has begun.
Now, this is where loops come to mind.
The way I have my Cursor cloud agent or
Devin set up is as follows. Once they
receive the information from the linear
ticket, and I want you to listen to me.
I don't want you to copy my loop bar for
bar, line for line, but I just want you
to understand how I'm thinking about
this and how these things work. So, my
cloud agent starts to work on the
ticket, whether it's a feature request
or a bug fix, whatever it is. The
agent's going to run code, it's going to
continue to think, it's going to plan,
do all that stuff. Once it's done, it
does the following. This is where the
looping begins. It starts to use
computer use. It uses the desktop. The
cool thing about Cursor Cloud Agent is
it has access to a desktop, and so does
Devin. Devin also has access to a
desktop. So, both these agents have
access to computer. This means they can
run my app in the computer and can use
computer use to test it out. So, what I
want once the agent is done writing the
code is I want it to use computer use to
actually test out the fix, right? In
this case, I can actually show you an
example. Let's show a Devin example. I
can play a video here where it's testing
out connectors, right? We wanted people
to be able to pick different
permissions. So, you can see here, let
me pause this real quick. You can see
here that asked the agent to create a
new Google Sheet titled whatever using
the Google Sheets account connected,
right? And it did that. Then it's going
to go back to connectors and check out
the permissions. The permissions to
create a Google Sheet was always
allowed. So, we can see that this
feature that I asked it to create, which
was managing permissions, it worked.
But, the way
that it worked is I wanted the agent to
use computer use in its desktop and to
actually record a video testing the
feature. And what's cool about this loop
is not when things go right, but when
things go wrong. For example, the
feature that I showed you earlier, the
first run the agent actually got it
wrong. And look, I'm going to play this
video, and you're going to see where
it's testing, where it sets the
connector permissions. Check this out.
To uh always allow. So, meaning when the
user prompts it to do a specific thing,
it should just do it. But, watch what
happens.
It's going to ask if it can do it. And
you can see here the Devin agent marks
it as a fail. So, computer use with a
cloud agent and the ability to record
makes it so that I can tell the agent to
continue to loop until the desired state
is achieved, until there is a video of
the agent successfully doing the thing I
wanted it to do. So, this loop right
here makes sense now, right? Agent
builds, it's being tested using computer
use, we evaluated, the agent checks the
state, checks to see if the desired
state is achieved. And remember, this
ticket does a bad job of explaining how
we write it, but you can see here what
the expected behavior is and what the
actual behavior is. So, the agent has
context as to how this feature or how
this bug is to be fixed, how the desired
state is to be. So, we keep looping,
right? It checked if always allow
worked, it didn't work, so guess what?
Give it back to the agent, agent writes
code, tests again. Doesn't work, agent
write code, tests again. Doesn't work,
agent writes code, tests again. Once
this loop finishes, we head on to the
next step. So, this is how I want you to
think of loops. In order for a loop to
be successful and in order for your loop
to not burn your subscriptions, your
tokens, the the evaluation needs to be
clear and cut. In this case, it's
defined in the ticket. And not only
that, the agent is using computer use,
so it can see, "Oh, I was supposed to
fix chat streaming, but chat streaming
didn't work. So, therefore, this loop is
going to be successful all the time
because the feedback loop, the success
state, the desired state is not only
easy to check, but easy to identify and
easy to state, right? I have it in my
linear ticket and it has computer use to
confirm this. So, this is another
example. I can even go on Cursor and I
can show you I wanted to build a new
onboarding flow for people to create
virtual cards for their agent. And once
it was done, I told the agent to make
sure to record a video. And as you could
see, it created a video of it creating
an agent card. It's showing me the
onboarding flow, and it's also showing
me the cards that exist, right? So, this
is a successful run. And you can only do
this with cloud agents because doing
this on your own machine, unless you
have a very, very beefed-up machine. I
have a beefy machine. It will burn the
heck out of your computer. So, this is
the first loop using computer use in a
cloud agent to verify that whatever fix
or new feature is developed actually
works. Now, once we pass this step, what
the agent then will do is it will create
a pull request, a PR. I'm using GitHub
for all this stuff. It will create a
pull request, and in the pull request,
it will post the video. I'm pretty sure
I have an example here where this is a
merged PR, and you can see it has demo
videos of success state. So, when I'm
reviewing the PR, I get a video of the
fix in action. This is more just a good
thing for me that review makes sense.
But even though the video might work, I
still use a code review agent, and this
is where loop number two happens, right?
Once it creates a PR, I'm going to wait
for a review, or the agent's going to
wait for a review. And the tool that I
use for this is Grep Tile. The reason
why I love Grep Tile is because Grep
Tile has the slash Grep Loop skill,
which allows your agent to loop against
its feedback until you get a perfect
score. Let me show you an example. If I
go back to this merged PR, you can see
here that the confidence score is a five
out of five. Now, sometimes the agent
might get a four out of five. If you're
using Fable, it's always a four out of
five or a five out of five. But let's
say you're using GPT 5.5 or Opus 4.8,
you might get a three out of five or a
four out of five. What Grep Loop allows
you to do, and I've talked about this in
many videos, it's a skill that basically
tells your agent wait for the PR review
from Grep Tile. Once you've uh received
the PR review, if it's a three out of
five or four out of five, read the
feedback you get, read the comments that
you get, address those comments, push to
the PR again, and wait for a review. And
that's what loop number two is. I
basically wait for the code review agent
score. If the score is less than five
out of five, what does the agent do? It
refines the code and resubmits. Wait for
a new score. If it's under five out of
five, again, refine, push. Under five,
refine, push. Once the score is a five
out of five, we break out of this loop.
And once this loop is complete, then
it's ready for human review. So, even
though I said I have this one giant
loop, it's really a combination of two
loops. The first loop is in charge of
the creation of the feature or the
fixing of the bug. And the feedback that
it needs in order to break out of the
loop is a video or not a video,
actually, the video's for me, is
computer use, right? The agent has to
use the computer and experience success,
whether it be the feature working or the
bug fixed. Once that happens, then we
move on to step number two or loop
number two, where this is pushed to
GitHub, a PR is created, and once this
PR is created, we wait for Grep Tile to
give us a score. If it's under a five
out of five, we loop. We push the
feedback back to the agent, agent
addresses Grep Tile's feedback, waits
for a five out of five. If it's not,
again, we refine the code, resubmit.
Refine the code, resubmit. Once we have
a five out of five, then the PR is ready
to be reviewed. Now, notice how I'm
still involved in this process, and
where I'm involved is describing the
feature, right? And making sure that
everything is done accordingly. So, the
human reviews me reviewing the entire
PR, the video, and I might look at the
function signatures of the code, but I'm
not reviewing the entire code. Now,
understand this. In order for you to
build this out fully, you have to be
involved in each step at first. Let me
show you a perfect example. A perfect
example is maybe this feature right
here, chat stream and calling connectors
are slow and breaks, right? So, this was
from PLO 212, which means I use linear.
Uh the information, the bug was
described in linear, and it read it, and
it proposed a plan, and I told it I want
you to recreate the bug, experience them
so you know exactly what's the issue.
So, it reproduced the bug, right? It I
saw it used the computer, and it
reproduced the bug. Now, it needed to
log in, and 2FA blocked it. I gave it
2FA access, and it finished the repro,
and I got a video for it. You can see
here that
it used the computer, recorded a video,
and it's going to experience
an error. So, you could see here that
streaming doesn't work. The the block of
text just appears all at once. So, I
told it to reproduce the bug, so it
understood the bug properly, and then I
asked it, "Why is the text not being
streamed instead of just showing all at
once?" It explained what the issue was,
and I said, "Yeah, I want streaming to
work. It must work. What's the plan to
fix this?" Created a plan.
Okay. And then it brought up another
issue, and then I told it to
investigate, and then it identified the
issue and made a fix. And once it made a
fix, I said, "Show me a recording of
this bug successfully fixed." And we can
review this video, and we can see that
types of prompt and streaming works now.
Now, the reason why I'm showing you this
is before I turned this into a loop,
before I created a skill for this, it's
called testing Pluto PRs. Before I
created this skill, I want you to
understand I built this loop myself,
meaning I manually walked through these
steps. So, if you have a plan on
building a loop something similar like
this or this exactly, I would say first
work with the agent and build each step
yourself, meaning write a description,
right? And then connect the MCP tool and
then get the agent to pick it up. And
then once it's built version one, then
you say, "Okay, please test this out by
using computer use and send me a
recording of a successful run. If it's
not successful, please keep building
until you have a successful run. Do not
stop until you have a successful run and
a recording to show me." Boom, you just
built your first loop. And then you do
the PR part. "Okay, this is great.
Please push to GitHub. Have Greptile uh
you got to set up Greptile on GitHub."
And you say, "Create this PR." The PR is
created, Greptile is running, and then
Greptile gives you a three out of five
or a four out of five. Tell your agent
to use the Grep Loop skill. You can pull
it up from the internet. And then get a
five out of five, right? And then you're
going to see it work, get a five out of
five. You're going to review everything.
You're going to push this. Ladies and
gents, you have a loop to produce and
generate production code. Now, here's
the thing. There's many places where you
can stop things not going right. In the
first loop, if the recording that you
get is bad because the agent
hallucinated, you could stop that. If
you don't get a five out of five, it
doesn't get merged. You could stop that,
right? So, I believe I've built a robust
loop. Let's call this master loop using
two loops. And this is what allowed me
to ship over 75 PRs using Fable 5. I
definitely think Fable 5 is the reason
why this works. I'm sure this could work
with a GPT 5.5. Hopefully we get GPT
5.6. But this is my loop. This is how
I've been shipping using Fable 5. Let me
know your thoughts in the comments down
below. Make sure to like, comment,
subscribe. I have a couple new videos
coming out soon, so make sure you
subscribe. I'm going to share with you
the projects that I built with Fable and
how I built them, and I have a a video
on Cloud Agents coming soon. It's just a
great time to subscribe. We're almost at
100K. Thank you so much for watching.
You've been awesome. My name is Ross.
I'll see you in the next one. Peace.
