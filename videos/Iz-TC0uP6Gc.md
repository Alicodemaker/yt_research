---
title: "I Replaced WordPress with this Stack for a Real Client Website"
link: https://www.youtube.com/watch?v=Iz-TC0uP6Gc
status: Filed
note: "Guide: 13-client-website-playbook — Astro + CMS + Cloudflare, client questionnaire, FAQ from objections"
added: 2026-11-24
---

I made a website for a client without WordPress, no Pagebuilder Just Claude, Sanity,
Astro, and Cloudflare. Completely new stack for me. And maybe that surprises you because
maybe you see me as the Elementor guy but listen, things are changing. my friend asked me
to create a portfolio for him, and I was like, "Yeah, this is a simple project. I can do
this with AI. It will probably be a lot faster". And it was. I think in total it took like
two days, but that's including all of the meetings, and setting up the CMS so that the
client could actually edit the website So I'm getting more and more convinced that we
don't really need a WordPress and a PageBuilder to do a relatively simple project. When
projects get super big, then a PageBuilder still has a place. But for a simple portfolio
like this, maybe not So I thought that this was an interesting experiment. My client is
super happy. The website is super fast. So let me show you how this went. Okay, so this is
the client. He has a photo and video business, and he also does weddings. But so far,
these weddings were a little bit on the side. he wanted to take it more seriously, And up
until now, he would send like a preview link I think he would use something like Pixieset
and then send this link to the client, but that's only from one wedding. So he wanted a
place where his whole portfolio came together, And a website is perfect for that, of
course. But then he also wanted the website to be a little bit of a sales machine, so his
prices should be included, because that's, of course, always the question that people
have, the different packages, all of the information there, so that when people contact
him, they already know a lot. I also convinced him to add an FAQ to the website, to take
away even more objections. and I'm sharing this with you because I wanna remind you that
our role as a web designer is not just to make the website, it is to guide the clients
through the process. So for example, there's a question here. It is, it is in Dutch, but
it says, "We are not photogenetic, and we don't like posing. Is that a problem?" This is a
question that he often gets. I didn't know that. I asked him, then I said, "Wow, that's
super interesting. Why don't we put this on the website?" And then he got super convinced
that we need an FAQ. so now the website is not just a portfolio, it helps him to sell, to
take away objections from the client, not just about the photo, but also about things like
insecurities, and so this is all part of the client questionnaire process that I go
through with a client. I always make sure to write down the main goal, the secondary goal
the audience. We do some competitor research. I ask him what he likes and didn't like
about his competitors. And very importantly, I, gathered some inspiration on Dribbble o-on
different styling for wedding websites. and then he picked two that he really liked. It
was this first one and the third one. so this also takes away a lot of anxiety on my part
whether what I'm gonna design is actually good In this case, Claude did the design But I
would argue that I did the design, right? Because what is design really about? It is about
making decisions. And so the first prototype already came out quite good which is this
one. So here you can see the first prototype, and my original prompt was of course also
quite big Is it perfect? No, but it is very close to what I wanted. He, by the way,
already sent me a bunch of photos, so I could actually have some real content in there And
I do have to say though, this is not actually the first version that Claude made. That was
actually a lot worse, but I didn't actually make a screen recording of the absolute first
version, so this was already after a few hours of prompting. so I think this took around
two, three hours of re-prompting, making sure all of the details are nice and from this
point on, I, of course, also wanted feedback, but how do you ask for feedback if Claude
just makes an HTML preview somewhere in a folder? how do you get feedback? Because when
you're working with Figma, it's easy. You share a link to a client, and the client can
place comments. So I discussed this with Claude, and I was like, "Wait, WordPress is
actually maybe a great solution for this so I asked Claude, "Can you maybe not make a
plugin that helps me to gather feedback?" And Claude said, "Sure, I will build you a
plugin." and so I asked Claude to make a feedback plugin that gives the client this button
over here, so it can just add a comment on a specific element. So for example, can say Can
we make this one solid? he can put in his name over here. I added bold and italic and then
once the client presses save comment here, it shows up here in that plugin, again, that
Claude generated for me. And then it also sends me a Slack notification that my client has
posted a comment on a prototype. So this is really cool. It's not running on the WordPress
install, by the way. It's not messing with my theme or my pages. but the comments do show
up in my WordPress install If you guys are interested in this plugin, Then maybe I can
make it available. because I'm super happy with it, and now I'm already using it for many
different projects, as you can see right here and there are other solutions where you can
upload an HTML doc and then, get feedback, but most of these are paid so having a plugin
like this is perfect because the link is literally, my website/preview and then slash the
version number and because my website is connected via Novamira to Claude, I can just ask
Claude like, "Hey, I saw that there's a Slack n-notification coming in. My client has
posted a new comment. Can you check the feedback?" And because the comments are actually
connected to the elements on the page, Claude can then understand which comment relates to
what In the first prototype of my plugin, uh, the comments were not connected to the
actual elements on the page. So the comments, like, were flying around, which was not
good, so then I improved it, and now they're actually sticking to the elements So again, I
could just ask Claude like, "Hey, the client has, put some feedback. now improve the HTML
file in my class folder, and then once you're ready, Upload the new version back into my
website and then generate a new preview link for the client." so this is already really
cool, but then came the challenge about the CMS, because the client wanted to update the
portfolio itself. So then I was like, "Okay, what am I gonna choose here?" And I ended up
using Sanity. So if you're not using WordPress, you still need some kind of system to
manage the content that a client can easily log into. And I've looked at a few different
options. the first one was Sanity. I'm also looking at Pages CMS. This is an open source
CMS. Keystatic, I'm doing tests with this one. But for this project I chose Sanity. They
have a very nice free plan, So that's the one I used And then you can literally build your
own little CMS with some post types here. So here we can see the actual photos that are
showing up on the website. he can change its position really easily. he can easily add a
new portfolio item, say whether it's a photo or a video. Put a alt text in here, and the
moment he clicks save, the build automatically gets triggered And then Cloudflare puts the
new version live In the same way as it works with WordPress, the moment you click save,
the changes are live. but then without all the caching layers and everything that makes it
slow So now the client can manage their reviews, for example, over here Really, really
simple, right? So when the client logs in, this is the only thing they see. They don't see
anything as you see on WordPress where you have like pop-ups and all kinds of things that
the client really doesn't care about. The client only really needs to see something simple
like this. and then everything is hosted on Cloudflare. So I made a Cloudflare account for
my client And then told Claude that I wanna host it on Cloudflare. And because this
website is quite heavy when it comes to images, I of course wanted it to be fast, so I
choose Astro, Because Astro ships very minimal JavaScript, which makes it fast. This is
also a problem on WordPress, especially with PageBuilders. It ships a whole bunch of
JavaScript, and that's what's Astro's trying to solve I haven't actually showed you the
website, Uh, you can also use it to make a WordPress website headless. I cannot explain
the whole stack in this video. That's also not the goal of this video I just wanted to
show a little bit of how it works So Astro makes sure that it's fast. The actual dynamic
data is saved inside of Sanity. It is hosted inside of Cloudflare And before it's being
pushed to Cloudflare, the front end code is being pushed to GitHub as kind of like a
connection in between. Yeah, it took me a while to figure this out, but the result is
pretty good as you can see in terms of speed and it's not even built perfectly, in terms
of variables and classes, something you would do in a PageBuilder. But honestly, you don't
really need to for a website like this because it is a one-pager. AI is good enough at
this point to make sure that the design is consistent on one page. When you're working
with a huge project with multiple pages and templates, then a design system becomes a lot
more important. But for a one-pager, it's kind of like fine. If something looks off, you
can just tell the AI to fix it, and then it can just fix it And I know that not everybody
is fan of AI designs, and I totally get that. some of you will probably think that this is
AI slop, but I do not agree with that. I think that design comes down to making decisions.
Yes, AI and especially Claude has certain things that it repeats, but again, this is very
close to the actual style that I wanted. The client gave a lot of input, and if I would've
made this in Figma, it would've been really close to what you see right here A lot of what
gets called AI slop is actually just people, recognizing patterns that the AI is doing,
but good designers also design in patterns. at the end of the day, you're designing for
your client and not for the design community So that's just something that I wanted to say
so yeah, the site is live now. I think my experiment is successful. I did not use
WordPress. I did not use a PageBuilder, but it was also not a few hours of work. I mean,
maybe just the design and the build of the actual front end was a few hours. But making
the website editable for clients is not easy. Using something like Cloudflare is not as
easy as a platform like Hostinger. A GitHub also needs to be in between I also helped the
client with setting up their email and domain. so again, the whole thing took like I think
16 or 17 hours. But if I would have designed and built it by hand, it would probably take,
like 40 hours. So I think it's still a win so yeah, again, a successful experiment for me.
Like I said, I'm testing more solutions, but I think we're going to a time where we may
not need the PageBuilder and WordPress all the time. Okay, that's it. I hope to see you in
one of my next videos
