---
title: "Cloud agents fixed multi-tasking"
link: https://www.youtube.com/watch?v=gnDVLqk3BDg
status: Filed
note: ""
added: 2026-11-24
---

If you've watched people run four or five different coding agents at the same time, and
you've wondered, how do they keep all of it straight, you've probably heard two answers to
that question. One is they use a thing called Git work trees. Or the other is maybe they
use cloud agents. So maybe you've tried work trees, but they were sort of confusing enough
that you just went back to working one-on-one with a single agent, you know, one task at a
time and then just waiting. And maybe cloud agents sound interesting, but you haven't
really seen what they look like yet. So, I don't use Git Work trees anymore. Every one of
my agents runs on its own computer in the cloud, not on my laptop, not on my Mac. And so,
in this video, I'll show you what that looks like. And I'll give you the three reasons why
I have moved all of my work into the cloud with cloud agents. And I'll also answer the
obvious question which is if every agent is working in its own isolated workspace in their
own machine in the cloud, how can they actually work together and talk to each other? And
at first that was a pretty big area of friction for me. But I learned my way around that
limitation and it became my favorite aspect of multitasking with agents in the cloud. Now
the tool that I use for this is called AMP. And AMP calls its cloud agents orbs. And so
this video is not sponsored by AMP. I'm just showing it because I think it makes working
with cloud agents really easy. You can also use a tool like Cursor. They have a cloud
agents feature. You can use tools like Devon and Conductor. Those are also cloud-based.
Even Claude and Codeex have their own versions of running tasks in the cloud as well. So
there are multiple different tools that you could use to go cloud-based, but today I'm
going to show you my favorite, which is AMP. All right. So I'm looking at AMP. And over
here on the left side are all of the different orbs or cloud agents uh that I have
running. So as you can see I am uh multitasking. Each uh colorcoded set of orbs is like a
separate project that I've been working on. Um so I am you know really really multitasking
this way. And you know the you can sort of see how some of these are indented underneath a
top one. Um so the the top one is sort of like my orchestrator um agent. uh and then that
one delegates and spawns and talks to these other um cloud agents. So each individual one
is actually a project that is running in the cloud on its own separate computer and I can
you know look at the the files that are going on there. I can see, you know, uh what what
changes were made. And it's even got this pretty cool feature where you can uh run the app
uh locally, which means it's running locally on the cloud computer. And then it creates
what they call a portal where I can actually view the app in my own browser where I am
here. So, here is a little project management app that I just started building as a a demo
project. And u you know, I've got a couple of projects here. And this one is running
locally on the cloud computer that is running this this project. And so we're going to be
working on this one today. And we're going to make a few changes to it. So I'll start by
just archiving that particular amp so I can start fresh here. And I'm also going to sort
of tuck away these other projects that I have been working on this week. So those get out
of our way. And uh yeah, let's just start up a new orb or a new cloud agent if you will.
So, um, I'm going to select that project, which is, uh, it's a project management app that
I'm calling projects. Um, this is not a real tool or anything, just a demo. Uh, they also
have this pretty cool thing where I can select a different mode, and I can basically, um,
toggle between different models. And I'm going to start by giving it a prompt. All right.
So, I want to add a simple search at the top of the app, which would let me search
projects by name or keywords that might be present in the project's description. All
right. So, you know, basically we're going to add a simple search feature and I'm going to
start that up. And so now what's happening is it's going to start this task. But first
thing it's going to actually spin up the orb or spin up the cloud uh virtual environment
here. And that's one of the things you know when working with cloud agents, there is a
little bit of a delay when you're just starting up a brand new task because it does need
to, you know, initiate the new um cloud environment. Um there are ways to save some
default settings and some default scripts and things that need to get installed on the
cloud environment. You can also save uh credentials and secrets that uh that need to be
used to connect to different services. Um so that is all set here. So now I can actually
see the files in this Ruby on Rails app. Um that is so all of this is actually up on the
the cloud environment and now it's getting to work on you know adding that keyboard first
project search at the top of the app. One of the things I like in AMP is you know like the
overall interface and all these little like personality details. Um they have this like
animating orb when you know you know to show me that this particular agent is currently
working on something. So that's that's pretty cool. All right. So that took a few minutes.
It looks like it's all set. I can see uh some of the files in my project have been uh have
been edited. Those are marked with uh the yellow color. Um I can also see all of the
changes here. Um but what I really want to see is how this thing looks in action in the
actual app. So what I'm going to do is I'm going to ask the agent run the app and open up
a portal so I can see it. So, this is going to use AMP's portal feature, and it's going
to, uh, set it up with a simple Okay, so, uh, it just opened up a portal, and I'm just
going to click that to open it up. Uh, I could open it up here in AMP itself, and that
works, but I actually just like to open it up in my regular Chrome browser. Just creature
of habit here. Okay, cool. So, I can see the search field is up here. I like it to be
keyboard friendly, so I'm just going to hit the slash key, and that is working. And let's
see if it uh Yeah, cool. Very nice. So, I'm going to look for that launch project. And
there it is. And if I hit return, yep, that takes me right into that project. Perfect.
Now, one of the most satisfying steps in the process is of course to ship the change. So,
I can go to the the changes um and I can use the the keyboard shortcut to ship it. So, I'm
just going to do that right now. Got that pretty cool effect. And what that is going to
basically do is it's going to give um AMP my uh you know my preset prompt for uh merging
it into main. And of course you can uh configure this to just push to a feature branch.
You can have it issue a PR and open that up on GitHub. But if you're just a solo builder
like me and you just sort of want to like move fast, especially on smaller projects like
this, um you can just do it that way and just ship it. By the way, if you're new here, I'm
Brian Castle and I run Builder Methods. That's where I host live and recorded workshops
that help you stay current on building with AI. So you can get my free builder briefing
where I share five minute takes on staying ahead of this curve. You can get on that by
going to buildermethods.com. And you can join my next live workshop where I am going to be
diving deeper into how I build using cloud agents or you can catch any of the past
recordings of the previous workshops as well. So you can join us there by going to
buildermethods.com/workshops. All right. All right, so here's the first reason why all of
my work is happening in the cloud now. I'm able to fire up agents on tasks and then I can
just get up and walk away. I can even close my laptop and shut off my computer mid build
and then I can open up AMP on my phone or switch to any other computer so that the same
thread is right there still working and I can pick it up and continue from anywhere. So
here's the second reason why I'm all in on cloud agents and this one's even bigger than
the first. Every agent has its own checkout of your git repo. So I can run several agents
at once with nothing to set up. Compare that to running parallel agents locally with git
work trees. You know, like three folders, three branches, three terminals. I mean, it
works, but it's cumbersome. And most people try that a few times, but then they just come
back to working one-on-one with a single agent, and then they have to just wait for each
task to complete before they can start the next one. All right. So, let's try a little
multitasking with orbs using two different cloud agents at the same time. So, let's fire
up a new orb once again. And we're going to select my projects project. All right. On this
first one, and I'll give it a prompt for what I want to do here. I'll use my voice for
that. Let's add the ability to create and update and delete notes on projects. And when
you're done, run the app and open it in a portal so that I can check it in the browser.
All right. So, it's going to uh start up the uh start up the orb right here. So, that one
is getting to work. And while that's working, let's fire up another orb, another thread,
if you will. And on this one, let's change all of the buttons and that primary color from
blue to red. And I forgot to instruct it to uh run the portal on that one. So, I'm just
going to show you that I can actually queue up additional prompts to uh to either steer it
while it's working or I can cue them up to to be sent in after it has like its next uh
available opening. So, I'm going to do that here. And when that's all set, run the app and
open up a portal so that I can see it in the browser. And I like to use the pinning
feature in uh in AMP. And and then I can also give these like a unique color that makes it
easier. And I even added some rules in my agents.mmd setting inside AMP to instruct it to
like automatically color and automatically pin my uh pin my threads to sort of keep things
organized. And that's really helpful, you know, when I have multiple projects going and
multiple uh threads happening underneath each one. Like just a little while ago, I shipped
some new features in my FlyWrite app. I'm working on my video process. I'm doing some some
growthbot work down here. So, you know, really multitasking while I'm actually recording
this video and showing you uh this stuff in this project management tool. So, yeah, just
having a blast uh running these orbs in in the app. Okay, so it looks like both of those
threads are done with their work. So, let's look at the first one, project notes CRUD. And
so, yeah, I can see that it did that. And, you know, one thing that I like that it does is
it typically takes a screenshot of the work that it did and it just puts it right there in
the chat. So, I can immediately see the new feature. I can see that there there is this
new notes feature, but it also started up uh a portal, meaning it's going to show me the
local running app. And I'm just going to open that here. I'm going to open it up in a
browser actually. And so uh here is the project management app. And I can go into any
project. And inside that project, I've got uh this this notes feature. So yeah, let's
create that note. Oh, I see. The the UI that it uh designed is actually not great. it.
This is like the editor of an existing note. So if I want to create a new note, I would
say this is a new note. Hello world. I'm a note. Okay. So now I have a second note. So you
know that UI would need some work. And this is not even a real app. So I'm not going to
worry about that too much right now. But yeah, so that is um the work of one of the orbs.
But if I open up the other one, this is where I asked for all of the links and the buttons
to be changed from blue to red. Again, it gave me a screenshot, but I'm just going to open
up this portal in the browser. And so, notice I have two separate tabs. Both of them are
looking at two different branches. Really, these are both running on two completely
separate cloud-based uh computers, if you will, or virtual environments. Um, so on this
one, you know, all of the links and everything are using the new red color, and that's
that's great. So, of course, from here I could, you know, then like ship each one and
merge each one into main and uh and go through that normal process. And so, really, this
is very much like we're managing a remote team where each team member is working from
their own location, from their own computer. They're pulling down their own version of the
codebase. They're making their own changes and contributions and pushing them back in and
merging just like any remote team would, except in this case, we are managing agents
working in the cloud. You know, one of the things that I got a little hung up on when I
was just getting started with moving all of my work to these cloud agent environments was
how can I have my agents work in their own isolated environments but still work together?
You know, how can I have an agent orchestrate other agents and have the agents actually
send each other messages, right? Because that would be really useful when the agents work
has to wait on another agent to finish their task. you know, one is dependent on the other
or when the work has to span across multiple GitHub repositories and that actually happens
a lot in my projects. You know, for example, when I work on a new feature in one of my
apps and that feature needs documentation, the docs typically live on a separate website
which is a separate repository and that has its own separate deployment. But I want the
feature and its documentation to be shipped and deployed together in concert, right? So
that would need two different agents working on two different machines, two different
GitHub repositories, but the second one can't start on the docs until the first one
finishes the feature and the second one can't write the docs unless it knows what was
actually built in the feature. So how do these two different agents actually coordinate uh
this this work together when they are literally working on two separate machines in the
cloud? Well, as it turns out, this has been the real unlock for me and what has me really
excited about leveraging cloud agents to be able to talk to each other and even having one
agent spawn another agent and send messages to each other and coordinate on work happening
across multiple repos. Let's see this in action. Right. So, I'm going going to once again
start up uh another uh orb or another uh thread, if you will. We're going to start in the
same repository that we've been working in. This is the projects uh Rails app, but I also
have another another repo that I've called project docs. And actually, I have not even
built anything in there yet. It's sort of like an empty repository. Um but that's going to
be like the doc site for this, you know, fictional project management app. And so I'm
going to give this a prompt. All right. So I want you to spawn a new thread using our repo
called projects docs. And there I want you to build a simple documentation site as HTML
and CSS. It should document all of the features and functionality that we've built here
into this application. Have that agent run it locally and then have it set up a portal so
that I can preview it in the browser. All right, so we've just spun up the first orb now
uh which I've named feature doc site. Actually, AMP named it named that for me, but this
is still happening in the Rails application repo. And in just a second, it's going to
spawn up a second orb to work on the actual uh docs site. And there we go. So now you can
see this first one is sort of like the orchestrator. That's the one that we've been
talking to. Um and it even linked to the thread that it has just opened which is uh tucked
away underneath over here. And this one is happening in the project docs project which is
in that uh repository. And so you can literally see here this one has sent it a message.
So this is the message that the first orchestrator sent to the second agent and they're
literally sending messages from two different cloud environments and they're working on
two different GitHub repos. And so when this second one is done, it's going to send a
message back to the orchestrator. Of course, if I wanted to, I can just come in here and I
can, you know, send in prompts and steer it and and and give these sub agents, if you
will, um, you know, additional direction. Typically, I just speak to the orchestrator most
of the time, but I really like AMP because I can still inspect any of the individual um,
team members, if you will, and I can even, you know, look at the files that that that one
is working with, and I can look at the files that this one is working with. And and you
can see that this top one is the Rails application with all of these files over here. And
this one is the simple um HTML site which is not even built yet. All right. So this is all
set. Just took a few minutes. And I can see in the main orchestrator thread that the uh
the subthread reported back and this is the message that it sent to the orchestrator. And
then the orchestrator just gave me this link to uh to open it up in the browser. And here
we go. Here is that doc site that was just created. Um, pretty cool. I didn't really give
it much design direction or anything like that because this is just a a quick project, but
yeah, it's exactly what I asked for. Cool. Um, so, uh, and then I can also see, you know,
go into that sub thread and I can see all the progress that was made here. And, uh, this
was the message that it sent, you know, to the orchestrator. So, this is pretty much how I
work all the time now, right? I'm mostly communicating with like one orchestrator thread
on one orb or or one cloud agent if you will and then I have that one spawn up um other
agents to typically I do that when they need to work on other repos that are sort of
related to each other. For example, earlier today I released some updates to fly. That's a
markdown writing app for Mac. And um you know one of these orbs was for making the actual
update itself in the in the Mac application. Another one was to write up the documentation
to uh you know to on the on the doc site and then even another one was to like release the
the the new released one out to all customers on flyite. So you know multiple orbs uh
spawned on that one and you know that's basically how I'm working in in just about
everything these days. Now, there are two kind of downsides to working this way. The first
is that you do need to have an internet connection, but that's only for you to be able to
see the progress and to message your cloud agents. But if you lose your internet
connection, like if you're, you know, on a train going through a tunnel or something like
that, your cloud agents are still running in the cloud. So you'll see their progress when
you get back online, but your personal internet connection is not going to disrupt your
agents like it would when you are working locally, right? And the other one is that
starting up or waking up a cloud agent has a slight delay, maybe 5, 10, sometimes 20
seconds. And so obviously when you need to start up and wake up a cloud environment,
there's that little bit of startup time that's involved there. But once it's up and
running, it feels really snappy, just like you're working locally. And I mean to be
honest, you know, both of those things are things that I'm happy to live with because I
find that the benefits of working with cloud agents far outweigh those kind of paper cuts,
if you will. So, this is how I work now. I'm not tied to any one machine anymore. I just
start up these agents and I check on them from wherever I am, whenever I want. But the
bigger change is that working this way is what finally got me to really embrace multi-
aent orchestration as my default. I mean, I'm literally multiplying our output by having
agents working in the cloud, talking to each other, and coordinating their work. Now, if
you want a deeper dive in this workflow, I'm going to show it in more depth at my next
live workshop, which is happening in October that's on the topic of building with cloud
agents. So, you can join me there live and there's going to be a live Q&A session as well,
or you can catch the recording anytime in the future. So, that workshop and all of my
workshops are available at buildermethods.com/workshops. So, don't forget to subscribe to
the channel so you don't miss my next video on building with AI. And until then, let's
keep building.
