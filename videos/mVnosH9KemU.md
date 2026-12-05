---
title: "My NEW Claude Code Setup For Coding (2027 tutorial / newest model)"
link: https://www.youtube.com/watch?v=mVnosH9KemU
status: Filed
note: "Guide: 01-setup-environment"
added: 2026-11-24
---

So recently I reunited with Claude as my
main coding agent. And even after
spending hundreds of hours using it in
the past, so much has changed recently
that I found myself completely updating
my development workflow. So today I want
to show you what a realistic day in the
life of a solo founder looks like as I
build out a major feature for my latest
project, the Startup Club app. I walk
you through all of the major updates
I've made to my Claude Code setup to
help me plan, build, and test my work
way faster than ever before. And
hopefully by the end of the day, I can
deploy something that's working and
being used by real customers.
So, after launching the Startup Club app
in my previous video, there are a few
things I want to add. And the first is
private voice and video rooms, as I want
to be able to actually see and talk to
you guys inside of the club. This
feature is nothing revolutionary, but I
know it will be a great addition for all
of the members inside of the community
because being able to have an actual
conversation through voice or video will
feel much more personal than just
sending plain text messages. So, for the
first version of this feature, I just
want to provide a lounge where members
can hang out, ask questions, and catch
up on what everyone's building. And then
also provide co-working rooms where a
small group of us can all focus on a set
of tasks, lock in, and do some deep work
without any distractions. I've actually
used similar features in other apps
before and it works surprisingly well to
stay accountable as well as just having
some friendly company along the way.
Now, this feature might sound simple on
paper, but you'll see later in the video
that it gets quite technical when it
comes to actually implementing it,
especially since I want everybody to be
able to join, hear, and see each other
with as little latency as possible. So,
with all that said, hopefully by the end
of the day, I can deploy something
that's working and get my users testing
and trying it out.
These days, the first thing I do when
building out a feature like this is
scaffold and mock the UI first before I
even start thinking about the backend
architecture. And for UI inspiration,
I'm not looking to reinvent the wheel
here, especially since voice and video
chat is such a common feature people
already know how to use. So, all I do is
look at how successful apps handle their
layouts and controls for voice and video
calls. And then I go with the options I
think have the most intuitive and
cleanest design. Then, this is where I
use Claude to help me build out the
first version of the interface with a
realistic mock data set tied to it. by
mocking out the UI with fake data. It
lets me quickly test the look and feel
of the new feature and compare it to how
I imagined it in my head. And doing this
first will help you catch a lot of
design flaws and allow you to test the
full user experience before committing
to any tooling or architecture
decisions, which is something that's
much harder to change later once you've
already started building and before
coding agents. Creating all of these
mocks and wireframes would have taken so
much time and effort. But now you can
literally simulate your entire feature
with one prompt. Then once I'm happy
with how the mocks turn out, I use
Claude's plan mode to work through the
actual implementation. And whenever I'm
hashing out ideas inside of plan mode, I
always prompt Claude to ask me as many
clarifying questions as it needs to
before finalizing the plan. The aim is
to make sure we're on the same page to
reduce the risk of hallucinations and
avoid any extra back and forth trying to
get the result I actually wanted. And
usually, if the plan looks good, it
tends to implement what I asked for with
minimal changes needed. For example, I
wanted the co-working room to be
designed in a way that specifically made
for productivity and minimal
distractions. And during my planning
session with Claude, I made it clear
that each participant should be able to
set their own timers. The microphones
should remain muted. And when users
navigate around the app or switch
between browser tabs, it shouldn't
interrupt the session. And for the text
stack and architecture for this feature,
I'm sticking with Superbase for the back
end since that's what I'm already using
for the app's database. Then for
managing the voice and video calls, I'm
adding in a service called LiveKit Cloud
to handle all of the infrastructure that
goes into it. And honestly, building all
of this from scratch would have been so
much more complicated. So stumbling
across LiveKit was a really lucky find
since it handles all of the painful
parts of hosting and managing voice and
video calls for me. And the way they fit
together is pretty simple. The app
checks for users access permissions
through Superbase, then grants them
access through tokens to LifeKit so that
they can connect to the rooms and
everybody can hear and see each other.
And then once I'm happy with the plan, I
switch over to auto mode to let Claude
start implementing my new feature. For
this build, I'm using Fable 5.1 at max
effort. And by using auto mode, it just
helps cut down on the amount of times
you have to manually approve the
permission prompts whilst Claude is
working since it can intelligently make
decisions on which permissions actually
need to be manually approved by humans
and which ones don't. So, if you like to
run multiple agents at parallel, I
highly recommend using auto mode. It
saves you from constantly context
switching just to approve some minor
permissions for each agent. And on the
same topic, that's also why it's so
important that I make sure we're both
fully aligned from the planning stage so
that when it comes to the
implementation, I can trust it to do
what I expected it to. Another part of
my Claude setup is making sure the
Chrome extension is set up and connected
properly. To do this, just run / Chrome
include to check the connection and
permissions. Then just follow the
instructions to configure the browser
extension until everything is enabled
and green. And by doing this, using
claude code becomes a much smoother
experience as it can automatically
retrieve information from the browser,
verify its own work, and test the
results before finishing the session. So
for the rest of the afternoon, I just
kept iterating on the new feature,
fixing bugs as they came up, and added
tests as I went along until I reached a
point where I felt confident enough to
deploy it to my users.
After a full afternoon of building and
making adjustments to the new rooms
feature, I'm pretty happy with how
everything is coming together. But
before I clock off for the day, I want
to do a proper round of testing before
putting this into production for my
users. That means going through the full
user experience manually and try to
catch any obvious bugs or edge cases
that come up. And to help me with this
and speed up the process, I'll be making
use of Claude's ultra review command. To
start a review, simply type / ultra
review in Claude code. Then a team of
agents will get to work on analyzing the
latest changes in my current get branch
or any open pull request. And then it
will search for any bugs or issues I
might have overlooked. And in this case,
it actually picked up a quite serious
bug with the webcam logic whenever a
user shares their camera in a room. It's
something that's definitely worth
addressing before pushing to prod. And
honestly, this is the kind of bug that's
easy to miss, even if you're manually
testing and try your best to cover all
of the different user scenarios. So,
having these review agents go through my
code gives me an extra layer of
protection to catch these problems early
before they reach my users. And with
that fixed, it was time to log off for
the day, get some more exercise, and see
if we can get any real users testing it
out and provide some feedback.
Hold on.
Do that.
My goodness.
All right, so to wrap up the day, I did
manage to get the first version of the
rooms feature deployed and tested with
one of the members inside of Startup
Club. We were able to chat, share what
we were working on, and then spend some
time working alongside each other in the
co-working rooms to get some actual work
done. So, in the end, I'm pretty happy
with how much I got done today. And
hopefully this video gave you a look at
what a realistic day of a solo founder
actually looks like building and growing
apps. If you'd like to get started with
Claude Code for your next project, join
the Max Plan using my link in the
description. Thanks for spending the day
with me and I'll see you in the next
one. Bye-bye.
