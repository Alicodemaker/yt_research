---
title: "I Tested The Viral Github Repo That Reverse Engineers Anything"
link: https://www.youtube.com/watch?v=dAzs_rU6080
status: Filed
note: ""
added: 2026-11-24
---

Reverse engineer everything or REA is an MCP that allows you to virtually rebuild any
software you want by actually decompiling the source app and then giving your AI agent a
bunch of instructions behind how to recreate and replicate those features. Pretty much
everybody is talking about it and doing cool demos like reverse engineering their Apple TV
remote in around 45 minutes or like one person on X thinks reproduce the entire suite of
Photoshop apps. In this video, I'm going to run you guys through how REA works, but also
why I think a couple of people are are missing the point and ultimately speaking what this
means for software more broadly. So, yeah, everybody on planet Earth is making a big fuss
right now about REA. Matthew Berman said, "Reverse engineer anything. Software is done."
Um, you know, this fell here said, "Software is dead. Long live software." Anjad, the
Replet CEO said, "This is insane. Pretty much all software will soon be open source." And
Jaden Williams says, "God help us all." You know, somebody that used to develop software,
I can empathize with a lot of these concerns. But there are a couple of things that I
think you need to know about Rea to really be able to deduce whether or not that is a true
and b what you can do about it. So first, the way reverse engineer Anything actually works
is you, a lowly human, will ask your super smart squiggly AI agent, "Hey, how does this
feature work? Can you make me this app?" and reverse engineer it. Your AI agent then sends
a request to the REAMCP. This then sends a request to a tool suite containing apps like
GIDRA, which I think was initially released in 2019, Hopper, which I believe is 2011, and
even IDA, which I'm pretty sure was released in the '90s. Uh, this REA library then allows
your agent to seamlessly communicate with each of these tools. It can then use Chrome dev
tools and other uh you know services to help poke around the app and learn more about it
before finally giving you some sort of result. That result usually includes some pseudo
code which just means not actually code but just highle descriptions of what's going on,
some proof of what's happening and then any unknowns. Your agent then picks that up and
then it just continues circling around and around like a fat merrygoround until your agent
has effectively rebuilt the whole app. It's pretty easy to get up and running with this
stuff. You literally just tell your agent, hey, go download reverse engineer anything,
Rea, and let me know when you're done. Um, I'm using this inside of a cool terminal
manager called Orca. The reason I like Orcco is because I just got to, you know, really
quickly and easily create a bunch of terminal subdivisions, and then I can run Claude in
one, codeex in another, and so on and so forth. You don't need to do that, obviously. You
can do this in whatever freaking app you guys want. Um, I just, you know, I like this one
because it makes me feel all smart and bigrained. As you guys could see, the main agent
here is already found Rea. And now we can go and we can try rebuilding something. All
right, now that it's all downloaded and installed, thanks Claude. We can actually just
start a new Claude session. So I'm going to exit out of this. I'm going to go claude
again. We were indeed busing. And now I'm going to say use Rea to rebuild the preview app
on my Mac. So for those of you guys that don't know, preview is uh just like a little
photo app. It looks just like this. And uh in my case, I have this loaded up with a pretty
badass looking picture of some scary titan looking thing attacking some tiny humanl
looking thing. And you know, there's a bunch of different functionality here. I have a
little eye button that I can click. I have a little zoom out, zoom in. This is this is an
application essentially. And so I could, you know, rebuild my own obviously, but what if I
really like the way that this was laid out, the way that it looked? What if I wanted the
ability to, I don't know, uh uh draw boxes or maybe do a little bit of handwriting on it?
Well, that's where something like Rea would come in handy. And so, I just said rebuild the
preview app on my Mac. And now I'm just going to sit around and wait and let's see what
happens. One tiny tweak. While this is happening, I'm going to get Claude to try and
rebuild the same app without using Rea. So I'm going to say without using rea preview app
the photo viewer 1 and then serve me the result. You can do this in I don't know however
you see fit. Let's see which one here I like more. It's done some decompiling with GDRA
and I'd say we're probably halfway done. And it looks like these two are actually in a
race to the finish trying to create the preview app in their own independent ways. Okay.
Okay. And so the end result uh was first completed by Opus without any library. As you
guys could see here, we have the the preview app. Does seem a little bit laggy. I think
that may be because I'm currently developing the other app in the background. But hey, uh
we'll compare them more broadly in a moment. So it's been another, you know, 3 4 minutes
since uh still waiting for the one on the left, aka the REA version to work. It's testing
by opening and closing a bunch of tabs, flashing alpha on my screen. Um, I think it's
actually going to launch now with three files and show me the difference. Cool. And so
here is the app that Rea developed. Okay. And then here is my preview app on my computer.
And as you guys could see here, it is virtually the same thing. If I just were to pull
this open to approximately the same size as my other computer, as my other window. Let's
see. We have what looks to be the title. This one is far longer, which I think explains a
big chunk of the difference. We do have the information. We can zoom in, zoom out. We can
share this. Uh looks like we can also draw on the page and the drawing is occurring far
faster than the other app. Uh looks like we can also rotate as much as we want, stop the
annotation, and then ultimately save this file to my computer, which is neat. The issue is
everybody's treating this like it's a super new thing. Um but I think like a lot of
technological developments, to be clear, it is not. I mean, GIRA over here has been around
since, as mentioned, 2019. It was actually released by the freaking National Security
Agency. I don't know if you guys could tell, but that is an Americanass looking eagle. The
Hopper Disassembler, I don't know if it's clear, was also not made any time recently. That
website looks like it crawled out of the stone ages. Finally, IDA, although a little more
modern, was also released forever ago. And so, the point I'm trying to make here is
nothing is super new or special. All REA does is it just basically gives your AI agent
access to these tools in a really simple interface. And that is ultimately what allows it
to do this reverse engineering. But I want to make things really clear here. Um, I've seen
a lot of people talk about how dope this thing is and how incredible uh this enables
scientific and software advances to to be, but I haven't actually seen very good demos and
so I think this is one of those situations where the internet has probably gotten a little
bit ahead of itself. Uh, you know, there's a lot of incentives on signal boosting cool
developments like this. Obviously, a lot of people have also been doing very dope things
with games like, you know, Tony Hawk's Pro Skater in Halo 3 meets Modern Warfare times
Runescape. Um, you know, I myself had a reverse engineer moment a couple days ago where I
combined themes from Minecraft and then Attack on Titan and made a really dope game. And,
you know, I think it's more of like a mimemetic cultural moment than it is genuinely
speaking a new breakthrough. And part of the reason that I think you know this is because
virtually every video that talks about REA starts with a graph that looks something like
this, which is just how many GitHub stars it's gotten over the course of the last few
days. You can see that it was, you know, probably reasonably steady about a week ago, week
and a half ago, but last few days in particular have been pretty nuts. Um, you know that
when a video starts talking about how many GitHub stars a thing has or how super trending
it is that it probably lacks something more interesting to show you instead. Like if the
only thing you could talk about are GitHub stars, then it's like, well, why don't you just
show me the super dope demo instead, right? Like why are we talking about people's
perception to a thing as opposed to the actual value of the thing itself? Anyway, that's
just me being an old man. More broadly, you know, there are some really cool reverse
engineering applications. And I think as somebody that's been doing a fair amount of this
stuff myself over the course of the last little while, I should talk uh in generalities
about what this means for software. Most software is going to become open- source. And
that's because what we've done is we've moved up an abstraction layer from specific
software applications and how they're done to a general intelligence aka you know your
clouds your codeexes um that can just rebuild software on the fly. To that end most of the
frontends and backends are also going to be highly commoditized if not already. I mean
we're seeing a bunch of really cool things happen this Cambrian explosion of opportunity
and availability. You know, I always like to think about things from a business
perspective as, you know, a business owner and somebody that's made a fair amount of money
with this stuff. What new opportunity does this really open versus what doors does this
close? And this closes a lot of doors. Not reverse engineer anything to be clear, but just
the trend of this technology more broadly over the course of the last few years up until
now. Um, virtually all of the rapper apps that wrap around claude and codecs and deliver
some sort of additional functionality like sweet visuals and hell even my sexy explainer
app that you guys could see right over here. All this stuff is just swallowed up by the
models themselves through design updates, you know, interactive explainer updates. Um, the
cool software games and stuff like that that you guys are developing, you know, the the
actual value ladder has moved. And so, while I think you could probably get some short-
term benefits out of reverse engineering your favorite app and trying to sell it on Black
Hat World or whatever, obviously you'd face severe intellectual property restrictions. And
so, it's less we can make a dope business out of this. And more the barrier for
recombining pre-existing ideas and turning into something kind of cool has gone down. And
the barrier to like hitting trending on X with a cool demo like this has also gone down.
To be clear, you don't need reverse engineer anything to reverse engineer an app. You
could actually just tell your agent, hey, I really like XYZ feature in XYZ app. Could you
go and figure out how it works and then reverse engineer it for me? And you know what?
It'll use its own little screenshot tool, take screenshots of like an animation as it goes
across the page or whatever the hell it is that you want it to copy. It'll do it for you.
You don't need a cool library or whatever. It'll already know how to do that just through,
you know, virtue of its own reasoning process alone. Will it do so perfectly? Will it copy
the exact functions of the app? Probably not. But I wouldn't be surprised if a lot of
those functions that it is attempting to replicate actually end up being more efficient
when written by AI than by humans alone. We saw this with the recent Photoshop suite uh
repurposing. And it's going to be pretty cool. You know, we can get pretty close with just
vanilla clawed code. And I want you guys to know that that's now. I mean in like a month
or or two realistically cloud code is going to have a lot of these reverse engineering
features not built directly in but the post training that is continually occurring on it
will guide it towards being able to do most of this on your own. uh we also don't know if
we need all of the you know component apps there GDRA for instance or IDA obviously they
did help replicate speed so I think that's pretty important we can produce you know the
plausible um um visual and like backend analog of any app with REA we can also do it
visually in like probably twothirds of the time if not faster um just by using vanilla
agents so while there is a little bit of a speed bump there I just want you guys to know
that most of this would probably be just captured by agents in general so get ready for
the reverse engineer era all All right, hopefully you guys appreciated the video. I had a
lot of fun putting it together.
