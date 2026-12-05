---
title: "Herdr: Run Claude Code Agents on Every Machine You Own"
link: https://www.youtube.com/watch?v=plb8d-DR4I8
status: Filed
note: ""
added: 2026-11-24
---

This is one terminal running Claude Code agents on my Mac, my Linux laptop, and my Windows
PC, all at the same time. It's called Herdr. I'll show you everything, the basics, the
shortcuts that matter, four agents building at once and connecting every machine you own.
My name is Stefan, I'm a software engineer, and this is how I work every day. We start on
one machine, and then for agent, each in its own work tree, build a small open source
script that gets any machine ready in one command. On Windows, you'll watch it install
what's missing live. At the end, all three machines are in one Herdr instance, and it
works both ways. If you run long agent sessions or more than one computer, this is for
you. Let's put our agents to Alright, so here's the plan. The first thing I'm going to
show you is how to set up Herdr on your local computer. Then we go through the most
important key bindings and shortcuts that you need to navigate and find your way around in
Herdr. And then I'm going to show you how to hook up other devices in your local network
to the same Herdr session so that you can control your different devices that you have on
your local network from one point. So you can, for example, control the Herdr session on
your Windows PC from your Mac, and vice versa. We are going to create a script live in
this video that will help you to get this all set up. I will open source that script
later, you can just use it. But before we do all that, let's talk about what Herdr
actually is. Now, if you're familiar with stuff like tmux, Herdr is kind of similar, but
also very different, because Herdr is a terminal tool that is made for working with
agents. So you can see here that on the live example on the Herdr website, actually, you
can see which status your different agents are currently in. So you can open different
workspaces, then you can see exactly what each agent is doing, because each agent spawns a
separate tab or window down here. And you can exactly see if an agent is blocked, if an
agent is done, or if it's still working, or if it needs any kind of feedback from you,
it's stuck on some questions, so on and so forth. You get posts and notifications. And
I've been using this in the past three weeks or so, and it has been an absolute game
changer for me, especially the remote setup. That I can run heavy tasks on my desktop
computer and can just go over to the living room, take my small Omachi laptop, and have
full control over all sessions from this laptop, and can get notifications when something
is stuck while I'm watching YouTube or something. I found this to be really cool and I
want to show you how to get that up and running for your computers as well. It's really
easy to get her installed on all kinds of devices. The easiest thing if you are on Mac is
either to use a homebrew or just copy the curl script here live from the page. Then they
also have instructions for Windows, Nix, and some manual installers. You definitely get it
up and running in no time. It's really easy to do. So copy this curl command or use
homebrew, however you want on your Mac, and just drop that in here. I already have
installed it, so it will not do it again. But this is basically the same thing that you
need to do, and it's just one command and you have it up and running. Once you have that
done, you can start Herdr by just typing Herdr in your terminal. And when you do that for
the first time, you get a couple of questions. I don't exactly remember what they were, to
be honest, but they are really easy to answer and set up. It will just basically ask you
which AI tools are you using. So in case you use Claude Code, you just check mark that and
that will hook it up automatically to Herdr so that it is aware that you're using Claude
Code or Codecs or whatever you use, and it will automatically get implemented. It's really
easy to do. Then you can also choose a theme, I think, all very self explanatory. A little
disclaimer on uh this one. I am using iTerm 2 as my terminal. And uh when I first set up
Herdr, I don't know if they fixed it meanwhile, I had the problem that the right click did
not really work all the time. So it's still kind of flaky, but I got it set up with the
help of Claude Code. So if you have the same problem that if you click somewhere and this
pain does not appear, but the iTerm 2 pain, then you have a problem that the mouse is not
catching properly in the iTerm window, and it's a iTerm specific problem. If you use
another terminal, you probably don't run into it. I didn't have it on my WSL2, I just had
it here just to tell you and notify you about this in case you are wondering, hey, I'm
trying this and it's not working. Uh that's the reason, and you can get it fixed with the
help of Claude. So now it's working, it catch the mouse again. And you have basically
different options here. So you can right click, you can split the pain, same like you
would do on TMOX or iTerm 2, you can zoom, you can uh Do all kinds of stuff. And then over
here in spaces, these are basically the spaces that you have. And you can drag stuff
around, you can make it shorter, smaller, whatever you want. It's all basically mouse
responsive. So if you want to do that, just click around a bit and get familiar with that.
You can also click here to create a new tab and um all this kind of stuff. So all of those
buttons you basically can click on and they will open stuff. You can check out key
bindings, you can go into the settings from here, and you can detach, which we go into
later, which closes her. So now let's start it up again and continue with the next step.
Next up, let's start about shortcuts you actually need. So there are a couple of things to
know. There is a so-called prefix key. And if you go here on the menu and you open key
bindings, it will probably tell you what that is. It is control B on the Mac, for
instance. I think this is different on Omarchy. There it's command and B if I'm not sure.
But it will show you here. So the prefix key in this case is the key that triggers this
prefix menu, and everything is controlled via this prefix menu. So if you just press Q
here, it will just write in here, right? But if I press prefix B, so I open the prefix
thing, and then I press Q, it will actually send the prefix command and quit her. So it's
a little bit getting used to, but once you get used to it's really, really, really
helpful. So now the most important key bindings I found are, for example, um prefix. So I
press Ctrl B again and then I press V. This splits the terminal, that's really useful. Or
you can press uh Ctrl B again to open the prefix menu and then minus, which will also
split it to the bottom. So this the one is the one command with V is splitting it to the
right, and the other one is splitting it down. So you can have multiple nice things here
and nice windows, and you can click around them to focus them as well, or you can switch
between them with prefix again, and then you press H, for example. This changes the window
to the left, or you press again prefix and j, I think goes to the right, or Yeah, L, it's
L and uh H goes from left to right, and I think prefix K and J goes from bottom to top.
Yeah, exactly. So J is down and K is up. These are pretty important to know if you want to
get fluent in this, and if you actually get fluent in this and uh memorize all of these
keystrokes. You can move so incredibly fast in this tool and spawn multiple agents in one
window and navigate between them. Of course, you could also just use your mouse to do
that, but if you use something like Omarchy, which is heavily keyboard focused, then this
is uh very great speed that you can achieve with that. Another cool prefix to know is
prefix, so control B and Z for zoom. And this basically focuses on one of these tabs. And
then you can do the same thing again and zoom out again. So this is basically more focus
than a zoom, but it's really useful if you want to focus on one session. You can also do
right click here and do the same thing with the right click. Right click context menu.
Next on the list is prefix and G, which is go to. And this is also really useful if you
have a ton of windows and terminals open. It gives you a quick overview where you want to
go to. So this is the third shell. And if I do that again, prefix B and G. You can go back
to terminal one. So you can very quickly switch between certain windows. And then you can
also switch between tabs. So if you have more tabs open, this are tabs, these are spaces,
and these are agents, I guess. So let's say we call this tab two, create a new tab here,
and of course there's a shortcut for tabs as well. And then if we go um to go to again,
this tab also shows up here, and it shows up nicely structured in a terminal or in a
folder tree, so to say. So this is pretty pretty cool. Alright, and the next thing we can
do is we can switch between tabs with uh prefix, again, control B, and then press C to
open a new tab. And prefix n is switching between tabs. So if I do that again, it switches
to the tabs. That's pretty cumbersome to be honest. I just rather click on that. But if
you are on a marchie again, it's faster if you do that. I mean you can put the prefix key
also on one key that you rarely use, probably. So if you put it on I don't know, some
weird sign that you never use, then you have just one key to press, makes it easier. And
if we do P it switches back, and if we do prefix N, it switches to the right. So left, P
is left, and is right, if you ever need that. And if you want to learn more about key
bindings, it's also prefix. So control B and question mark opens the whole panel. And you
can go buckwild in here, you can learn all of them and memorize all of them. What one
thing that is pretty useful as well is to press prefix and q. Which detaches the session,
but detaching the session does not mean the session is lost or closed or anything. If you
open it up again, it will jump right back to where you left. And if you have agents
running in the background, they will keep running as well. So this is very important and a
very cool feature of Herdr. Same like Tmux. If you log back into a running Tmux session,
it will pick up where you left off, which is the whole point of Tmux. So I guess to wrap
up those shortcuts, control B for prefix and question mark, and you have all the key
bindings right there. If you need to look anything up, you'll find it there, and you can
learn whatever fits your workflow best. So as I mentioned earlier, Claude sessions and
general sessions in Herdr persist. And I also said that it will run through the automatic
or in initial setup and already hook up the coding agent that you use because it
automatically detects what kind of tools you have installed on your machine and then plugs
that in. In case it didn't do that, you can run that manually by doing her integration,
install claude, for instance. And it said install cloud integration hook to use, blah blah
blah blah blah. This is done during initial setup for sure automatically, at least it was
in my case. And yeah, that's just as easy as it gets. And then if you open up Herdr, we
have, of course, access to Claude in all of these sessions. The next thing I'm going to
show you is how agents are working within Herdr. This on the left always represents in
which folder you currently are. I'm in my root or home folder, so it's represented by this
squiggly line. And if I go to another folder, it will change here and it will also show
you on which branch you are currently at. And this is pretty useful. Now down here is
nothing yet, but that's gonna come in a second. Now we are using my AI Coding Orchestrator
that I have shown in previous videos to pull up a task and actually build a tool that
helps us to hook up our local devices into this Herdr so we can see them from across our
local network. And to do that, I'm copying the prompt from my coding orchestrator. If
you're interested in that, check out the previous video where I talk about that. I'm not
going to get into that right now. So I'm launching Claude. And first I need to trust this
folder because I haven't opened it yet. And then Claude pops up in Herdr. And you can see
right here in the bottom left, the herdr-kit Claude agent just started up. And this is
where all of your agents will pop up. Now I'm going to paste in the prompt. And we put
this into here. This now claims a task from my AI cording coding orchestrator board, which
has some instructions what we want to build. So let's try if that works. And once we do
that, we can see that the session is yellow, which basically means Claude is working on
something currently. So it's searching that now, and then it will start working on it. So
Cloud grabbed the task and now it's checking the repo and tooling. It should be a pretty
empty repository. That's the one we are building right now live, that I will later share
with you guys, so you can run that on your own computers or modify it however you want it.
Just to give you guys a quick view what I'm actually talking about and where I'm pulling
this task from to get a better understanding. This is my tool that I've built. It's not
public, it's just a tool that I'm using locally to work on a lot of different projects at
the same time. And this is how it looks like. And you can see there is one task in
progress currently, which is the one that he picked. And if I open it up here on the side,
we can actually see the prompt body, and this is what Claude will basically pull into its
Herdr session, and it will tell it what to do. So I have laid out a roadmap here of tasks
that it should go through, and also some verification steps. And we have a little history
down here, and we can follow the progress here. Uh let's switch back and see that Claude
is already coding here. So it will soon be finished with the first step, I'm sure. It's
creating the repo outline now, adding the MIT license because I published that publicly
later. So let's let it finish up and see when it prompts us or anything changes. Alright,
so Claude has finished, and mistakenly I clicked on the toast thing that pops up in her,
which is cool. Let's see, it should be able to resend that. I just told it. So once it's
done or has any kind of notification, you will get or you will hear a small sound. There
it is. herdr-kit step two ready. So this is what pops up and notifies you that he has been
done working. And then this thing here turns into this green, not filled out circle. And
basically it tells you that uh the work has done and there's some stuff to read. I think
when there's an active question, it's a uh filled out green dot, if I'm not mistaken.
Maybe we can still see that in the video. Um but it just told me now that it's finished,
the step is ready, scaffold is done, waiting for okay to commit and push. Okay, let's do
it. And it jumps back to the yellow circle, which indicates that Herdr or rather claude is
working. And at the same time, we can see in the coding orchestrator that this step has
been automatically set to done. And there's the final lock. And done just now. So it says
here that it did what it was supposed to do, and everything is done, and we can therefore
continue with the next one. So now to the fun part. We actually let four agent implement
the next four steps simultaneously in different work trees and coordinate it via Herdr,
and I'm going to show you how to do that. To do this, I'm going to spawn four different
windows and four different work trees. Now first I'm going to exit this session. So it
goes back into the main space here. Let's clear the screen up, and then we are going to
use another prefix or shift command. So we press uh the prefix button, control B, and then
we press shift G, which spawns a new work tree automatically. So it spawns a new work tree
window in our repo. So it is aware of that, and we can do that. So we have a checkout
here, we have a branch here, whatever that is called. I don't think we need to name it any
certain way. We can if we want to. I mean we can we can name it uh the as the task is
named, basically. So let's do just that. I'm gonna copy that over. So this work tree is
called work tree minus. This or let's do forward slash. I think it did forward Yeah, same
thing. Okay, create and open, then again, control B for the context menu, and then I still
have to look at the screen here because I cannot remember all of this. We actually have to
go back into the Herdr session to do that, into the main session, and then we do again
shift G. So we have to do that four times, and it's in fact forward slash. So if I delete
that, it deletes the whole line. And then click back into this window, open the context,
shift G. That's also a way how to quickly learn the shortcuts if you do that over and over
again. Now we have those four work trees in here under our herdr-kit session. So you can
already see that this is very well organized and just look super clean to work with. Now
I'm going to copy all of these. So the first one is the Tailscale. And I have to open
Claude, of course. And then we use Sonnet for this, just for efficiency now and not
wasting too many tokens. So we're gonna say this claim step three. Then we click in the
next one, we say Claude, open that one, and we say claim step four. Next one is the SSH
step. Another clot session in here. There we go. And finally the last Another clot
session. Hit it up and throw it in. And now we can see that all of these are working in
different work trees, completely separated from each other, and you have the full overview
over here, and can check out what every session is doing. Now let's give that a couple of
seconds to see what's going to happen next. Now there's two things to mention. I probably
will not be able to show the toast thing live on screen because I will probably miss it
and will not be able to hit the record button fast enough. But if there is a toast popping
up in the lower right corner of the screen, like I show you previously, you can
theoretically press the prefix key and then O, and it will jump to that very toast source.
So it will jump wherever the toast came from to the session and lets you interact with it.
The same thing is true if an agent is blocked. So if an agent is blocked, you can press
the prefix key and B to jump to that session and work on unblocking it. I hope I can show
some of that live on screen, but as of now, as you can see, all of the four sessions are
currently working heavily, indicated by the yellow dot. There we go. There is one toast.
So if I press uh prefix and O. I'm too late now. So didn't make it. But you can see now in
the left, there's a green dot appeared. And if we click on it, it turns actually hollow.
So this indicates that we have read the notification, and this means that this step was
built. So we let the other steps finish first. Next one made a sound. Let's try now. Oh
yeah, now it worked. I pressed prefix and oh, and it jumped right to that toast. And there
is the next one already already finished. So we have three sessions of four already
finished, which is cool. And I just like how that works, and this overview is absolutely
great. So for the completed tasks. We can or cannot read that through if you want. I'm not
gonna do that now. It should be all fine. I'm using another skill that I've built, which
is just ship now, which basically tells it that it can push that and merge it into main
without further confirmation. So I do that on these because they are all separate work
trees. There might be some conflicts coming up, but we will see that if that's the Didn't
want to push. Yes, please go ahead. Sometimes it doesn't work out of whatever reasons are
some stuff is set up in the repo and it doesn't go through. It just confirms again. Yes,
please do that. There we go. So the branch is over there. And should be fine. So while
this is working, I'm going to show you how the detach part is actually working. So we see
that there are still work in progress items. So if I press uh prefix and then Q, it will
close. And I can do other stuff if I want to. But if I come back to that, anytime it's
still doing the tasks and still works through it. If I if it lets me click, there we go.
And this is still completely running as intended. All of these have been done, I guess.
They're all merged, merged, merged. And the last one is still running some tests. Let's
let that finish up, and then we can continue. And by the way, the cool thing with this is
even we can do prefix q to detach and then we can close up iTerm2 And then open iTerm
Let's get that open up. And if we go to Herdr, we can see that the session is in fact
still running. So it's even persisted when you close your terminal window completely.
Okay, cool. So all of these tasks have been done. Now step seven on the board is actually
dedicated to merging them, so I shouldn't even have been in need to do that manually. It
would have done that just with this step. But okay, we did it anyway. Does not matter. It
should recognize that it's already merged. And throw in the last one that hasn't been
merged on top, and then we should be good to move on. Okay so it has merged all of that.
Now we need to run another And that is if the Herdr Doctor thing actually works that we
just built. herdr-kit Doctor should run something. It shows us that we are on macOS, the
Tailscale is up, a MagicDNS name, it's listening on port 22, Tailscale SSH is off. So
because we don't need access from outside of our network, that's why we use a local SSH
server and the Herdr version and the Claude Code integration. So that all works. Let's
copy that over as requested to the other prompt to show it that it indeed has worked. So
this is the stuff that you can then later run if you clone this repository and use it to
set up your own local set or get it running up and running with your own local
installation. That is one of the commands. That will of course be all written in the
readme as Alright. Herdr connects to other machines over plain SSH. The hard part is
reaching them. That's what Tailscale does. Every device joins one private network and gets
a name. So my Linux box is just its name. No port forwarding, no IP addresses. But there
is one important note. This setup uses regular SSH over Tailscale, not Tailscale's own SSH
feature. Tailscale SSH stays off on every machine. A report this week called Tailworm
showed how it can be abused from inside a Tailnet and there is no patch for it yet. The
network itself is fine, and the script checks that for you. On a fresh machine, the same
command does all the work. It installs Tailscale and opens the login in your browser. All
you need is one free TailScale account, the same one on every machine. It turns on the SSH
server so Herdr can reach the machine over your Tailnet. It makes also sure Tailnet SSH
stays off. It installs Herdr and the Claude Code integration, and at the end the doctor
prints the exact line to add to the machine. Every step checks first, so running it twice
is My Mac and Linux box is already set up. So here it skips the install and just confirms.
For Windows on my WSL2 now, Herdr also runs natively on Windows, but for Claude Code I
still run it inside WSL2. That's where Claude Code sandbox work and Herdr's plugins aren't
stuck in preview. This distro has no Herdr and no SSH server yet. So here the script does
the real work. Tailscale is already there, so it skips that and installs the rest. Let's
give it a So I just cloned the public repo. You will find the link in the video
description. And then what we have to run is the herdr-kit setup command. And that should
automatically check what we already have and what we don't have. So it already correctly
discovered that we have TailScale and it's up and running. And we do not have OpenSSH, so
it should pull that and install it. Then it also recognized we did not have Herdr
installed, which it did install, and took about a couple of seconds. Of course, if you
have to still install TailScale, you need to log into the browser and hook that up, but
that should be pretty self-explanatory as well. And once you are done with that, we can
continue with the next step. I actually forgot to push the doctor update. I just did that
now. So we can do herdr-kit Doctor to make sure everything is connected and hooked up.
That should show up at the end of the last command that we have been running. So
everything is up and running and should run good. We can also see our Herdr machine name.
So this is called overlord minus WSL. So from our MacBook, we should be able to add that
using that very command. But now let's run Herdr and see if it actually runs. And it does
run. It works well. It already has Omarchy in there, which is probably due to residue of
my old config because I had Herdr installed here. But for purpose of this video, I deleted
it and seems like it was still connected there. So this is all working, and now we can
only see local basically here. And we also see the Omarchy, which is currently switched
off. If I would switch that on, you would see the chats there popping up as well. But now
let's try to add our MacBook to it. So from the previous step on the MacBook, I already
know that it's called MBP. So what we should be able to do here is to run her machine at
MBP, which should resolve over And boom there we go. Right there is the context of our
MacBook Pro. So here we can see all the chats we have been working on, and we can
coordinate them as well. So we can go over here. Here we can see that it has been uh
pushed. So that was the doctor fix I just uh pushed there. And if I do clear here, that's
the way how to do clear basically in Claude Code, of course. Uh we can see that we have
full control over the Herdr session over on the MacBook Pro. So we can go now on the
MacBook Pro context, click on new, and open a complete new chat and get a complete new
context down here as well. Uh we can start new sessions, we can start sessions from
different folders, we can start new cloud sessions. We can do all kinds of stuff. We can
basically fully control the Herdr instance over on our MacBook Pro. So let's now jump back
over to our MacBook and actually see if we can add this WSL2 session in there. Now a quick
side note, you have to have Herdr actually open and running for that connection to work.
Alright, guys, we are back on Mac OS, and now we should be able to add our WSL2 to our Mac
by typing header machine at overlord wsl. That's the name of my WSL instance. And once we
hit that, it says saved SSH machine, remote server is ready, open her clients connect
automatically. So we can see that the WSL is indeed popping up here. And if we hit up
Claude, for instance, in here, what machine are you on? Don't show anything that we would
need to blur to save us some time in editing, not that it prints Mac addresses and all
this kind of stuff. It's just for fun. So it should uh now run on WSL. There we go. We are
running on Windows inside WSL2, so it's recognizing my Windows computer. And That is
working. And now what should also basically work is if we go and do her machine at
Omarchy, because I ran the script to test it on Omarchy as well. And boom, our Omarchy
laptop. Which is right here. Probably very hard to see now because of the lights and
stuff. But that's here. So that's live sitting next to me. And it's added, and we can see
here as well. What machine are you on? Don't reveal anything we need to blur. That's
really just for fun that I don't need to blur it afterwards. Otherwise it prints stuff
that shouldn't be Let's see. There we go. I'm on a Microsoft Surface laptop too. Here is
what it has. Omarchy. And some other details. And that's where my Omarchy is running on,
obviously. And now we can see in the left bar here, we have full access to all of our
connected devices. And we can spawn new agents here. We can do multiple tabs in here. We
can go to different folders and do whatever we want with it. And as long as the laptop
stays on or the device that you want to connect to stays on and Herdr is open, you can
connect into it from anywhere in your local network. And if you want to set up Tailscale
and connect from remotely into your home network where your massive server is standing,
you can also go and do that. But again, take it with a grain of salt. Currently there's a
lot of hacks going around, so I would be careful doing that at this moment, unless
Tailscale is providing a fix for the potential vulnerability that's currently going
around. So is it worth using Herdr? For me personally, the answer is yes. My Windows PC
runs the long jobs like a whole roadmap in one session that has to stay alive. I check in
from the laptop from the sofa. So for me it's pretty cool. And when an agent gets stuck on
a question, I get a notification, so nothing just sits there and waits for me. It wasn't
all smooth though in iTun 2, the right click was flaky at first, and I forgot to push a
fix before running the doctor. Well it really depends on your setup, like always, and
things keep changing all the time. If you work across several machines, it's a game
changer, and I'm still figuring out the best way to work with it, but I'm definitely
keeping The script is open source. The link is in the description together with the full
written guide on Cusec.com. Tell me in the comments which machines you connect. And also,
if you like this video, of course give it a thumbs up by all means and subscribe to the
channel if you like this type of content. And I hope to see you back in the next one.
Until then, guys, see you.
