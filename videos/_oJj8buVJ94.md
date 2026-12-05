---
title: "I Connected Claude to Framer via MCP — Here's What Happened"
link: https://www.youtube.com/watch?v=_oJj8buVJ94
status: Filed
note: ""
added: 2026-11-24
---

If you've been following me lately, you may have noticed that I've been going all in on
cloud code lately. And the reason being is that the level of fidelity that I've been able
to achieve with website design, SAS application design, mobile app design, all through
just by prompting and talking in natural language with quad code is mind-blowing. And
that's where I've started to sort of realize and come to this point where I'm really
questioning the place of tools like Figma, tools like Framer. And if you've been following
this channel, you may already know that I've been a huge advocate of Framer. All of my
startups are built on Framer websites. Now, through all of my exploration, I can still see
that there's a level of precision and control that you can achieve in Framer that is
unmatched. Especially if you're a designer, you want to achieve intricate experiences
through transform effects, animations, etc., then Framer still is unmatched when it comes
to that. Now, that being said, if you do work with Claude in a way that a creative
director or a head of design would work with their design team, then it will surprise you.
And that's exactly what I've achieved. I've been able to build out beautiful, intricate
experiences with Cloud Code, too. So, as a designer, I still see the value of Framer, but
if I was to put my business owner hat for a moment, then maybe getting exactly what I need
might not be as necessary. rather getting something good fast out the door is going to be
way more important. With my startup Blitz, we need to keep testing different pages,
different hooks, headlines, and that's something you can achieve when you're building
pages with cloud code. Now, the setup with cloud code is a bit awkward. You have to set up
a third party tool that allows you to publish pages that allows you to give you some of
those features that framer offers you like control your content via a robust and scalable
CMS have all those SEO features built in. Frameware also comes with a marketing suite
where it offers advanced analytics, split testing, funnels. Now, all of that can't be
achieved directly through cloud codebuilt websites. Need to find a range of third party
tools to publish it and access those type of features. So, the ideal workflow for me would
be if I can bring cloud code directly inside of Framer to build my pages. Luckily for us,
Framer also offers an MCP integration via their plug-in. And what that means is that you
can technically connect cloud code or any other AI agent that offers an MCP server through
the MCP plug-in on framer. So your AI agent can build your pages directly on Framer. And
that's exactly why I made this video is I want to see if Framer still stands the test of
time and whether or not I can still build beautiful pages except using Claude Code as my
agent that I speak to in natural language connected through Framer's MCB plug-in. Now, if
you're new to this channel, my name is Omar Furuk. I'm a designer turned startup founder.
My first startup, Glorify, was recently acquired by Lead Pages. That's where I work as
director of product experience. I also run a productivity startup, as mentioned, called
Blitz, which helps you achieve unwavering flow state. And more recently, I'm starting to
build out a cohort-based program which allows founders and designers to upskill in AI so
they can build beautiful experiences using cloud code. All the links are available in the
description of this video, so do check that out. Now, without further ado, let's see what
we can achieve by connecting Cloud Code into Framer via the MCP plugin. All right, so
we're inside of my Framer site for our startup Blitzet, and we'll go ahead and get started
by connecting the MCP plugin to our claude code. So, I'm going to go into the exploration
um button over here at the bottom right, which allows you to browse any component, any
page. It's essentially just a quick search across the entire frame of site, including
plugins. And if I type MCP, it's already there in the list, but if you're looking for it,
just simply type MCP and it should be under the options for marketplace plugins right now.
Once you click it, it'll open up the plugin. You then need to login through Google off.
That's the only option that you have right now. Once you've confirmed login, just head
over back to your framer page and then you should be logged in. Now, it's very important
that you never share this URL with anyone in the public because it contains your personal
session key as it says in this call out. I'll go ahead and now copy my unique MCP URL and
then I'm going to head over to Cloud Code to set up a custom connector. So, we'll go into
my Claude Code via the browser. Inside of Claude Code, you just want to head over to your
menu at the bottom left, go to settings, go to connectors, and we'll go to the bottom and
add custom connector. From here, we'll call it framer. We'll paste our unique URL and
we'll hit add. There you go. We can then go ahead and configure it. So, we'll click
configure on the right. And I'll want all of this to be set to always allow. That's
typically sort of if it's a trusted um company that offers the MCP plugin, then just go
with always allow. It should be nothing concerning there. But to quickly explore what the
MCP gives you access to, um there's a bunch of stuff listed over here. It can allow you to
create CMS collection, create a code file, create a page, create a CMS item, delete node,
duplicate node, export react components, get CMS collections, get CMS items. There's a
bunch of get actions over here that we can pull get data. Uh we can also manage the color
style, manage text style. That's pretty neat. Read code file, search fonts, update code
file, and update XML for node, upsert CMS item, and zoom into view. So, I do hope that
this gives us enough um you know, I'm I'm banking on the create page and I do hope that
create pages not just create a blank page, but allows you to also uh you know, talk to
Claude to build out your layouts. I'm assuming that's the case cuz I've seen some use
cases of this setup online and it's done uh you know, pretty incredible things. So, let's
get framer side by side next to a cloud chat and see if we can actually start to build out
our pages. All right, so I've got a cloud chat on the left hand side. I'm going to start
with claude chat and see. I'm not even sure if claude code specifically would work. If you
don't know the difference, essentially claude comes with three products. One is just a
general chat, a bit like chatpt, but claude chat. And then you have uh claude code which
essentially allows you to build out code projects. Um and you can run that in your desktop
app. And then the third thing that you have is also um this in the desktop application
specifically is this. you have claude co-work which allows you to run different actions in
your actual computer right so I I use this pretty often to organize my files to you know
run different admin tasks and it does a phenomenal job so those are the three products
we're going to start with claude chat um I know I mentioned claude code a couple of times
but I think that the claude chat is really the main use case for this so let's go ahead
and try that um and then we're going to go back into the MCPS any further setup here? I
don't think so. I think Oh, it says that you need to keep the plug-in open while using the
MCP. Copy the MCP URL below and add it to your MCP client. Claw desktop. Uh claw desktop
or cursor. Okay, so it does say that we need to use claw desktop. So, I wonder if this
would actually work. Let's give it a go. When the browser, I don't think it'll work based
on what it says here. So, let's try it. Prompt field over here. I use a tool, by the way,
called Whisper, which is this tool right here, which allows you to transcript your voice
so that you can prompt much faster and just sort of brain dump. And what it does, it
polishes your brain dump so you have a refined prompt of what you're trying to say. All
right, so pull my Blitzet website um from framer and build out a new page called um
Blitzet for founders. Okay, so it can see the bliss project in framer. Okay, it's
understanding our design system. That's cool because I was hoping that it would understand
the context of our components and things like that so that it can reuse those to to build
out my page. It's got a solid understanding of my design system. There's a dark theme.
It's got that on the money there. It's discovered the textiles, the card patterns. Um,
nice. Okay, so what does it say here? I pulled a full structure and design system for your
blitz frame product of the dark theme. Okay, I don't really see a question. I'll just say
go ahead. Go ahead. Go ahead. Looks good to me. Let's see what happens. I'll create a page
and add section step by step so you can come and see together in real time. Let me start
by creating the page and loading the tools I need. Okay. Page created. Add for/founder.
There we go. The page is created everyone. It's done that part. Let's see if we can reduce
the MCP window size cuz it's a bit big right now. Cool. Okay. So, I'm really glad that we
can do that cuz the MCP plug-in was taking a lot of space. So, first thing that to note is
I'm in my browser. It specifically says that it only works on the desktop app, but it just
it doesn't just work on the um desktop app. It also works in the browser app, which is
super neat. Okay, cool. It's using different components. The hero section, I don't think
it's done a good job of adding the right color. Maybe there's a bunch of white text that
is not there that I'm not seeing. Um, it is using my components though. can see buttons. I
can see cards. It's used the social proof uh ticker that I created a bunch a while ago.
Let me see if I can zoom out a bit so I can see what's actually happening cuz it keeps
moving the canvas. I don't know why it does that. Again, reusing a bunch of existing
sections that I have in other pages. So, that's neat. It's also creating a couple of new
ones like the top those cards at the top. You know, I don't have that anywhere on the
website. So, that's interesting. It's using emojis. Typical of AI just doesn't want to use
icons for some reason or maybe doesn't have access to those. The only issue that I see in
all of this is that it didn't really spend enough time thinking about the background color
of this page. Um, not sure why. It says that it's got a neutral background color. I think
the sections itself. Yeah. So, the problems is that all each of these sections has a fill
set to white. Um, and that's the issue that I'm seeing here is that we're not seeing the
content because the sections are white. Okay, so it's adding the FAQs. Okay, there we go.
The page is fully built out. Let me create the website URL. We don't actually have the U
tablet and phone breakpoints. It should have done that. Let me see if it can correct some
of those issues. Add the different breakpoints, tablet and mobile, and make sure each
section doesn't have the fill color set to white because I cannot see the black background
at the moment. Each section has a white fill. Please fix these issues. There we go. It's
fixing all the problems. Some of the layout choices isn't the best, but it's definitely a
good starting point. I can say that. Built for chaos of founder life. Cool. So, it's got
the context for, you know, based on the page I asked it to create. So, I'll talk to it
more and see if we can add more on the top fold. maybe reuse some of the topful components
that I have like on the homepage. Uh we've got a bunch of, you know, nice product shots
that we use for Blitzet. There we go. We see the the mobile break points coming in, I
think. So, what it's done is just created a frame, right? Um in a stack. So, you know what
you're supposed to do is add the tablet and mobile. It hasn't done that. what you did
there didn't make sense because you created tablet and mobile as standalone frames outside
of the breakpoints. Can you actually add the tablet and mobile break points first and then
uh optimize the content that comes from that uh from the existing desktop breakpoint.
Okay, so it's recognized the issue and it says it's going to try to fix this. Let's see if
it can actually fix it. I don't know if it can or not. Okay, so I don't think it's using a
best practice creatpoint. and sort of just creating custom breakpoint ranges. I think what
I'm going to do to just save it some time, but an easy way to do this is just add the
breakpoints yourself. I don't think we can rely on Claude right now to do that. Okay, it
says the MCP plugins disconnected. Let's maybe close it and open it again. Hopefully that
works. Okay, we're back online. Cool. Okay, we're back online. Cool. Make sure you fix the
tablet and mobile break points so that it is fully responsive. Seen the prop. It's
actually acknowledged that I have proper breakpoints in place which is good. Um let's see
if we can actually just fix the layout issues that we see here like the mobile stacking is
all messed up. Ah it hit a snag again. So all right. So now that we've already tried and
tested um the browserbased claude chat approach, let's go into the desktop app which is
what I have over here. And we'll actually give claude code a chance this time. Right? So
claude code is also got its options to add its various connectors over here. You can see
all my connectors here including framer. Hopefully we can make this work. Now one thing
that you have to note with cloud code is that it requires you to set up a either local
folder or a online repository to store all of your code. Right? So typically that could be
GitHub or Bitbucket. So, I'm just going to set my local folder which I have uh for a
project called granular. Um, so I'm just going to use that and see if it still kind of
makes the changes directly on framework cuz that it doesn't really matter what folder I'm
using in this scenario cuz we're making the changes directly on frameware. So, I'm going
to start with a few lightweight tasks this time instead of going all in like I did when
we're running the the chat browser approach. Starting with the headline. So turn this
headline into something a bit more concise in the forward slashfounders page. This is for
my framer website. Okay, it worked. Nice. So big build stay focused. Um definitely that
kind of founder approach and it's giving me a subheading. Nice. Okay, we're getting
somewhere now. Add a product focus shot in the top fold. Currently there's no product
shots. You can find some uh via my components and yeah, use one of the product shot
components that I have existing in this uh project. Going to quickly remove this banner.
Okay, looks like it's found some kind of screen component. Ooh, there we go. Cool. Found a
decent product uh shot and it made the right choice, I believe. Um so, pretty cool. The
scaling of it over here is not the best option. So, I think some there's going to be some
manual work to adjust this. Like the way I would do this is overflow it and then possibly
turn it into an absolute positioning and then turn it left. But then yeah, so there's a
lot of adjustments we got to do there. Uh let's see if it kind of figures it out. Okay, on
the mobile breakpoint, we need to make sure the product shot maintains its aspect ratio.
So I would put it in a frame um that maintains the scale of it. Um, set the actual
component to absolute positioning and left align so we see the main part of the product
and perhaps use transform effect to scale it down. I'm trying my luck with this one. Let's
see what happens. Okay, it's getting to work. It's starting to wrap the component in a
frame, I believe. Oh, wow. It was doing it on the side of the page. Look at that. Pretty
cool. Okay. So, there we go. That that we just had the crash again. So, maybe we were
asking for a little bit too much with this. So, I'll have to turn off the MCP server,
bring it back up again. Um, so that's unfortunate. It came close to to figuring out the
solution. So, I appreciate that it definitely tried, but um it it did it did crash. Right.
So the conclusion here is working on claude's desktop app and using cloud code doesn't
make any difference in terms of um the connectivity to through the MCP plugin, right? It
still tends to crash. What's a bit confusing and a little bit frustrating is that the
first oneshot prompt that we did to get to this initial starting point was very decent,
right? As you saw, we did one prompt. We didn't give much of a description. We just said
we wanted to create a paid founders page for Blitzet. and it did a decent job of creating
the copy, adding the content, pulling from components, and getting that first draft. So, I
was really happy with that. Actually, there's one last task that we want to we want to try
because creating pages is just one use case. And I truly believe one of the most powerful
and most useful use cases is in fact building pages at scale using the CMS. And why I
think that's useful is because it's a scalable approach. You're using a templated page. If
I go to Blitzet, we have multiple CMS pages for various um types of content. We have our
guides. You know, that would be super useful if someone in support can just kind of
dictate to Claude and then ship a new article immediately. That would be great. Imagine
just screenshotting a testimonial and dropping it to Claude and they ship a testimonial
item. Uh and then finally, we have our blogs, right? This is super useful because we can
start to really focus on high value content. Uh, and of of course another one includes
included in that is our comparison articles. So, let's give this a shot. I'll try with
something a bit more simplistic. Um, we'll go with the blog and see if we can create an
interesting article. Um, so let's switch over to the desktop app chat this time. And I in
fact have a project set up for Blitzet, which is where I kind of run all of my
brainstorming and strategy sessions uh in cloud. So projects in cloud is really useful
because um you can store all the chats in one place for a particular topic and then it has
the context in memory across all those chats which makes it more efficient to give you the
best results. Right. So uh we're going to do a one prompt and ask it to use. Let's see
just double check the framework. Yep, the framework connector is right in there. ship an
article in our blog that covers the best to do list applications that offer an MCP server
so you can connect your favorite LLM like claude or a workflow via N Zapier or similar
generate your to-do list and make you more productive. Uh include Blitz in that list and
make it a high value uh article that is SEO optimized that can grow traffic. All right, so
let's go ahead and submit this prompt. I'm really excited about this because as you know,
SEO ain't easy. Uh it's sort of a longhaul game, takes a lot of time uh and patience. And
if this works, then you know, we'll be it'll be a huge win for us. So it's done comp
comprehensive research. It's even looked at our own road map website where we use uh the a
platform called Frill to capture ideas from our customers which is actually public fa
facing. Wow. Yeah, lots of cool stuff over here. Let's see what we get. Okay, so
unfortunately it says that the MCP connection is completely down. Oh man, that that's a
shame cuz uh I was so stoked about it hoping that we could get it live and I don't know if
it's because I was in the CMS page waiting for it to happen. Maybe I have to remain on
this page because it says that you know you need to have the plug-in open while using the
MCP. Um and so let me just try again. Eureka, we've got a article live apparently. Manage
task using AI in 2026. The slug is best to-do list apps MCP server AI and it's in the
productivity tools category. It's authored by me, of course, uh yours truly. And then we
go down, we we see it's a a 3,000word article that covers all these topics. Um it doesn't
have a proper cover image. It's just got a defaulted one. And then it's got uh it requires
me to review and publish it. So, let's go check it out. There we have it. So, yeah, this
is a very comprehensive article. Really, really happy about this. It's got links um to the
relevant platforms. Um, and it it feels like a high authority, highv value article. But
overall, that concludes my review of Framer's current MCP plug-in built by someone within
the community. I believe his name is Tommy from what I can see. Here's the MCP plugin by
Tommy D. Rossi. It's a great start, right? But I think frame needs to do more work by
actually building their own kind of asset here, right? Because this is the future of how
people are going to build. I'm saying that not just as a business owner but as a designer
too. I think if businesses are going to expect this, then designers will need to kind of
follow through and build at that pace, right? And then what will happen is I believe the
craft around building out intricate experiences will be sort of the secondary step, right?
So you would need to draft out something that is production ready that can go out and then
designers can spend time on those same pages or if they've got more kind of lead time to
launch a particular campaign then they can spend more time on the details there right so
it really does depend on the goal of the business what I can say for sure is that most
businesses most businesses are not going to care about the finer details and the magic of
like beautiful interactive experiences on their landing pages especially for marketing
campaigns Right? Craft is not going to go anywhere. But I think designers have to evolve
their approach. They have to be more dynamic, more versatile, uh more kind of AI first
driven. But looking at this plugin, it's not there yet. It's not going to support that
workflow. So I do really hope that the framer team are going to dial up the possibilities
through an MCP connection um and perhaps create their own plug-in similar to workshop that
connects cloud code to actually build their sites uh autonomously. And I don't think it's
a bad thing for designers. I think a lot of designers are worried about, you know, is
their craft going to be kind of stolen by AI? They've put so much energy and craft across
all of these frame resources, templates plugins components and assets, right? If anything,
these resources are going to be huge assets for uh an AI native world because what you can
do now is imagine plugging in your template. a business owner can purchase your template
and now deliver even faster results for themselves in the aesthetic that they like. So if
you're a frame builder, frame designer, let me know what your thoughts are. Drop it down
in the comments below and if there's anything that's interesting there, I will relay to
the framework team. So final concluding thoughts and pros and cons on the MCP plug-in.
It's great to give you a quick starting point right on the framework canvas using your
existing components. That was nice. It's great for publishing a quick article via your LLM
uh with minimal effort, right? What are the issues right now? Connectivity issues. You
know, it tends to fail on more granular tasks that you ask it to do, especially when it
comes to building and refining your pages. Uh especially when it comes to mobile
responsive layout issues. But yeah, that concludes my review of using Framer's MCP plug-
in. Hope you enjoyed this video. I'll see you in a future one. And of course, never stop
