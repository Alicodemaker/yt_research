---
title: "You're Using AI Skills Wrong (I Was Too)"
link: https://www.youtube.com/watch?v=TpYBwkhy9JY
status: Filed
note: "Guide: 02-project-memory-context — skills fix bad habits"
added: 2026-11-24
---

We need to talk about AI skills. Right now, there's a lot of stacks that exist. Uh whether
it's Matt PCO's skills, there's Theo that just launched Tstack. And what are AI skills
meant for? Because most likely you're going to be like me and was just doing it wrong. And
how I think just the too long didn't watch. If you take anything from this video, it's
this point. You don't make a skill for something AI does well. You make a skill for
something AI does bad or it does something that you don't like and you want to change that
behavior. At the end of the day, when it comes to agents, whether you're a Claude guy or
if you're a codeex person, whatever it might be, uh there's tendencies each one of these
models has. Even the local models I actually have trained as well. And when when I'm in
those local models, there's certain tendencies each model has that it doesn't that I don't
like. And that's where skills can fix these things. And that's what I wanted to show in
today's video. I'm officially announcing tit stack. Yeah. Yeah. Well, Tstack was just
taken by Theo a day ago. And well, there's Pstack and some other stacks and I just wanted
to change mine up and uh that's what I came up with. So, let's without further ado, get on
the desktop and talk about this. Uh, I I I don't actually use a Mac, so we're going to
actually have to go over here. [snorts] I'm constantly using agents to scrape websites.
And that brings us to today's sponsor, Firecrawl. With Alexandria, they have an extensive
library of already agent ready files from a whole bunch of different websites like GitHub
I use all the time and many other indexes that are in here. They have a public records. So
like a lot of hidden information or things that agents don't pull correctly. It already
has all that information to markdown files. So you can pull all that in without the agent
having to build tooling and then trying to scrape it and then oh I can't get that
information or get the correct information because there's a bunch of JavaScript on the
page. And not only that, you can even ask and prompt firecrawl to say, "Hey, I need to
sign into this site to pull private information that's associated with my login. You can
just say using skill fire crawl, open up a private window, I will log in, you log in, and
then say I've logged in. Pull and scrape the information for me and hand it off to Claude
Code or Codeex or whatever you want. It has a ton of integrations. So check out firecrawl
today by going to link.christitis.comfirecrawl. So here is my stack my skills for AI
usage. [laughter] And the big thing I want you to do is grab the stuff and figure out what
AI or the model you like to use. Whether you're using cloud, you're using GPT, whatever it
might be, you're using a local model, there's things that it does that you don't like,
that's where skills comes in. I'm going to show you the very first skill that is probably
something you could identify with right now so you understand what I'm saying. Create a
YouTube thumbnail. Now, most people, you can create a thumbnail, but 99% of you watching
this, you're going to know, hey, GPT wrote that, oh, that looks like a clawed thumbnail
because there's certain tendencies they all have. And that's where I like to fix it. So,
what I do is one, it's not allowed to do any text. And I'm like, hey, no text. You suck at
text. I don't want the paintbrush effect with bold text whether you know whether it's
bright red, bright yellow or just bright white. I I'll do that and I'll do that. And also
it oversaturates the hell out of everything. So keep the colors natural and controlled
more about blending in with the environment. I'll like to feed it assets and then say,
"Hey, make a background with these assets and then blend me in and match the shading and
coloring." That works very well. Uh, so only allow cropping. Never touch people. Preserve
them. Don't regenerate. Don't beautify. Don't make me look younger. I'm sorry. I got crows
feet here. I want that detail there. That makes me human. And it's important to be human.
[laughter] I I love this. So, it's got this workflow. So, let me show you that in action.
I already went ahead and prompted this and I said, "Hey, let me grab this brown curtain
background. I don't know where I got it from, but I wanted to put me behind it, behind the
desk in front of this laptop here." So, I did that. Well, this is a fine photo, but it
really didn't do much. It just added some lighting and kind of it it's persuasive enough
that I'm there in this scene. But I was like, use the photos craft or your photograph
skill. It'll just automatically pull it in based on the description of your skill. This
one being photograph. So it said, hey, here it is. And it opened it up and made that one
here. But I made it layered. So when I open the skill, I already kind of blown me out a
little bit. added some uh background text, but you can see all the layering here because
the problem with AI skills a lot of times in thumbnails, I I'm tinkering around with a
bunch of different versions behind it. So, I'll take this, redo it, and then maybe I'll
even feed this back into the AI and say, "Hey, uh, fix this so it pops more or whatever it
might be." I don't know. I'll probably actually do two or three different takes of this,
but I just want to showcase kind of doing AB thumbnail tests. I might have like an idea
and do like two or three different iterations. A next thing would be like MD book. I use
it a lot for my Linux desktop guide. This is actually on Amazon and it can be purchased
from there or if you just want like the the direct file, the EPUB file, you can get it
from cttstore.com. But I want to make sure it stays standardized and I want to make sure
that manuscript I can upload and edit at any time to uh KDP which I made a skill for. So
what I do is for any KDB ebook or print work I'll say hey I'm going to be submitting this
to KDB uh which is Amazon's publishing house and it has all these strict criteria that has
to happen in the manuscript and it goes through this entire manuscript workflow and says
hey here's all the different like DPI specifications and other things. So if there's
something that gets screwed up, I can easily come in here and say, "Hey, this is a new
specification Amazon added. Make sure you add it to our workflow." So this is just a
specialized workflow specifically for that MDbook uh thing where I publish it for free for
everybody online for the Linuxbook doc uh Linuxbook.com. Um but for those that do buy it,
I wanted to make it packageable to where I'm not spending days going back and forth
submitting stuff. I just want it to always work. Uh, so I made a skill for that. So the
photograph skill actually ties in with the YouTube thumbnail skill. Uh, I use both skills
at the same time in a lot of ways. When it comes to bash scripting and Linux cis admin, I
don't use these skills typically with AI frontier models. They usually do good enough job
these days. I don't need to. Local models still require some finesse. So, a lot of times
for local models, I'll do something. However, I I left these in here because I'm about to
redo this skill specifically over security. I think security scans and vulnerability scans
or something that needs to be done internally for pretty much any environment. And I
wanted to make like a generic skill for like scanning an entire environment. uh whether
it's GitHub repos or just checking open ports and just having a full-blown security scan
kind of at your fingertips uh because I see that as a big thing kind of happening in the
future where I think Enthropic and OpenAI are going to try and monetize it and have like
hey you need to run a 247 scan and pay us a million dollars a year or something. I'm sure
that's coming down the pipe, especially for big business, but I feel like this should be
done internally and I don't think that they have the skills to properly do that. From a
CIS admin point of view, I think they're pretty weak uh because of the traditional things
and things I've seen from not properly sandboxing environments and and just a lot of
security issues that have happened with AI. Most of it is from, I would say, them not
having the skills or necessarily the the personnel to orchestrate that. Maybe it's against
their best interest. I don't know. This this isn't that video, but I just wanted to say a
security skill specifically for a local model might be something really good in the future
and why I kind of left these in. Even though I don't really use them, they're good. And
then obviously DWM Titus where I have this right here where I I want to go through my
entire OS and be like, "Hey, I'm running into this problem. I wanted to pull that skill."
And that just kind of lays out where everything is in my distribution, which uh you know,
some of the frontier models can go track down and pull, but if I just lay out kind of
where everything is in the skill itself with the references, it can know, hey, here's
where all the skills and the the themes and mouse. So, it not sitting there, you know,
searching around and having to pull directly from the internet. it can just pull it
directly from the skill because it's a very specific thing that it does. So, uh that's
something where I built this skill specifically for my distribution. But this can give you
some ideas for, you know, security researchers and other people out there. I think they
probably have their own skills. And you can kind of take these and figure out which one
works best for you and then modify it. Download it. Use this as a starting spot if you
want. But don't just download all these skills and toss it in there and go, "It just makes
me smarter." No, it really doesn't. You really got to know how to interact with each one
of these. And it's really about picking the things you don't like. And if you're like,
"Hey, the Frontier model's perfect in my eyes, and Claude does everything perfect. I don't
need anything." I'd be like, "Great. Delete your skills directory because you don't need
it. If it does everything you like, and you don't want it to change, don't use skills."
you know, [laughter] that's okay. Uh, and if you want it to behave a certain way, you
know, that's when you use these to tweak existing behaviors to be better. So, let me know
your skills you use down in the comments because I really want you to think about this in
the future, how to modify these models to suit your needs. And that's how it just makes
you more efficient. Because if you're constantly going back and saying, "Hey, this looks
terrible. Desaturate this picture and fix it." Well, it would have been nice if it just
did it off the first go, and that's what these are for. So, that's why I demonstrated
these. Uh, let me know what else you'd like to know about it. I'm trying to kind of fix up
this so it' be a proper stack so you at least you could get some examples of what to do.
But always think of it as, hey, this model does something I don't like. I'm going to fix
it with the skill or fix that behavior or tweak that behavior. And it doesn't really need
to be uh about something that's the proper way of doing things. Like let's say you're just
a solo and you just want to push to main on a git repository and you're tired of it always
making branches and doing a pull request and then merging that in and you're like I don't
need all that. I just want it to push to main so I just get the commit. It'd be much
faster because I'm not collaborating with anybody. Well, you can make a skill, call it,
you know, I don't give an F skill and I'm just always push to main and just always say
that at the end or you can make a specific explicit trigger. So, forward slash uh always
push tomain or whatever it might be and then it would always do that behavior. So, that's
what it's for. That's what this video is about. I hope it helps somebody out there and I
look forward to your comments because again, this is changing so fast. I always am
intrigued by what the community comes up with. So, thank you guys. Always keep learning
and I'll see you in the next one. The next one's going to be a security video. I have to
talk about securing environments, using AI to some extent if you want, but really go over
the basics because I think a lot of people are missing networking, CIS admin work, all
that. Oh, I could just go on and on. That's a whole different video. So, look for that.
The next one coming down the pipe and I'll see you in the next one.
