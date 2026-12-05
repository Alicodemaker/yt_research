---
title: "The Claude Design Workflow Nobody Is Showing Yet"
link: https://www.youtube.com/watch?v=NXo02yw_1Ac
status: Filed
note: "Guide: 05-design-ui — design system from an existing site, handoff to Claude Code"
added: 2026-11-24
---

Last week Claude released Claude Design, which is their version of something like Lovable
or Bolt built directly into Claude. And I've been spending time exploring and
experimenting, seeing how this could be used in real web design process. Though that was
quite challenging since we get about three to four prompts before the limit gets hit and
we have to wait for that 24-hour reset, but I still was able to find some cool use cases.
One in particular, which is to have Claude Design take an existing website and build a
design system from it, being able to reuse that design system in creating landing pages
and simple websites, which I find to also be useful for some clients that just might need
quickly spun up websites on the go. I also found a workaround from that rate limit, so
we're going to take a look at that and how to work this design system workflow. Here's how
to access Claude Design. First, it's going to be inside of a browser. It's not in the app.
When you go to the browser, go to more and you're going to see design right here. Keep
this in mind too, you have to have a paid plan and doesn't matter if we have Pro or Max,
we all have the same limit for right now cuz this was just released. Now we do got some
cool stuff here. We could create wireframes or high-fidelity mock-ups, create slide decks,
use animations, we could do all kinds of stuff. I'm even seeing other creators creating
video templates as well, which looks super super dope. Right now though, what I want to
focus on is the design system. And we are first going to start here creating a new one and
we're going to keep this on high-fidelity cuz once I create the design system, I want to
spin up a landing page based on it. Go here to click on create and from here it's quite
simple. We can start up here putting something about the brand and about the project that
we're going to be working on. If you have a GitHub with all of your resources and brand
assets, you can link it there and it can pull all that data from here. We could also link
files from the computer. Let's say if you do have like a PDF with your brand guide and
ideally, personally, this is probably the best way to go uploading a Figma file. This
should be able to pull all the brand assets as well creating a design system. I'll test
this out more later on and compare how each of these work. We're going to do something a
bit different though. Down here, we're going to describe the project, what we want done,
but we're also going to link it to an existing website asking Claude to crawl the website
and pulling a design system from it. But before we do that, we do need to add our font
files and logos and any other assets that we have like images and stuff like that because
I did find that it struggled trying to pull the logos or fonts. It was being blocked most
likely from Cloudflare or something, so it's just going to be a lot easier. So first, I am
going to upload those. I'm going to be using my own website as an example. Then next, let
me grab the URL to the website I'm going to use. Now this is our new website. Right now
it's in development. It's just being worked on like in the very beginning stages, but I do
have the CSS framework set up. I have all of our color variables and everything set up, so
let's use this and ask Claude to create a design system out of it. Here is a link to the
website that we are working on and we need to create a design system from this. I need you
to crawl the homepage and only the homepage. Do not crawl anything else inside of this
website. Look for the color variables, the typography variables and any other other design
tokens that we would use like border radiuses for an example. They all have a design
system and CSS framework already created, so use that framework for our design system. And
then let me give it something about the company. I'm just going to grab this header. It's
going to be a little bit generic, but we could come back to it later. Let's go ahead and
continue to the generation and you can see it's going to take about 5 minutes. So I'm
going to go grab a cup of coffee and be right back. And that took about 5 minutes. Now
it's really important to make sure you're specific to only crawl the first page. One page,
that's it cuz if not, it'll crawl the entire website. It'll take a very long time and eat
up all the resources. Looking at this, I can see it got some things right and some things
wrong. We're going to have to fix what is wrong. First off, it did get the primary color
right, but then it started adding new colors that I don't have inside of my design system.
From the website, I can see that this looks okay, but when I go and check out my spacing
like the corner radius, it is using different naming. And then if we're looking at
something like the cards, using the right border radius. So I'm going to give it one more
prompt. Okay, that took a couple minutes and I can see it is still making some mistakes
and maybe I wasn't as clear as I needed to be. For an example, our neutrals and now
removed them and put base surface. So this is just a first look and you can see what the
real process would be like. It would take some time fine-tuning this. Now if we look at
the web UI kit, it does look a bit close to what I already have. So that part is pretty
cool. Now what I would do is take time on this to fine-tune it, to keep working on it
until it is right. We're going to be able to reuse this across multiple projects. Before
though we go ahead and have it build out anything for us, we might hit our limit because I
already had two prompts and usually I got about three or four before it hit that limit. So
what I'm going to do to avoid that is go to share and I'm going to go over here to handoff
to Claude Code and now I have this command. Let's copy it and I'm going to go over here to
Claude Code. Let me go to a new folder. I'm just going to paste this off, have it crawl
it. Let's go ahead and trust the workspace and we'll let it get set up for a project real
quick. And while that is working, I'm going to go back over here and we are going to have
it create something. Again, I would make sure to have my design system fully done, but
let's have some fun for right now and work with what we have. All right, I'm going to call
this the new LA landing page for the Lightbox Academy, put it on high-fidelity and now
let's make sure we have the right design system. You can see we have it selected here.
When you add multiple design systems, well, you could click on that and choose the one
that you would like. You could also add a screenshot or attach a code base or even just
drag in a Figma file, which is next on my list for testing. For now, I'm going to have
this build a landing page and already created a prompt and we're just going to see what it
does with it. And I'm using this as an example for a landing page. Let's say a client has
a campaign and they say, "Hey, we need a landing page. We got a sale coming up." Well,
this could be a really good use case in creating a fast landing page for a client. And
while that is building, let's check back over in Claude Code and it did ask me for some
questions, so I gave it an answer and I set up the project. So let's go back over to
Claude Design while this is getting ready. Okay, there we go. That's what we got. Now we
do got the light mode and dark mode. Let's see how we are looking. Look it, it's using the
design system. That part is cool. It is very AI-like, but it's also not bad for a quickly
spun up website. This is actually not too bad at all for something that was quickly spun
up. Now imagine a client needing to spin up a website or landing page for something really
quickly and you come back with this. It is matching their style. It is matching their
brand voice and this is what I see we could achieve using design systems inside of Claude
Design. Now let's go back over to Claude Code because I would like to update this. I can
see like the letter spacing is off. It's not using our full color palette. There is a lot
that I would still like to work on like you know, this is not even part of the color
palette either. So there's still a lot of work to go back and forth. I would also like to
add some maybe GSAP to this since it's actually easy to do with Claude Code. And since
this is a good starting point, I'm actually going to go back to the handoff to Claude
Code. Let's go back over here, hand this off and it took a couple minutes. It grabbed it.
Let's go ahead and just make one update and this will give you an idea on how we could
continue using the design system, building out landing pages or even simple websites. And
I asked it to fix the design to not use that bulky font. I actually made a mistake when I
uploaded my fonts. I put in the wrong folder from the trial instead of the ones that I
bought. I'm only using three different font weights. Let's go ahead and add some GSAP to
create some cool animations. Also to fix the banner. We're going to have something where
it's center and we have like a dashboard style underneath the header. We're also going to
improve the layout and add a Bento grid towards the top of the page. All right, it
finished, but let's take a look at what we got. Let's go over to our index.html. Open this
up and you know, you see it's still doing things I don't want it to do like using fonts
that are very AI-like that are not part of my design system, but this is where we work
with something like a Claude MD file. Set specific rules. Once we fine-tune that design
system in Claude Design, fine-tune that Claude MD file, so we don't have to keep prompting
it over and over, then we could get something quite solid. And that was pretty cool right
here. That animation that came in. We got some cool animations. Look it, I could use this
definitely as a starting point. I could see where I could go with this, especially
spinning up something really really quick. And overall, I think this is a pretty fun as a
web designer seeing what we could actually do. Not bad. Not bad at all. I would say
another hour or two prompting this away using and creating the right MD file and skills
and all that to go with it. We could actually get this to something where it is a usable
landing page and for us web creators, we could speed up our workflow and we could deliver
more for our clients faster. And that's a first look at Claude design. I would love to
hear what you think about it. I do look forward to creating some more videos around it
because I see a lot of potential, especially for us real web designers creating real web
design projects working with real clients and just improving our overall design workflows.
If you do have any questions or ideas or thoughts about it, drop them inside of the
comments. I look forward to hearing your ideas. So, that is it for this video. Thank you
for watching. I really do appreciate it. I'll see you in the next one.
