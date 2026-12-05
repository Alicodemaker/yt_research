---
title: "How I Use Claude Code to QA Every Pull Request"
link: https://www.youtube.com/watch?v=-ByhhmeKG_A
status: Filed
note: "Guide: 15-advanced-automation — automated QA agent"
added: 2026-11-24
---

Hey, I'm going to show you how I set up my remote development environment and how we set
up our own QA server that weighs every single PR that's merged. It takes screenshots,
records videos, and gives us a really good overview of what's happening in each PR and
gives us that extra level of protection to make sure we don't have bugs sneak in. This is
for Inbox Zero. It's an open source AI email assistant. Feel free to check it out at get
inboxzero.com. The code itself is open source, but this QA server, it's not open source
yet. I might open source it in the future if people want it, but I think you'll also be
able to take a transcript from this video and be able to create a very similar setup to
what we have. A quick overview of what we'll cover in the video. All of this is on a heter
server. I'm using T-max and claude code for it. We use tail scale and cloudflare tunnel.
We're also using infysal for the secret management. I'll go over agent browser and the
slack notifications. This is what our QA dashboard looks like. So you can see every single
PR that's merged has an item over here. So recently I just merged in I'm adding agent
browser skill into the repo itself. So there's no tests to run. So you can see it there's
nothing here. But if I jump into another one, this is related to attachments. You can see
the AI decided to create lots of tests. I didn't have to define any of this and it just
runs automatically. And here you can see the screenshots below of the actual product and
how it's clicking through it. So, it's very easy for us or our QA person to go through
this afterwards and see if anything pops out, if there are any mistakes. And you can see
the AI is also checking itself and it's saying all these tests have actually passed. What
you're seeing on screen actually has screenshots and these steps broken into two and this
is actually a bug. In the latest version of what we have, each step has a screenshot below
it. So, you can see navigate to drive page will show this right below and so on. Now, the
idea here is the prompt is literally the pull request. So the AI doesn't really have any
other context. We're not defining you have to go and test one thing or another. Like what
the test is is the pull request. So pull request just got merged and now the AI looks at
it and it sees okay these are the 10 things that changed. We now need to go and test it.
So testing could happen in a few different ways. If it's changes related to the front end,
then it will use agent browser to go and check things visually to make sure it all makes
sense. If we're adding new LM calls or we change the LM calls, it will check if we have
the evals for it to sanity check that it's doing what it needs to do. And in if there's
backend changes, then it will go and add tests as needed as well. Also, when all of this
happens, if it sees a mistake, it will create a new pull request and also ping us on
Slack. Now, I'll show you the script for the QA server in a little bit. But before that, I
want to show you that you can also use this server that I have set up for development. And
I have been doing that a bit as well. And I am considering moving all my development over
to this server. Here you can see I have Claude code running. It looks exactly the same.
This is CMAX that I have running here. And within this, I'm on the server and I'm running
T-Max inside that. And so that's what you see over here. Claude code inside T-Max inside
CMAX. Now, the reason I like this is just it makes it very easy to open up these panels on
my Mac. CMX is basically ghosty but with a slightly different interface that it makes it a
bit easier to manage for aentic work. Over here, you can see my server. I called it OC.
Originally, it was for some open claw testing, but it's no longer doing anything related
to that, but it's kept its name from that. So, here you can see I have some commands.
These just make it really easy to SSH into the server. What you can do in your SSH config
file on your machine is you can set different hosts. So basically if I do SSH openclaw
it's going to automatically go into this host name with username Ellie this SSH key
basically identity file and then it's also going to run a remote command. So basically
it's going to SSH in and then it's going to run T-Max new session and attach to main. If I
just run sshop openclaw, if I do open claw new, then what it's going to do is create a new
t-munk session. And if I do openclaw raw, it's just going to do a regular SSH into the
server. So that was the SSH config file you saw. And if we just want to try that out, you
can see if I do SSH open claw, it's just going to go directly into the main. And you can
see it's actually already attached to clawed code running. And actually, that was the same
session that we have over here. Now, one of the reasons that I run T-Max on the server is
that even if we exit out of the server, T-Max will still be running. So, you can see there
was a live session with Open Claw and we're able to go directly into that session. But if
we weren't using T-Max, we basically get a fresh setup in the server each time. Now, I can
also SSH directly in if I don't want to use T-Max. The reason for that is that there are
times I don't want to be running T-Max or attaching to a specific session. And so, I can
always just SSH in as usual if I want to. The other thing I set up for myself is a work
tree script. So, Conductor has got me really in the habit of building everything in a work
tree. I'm working on a lot of different things in parallel. And work trees make that
really easy to do. If I'm working on just, let's say, the main branch and I have 10
different changes all happening at once, it's very difficult to be able to commit and push
and create pull requests that way. Work trees basically solve that and basically give me a
clone of the project in every single work tree. So it's like I'm working on 10 independent
machines or 10 different folders on my computer. And so I have some set up for that as
well. So I can do OC workree and it will take me directly into claude code with a
different work tree. Now something you'll notice as well is when we logged in, we're using
remote control. What this means is I can pick up this session from somewhere else
afterwards. So I can go on my phone to continue the session or you can see I can go to
this URL on claude web and also continue it there. Now, you can do this on your regular
computer as well, but the reason this is so nice is that when you're running it locally,
you need your computer to be running for you to continue the session on clawed web or
clawed mobile. If you run it on a server that's always running, well, then you don't have
that problem anymore where you've shut your computer and it stops working. It's just
always going to be working. So, I can pick it up from my phone whenever I want to continue
the session. There are apps like amphetamine that let you keep your session running, your
Mac running even when it's closed. So I was using that when I have a long running session
on my Mac and I'm working on a conductor claw code and I want it to just let it run and
have the computer closed. But with this I don't even have to think about it. I can the
server is always running. So I can just close it at any time and it continues. And by the
way here you can see how things are working. Over here we are in projects inbox zero. So
this isn't a work tree. This is just regular clawed code. But over here we're running in a
work tree. So it's in doclude work trees binary sniffing storman just a random name. And
so we have a copy of the repo running in this folder. And so any changes we make will only
apply to this folder and not to main. And this is just very handy to create separate pull
requests that don't touch each other. Basically allows us to work on separate branches.
Now getting back to our QA server. So how does this actually work? So here you can see I
have an internal repo called ops. It's not open source. Maybe we'll open source it in the
future but for now this is just internal. Now, basically what is happening in this script
is we're running a script every minute and we're checking are there any new pull requests
on GitHub that have been merged. If they have been merged, then what we're going to do is
we're going to start up a dev server and we're also going to have Claude start up. So here
you can see this is the prompt we're starting for Claude. It basically says look at this
pull request that has just been merged in and see if there's anything that needs testing.
So the core of it is to do QA on it. So we want the AI to work like a regular user, click
around the site, take screenshots for us so we can see the progress and then report back.
Did everything work as expected? And we can also look over those screenshots very quickly
to see is there anything that looks off that maybe the AI didn't pick up on. It's not just
this type of QA that it's doing. It's also going to check are there any tests that we need
to add. So for example, let's say we added a new AI call and we forgot to add tests for e
vows for it. then it will go and do that and create a new pull request with those fixes
and it will also go and write additional tests for us if we forgot to do any of those.
Here you can see the rest of the prompt. It's saying that it should use agent browser. So
this is a versel project and basically what it's going to do is it's going to attach to
the Google Chrome which is running on the server and it's going to click around and do
things for us. This is the agent browser project. It does a really nice job. We actually
run it in CDP mode. So it connects to like an existing browser, but you don't need to run
it this way. If you look at the docs, you'll see this is how you can run it via Chrome.
But you also have an option called Light Panda, which is a new browser written in Zigg,
which is highly performant. You can see how much faster and more performant it is than
Chrome. For example, execution time is nine times faster. Memory peak is 16 times lower.
Chrome is a beast when it comes to memory as we all know. And so light panda is a better
way of doing that. The reason we're not using it ourselves is it doesn't use persistent
profiles. That's not supported, at least not with agent browser, but I'm assuming it's a
limitation of Light Panda. You can look into that if you want. But anyway, we used agent
browser to jump around the screen. The biggest challenge we had is getting the Google
login working. We wanted to log into both Google and Outlook. Our app is an email product,
so we work with Microsoft and Google login and so that becomes a little bit tricky. And
also, if you want to click around Gmail for any of the tests as well. So you want to go
and log in manually and there's a few different steps to go and do that. But what we did
to make this work is we basically run Chrome on the browser and then we get the UI
streamed back to our Mac using VNC. We do the login. It gets saved as a Chrome profile and
then in the future the AI can just use that loggedin profile as long as it wants. For many
apps you don't need to jump through all these steps but if you have this challenge here's
one way to solve it. Now, when the tests finish running, we ask Claude to store all of
this for us in a directory on the server. Right now, we have plenty of space on this
server, so we're just storing it locally, but we could store it in S3 in the future. We're
asking for both screenshots and a video recording. Right now, the very last thing we'll do
is we'll use a Slack web hook to ping us in Slack when the tests are ready, and then I can
click in and look around what's actually happened. Now, we've explained the different
steps of what we're doing. I'm going to tell you more about the setup. The server I'm
using for this is HNA. It's actually the first time I'm using them, but the prices are
great. I started with a 4 GB server, but I moved up to 16 GB RAM. It's around €20 per
month. I blocked off all ports to the server to make it secure, but I can SSH in using
Tailcale. Tail scale basically puts all your devices on the same network. So you can have
your phone on the tail scale network, you can have your computer, you can have your
different servers and they can interact with each other on a secure network that no one
else can get into. The QA server itself, you can see it's at qa.getinboxzero.com. There's
nothing that sensitive on it at the moment, but we didn't want to release this to the
public. It's more internal tooling for ourselves. If you try and go to the site, you'll
see that you will be hit with Cloudflare access. This is a really nice way to get access
to a service. So, Cloudflare can get access to the page, but nothing else can. And you
need to go through a Cloudflare login to get access to this. This is using Cloudflare zero
trust. For the server itself to display the UI results, it's very simple. It's just
regular HTML and CSS. We use Caddy to show the front end for this QA server. So, this is
just a very simple Caddy server. I've never used Caddy before, but it seemed like a simple
solution that Claude Code recommended. All the AI is doing is writing JSON files for us
and storing the screenshots to disk, and we just needed a very simple way to display that.
So, that's what you see over here being displayed. Now, I think that covers high level
quite well everything that happened. You could create a very similar setup yourself.
Everything I did over here, I actually had it committed to a repo. So, if we ever want to
do this again, we have it all stored here. You can see the caddy file for the server. And
so everything in this repo makes it very easy for us to do this setup again when we need
it and giving skills and instructions for the AI to handle this repo correctly as well and
how to properly test the inbox zero project. One more thing that we did is we gave this
server its own GitHub user. There are a few ways to do it. You can use your regular user
and then choose a token for it to use. I wanted to completely separate this server for
now. So, it has its own user with somewhat limited permissions. So, it can't just go and
do anything. Lastly, as we finish off the video, people have been asking me, aren't there
other ways to go and do all of this? And the answer is yes, but I'll tell you some of the
pros and cons. So, one question is why not use Claude Code on the web or GitHub copilot
which goes and does all these things? So, for GitHub Copilot, I haven't used it a ton
honestly. I haven't used it in years, but I want to be using the best tools out there. So
claude code, codeex and cursor are good ones. Claude and cursor both have web interfaces.
So why not use those? So firstly, you definitely can. That's probably a simpler approach
to get started. The advantage of having it on your server is just you have full control of
everything. I don't know what the limitations are here for clawed code, but they spin up
an instance for you as needed. You can do a lot. You can set environment variables. You
can code however you want, install different packages, and so on. But with your own coding
server, you have full flexibility to do whatever you decide. You're not limited to what
Claude code has decided to do for you. And especially when it comes to the QA server with
the caddy results that we saw over here, I don't think there's a way to do that with
clawed code. But on our own server, we're storing the images, we're storing the test
results, and we have a UI which is always available for anyone in our team to go and look
at if they want. If you're just using the server for remote coding, then maybe claude code
web is a good option, but I still feel you're going to be somewhat limited. You can't
choose the dev experience that you want. Now, another question is why not use playright
MCP instead of agent browser. I didn't look into a huge amount, but over here you can see
this person is seeing 88% efficiency increase using agent browser versus playright, and
he's talking about tokens. Here you can see another user that's saying token usage was
higher. I can imagine playright MCP because it's an MCP. It's having to inject a whole
bunch of information into your context when it gets started compared to a CLI where it
just loads it on demand. I don't have strong opinions here. This is just what we happen to
be using. There are 20 different ways to do the same thing. So feel free to do it the way
you want to do it. The next question was why not use playright traces for it. So for those
that aren't familiar, playright trace viewer is a GUI tool that helps you explore recorded
playright traces after the script has run. Traces are a great way for debugging your tests
when they fail on CI. You can open traces locally or in your browser on
trace.playright.dev. And here you can see a bit about how it works and you can really dig
into anything from the recording. That's a feature we don't have available in our own QA
server. So why aren't we doing this? Maybe we will in the future, but like to note agent
browser doesn't use playright. So it wouldn't be a onetoone. We'd have to switch the
architecture of how we're doing it. Maybe there's another way to do it with agent browser.
But also I would say all of this stuff isn't really that critical to us. Basically the
goal we set out to accomplish was that we have a human QA on the team and we want her to
check everything that's happening in the platform. We wanted this AI to do the same thing.
Now when she does QA, she's not busy passing any traces. She's just saying this is what
doesn't work. She puts it in linear and we need to go and fix it. Our AI has enough
context for all of this. When it's running its tests, it can check the server logs. It can
really do whatever it wants and it can figure out the bug pretty well. And based on that,
it can create an issue or it can actually create a pull request with a fix for the issue
that it's found. And so, a lot of these tools are built for humans. But the AI actually
just doesn't need this most of the time. Maybe I'll run into cases in the future where
these sort of things would have been helpful, but for now it just isn't necessary for us.
Last question before we wrap up is, do we create end-to-end regression tests for
everything we're doing? And the answer is no. We don't actually want to blow our repo with
thousands of tests like this. Every single PR that's merged, we're running this through a
process on it. We don't have to define what is being tested. We just tell the AI, hey, go
and test this PR as you think makes sense. We have an end to-end test suite, but the
reason we don't want to bloat it is because it takes a while to run. It also connects to
Gmail and Outlook, and it it's just quite a headache to have it working, and it's
something we don't want to fill with noise. We also have thousands of regular tests
running on our repo, unit, and integration tests, and those are fine. Our QA agent
actually can go and add more of those in as it needs because those are very quick to run.
So I don't mind adding another few thousand if it wants to. But for the end to- end stuff,
we want to be more specific about when it actually makes sense to add tests to that. So
anyway, I hope this video was interesting. It covered quite a lot of different ideas.
Hopefully you can take some of these ideas to your own projects as well and speed up the
coding within your organization as much as possible. We've covered quite a lot of
different ideas in this video, so I hope it was interesting and that you subscribe for
future videos like this. And I'd love to hear in the comments if you have any cool
workflows you've built out yourself to make you more productive as an engineer.
