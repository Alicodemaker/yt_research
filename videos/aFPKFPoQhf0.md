---
title: "Design, Build & Launch Live Websites with Claude Code (Step-by-Step Process)"
link: https://www.youtube.com/watch?v=aFPKFPoQhf0
status: Filed
note: "Guide: 05-design-ui — design brief, outside-in fixes, rules as you go"
added: 2026-11-24
---

I've been exploring new web design workflows using tools like Cloud Code for real client
projects and I'm not talking about the AI hype bro stuff not what the slob gurus are
teaching. No $10,000 10-minute websites here. Those don't exist. I'm talking about real
repeatable processes that are following best practices especially around things like
security. And here's an example of a website I completed in a short session and was able
to quickly push it live. It's a static HTML and CSS site but I found this is a perfect
place for web creators to begin. It's a great starting point for learning new workflows
using tools like Cloud Design, Cloud Code, CodeX or other AI agents. It's all about the
process making this repeatable and predictable and it's a simple four-step process first
beginning with the design. We're going to be using Cloud Design. Then the development step
we are going to hand off the design to Cloud Code. After the code is ready we are going to
manage and store our code in GitHub and then from there to have a live website we are
going to push it live to our server. For this we're going to be using Hostinger and this
last step is actually the simplest and fastest step out of all of them. This is a really
good use case for smaller websites like one, two, three pages maybe where clients don't
need full editing control. It's also a really good use case for replacing Figma in the
design process. Now hear me out I am an old school Figma designer. I love Figma and
letting go of Figma in some projects was difficult for me but I found I was able to get
better results especially for smaller projects where instead of spending hours or even
days creating a high fidelity mock-up I could spend a few hours create a live prototype
and the client can see how the actual website looks just like this one that I created for
a current project that I'm working on for a real client. And then from here we can see
much better if we are going in the right direction of the design or if we need to make
some changes. And then we can either choose to keep it as it is, HTML CSS, and leave it
static, just cleaning up the code a bit, or we could just use this as our mock-up and
rebuild it in the platform that we choose, like WordPress, Webflow, or whatever we feel is
best for the client and the project. We'll begin with the design process in Claude Design.
This can only be accessed inside of the browser, so go to Claude in the browser, and make
sure you have at least a pro plan. We're going to find the design here, and this is where
we get started. Now, before we get started here, there are a couple of steps we must take.
And this is basically the same that we would do before starting any project. First off is
preparing the design brief. Here is an outline. This is a simple starting outline. You can
take a screenshot of this, but basically, it is the same thing that we would do on a real
project, gathering all the information from our clients that we usually would get in the
discovery process. Then, we need to make sure we get all of our brand assets ready as
well, like logos, colors, font files, images. We could even use filler images, which we
are going to do in this project. And then, after the design brief is ready, which I have
created here, it's a bit more detailed. I used Claude Chat to help out with this. And a
few things to highlight in here are going to be having the brand identity, the visual
direction, reference websites. We want to make sure you have some of those ready. We also
want to make sure that we are giving the content structure we want to use. This part is
where I found we need to take more time. Whatever Claude usually proposes is nowhere close
to what we really need. And then, also, the technical notes. This is where we're going to
choose, are we going to build this in a framework like Next.js, or keep it simple and
static with just HTML and CSS? And we also have to be specific. Don't know why yet, but we
still have to be specific about making sure this is mobile responsive. I did take some
time, put together my design brief, and I did get my font files, which you can see here. I
did get a bunch of images as well since this project is for a gym. And what I did was just
go to Unsplash, and I just searched for images that I liked. And I would suggest doing
this because the images you choose could also help in the design direction as well. And
then I got just a couple of logos. I made something really simple inside of Figma. Now
that we have the design brief and assets ready, we're going to go in and create a design
system for this project. So, select design system, click on create a new one, and then
from here we're just going to give it the company name. And I just put this from my design
brief. And now we have a few examples here. These first ones are good if you already have
a website created and just want to take the design system from those existing websites,
whether it's on GitHub or you have the code directly on your computer. Or if you have your
design of Figma already, you could upload the file and create your design system in Cloud
right here. And I have done this previously and got awesome results with the Figma file.
Then we are going to add our fonts and logos. But let's say you don't have these yet,
which we don't for the project that I'm going to use. This is where we are going to take
our design brief that has all the information. It already has example web sites that we
need. And we're just going to drop that in here. That's it. And before we get started, we
do need to add all of our brand assets right here, the fonts, logos, and images as well.
And I'm just going to upload everything that I have inside of my project folder. We have
everything ready here. The next step is just to go to continue generation. It says 5
minutes, but this could actually take about 15-20 minutes. But real quick, let me go back
because I just want to highlight something in case if you're getting started and you don't
have a color palette, which I don't have for this project. Well, you can actually give it
a URL like here is an example website I like. We can give it this URL and we can tell it
take the color palette from this website and it will crawl it, it'll use the same colors
and it just makes things so much easier. So, we're all ready to go. Let's continue and
generate it and then we will come back. In a finish, taking a little over 20 minutes. It
does take a bit of time, but while it is propagating your design system, you could go
through and you could actually work on it. Like for an example, the display type, our
headers, they were using all caps in a different font. So, I would just go into needs work
and I would tell it, "Hey, don't use all caps, use the right font." And it will update it
and while we're waiting for it to create the design system, we could work on the design
system simultaneously using our creativity and using our design skills. If we don't like
the way the buttons look, we just go in and let it know, "Hey, we don't like these
buttons. Let's change it up. Let's make them a full radius for an example." And then we
could even get an outlook of what the actual landing page will look at and looking at this
I can see I got my work cut out for me. Now, it's a okay start, but I also feel like there
are some things wrong in here that I don't like. So, I definitely am going to want to work
on it, but before going into the development and building out the page, we just want to
finalize our design system. So, make all the changes here. Once it's done, let's just go
ahead and publish it. We're all good and we can exit out of it. So, I'm going to exit out
and now we're going to create a prototype high fidelity and this is where we're going to
put in just a little bit more work before we get into the development side of things. So,
I am going to select the design system. Here's the one that we just created. Let's give it
a name and let's create. Now, what we're doing is creating the high-fidelity website. And
then from here, we could just reuse our project brief, which is what I am going to do. I'm
just going to paste that in and I'm just going to send. And then, even though we have a
very detailed design brief, it still has a few questions. This is really helpful,
especially if your design brief isn't so detailed and if you're still new to this, and I
feel that Claude Design is worth really getting to know. You can see here it says that it
already has most of the details, but just wants to make sure it is aligned. So, just go
through, answer these to the best of your ability. This is a good start for everybody at
all levels. Go ahead and hit continue. And that took about 15 minutes to generate the
landing page in Claude Design. Now, right off the bat, I can see that it's okay, but
there's a lot of work that needs to get done. There are a lot of design mistakes and
issues happening here, things that I would want to fix. And we can fix a lot of these
directly inside of Claude Design. Now, we have a few built-in options like we got this
markup option, where we can now select on different elements. Like, let's say some of
these menu items, which do not need to be here. That's one of the big mistakes I see, way
too many menu items cluttering everything. Another option is this edit. We can now go into
an element and we have more control over the changes that we make, directly impacting the
values, which I think is going to be very helpful for those who are coming from page
builders like Elementor, Bricks, and things on WordPress, even something like Webflow. So,
we could go in, take time, fix a lot of the things that we don't like. Like, I just don't
want this. I would not want this. I would just delete a lot of this stuff. I would make a
lot of adjustments, get it to just a really good starting point. But then, we're going to
need to make some bigger fixes, which is going to happen in the development stage in
Claude Code. So, once we got it ready here inside of Claude design or if you do hit your
limits in Claude design, then hand it off to Claude code and finish it there. To do that,
we're going to go up here to share. We're going to go to send to, select Claude code, and
then let's go ahead and copy this command. Let's jump into Claude code now. I'll be using
the desktop app. You could do this inside of your terminal, VS code, whatever you prefer.
I prefer the app personally. I am now going to create my project folder. So, I do have one
folder for all of my Claude code projects. Inside of here, I'm going to create a new
folder, call this one gym site. Now, I could go in, select on that folder, and now we
could get to work. I am going to be using Opus 4.8 for this, and I am going to select on
auto mode right now just cuz I want to go a little bit faster without having to answer a
bunch of questions, but plan mode does work best. Let's put in that prompt. And this is
going to take about a good 10 15 plus minutes because if we were to look at our project
folder, it is empty. All of the code from Claude design including our images, our font
files, the logos, all of our brand assets is going to be transferred into this folder. So,
let's let it get to work and come right back. And that took only a couple of minutes. It
was actually kind of fast. If we go here to the folder, we could see that in the assets,
it has all of our images, our logos, even our font files. And then, to see the site, what
we want to do is double click on the index.html. Let's open this up inside of our browser,
and it's going to look just like what it was inside of Claude design. But real quick,
let's jump back over to Claude design because this came up here while we were in the
middle of that. To start a new chat, save 126,000 tokens. This is the reason why I only
start off in Claude design, make a few adjustments here, but then do the rest of the work
inside Cloud Code because this is when the development begins. From here, this is where we
start to work with Cloud Code on fixing everything to get it right. It's only a starting
point. Sometimes the starting point is good. Sometimes it needs a lot of work. This is one
of those situations where it does happen to need a lot of work. I like to start from the
outside and work my way in. For example, I can see that the spacing around everything is
not working. Everything feels too narrow. So, I'm going to apply my system, and here is my
system. We first need to fix the sections because the spacing is off. First, let's go
ahead and remove any padding or margins from the containers. We should only have the
container set to a width, and we are going to have it at 1360 pixels for the width. And
we're going to have that on every container. For the padding, we're going to apply the
left and right padding to each section, and they're going to stay globally the same on the
left and the right. And we're going to use clamps. It's going to be 80 pixels on desktop
and 20 pixels on mobile. After you have fixed that, create a Cloud MD file so we can start
to gather our rules and our guidelines and then apply those rules and guidelines for our
section spacing. This way we keep everything consistent in this project. And that is a bit
detailed, but that's because I have a system that I use. And for those of us who have
development skills and design skills and work on sites in WordPress and other platforms,
well, we develop our own systems that we use there. And we can reapply our systems here.
So, if you are brand new though, one thing you can do is instead of getting as detailed as
I just did, you could just say, "Can you make all of the sections have a wider spacing?"
And then you can work from there. But, if you have experience with design development,
feel free to get granular. In fact, I would even go as far as to use my own design system.
Like here is my CSS framework that I use inside of Core Framework for all my bricks
websites. I could just go here to preview CSS, I could copy this, I could send this over
to Cloud Code, and I could say, "Hey, use my variables, use my naming for all my classes,
my variables, and let's reuse my CSS framework." And this works really, really well. And
it finished that in only took of minutes. Let's go back to it, refresh, and I could tell
right now, okay, it did not fix the hero, but I did not give it specific instructions for
it, but the rest of the page I could see now it is using the right width. Now, from here,
where I would work is starting from the top in each section and work one by one. For an
example, this menu here, it doesn't work for me. I don't even feel like we need the menu.
So, I would just go back into Cloud Code. Let's remove the menu items inside of the
header. All we need to keep is a logo, the phone number, and the call to action button.
And as that is working, you could even prepare another prompt to make things go faster.
Let's fix the hero section. Let's align everything to the center. For the text, let's go
ahead and make the text a little bit smaller at about 1 rem. And let's go ahead and remove
those design elements. There is a little arrow pointing down that has a hover effect, and
then there is some text on the side of the hero banner that is saying established East
Nashville. Let's remove those, and I'm just going to keep this here letting it finish the
current task. It's only at about a minute, but it should go pretty fast. Okay, so that
took less than 3 minutes. Let's take a very quick look at it. Okay, it looks good. This is
exactly what I want. Now, let's get the second task going. It did though ask some
questions, so I'm kind of going a little fast right now just to sh- show how this looks
and how it works. But Claude will give you some ideas, some suggestions, things that you
might want to take a closer look at, which is really, really helpful. But while it is
working on the hero, let me walk through how we complete the development on this. We would
go through section by section. We would make small changes. There's something you don't
like, we either remove it, we fix it, and there's something you might want to add. Like
one thing I noticed on this landing page, it's missing images. It also has a price box I
don't want. So, I'm going to remove things. I'm going to add things. And this part of the
process, it does take time. It takes work. We want to put in our work and effort. We don't
just let AI do it all. Instead, we are using AI as our tool. And the tool is only as good
as the person wielding it. And I'm going to make one more fix before we move on to the
next stage. I'm going to remove this line in the subheader. That's a very good indicator
that this is AI slop. We don't want to leave the slop, we want to de-slop it. So, let's do
that. Let's remove the line in the subheader throughout the entire site, and then let's
add that to the rules in the Claude MD to not add lines to our subheaders. And as we go
to, you're going to hear me give rules to the Claude MD. This allows us to build that
system and rules and guidelines for Claude to follow. This way, when we start to make
additional pages, it gets so much better when we get to page two and three by doing this.
Okay, and that took 1 minute. Well, 1 minute and 5 seconds. It is removed. And this is how
it works. Now, again, we would spend more time on it, but let's move on to the next step.
And that is to push this live. But before we make it live, we want to follow best
practices, make sure we're keeping everything secure, and keeping backups as well. That's
why we are going to push this to GitHub. You need a GitHub account. It is completely free,
just create account and there's only really one thing we got to do to get started using
it. Go over to your settings and then from your settings, we are going to go to the SSH
and GPC keys and you want to create an SSH key. Now, this key is going to live inside of
your computer. You only need to set it up one time and this takes only a few minutes to
set up. Just use Claude chat, have it walk you through the process. You can send
screenshots over. Once you have it set up though, you are good to go. What you're going to
do is go here, create a new repository, give it a name. I'm just going to call this gym
site. Make sure you are choosing private and then create the repository. And now you going
to want to go to the SSH here. Let's grab this link and then we are going to share it
inside of Claude code and because the SSH is connected to our computer or machine that we
are working on, the connection is inside here. It's not with Claude itself. Claude can
just use a connection from our computer to GitHub. So let's go ahead and share that link.
Let's upload these files to this GitHub repository using the SSH connection we have
already set up. And I made a mistake. I hit send too quickly, but I got it and it's all
good and it is easy to push. As you can see here, it just took a couple of minutes and it
pushed it successfully. Let's go back over to my GitHub, take a look and I am going to
refresh it. And there we can see now we have all of our files. So it is pushed into
GitHub. Now the next step is to push it from GitHub to a live website and for this I am
going to use Hostinger. I've experimented with other hosting and servers for hosting AI
created websites and by far Hostinger was just the easiest setup. In fact, look how easy
this is. I'm just going to go over here to websites. I'm going to select on add a website,
and I am going to choose custom PHP and HTML website. Now, we also have this option here
to create a Node.js web app, and this is going to be for more advanced AI built websites
like with Next.js and React. And real quick before we jump in there, let's take a look and
I'll show you what I'm actually using. This is going to be the business plan here, and I
got a link to this inside of the description. I also got a coupon code, and in full
transparency, you know me, I always keep it real. I do partner with Hostinger, but that's
only because I just found this to be the best option right now, and I think it's going to
be the best option for most when it comes to hosting AI creative websites that you're
building on your own. With the business plan, I mean, it's like 200 bucks plus a discount
for 2 years, and we could add 50 websites, which is cool. So, you could use this to really
practice and build a lot of stuff, especially for just creating something really quick on
the fly. And then we do have the option for the Node.js right here, and this is a big
deal. And you're going to see that in more of my upcoming videos because I'm going to be
creating more websites and web apps using Next.js. We're going to go back to add a
website. I'm going to select custom PHP HTML website. This takes only a couple of minutes.
I am going to use a temporary domain for right now. If you have one though, you could
connect it quite easily. It's going to set it up, and that took just seconds. Now, we
could manually upload everything by going over to the files and opening up the file
manager, uploading it there, but there's a much easier way. Instead, we're just going to
go here to advance, go over to get. At first, you're going to be prompted to continue with
GitHub, and you got to connect it. And it's just going to ask you to log in through the
SSO. Once you do have that logged in, you're done. You're ready to go. You just choose
your repository. I'm going to choose the one that I just created, select on next. We are
going to deploy it, keep it on main, deploy. And this part, again, it's going to take less
than a minute. In fact, that just took a couple of seconds. I didn't even get a chance to
take a break. Let's go ahead and click on the link and check this out. It is now hosting
live. I could take this link, I could share it with the client, I could start getting
feedback. Let's take a look at making some updates. I'm going to go back over to Claude,
and I'm going to fix this title. I want it to be just in one line. So, let's go back over.
Let's fix the title header. It is right now in two lines. Let's make it just one line
instead of breaking it in two lines, the built for the grind in just one line. Okay, that
wasn't the best prompt. I'm kind of just in the flow right now, but it should be able to
do it very quickly. And if you do know HTML and CSS, you could literally go in there and
remove this BR tag in like 5 seconds, which is something I would do. You don't have to
have Claude do everything if it is that easy. Okay, and that took a minute and a half, and
quite honestly, a waste of tokens for those of you that do know code, it would have been
much easier just removing the BR tag, but I'm going to make sure I am going to the site
that is on my index.html. So, this is the one that is built with Claude on my website.
Now, we want to push it live. Going back over here, this is the one that is built with
Hostinger. It is still showing the old version. So, this is how we update and how easy it
is to make updates, because this is the common concern that I hear when creating these
static HTML and CSS sites. Let's push this update live to our GitHub repository. And
that's it. It'll take maybe 2 minutes for it to push this version to GitHub. Actually,
that took less than a minute. Now, we could go back over to Hostinger. And again, I want
to make sure we are on the right URL. So, this This the Hostinger URL. Going to go back
over to Hostinger, go to our dashboard, back over to Git, then we're just going to select
on redeploy. And now let's take a look and we can see the update has already been
published. And that's how easy it is to make updates and make changes and push them live.
And then, whenever a client comes back and maybe they have a request, let's change some
text, let's make some fixes, add some new sections in, we could just go in, work on it
right here inside CloudCode, push it directly into GitHub, and then we have our updates
automatically applied to the website. And this by far has been the easiest way that I
found to push a website live, make updates, and just have everything just so easy and fast
as well. And this is the reason why I am using Hostinger for the websites that I'm
building with CloudCode. This is a simple and quick way to get started building sites with
AI. It's all in the process. And now, as web creators, we have more options. This is the
beginner stage. There are next levels using different frameworks like Next.js and
connecting CMSs and databases, which I have coming up next. Now, if you are already
building sites with CloudCode, CodeX, or other AI agents, let us know your process in the
comments. This way we could all learn from each other. And if you are interested in
learning more design workflows using these tools like CloudCode and CloudDesign,
definitely let me know as well. I have more coming up. So, you know the deal. Make sure to
do that good YouTube stuff. Like and subscribe. I really do appreciate the support. Thank
you for watching. I'll be back with another one.
