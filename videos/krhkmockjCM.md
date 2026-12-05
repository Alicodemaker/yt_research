---
title: "I stopped using plan mode."
link: https://www.youtube.com/watch?v=krhkmockjCM
status: Filed
note: "Guide: 02-project-memory-context, 04-planning-specs, 13-client-website-playbook — plans as files, cycle folders"
added: 2026-11-24
---

Tariq from Anthropic recently posted
that they're thinking about killing the
plan mode feature in Cloud Code. Now, I
stopped using plan mode months ago, but
I haven't stopped planning. You know, on
big projects, my agents are planning
more than ever, and they don't lose
track of the plan, even when the work
spans across a bunch of different agents
and sessions. That's because my plans
don't live in plan mode, and they don't
just live in a prompt. They live in
files that every agent can read to get
up to speed quickly. and my agents can
write their progress to these files so
that they never lose track and go off
the rails. So, I want to give you an
update on my current planning process
that I use for just about every kind of
project these days. From building new
apps to releasing new features, even to
planning videos for this channel. So,
today I'll show you how my process
played out on a pretty complex project
that I finished recently where I
redesigned the website for builder
methods. So this project spanned
multiple agent sessions across multiple
repositories. It stretched across two
weeks and that would have been like
three months a few years ago. So we
hashed out strategy, we designed
mockups, we planned a whole road map, we
implemented it all. So let me show you
how I orchestrate all of that with
agents. Now it all starts with how I
organize my GitHub repositories. And I'm
going to show you how I do this across
multiple products that I that I run. So
um the first of course is builder
methods and then I also run a product
called flyite and a newer one called mo
and you'll notice how each of these
products actually has multiple
repositories but if I hop over to my
product Flyite. So uh flyite is a
writing app with a terminal built in.
It's really good for uh you know writing
markdown and it has a terminal so that
you can use cloud code or codeex or
whatever to help you with your markdown
writing. It's it's really nice. So it's
a that this is a Mac application and so
I have fly that repo is the actual Mac
application itself. It's an electron
app. Um and then I have fly site that is
this marketing site for fly. So that's a
separate codebase from the actual Mac
app. A couple other ones but again we
have this flywrite- meta. So that's
showing up in just about every product
that I work on. One more is Mo and of
course that's at moq. This is a an email
marketing software that you can
self-host and run and send your own uh
email. And so um I built this and I use
it and this is a standalone product as
well. Uh it could also save you a lot of
money from when you're when you're
sending a lot of emails for email
marketing. Um and so this too has
several different repos. Mimo itself
that is the uh Ruby on Rails application
and then Mo site that is the marketing
site for it and a couple of other ones.
But then here we go. Mo-Meta.
So what is this meta repo that I have on
every one of my product families? So the
meta repo is like everything else around
the codebase and around the brand around
the product. So inside the meta repo for
builder methods I have a folder called
cycles. Every project is sort of a
cycle. I typically have a a folder for
brand and that's where you know I'll
keep things like the logo design and and
the fonts and some and like the design
system and things like that. Um some
this one happens to have some work for
some like SEO reports that I run. Uh and
then I have a strategy folder uh for for
a lot of my businesses where I manage
you know some strategic planning
documentation for you know who the ideal
customer is, who our you know funnel is
and things like that. Um and so there's
a lot of like kind of meta stuff that
that goes into this. But like why do I
keep the meta repo separate from the
codebase itself? Well, for me it keeps
things organized, but for my agents, it
keeps the code base clean. So, when an
agent opens up my codebase, it needs to
see the code as it stands today. And it
and it shouldn't see old mockups or old
plans that are out ofd and not
applicable to what the current state of
things is today, right? So those files
would just fill up the context window
and they would maybe point the agent to
decisions and and style choices that
we've already moved away from. All
right, so now let's dive into what I
call the cycles folder. And you'll see
this cycles folder show up in all of my
product meta repositories. Right? So
there's one in the builder methods uh
repo and I have a couple of recent
projects there. And then in the
flywright meta repo in there we have
cycles couple recent projects in there.
Uh Mo meta that too has its own cycles
folder. And then I have this other
GitHub repo called content development
and that's where I develop all of my
content from my newsletter to you know
writing scripts for these YouTube
videos. And that too gets a cycles
folder and inside that you know every
piece of content or every new video gets
a a folder in the cycles folder. And so
I think of a cycle as basically a
project with a start and an end. So a
cycle could be a new feature. It could
be a site redesign as I'll show you
today. It could be a strategy session
where I'm just talking to the agent and
we're making some some strategic
planning decisions or creating a piece
of content. So all these things are
cycles of work, if you will. So I'm
going to jump back to the builder
methods repo and we're going to open up
um the cycles folder. And the first
thing that you'll notice is that every
cycle starts with a date and then it has
like the name of of what it was. And I
like to date these folders so that it's
really easy to sort of list them out. So
when I'm working in whatever tool I'm
in, whether it's AMP, um, you know, I
can go into the cycles here and I can
see them sort of like listed in in date
order there. You know, sometimes I open
up my projects in flyright, especially
if I want to sort of like edit something
by hand in the markdown. And for that I
would go into cycles and you know I I
can see all the different cycles in um
you know in this like dated order. So
that makes it nice and easy. Now if I
dive into one of these cycle folders,
every one of my cycle folders always has
what I call a summary MD. And the
summary is basically you know the
summary of the project. And it starts
kind of thin and as the project goes on
it it develops. It it gets it gets
longer. And this is sort of like a
running list of notes that my agents are
constantly writing into it. And
sometimes they're coming back and
they're and they're changing it to to
keep it up to date with some, you know,
some some like progress and results and
and and if like the current goals
change, then it'll come back and it'll
update these. So this is like a living
breathing document that just lives
throughout the cycle from start to
finish. And this is the first artifact
that is really helpful for any agent
coming in who needs to get oriented.
Now, obviously, I'm not going to come in
here and like read all this text all the
time. This is basically a tool that my
agents are using to leave little notes
for themselves and and sort of like
keeping track of like where did we left
off, what the next action is, what were
some learnings, what were some like
hiccups or things that we ran into so
that they the next agent doesn't need to
sort of run into all the same issues
over and over again, you know. Now, the
rest of the content are these other
artifacts and that really varies by
project. And this this is something that
I changed recently. Instead of being
very rigid about always having this and
always having that, aside from the
summary, everything else is sort of
flexible. So if I'm doing a really
complex project like the redesign, um
that might have a plan MD which is you
know sort of what we used to see in like
a plan mode type file. Um but this one
actually was broken out into multiple
phases. So we actually, you know,
created a road map. Um and then we broke
that out into different phases uh where
I can review each one and then each
phase has you know multiple uh artifacts
and these are just planning and notes
and review reports and things like that.
Um uh also did some copywriting for this
one since it was like a redesign and we
and we were like sort of like drafting
some some different copy for different
pages on the site. So all that stuff
just becomes artifacts that live as
files, mostly markdown files in the
cycle folder, which is all outside of
the actual codebase. So this is all just
like stuff that's in development, stuff
that we're working out. We're we're
shaping it. We're, you know, we're
really um getting the stuff right before
we decide to say yes, it's time to
implement. But if I go into let's say
like flyite and I go into look at one of
those uh cycles. Let's see recently we
shipped a new feature. Really simple. So
this one is just a summary MD and we
took some uh we took one screenshot just
to confirm it. So this was like sort of
almost like a bug fix sort of
enhancement type of thing. Um let's see
this one. Yeah, another like simple
feature just had just all it needed was
a summary MD. We took a few verification
square uh uh screenshots along the way.
So, um, you know, these cycle folders
can can flex. They can be really simple,
just one markdown file, or they can get
really complex. And, you know, I'm not
really directing all that stuff. My
agents are just building it out. But
later, I'll show you the agent skill
that I use so that I don't have to like
reinstruct how I want my conventions to
work every single time. Now, hey, if we
haven't met yet, I'm Brian Castle. Every
Friday, I send my builder briefing.
That's a free 5-minute read on the
workflows and tools that I'm using to
build with AI right now, including
systems like this one. So, you can sign
up at buildermethods.com.
And of course, be sure to subscribe to
the channel where I'm creating videos
like this one to show how my craft and
your craft keep changing with AI. All
right, back to it. All right, so now
let's jump into AMP. This is at
ampcode.com. And actually, my previous
video on the channel went into how I use
cloud agents in AMP these days. uh which
they call orbs. And so that's what these
things are. Every one of these is a
separate thread with a cloud agent
that's working on the cloud. So this
particular project was pretty complex
and it spanned over two weeks. And we're
going to go one, two, three. It's it's
sort of in a backwards order here. I I
can't really change the order of my
sidebar, but but we're going to start
down here. Number one, which is strategy
and design mockups. And after that, we
went into actually creating the plan and
the road map. And then we actually
orchestrated the redesign meaning we
implemented the redesign on the website.
So this first thread is really long and
uh you know this is the very beginning
of it but this is going to go really
really deep as you can see. So this went
over multiple days. Now I spent most of
my time in this thread in strategic
planning and that's what made up most of
this and it wasn't until like all the
way down here is when we actually start
to work on some design mockups. So, I'm
going to show you how I transitioned uh
from from one to the next. I'm not going
to get into all the different weeds of
of everything that we planned out here.
But, you know, the way that I started
off this process was uh kind of a a big
like brain dump, if you will. Now, what
I'm asking the agent to do just to get
started is I'm asking it to go, you
know, look at buildermethods.com and
start to get an understanding of what
was there and so that we can start to
think about uh the new the new direction
of of where we want to go. And then I I
said, "Ask me any clarifying questions
to dial in this new direction." So
that's where we started kind of
open-ended and we went through a really
long, you know, uh, back and forth
analysis and and question and answering.
And ultimately what we're doing in this
like strategic planning part is as as I
kind of go through individual questions,
it's hard to find them now because it
happened a couple weeks ago, but you'll
see lock it. I I say that a lot. Like if
we talk about one particular decision
that needs to be made, I might consider
a few different options with the agent
and then I'll say lock it or lock that
in something like that. What that means
is I want the agent to write the file
into my strategy folder. So this is the
meta repo builder methods- meta the the
repository that I have for that. I have
a strategy folder in there and this is
where I define some strategic documents
about the business. And so before we
ever get into designing mock-ups and
planning out what the new version of the
site is going to be and and the words
that are going to be on it and the look
and feel and the vibe, we need to get
the strategy right. I'm I'm not just
going to design a website just to change
the colors. I'm doing a redesign for a
strategic purpose and that's why I do
this uh strategic planning phase first,
right? Um and so eventually I get down
to
the design part. So, all right, we've
locked in the strategy. And now we get
into actually designing mock-ups. So,
this was actually like the very first um
stab at it. And, you know, the right off
the bat, what I didn't like was like the
two-sided uh hero section. What we ended
up going with was, you know, uh much
cleaner, just a a simple headline right
in the center. Um but, you know, like
this was like uh Claude's first stab at
it. And um and then we sort of like
evaluated that look and feel and then we
you know looked at a few different
variations on how we might like arrange
the content, left, right, center, that
sort of stuff. Um then we started uh
choosing different uh icon libraries to
just get that that all squared away. I
really like to get into the details on
this kind of stuff. We did a whole
couple rounds on flare. So uh you know I
wanted to um add a little something to
to the bottom here. you'll see how this
like fades to like different um you know
sort of like different blobs of color
with some lines and I went through
different variations on on that over um
the course of a of a week or so. So, we
did some some back and forth on that.
All right. Then we get into translating
the design from the homepage into some
of the other pages. I wanted to see how
some of the key elements are going to
work and so we started to build out like
these different pages. So, these are
just mock-ups. And when I say mockups,
they actually are um they actually are
HTML mockups. So if I go back into
cycles and see yeah so here is where we
had a cycle to design like V1, V2, V3,
V4, V5.
V5 was ultimately the design that I
landed on for the new builder methods.
So you know multiple iterations before I
landed on the right one. But you know
ultimately by the end of this process we
basically had the design more or less
locked in in terms of the look and feel
and some of the details on on the
individual pages. It's not actually
built yet but we have it in basic HTML
in in the folder here. So that's where
we ended up at the end of this thread.
We have like the design and the strategy
all locked in. Right. So from there we
went into this second thread where we
created the plan and the road map. So,
you know, just because the design is
locked doesn't mean that I'm ready to
let my agents loose on building it. They
still need this plan and a roadmap for
implementing that design because without
this middle step, a perfectly good
mockup can go off the rails once the
agents start building it. So, in this
next thread, I'm setting up those rails,
you know, like what gets built in what
order and the milestones along the way.
Now, today's models, they can oneshot a
really big project like this. They are
totally capable of that, but I still
want to plan a few like gates along the
way so that I can step in, I can review
their progress, and then I can course
correct them if I need to. All right, so
now we're in this uh second thread in
the in the threephase project, if you
will, um that I called plan and roadmap.
So the way that I kicked off this this
part was to start a new cycle, call it
BM redesign, and I explained to the
agent that this is going to be a
multi-phase project where we must
carefully execute it step by step. And
you know, this is particularly
complicated because buildermethods.com
existed with a with a whole design
system and everything in its previous
incarnation. And so part of this was I
want to rip out some of the old design
stuff and I wanted to replace it and
redesign and implement the new design.
So, you know, I I really didn't want to
like mess up the codebase and that's a
really tricky implementation when you're
doing a redesign on an existing active
codebase, right? So, mostly I'm giving
the agent some like technical direction
on, you know, exactly how I want that
process to play out. Um, you know, but
ultimately I I asked it to just sort of
like analyze all these directives and
then help me build a spec and plan
roadmap and a phased approach. Ask me
any clarifying questions to dial this
in. Don't start the actual actual
implementation yet. Just build the plan
and the road map in the cycle folder.
And that's literally the output that I'm
going for in this um in this process.
And then we just go through the process.
Again, multiple days of really dialing
this in. This hasn't changed over the
past year when it comes to spec driven
development. Most of my time is still in
this multiple phases of planning and
layering on and making sure that we are
aligned and documenting all this and
then letting the agents loose on
actually building it. This is how you
actually get like real work done. All
right. So, first like we're sort of like
starting high level and deciding like
what should the order of the phases be,
right? And then we kind of go in um you
know one decision at a time and I'm
going through and I'm giving my
feedback. You know, let's not do this. I
want to what did I say here? like let's
not do this. I want to keep the sessions
URL. Like I'm not going to get into the
weeds here, but you know, there's a lot
of like little things that I'm noticing
that like nope, that's that's off track.
I I want to course correct it now before
we, you know, go ahead and build it. I'm
asking questions back to the agent and
the agent is giving me its its read on
on things. Um, we're going through and,
you know, ultimately as we got to the
end of this in this cycle folder, we
ended up with plan.mmd. This is, you
know, a pretty detailed plan. Now, you
know, again, like I didn't have to go
through and read this whole wall of text
because I was actively engaged in the
deep planning conversation with the
agent. This is just the the written
artifact of all that. And again, this is
something that the agents are going to
use as they go through the process. And
then since this is multiple phases, not
all of my projects get to be this
complex, but this one was. So we also
broke it out into a road map which
basically you know decides what is phase
zero what's phase one um phase two I
think we ended up having like four or
five different phases so at this point
we've locked the strategy we've locked
the design we've locked the plan locked
the road map so now we can go ahead and
actually archive those threads because
we can start completely fresh on the
next one with a fresh agent in fact
that's probably what I did because these
things happened across several days,
even like two weeks. And so that's
totally fine, you know, because nothing
we've decided or locked in only lives in
the context window in a single chat. I'm
trying to avoid that. And so we're not
depending on that context window staying
active, right? The next agent doesn't
need to have been in that same
conversation. It can just read the files
that we've written into our cycle
folder. All right, so we're back in AMP
and this is where we actually started to
implement and build out the redesign.
And this all happened in this thread
that I labeled uh number three,
orchestrate the redesign. And actually,
as you can see, my main orchestrator
agent, then spawned a couple of other uh
sub aents, and they communicated with
each other. And in my previous video on
the channel, I showed how I orchestrate
all of this with multiple agents each
working in their own cloud environment
um here in in AMP. But that's actually
what what's happening between these
three uh threads, if you will. So, this
is really interesting because I kicked
this off with just this one sentence.
All I needed to say was, "Review the
newest cycle, the redesign project, its
plan, its road map, and get started on
phase one." That's the whole prompt,
right? All that work that took well over
a week of planning and design and
documenting the plan, putting the road
map together, the phases, all that, all
that has led up to this, we can just hit
go. We don't even need to spend time
reexplaining anything, right? Okay, so
it just got to work. Um, you know, it it
went through the process and and then
along the way it's like giving me links
to to check it out. So here I dropped a
link to another thread in AMP. Yeah,
this is where we established the plan
and roadmap. You'll find it here. So
these these agents can reference other
threads that I've had with other agents
and they can reference the documentation
that we put in place. So here we're
starting to uh lock in the design system
and um and just like the the
implementation of that in the system and
here I'm sort of just like giving the
go-ahehead go ahead to the next phase.
That means that I went in and I looked
at what it did so far. This was like
phase one. I liked what I saw. It's
going according to plan and I said
continue on to the next phase. So this
is how we keep it on track, right? we
have these gates in place so that me as
the human in the loop, I'm leading this
whole effort. I need to go in and make
sure that we're doing it the right way.
So, you know, along the way, I'm like
noticing some some things and I'm just
like giving just kind of giving some
some feedback along the way. Now, real
quick, one of the reasons why I did have
the agent spawn out multiple sub agents
is that one was in charge of actually
implementing the code side of the
redesign, right? that that involves both
front end and backend code. But then I
had another sub agent be responsible for
writing copy or rewriting page copy like
marketing copy. Um part of the reason
for that was I actually wanted to use
different models. I wanted to use Astra
for the coding side of things and then
this copywriter agent was I I believe it
was Fable that I had working on the
copy. So, so in the cycles folder, we
were drafting a lot of the copy um in
these pages. And so the agent would
write it in here and then the implement
would get it from the copywriter and
then the orchestrator would, you know,
put these pieces together and they're
just working together between
themselves. They're sending each other
messages. I could I could literally like
watch all their messages between them.
Um it's it's a pretty cool process. I
showed it all in the previous video. Um,
so that's kind of like the interplay
between the the marketing copywriter and
the implement agent. The other thing
that I wanted to point out here is like
as we go through the process, every one
of these phases, so like each phase gets
a brief um that the agent sort of like
wrote out to direct what's going to
happen in this particular phase. This is
sort of like the evidence of of what was
checked and then I have a separate agent
come and check the implementers's work.
So, that's a pattern that I've been
doing a lot lately where I really want
to have really strong verification loops
so that multiple agents are checking
each other's work all before it comes
back to me for uh you know for like the
final QA check. So, every one of these
phases has a review report. So the
review agent writes up this report of
everything that it um that it checked
and like the evidence that it checked um
and some findings you know and some
notes like I didn't actually go through
this in detail. This these are the
findings that the reviewer is giving
back to the impletor and then you know
sometimes they have like they go through
their own feedback loops all before it
comes back to me. And you know, another
part of my verification process is to
have the agents actually take
screenshots of the work that they do.
Um, and this and you can see some of
them are like mobile screenshots.
And this really helps them verify the
front end, the UI, making sure that it,
you know, nothing looks visually off,
the spacing is right. Um, it works on
all the different um screen sizes and
and like all the edge cases and all that
kind of stuff. And and you can see this
took a a while, like five phases,
multiple days. Um I mean the actual work
of of the agents doing it, that happens
pretty quick, but for me to get back in
there and and greenlight the next phase,
you know, it it happens over a few days.
Now, I'm sure you've noticed that I have
a lot of structure and conventions to
how I run these large projects with my
agents, the meta repos, the cycle
folders, how I want agents to document
their work. Now, I don't want to explain
and instruct my agents how to do all
that every single time I start a new
project. And so, that's where an agent
skill comes in. So, I wrote all of my
conventions into a single skill so that
on my next big project, I just start
prompting. And then the agent picks up
my planning structure and my conventions
the way that I like it. So, I made this
a global skill that's available across
all of my repos, available to all my
agents, no matter where they're working.
um even if they're working in these
cloud agent environments. And so this
skill is called cycle orchestration,
right? And so the main skill is actually
pretty thin. It's this is all it is
right here. Um and it basically says if
we are working on like a product
feature, then we want to coordinate uh
development like a development cycle. Or
if we're developing content like a video
or a newsletter or something, then we're
going to use the coordinate content
instructions. And so then inside here,
this is where I, you know, have those
conventions, the the standards, right?
It's like like you know, instructing the
agent like this is what a cycle folder
is and this is, you know, where it goes,
where to find it, and when you need to
go ahead and make a plan. This is how
we, you know, coordinate a a dev cycle.
So, it's all in here. And you like I
didn't really write this word for word.
I developed this with my agent over a
number of iterations. So I I a lot of my
work is just creating skills out of the
operations for how I how I want things
to play out and you know I'll have a
version one of this and then I I go
through multiple cycles and we improve
it and that's that's the whole process
now of like working uh you know with
agents like an AI native workflow. We're
developing a agent skills and then we're
just running them and improving them. So
um coordinating content and coordinating
development are pretty similar. They
have some differences, but again, I like
to try to keep things consistent where
we have a cycle folder, it's dated, we
have a summary MD, and then we sort of
branch out from there. You know, as
these models get better, we don't need
these rigid features built into the
harness anymore, like plan mode. But
that doesn't mean we should stop
planning. And if anything, I think it
gives us more freedom as builders to
design our own planning process and our
conventions for how we want to
collaborate with agents. And so you saw
how I'm doing that these days. And as
you saw, these days I'm using a tool
called AMP. And that has my agents
working in their own cloud environment.
And so that's another new shift that
I've made recently. And so you can see
what that's all about in my last video
on how I build with cloud agents. So
first, hit subscribe so you don't miss
my next video. And then I'll see you
over there next. Let's keep building.
