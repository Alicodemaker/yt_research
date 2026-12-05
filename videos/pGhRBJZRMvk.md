---
title: "How I designed my new app with Claude & Paper"
link: https://www.youtube.com/watch?v=pGhRBJZRMvk
status: Filed
note: "Guide: 05-design-ui — locked-UI page, updating every mockup"
added: 2026-11-24
---

I'm designing a new app right now, and this time I'm taking a very different approach. I'm
creating detailed design mock-ups of almost every screen, or I should say Claude is
helping me do that, in a design tool called paper. Now, this video is not sponsored, but I
do want to show you how I'm using Claude and the paper MCP, and how these have completely
changed the way that I design, spec, and then build a new app. And I think that this is
how we can finally break away from that vibe-coded look and get back to crafting
high-quality UI and UX now that the design tools have finally caught up to what AI has
been able to do in code for quite some time. So, in this video, I'll walk you through my
whole process. I'll take you inside my design file, and I'll show you how I'm using Claude
to iterate and dial in the exact experience that I want for my users. My new app, by the
way, is called Qs. It's a Mac app for making videos. So, it lets you plan a video as a set
of cue cards, and then it takes you through recording and editing in as little time as
possible. And of course, you can bring your own agent and have it help you every step of
the way. So, if you're making any kind of video and you want early access, you can get on
the list by going to Qs.studio. Now, this app has a lot of interconnected screens, so I
knew I would have to spend a lot of time getting the interface details just right. Now,
for most of my career, I've been designing in the browser with HTML and CSS, even before
AI entered the picture. But then, as AI models got so good at coding, we leaned even more
heavily into that idea of having AI just design our apps directly in the browser. And I
think that's how so many of these apps have that vibe-coded look now. Claude design aimed
to reintroduce design back into the process, but, you know, in my opinion, that only
continued that trend of leaving too much of the design work to AI without letting us, the
human in the loop, actually sweat the details. So, for this app, I wanted to take my
vision for a video creation tool and really start with a blank slate and work out exactly
how every screen and every interaction should look and feel and function. So, in my
previous products, I would have just gone from idea to spec to code base. But, this time I
knew that I wanted to start with a deep design phase to get those details right, and
that's what I'll show you today. And if we haven't met yet, I'm Brian Castle. I run
Builder Methods Pro. That's a community of fellow builders shipping real products with AI.
Actually, next week we're having our next live Q&A and sharing session where members and I
share what we're building and get feedback and get unstuck. So, these are happening every
month for members and recordings are always available. So, if you want to join us, you can
go to buildermethods.com/pro. So, let's dive right in here. I'm looking at my project in
paper. If you're not familiar with paper, it's pretty similar to Figma. It has the same
sort of layout, you know, lots of art art boards and you can design stuff. But, to be
honest, I haven't actually designed anything here by hand. Everything that I'm going to
show you has been executed in paper using Claude with Paper's MCP. They have a really good
MCP connection, so you can bring any agent to do the design work for you based on your,
you know, prompting and direction. And that's exactly what I did here. So, this is my
project in paper. It's really extensive. I've got lots and lots of screens here where I
just went through and worked out exactly how I want every part of the app to to look and
feel, you know, kind of worked out all the different views for how, you know, we work out
of a video with a timeline and script-based editing. You know, lots and lots of detail and
design cues that need to flow from one screen to the next. Of course, you can bring your
own agent, so I designed this built-in terminal on the right side, and that helps you kind
of plan out your cues. It can do the editing for you. I even worked out all the keyboard
shortcuts and how that interface is going to work and how you can customize those. So, you
know, just really sweating every detail about how all of this stuff fits together. Now,
the way that I've organized my project here in paper is if you see over here on the left
side, they have this thing called pages and what we're looking at is the first one called
UI locked and that means that these are all the UI screens that I have iterated on quite a
bit and then locked and decided like this is what we're going to use as our source of
truth. This is what we are building off of. Below that I've got a page called design
system. So, I had Claude go through and sort of extract all of the individual components
like the buttons and the menus and the toggle switches and all these little components
that we use throughout the entire app and that's how we ensure everything is consistent
and and helps the user stay oriented no matter which part of the app they're in. I'm going
to talk more about the design system later in this video. And then I've got these two
pages down here and this is where I sort of like did some exploratory stuff and threw away
some previous versions. So, if I look at early concepts not using I like to be very
descriptive in these pages. You know, these were some of the very first concepts where I
was kind of figuring out, okay, I want like sort of a system of of cue cards and and you
sort of read them off of a prompter. This was obviously like too busy on the page. Started
to kind of work it out of a few different ways. I experimented with having your agent
panel pop up from the bottom versus off to the side. And you know, then I started getting
into like how can I organize the the timeline in a way that makes sense? And of course we
want to have like script-based editing. So, I was kind of playing around with different
configurations on how all that kind of stuff fits together. Later on this idea developed a
bit further blocking off your video into sections or cues. That one that idea didn't quite
stick. So, as you can see, I went through lots and lots of iterations on this. Now, again,
I didn't actually go in and, you know, hand-design every piece of text and box and line
and button that you see on these. In fact, I didn't do that at all in Paper, and that's
what I love about using Paper cuz they have this really great MCP. And you can follow
their instructions on how to install the Paper MCP. It's like 2 seconds. And so, over in
Claude, which I have connected to Paper using the MCP, this is one of the earlier Claude
sessions that I was having a couple of weeks ago as I was having it do the design work in
Paper. So, So, you know, here was one of my earlier prompts where I said, "Okay, we're
continuing to iterate and figure out the best UI UX for the timeline interface. Version 12
has this layered approach, and, you know, it We're also playing around with this idea of
queue containers." And I said, "Let's try a version that keeps the queue containers, but
also keeps that top bar to display" So, you know, I'm going back and forth just like I
would if I were directing a junior designer on my team. And as you can see, you know,
Claude is taking screenshots, and it's doing work in Paper here, and just went down and
continued this process for multiple days. Uh maybe a week or two is is what I spent on
this. Just really going through and trying different ideas out with Claude, and and every
time I'm I'm basically prompting, and Claude is then going into Paper and executing. Now,
going back further in time, way before I even opened Paper, uh I started to work out the
initial concept for this new app that I would be calling Qs. And I went through
conversations with Claude, uh what I call cycles, and I covered how I use cycles and how I
organize my large projects. I covered that in a previous video on the channel. Um so, I
had, you know multiple cycles where I was working out, you know, different early
prototypes, what the business plan for this new product would be, what my strategic
planning would be. So, in this particular conversation, which happened about a month ago,
it produced a couple of different outputs. And so, these are just like concept boards.
These are not actual designs. This was just created by Claude, um just like kind of
artifacts to help me think through some like rough concepts for how uh a video creation
tool might come together with, you know, the particular ideas and my own workflow for
creating videos. Um just kind of like there's there's so many different ideas that need to
come together. I find that collaborating um with Claude in this way really helps. And I
was kind of thinking through what the user journey would be, like how they would go from
setup to, you know, doing like a raw take for an idea, then going into planning,
recording, and finishing, and how that all might fit together. So, you know, like that's
just like a very early early sketching and and kind of discussing in concept. So, that was
a a month ago. About 2 weeks ago, I was working out the design in paper. And now, let's
fast forward to today, where I have an active thread. I'm going to say um launch the app.
So, I'm going to have Claude actually launch a local version of the Mac application, which
is currently in progress. I'm about, I don't know, 30% of the way of turning these uh
designs into an actual application. So, here it is. And you know, again, this is not a
finished app. It's it's really only about 30% built. Um but, this is sort of like the
dashboard area, where I can organize my ideas and then the active projects. Now, why don't
we actually show you how I design with Claude in paper and show you this in action? So, um
let's go back to my paper project. And I'm going to go to my UI locked page. Now, as I
said, most of the pages or views in the application are mostly already designed here, but
I think that there's one part of the application that I have not yet mocked up with
Claude. So, why don't we do that here and I'll show you how this works. It's really pretty
simple. So, I'm I'm going to go into Claude. I'm going to go into my build queues and I'm
just going to give it a prompt and say, "I don't think that we have mocked up the export
of a final video screens yet. Check what we have in our written specs for that and then go
ahead and mock those up in paper. Add these to the UI locked page in paper." You know, out
of those those early concepts in these cycle folders, I I really started to kind of like
document all these specs. And so, right now Claude is looking back at all those previous
conversations. I had many of them, you know, which produced many different artifacts. And
it's going to go into to paper and then and then mock those up. Okay, so here we go. I can
see it's actually working. I'm not doing anything right now in paper, but you can I don't
know if you can see it. There's this sort of animation that's happening at the top-right
corner of the artboard in paper. That means that something, like an agent, is working on
this and these little dots mean that like action is happening. So, I'm going to wait
another minute or two. I love this. I love actually watching the screen come together live
just right before my eyes. You know, it's just adding little details. Now, if you're a
designer and you used to work in Figma or any app and you used to create these mockups by
hand, just think about all the hours that that used to take, you know? As we move over to
this next board, I've got a few more screens. I like the button to show in finder. That'll
be nice and handy. And it's still just sort of tweaking some final details here. Let's see
what's what's over in Claude. All it says is like it's using paper and it's going through
this this checklist. So it's going to give me a report in just a second. Okay, so it
finished up the export views. It ended up being about seven different different views. So
we you know, we start with ready and then we move into uh rendering and and exporting.
It's now finished and uh here is where we can sort of uh decide to export again. Of
course, we can watch it through and we've got more options over there. So that's looking
good. And then back over in Claude, you can see that Claude took screenshots of its own
work to verify that um it it did the job correctly. It's sort of doing some
self-verification before all that happened before it finished. So then when it verified
that it's looking good, it gave me this uh final view and it gave me some details on
exactly what it created um and and you know, sort of its like little design decisions that
it made along the way. Now, of course, what I would normally do is go in here and really
think about every one of these details and think through, you know, does this fit with my
overall goals for uh for this application and for how I want users to be able to export
their videos. That's time that I'll spend probably later today as I think about that
before I go ahead and build it. You know, the real value of a long design phase like this
isn't just that it lets me think through all the details. It's that whenever I make a
small design decision, like let's say I decide the color green means a certain thing in
the app, then I can have that change reflected back through all of the other mockups where
that shows up and then we're building off the same source of truth and we're not drifting
away. Right? So back in the days of designing by hand in Figma, that type of detailed
design work would have taken days to go back through and update all the little symbols and
find all the spots in the project where a button shows up. You know, now with Claude and
the Paper MCP, making that change on one screen is so easy, and then I can just tell
Claude, "Go find all the other places where that also needs to be updated and realigned."
So, let me show you an example of how that type of thing happened in this project. So, in
this video creation app, after you've recorded a bunch of takes for, you know, each of the
cues in your video, you have your transcript, then you get into this timeline editor, and
as you can see, it's it's kind of busy and complex. So, I was thinking about how can I
make this simpler and help orient the user in terms of like what are they currently
editing, what did they select? And I tried to play with some color here. So, the blue
clips on the timeline are actual content, so like camera recordings or screen recordings
or motion graphics. The red clips are audio, and then these uh violet clips are uh like
adjustments. So, you can do like a zoom in, zoom out, color corrections, things like that.
So, in this view, what I'm looking at is I have a camera recording selected here at the
bottom, and that opens up this editing panel where I'm editing that particular clip, and
this panel is sort of colored blue. All of the options, the header, and everything are
blue. But, if I jump over to this view, where I have selected this little violet clip
here, this is like a zoom like a like a punch in. So, I selected that, and now the editing
panel for that particular clip, where I can manage the the zoom effect, is is violet. So,
violet means it's an adjustment clip, like something is happening to the content, whereas
blue is the content itself. The third color there is green, and that's what defines the
layout. And this is what's going to really speed up the process of creating a video, where
like each section of your video just automatically snaps into a particular layout, whether
it's a camera plus screen or full screen or motion graphic. And you know, there's going to
be lots of other like smart options that you can apply to all the content that fits into
that section of the video. And since we're editing that layout section here, we see green
here. So that's like a detail that it took me a while to decide on that color system. And
once I did, I asked Claude to go back through and find all the different places where, you
know, we have these clips in the timeline and the editing panels, and just make sure that
all of that stuff is consistent because now that we're in the building phase and I have
Claude building off of the content here, I want to make sure that my coding agent, no
matter which mock-up it's looking at, it's using accurate colors, accurate details
throughout the whole process. Now once the design was far enough along, it was time to
codify the design system. So I've talked about design systems on this channel before, and
it's basically a way to ensure that all the buttons and the menus and the components that
we use stay consistent and don't drift from one part of the app to another. So we don't
want our agents to reinvent how to design a button every time we need one. And that's
where establishing a design system really helps. So once I had all these design details
sort of worked out, I had Claude go ahead and add this design system page right here. So,
it sort of just extracted all of the individual buttons and the inputs and the toggle
switches and these little, you know, components that we use throughout the application. So
sort of just sort of to make one single source of truth for like every time we are making
these things or showing them in the application, this is the official way that they should
be designed. That's what a design system is. So, we've got like light and dark modes. So,
once I had all the UI screens figured out in paper and we set up the design system, I then
had Claude turn my mock-ups into a written spec. Now, I've been talking about spec-driven
development on this channel for 2 years now and I've tried to show you that specs can be
written and organized any way that you want. And how you create your specs, that should
evolve as your craft evolves and as the models get better. Now, this project was one of
those times where my spec-driven process really changed a lot because this time I started
with that visual design mock-ups phase where we decided on a lot of the functional
details. So, my next step was to codify all those decisions into written spec documents so
that agents have both the visual reference and the written technical reference when it
comes to building out this app. All right, so I'm back in Claude desktop now and I'm in
the same session that I've been working through as I build out the actual Mac application.
Um here are the files and I I always like to organize my projects into cycles. Again, I
covered that in a recent video on how I manage these really large projects. So, this one
is this build spec uh cycle and I broke down the spec into many uh individual markdown
files. I I should say I didn't do that. Claude did that. Right? So, Claude took all of the
decisions that we had made in paper and like all the little things that we had like
discussed and then mocked up in paper, turned that into these written technical specs
covering like all the edit areas, the presets, the settings, um you know, just like kind
of jotting down exactly how I want every feature and piece of functionality to work. And
this is definitely one of the more complex uh more of like a prosumer or almost like a pro
creator type app. So, you know, uh it has lots of little bits and and uh decisions and
functional details that need to be um sort of decided on. And and I did go through all
that stuff during the design process, and now we have it all written out. Okay, so we have
all all that stuff kind of written out in, you know, files and files of spec documents,
but what's Claude going to do with that? Like I can't just like dump all that onto Claude
and expect it to just build everything smoothly, right? So, I wanted to build it out into
a road map. So, after these spec documents were hammered out, I had Claude write up a road
map and break it up into multiple phases. So, each milestone is a phase. This is milestone
zero, one, two. So, as of right now, uh I've already built out milestone zero and one. And
then we have, let's see, four, five. There's going to be six uh milestones on this one.
And this is something I like to repeat. Yeah, I could throw this entire road map, all of
the milestones, all these specs, the designs, I could throw all of that at Claude Opus or
Fable or Codex, and yeah, it'll probably build most if not all of it, but it's going to
lose its way, it's going to get confused, and things are going to break along the way. So,
I still like to go milestone by milestone and have it build out, you know, one piece of
functionality at a time, and then stop, and then I come in for review, and I and I do that
refinement. So, for example, um we've already built out the foundation and the dashboard.
And, you know, that's a chance where I get to actually look at the application to see how
it's coming along. And And, you know, once I see it in the functional app, sometimes there
are additional tweaks, whether it's to the UI or the functionality, that I want to make
here before we move on into the rest of the build, right? So, um here we're looking at the
dashboard. Let's see what that looked like in the mock-up. So, the dashboard is up here.
So, this was the mock-up in paper and this is the actual application for how it turned
out. It's pretty similar, you know, um I did uh add a little bit more detail to these uh
thumbnails. One of the things that we didn't quite mock-up in paper were these uh hover
states. And also, I worked out that I want everything to be very keyboard friendly. So,
that kind of stuff I added once I was here in the application. Um another thing that was
not in the original mock-ups, but I definitely wanted to add it was a search. So, we have
this icon up here, uh but I added the command K menu so that you can, you know, take any
action that you want. And of course, I can use the keyboard to pop out the terminal. And
that will let's me run Claude code. It let's me bring my own agent to Qs and have my own
agent help me with the editing and help me plan out Qs and help me plan out scripts for my
for my videos. So, that's a pattern that I really like these days, especially for local
Mac applications, you know, to have an MCP for the application which allows users to bring
their own agent and then that agent can basically do all the same things that a user can
do in the user interface. I really like that pattern and that's definitely what I'm going
to be going with here in this product. Oh, and one more thing that I spent more time
designing once it was in the actual application is the actual recording interface itself.
So, uh if I go back into the mock-up, that was something I actually didn't spend a whole
lot of time on in the mock-up. So, the recorder is this little like pop-out window. Uh
it's like a separate window from the application. So, if I go into this project and I go
into record. Here is the actual recording interface. And you can see it actually gives you
the ability to run multiple takes. And I can start a new recording here, and I can turn
these guides on and off if I want to. I That's an example where I didn't really get too
deep into the into the weeds on that when I was in uh paper. So, I spent a lot of time
working out these details and making this nice and like easy to use. And you know, it's
still a work in progress. I'm showing you I'm showing this to you in real time. It's about
30% built at this point. Now, if you want to follow along and get early access to this new
app for creating videos, you can get on that list by going to queues.studio. And if you're
building your own products with AI, come share them with us inside of Build Your Methods
Pro. Our next live Q&A and sharing session is happening next week, and members always get
access to all the past recordings. So, you can join us by going to buildermethods.com/pro.
Now, you may have noticed that I'm not using plan mode for these big projects anymore. So,
if you want to see inside how I'm organizing these large projects with agents, check out
my recent video where I show my current system. So, follow along by hitting subscribe to
the channel, and then I'll see you over there next. Keep building.
