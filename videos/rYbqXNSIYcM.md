---
title: "I Moved My Entire Design System from Figma to Claude (Here's How)"
link: https://www.youtube.com/watch?v=rYbqXNSIYcM
status: Filed
note: "Guide: 05-design-ui — Omar, coded component library"
added: 2026-11-24
---

Ever since I've been using Claude code
recently, I've been seriously thinking
about completely dropping Figma
prototypes. Because look at the level of
fidelity that I've achieved with this
prototype with all of the interactions,
the animations. It's essentially this
fully functional front-end UI, right?
And the best part of all of this is that
it's in the code framework that my
developers need. You know, before we'd
have to design in Figma through these
long design cycles. If I pull up my
Figma file,
you can see
here's my Figma file.
Um all these components with variables.
If you're a designer, you know how
painful it is to design that one by one
every state and then prototype it
manually, which is like look at the
spaghetti over here. This takes days and
days and days and to build your app
probably months.
You know, I've been working on this app
which is an actual one of our startups,
which is a real product with 10,000
users and it takes months to design
this. We've been working on the design
for this app on all the road map
features for almost a year plus, right?
And it's a very slow slow process, but
not anymore with Claude code, which is a
huge game-changer for us as a little
startup. Because design has been our
biggest bottleneck for our development
team because it's mainly myself that's
working on the design as CEO,
co-founder. I've been sort of the
visionary of the product. I designed the
original MVP. We have a design
co-founder, but he's also been
you know, occupied because he recently
had a child. So design has been a huge
bottleneck for us. But now with Claude
code, we can get this level of fidelity,
this level of pixel accuracy and it's
all interactive just like it would work
in the actual live application, which is
insane, right?
And so look at how
beautiful this is and I want to go
through my entire sort of prototyping
setup, what it looks like. I'll also go
through in this video
a few iterations of a component I'm
currently working on just to give you an
example of what it's like to build out
the individual components, right? So
let's go through my prototyping code
file over here. This is set up to my
local folder. I have a folder path
inside of my
MacBook and it's essentially set up for
that. I'll do separate videos on
actually getting started and set up on
Claude code, but I just want to show you
just sort of like give you the aha
moment of what this thing could look
like and be for you if you go through
the process, right?
This is a prototyping homepage I
created. We were just inside of the
windowed app simulator, which
essentially simulates the entire
application with all of the different
interactions. It's all clickable. It's
all interactive. It works just like you
would expect in the live production app.
Except that of course it's just a
front-end UI with no back-end or
anything like that. But as I work on
this, it's always ready to be shipped to
development, right? So none of those
design cycles are relevant anymore. I'm
just working with Claude code in the
chat, working with the agent to bring
the components from Figma, design them
inside of Claude code,
you know, QA the design and get it to
pixel accuracy. Once it's ready, I plug
it into a prototype right over here. And
so I'll go into the components view over
here where you can find my entire design
system in this page. So it's essentially
just a navigation across my prototypes
and components. I have one prototype
which which is this which I was just at
and then below that we have all the
individual components, right? Again,
here's the dashboard, the individual
task card, new task two,
new task three.
All of it fully interactive as you can
see.
I can add dates. I can add my subtask.
I can cross those over. I can delete
them,
right?
It just works exactly as expected.
And this is about I'd say one week's of
work
bringing all the design from Figma to
this setup and we've got like I'd say
about 80% of it is is in there, but
there's a lot of fine-tuning to be done.
And I'll give you an example of that.
For example, the task card, the main
menu, all of that is what I've worked on
very early on and it's to the level
where now it's just you know, pixel
accurate to the design. If I go to my
Figma design for example,
you'll see over here
um this is our nav menu over here and
you can see this is very familiar in
terms of design. It's pretty much
spitting image
to what you see
um in
inside of Claude code, right? So there's
Claude code
and then there's also the task card that
we showed earlier. Let me go into the
task card
and then pull up Figma. You can see like
hyper accurate. There's no difference in
this component over here to the one that
I have in Claude code, right? So you can
get that level of accuracy. And so the
way it works is
I'll show you a component I'm currently
working on. It's sort of halfway there.
You give Claude the context of what
you're building, what component it this
is and and what it's about. For example,
I have a settings panel. This is where
users go and adjust the settings for
their app.
Keep it really simple and then I plug in
the Figma URL. I've got
the Claude code Figma MCP and plugin
both connected over here. So I've got
the plugin and the connector for the
MCP.
If you're not in the organization plan
or enterprise plan on Figma, then you
will have limitations with the plugin
because you Claude won't be able to get
all the code context from your Figma
files, but I've been working without it
in fact and it's been okay because what
you can do is add your prompt, add the
link to your Figma link and Claude will
take a screenshot for the reference,
okay? So the screenshot is good. It's
not good enough like
it gets enough context from the
screenshot and can do fairly a good job
of designing it, but what you want to
supplement on top of that is simply
going to Figma
and let's say we're designing this
component over here. We then switch over
to dev mode and in dev mode as you know,
we'll have HTML and you would just want
to copy the HTML code over here of
anything that you're designing
essentially. So that's how that works.
You copy it and then you paste it to
give it context and it would do a
fantastic job of getting it accurate if
you give it the code, the link and a
basic prompt or explanation, right? So
coming back inside of my prototype,
looks like my prototype was reset. Let
me just reload it again.
So in essence, that's the process and
then another part of the process is
defining to Claude
via and what we call an MD file.
Essentially MD files these text files
that are
instructions to Claude in terms of your
project setup or what sort of core
instructions you might want to give it
at the start of any session that you run
for the project. For example, in
my Blitzit project, what I'm currently
doing is all these components that you
see over here are actually connected as
sort of source of truth to these
individual components over here that are
isolated. Whether I make the change
directly on the prototype itself or I
make a change on the individual
component, it'll always be mirrored,
right? So that's a you know, very
convenient workflow for me. So I don't
have to do any of this maintenance. If I
make changes in the component, I don't
have to kind of find old screens and
make sure it carries forward. It's all
done automatically because of that MD
file instructions.
And I've also instructed it to always
make sure that Claude stays on brand. It
always references the style kit. The
style kit has all my colors, my
typography, my button components and
some other styling information. Now once
you've got your core design system
inside of a prototype and you've kind of
rebuilt everything from Figma from
scratch inside of Claude in this format
that's easy to navigate, that has all
the rules that you want and you've got a
fully functional prototype of the app
itself,
it's very easy to then build out new
features, right? For example, we never
had a calendar feature. It's a highly
requested feature. It's always been a
pain for me to design manually. I gave
it a shot in Figma and I wasn't really
happy with the design. And so now I'm
not even going to Figma to design
concepts or you know, I don't ideate on
Figma. I ideate straight in code in
front-end UI, which is just insane,
right? Because the ideation timeline as
well is is a long-winded timeline to
kind of figure this out and you know,
later on then making them into final
components and prototyping.
But ideation can go on for a while until
you actually nail, you know, how you
want to do the the feature, right? How
does the feature come together? And so
now I'm just telling Claude sort of
one-shot prompt, "Hey, I need a calendar
feature. You know, the calendar feature
would
allow us to schedule in tasks directly
on the calendar in a week and month
view.
I want to see also all the existing
scheduled tasks in the calendar view
and any kind of meetings connected from
my Google calendar integration. I want
to also see my all day tasks." And now
what you see over here wasn't exactly
what it looked like in the first
version. It was much sort of simpler and
more basic. So one-shotting it will kind
of get you to like sometimes 50 to 70%
of the concept or if you're lucky, you
can get to like 80, 90%. But you
one-shot it to kind of just get the
engines going, right? It's a good way to
kickstart and build from, right? And so
you one-shot prompt the feature, build
it out and then from there you're just
working with the agent through natural
language, making adjustments, making
tweaks, you know, and so like you know,
there's a lot of things that I added
over here
you know, in terms of spacing, height of
like spreading the entire calendar
across this entire windowed kind of
experience. The tabs of switching
between month and week was in a
different position before and the way we
actually switch between them was done
like you know, we had these sort of
chevrons on either side of the whole top
folder of the calendar. So there's a lot
of different sort of approaches it had
initially which then I went and
fine-tuned in terms of both UX and
design, right?
And this is what got me to this level
where I'm really happy with it. And this
is ready to be shipped and sent over to
our development team, you know? So, it's
just incredible, right? We just live in
extremely weird times. Now, for the
remaining of this video, what I'd
actually like to go through is sort of
what it looks like to iterate on a
component, right? We have this date
picker. If you look at the our live
application, this is what our actual
application looks like. This is what our
date picker looks like today. You
schedule a task and it comes in like a
little pop up and then you pick a date,
and then you, you know, choose whether
you want it to be recurring or you
choose a specific time. The UX is okay,
but it can be much better. And so,
the opportunity you have here is amazing
because not only can you migrate your
components, but then you can iterate on
those same components, and then it'll
just be,
uh, you know, kind of synced globally
across, you know, your prototypes,
right? Which is, you know, sorry, I just
can't get over it. This is incredible.
Um, and so, one of the biggest feature
requests we've had is our users just
want to sort of separate, um, due date
and due date. So, instead of having sort
of the calendar view, uh, as the initial
starting point to pick a date and then
go into the kind of uh, settings of that
date and whether you want it recurring
and whatnot, we've completely flipped
the experience and have both due date
and add deadline in the same view so you
can do both because you might have want
to have a date that you want to start
the task and a date that,
uh, you want to finish it by, right? Uh,
and this is what sort of this whole
session that I've been doing so far has
got me to. You can see, it's quite a
long session of lots of prompts.
Um,
you know, just asking to adjust things
as we go along. So, let's continue off
where I'm from. I'm going to do a couple
of iterations and we'll end there.
Um, one of the things that we did with
this component is that I asked it to
keep the due date and add deadline in
the same view.
And the way it's done that it has this
little interaction where you have due
date, pick a date, and then add deadline
has a little bit of a different approach
to how you do it, which I'm not too
happy with.
Um,
you know, I'd much rather have it kind
of mirror the exact same styling as the
pick due date, right? So, I'm going to
ask Claude to do that. And I like to use
the mic option just to be, you know, you
can speak faster than you type, right?
So,
make sure that the add deadline
UI pattern is similar to the due date
add pick date pattern
with the button styling and the default
state.
Okay, so that should more or less get me
there. Um,
so, I want to fine-tune some of this add
date UI pattern similar to the due date
specifically.
Uh,
due date
due date pick date pattern
with the button styling and the default
state.
Let's give that a go. Let's see what it
does.
So, you can see now Claude is getting to
work.
It's reading my file. Uh, when it's
doing any of these actions, it probably
also get the context of my MD files.
It's following the instructions.
So, it see it says that it's, um,
looking at the deadline slot and it's
understanding the pattern versus the due
date.
Okay, Claude says it's identified the
issue.
Um,
and it's spot-on. It's exactly what we
said. We, you know, has a icon and label
with the pick date button approach, and
the deadline just sort of has a full
stretch. And there you go. It just made
the change for me, right? So, as we're
talking, now we have the pick date and
we have both.
Um, now that I see that, it kind of
looks a bit awkward in that you have
both that looks kind of very
symmetrical. So, I I kind of understand
why I did that initially, but, uh, you
know, it it just seems strange to have
completely two separate ways of doing
this kind of the same thing, which is
picking a date and then, you know,
setting it up. Um, so, let's see if we
can work on this to fine-tune it a bit
more. Okay, now that it's done,
let's see how this comes together. So,
there's the deadline.
There's the date.
Hm. So, I do wonder if pick a date
should
should we start in this format or
is it too much to ask to make the whole
calendar inline
when you're picking a date? And then it
hides all the other settings. So,
when you're picking a date, everything
below turns into a calendar. Let's give
that a shot, you know, there's nothing
to lose. It also makes this whole thing
more compact, um, instead of having
expanded views. But then again, it is
also nice to
see all the context in one go, right?
So, you can kind of pick a date.
Hm.
Because we literally have nothing to
lose, I'm going to go ahead and try to
see if we can try the nested approach. I
do like the windowed approach of having
sort of the extra popover for the date
selection, but I can't help but think
what it would be like when it's nested.
So, let's try this out.
Make the calendar selection nested
inside the original
popover.
So, the calendar selection for due date
will be
underneath due date
and for deadline underneath deadline.
The
both buttons would turn into a select
state with a X icon to close.
Um,
and
when you close it, it returns to the
default state with the plus icon.
Let's give this a shot. Make the
calendar nested inside the original
popover for the calendar for the due
date. I just make this clear. Due date
will be underneath the
due date
section.
The
Uh, the both
both both buttons.
There we go. So, created prompt list.
Send that in, and let's see what we get.
All right. So, I fast-forwarded about 15
minutes across a few iterations through
prompting,
um, that's led me to where it is now,
which it still needs a bit of work, but
at least I've solved some of those core
issues that I was concerned about
earlier. So,
um, for example, we've made the pick a
date consistent between due date and
deadline. So, the same UI pattern. As I
click this, it expands the calendar, and
we wanted it inline, which it has done,
right? And the cool thing about that is
that to maintain a reasonable vertical
space or vertical height, we only show
one calendar view at a time. So, if I'm
picking the date for due date, it only
shows that, and deadline, it only shows
that. Once I pick a date for due date,
I've also nested the repeat options
inside of a drop-down. It was a list
before,
uh, and it said you just pick what you
want, and it would follow that, or
custom would give you the different
options for custom. And then if I pick
the date over here, this is as long as
it gets. I think it can optimize a bit
more to make sure,
uh, taking too much heights because in
the experience, cuz this is a a pop-up
or a popover, depending on how we make
it available when they select the date.
So, a little bit of improvements here on
the heights. I have to explore how we
kind of pack in some of this design.
But, um,
overall, it's there, right? Like, we've
managed to make those, uh, interactions
is way better than the current solution
that we have. If we go back to my live
app, this is what it literally looks
like today. You pick a date on a
separate screen, you hit next, and then
you pick your settings for it. This is
just a much better. Everything's in one
view. We also have the option for
deadline now, which is a highly
requested feature. So, as you can see,
you can build out these roadmap features
so much easier in functional UI that's
ready to be shipped to our developers.
So, I'll keep working on this. And by
the way, I'm planning to create more of
these videos in the future, so do stay
tuned. Along with that, I also have an
intention to build out a live workshops,
which you can join and work through, uh,
you know, projects similar to this. I
might create sort of test projects so
that you can improve your prototyping
skills on Claude. So, if you don't want
to miss any of this, make sure you do
follow me. Other than that, I'll see you
in a future video. Take care. Bye.
