---
title: "Building beautiful UI using AI (My design workflow)"
link: https://www.youtube.com/watch?v=vpU9lZY69O4
status: Filed
note: "Guide: 05-design-ui — Ras Mic, design tokens + Claude Design"
added: 2026-11-24
---

Building with AI has never been easier.
With the models and the harnesses we
have now, you can truly build something
exceptional fully using AI. But that
does not apply to design, unfortunately.
You can look at a web or mobile app and
you can tell if it's just fully been
designed with AI because it has that
smell, it has those weird borders. You
can You and I can tell fugly design by
AI. But in today's video, I'm going to
be sharing with you my design workflow
for consistent and good-looking design.
Now, what do I mean by consistent? When
I say consistent, this is what I mean.
I'm going to take you to my Pluto app.
Uh this is an app I've been working on
for 2 months, super excited to launch
this. And you can see, I got a pretty
nice hero section. I got a pretty nice
landing page, right? You click this and
the video pops up. You know, you hover
on the button, you see the emoji
explosion. You got the little glass
liquid metal thing over the button. I
would like to think that this is an
exceptional, nice-looking page. And like
you got light mode, dark mode, cool
stuff. But then I go to dashboard, and
this looks nothing like the home page,
right? And even on the dashboard, you
you see this button right here, new
agent right here. It's pretty, I think
maybe rounded small, okay? And then, if
I go to chat, this is a lot more
rounded, right? So, there's
inconsistency
in my app. And the reason why there's
inconsistency, when I was designing my
app, I did not build out a design
system, nor did I use design tokens. And
understanding these two things is going
to be very imperative when I share with
you my workflow. So, what is a design
system? A design system is a single
source of truth for all things design.
It contains your UI components, it
contains design guidelines, and it also
contains your brand identity, right?
Colors, copy, whatever it may be, right?
So, that's a design system, and I think
we all understand what a design system
is. But core to a design system,
especially for you as someone building
the application using AI or a developer,
is we need tokens. And what tokens
essentially are is they're a
representation of a specific design
decision. For example, instead of having
padding 16 pixels and color being this
specific hex number, the design token
would look like padding spacing medium
and color brand primary. So, the
specific design decision is defined to
like almost like a variable, right? Why
this is important, Google puts it this
way, global themeing. Tokens make it
incredibly easy to introduce a dark
mode. You simply change the underlying
token value and the update propagates
everywhere automatically. If you have
built a page, and let's say it's light
mode by default, and you wanted to add
dark mode, you're going to find certain
buttons, certain badges are not
reflecting or converting nicely, and
that's because you just didn't use
tokens, right? Centralized maintenance.
If a brand changes its primary colors,
developers and designers do not need to
manually search and replace hex codes,
right? For example here, if I wanted to
change how the roundedness of this
button is, I would have to then go
manually and remember to change this
button and that button, right? Cuz I
don't have a design system. I'm not
using tokens, right? So, understanding
the value of a design system and design
tokens, and if you're a designer, this
is home to you, but for us
non-designers, this is very important.
Now, understanding all this, let's start
going through my design workflow. I'm
actually going to be designing something
with you. So, step one of this is I got
to collect inspo. And there's many
places you can collect inspo. First
place I would say is Twitter. I have a
pretty seasoned Twitter following where
I follow a lot of devs, AI people, you
know, there's soccer content, there's
Jesus content, there's dev designer
content. And usually, when I like
something, what I'm going to do, for
example, this is a page by Jack. I think
he's about to get married. Shout out to
you, my G. I would bookmark this. I
don't want to bookmark this cuz it's
weird bookmarking this, right? But, I
would bookmark it, and then I have an
app called Gather OS by a designer,
actually. And this app basically
propagates all my bookmarks, right? So,
I have a place where I have all my
bookmarks, and I can store inspiration
like this icon GIF right here. I liked
it. And there's plenty of other things
that I will bookmark on Twitter. Another
place is Mobbin. Now, I don't pay for
Mobbin, although it's a subscription
platform you can pay. Mobbin has a lot
of great examples, right? Onboarding
flows, hero sections, like dashboards.
They literally have everything, right?
So, I can click on sites, and like just
even some of the examples they have,
like for example, this right here is a
beautiful site, right? So, I could like
click on sections, and then I could like
save this section, right? Or I I guess
you would have to pay. Maybe you take a
screenshot. Whatever it is, right? So,
you have Mobbin for inspiration. So,
that's step number one is collect inspo.
And one site I can share with you that's
an inspiration of mine we're going to
use to build a design system is
family.co. It's some crypto wallet app
site, but really I just love the funness
and the like cuteness and like just how
cartoony, but very tasteful the site is.
So, this is, for example, a site that
I'm going to use to build a design
system. So, step one is collect inspo.
Step two is we're going to create the
design system. And the way we're going
to create the design system is we're
going to use Claw Design. You all
remember Claw Design came out a couple
weeks ago. Claw Design is absolutely
amazing for creating design systems. As
you can see, I've been using it heavily
the last couple of days. All right. So,
what I'm going to do is I'm going to go
to family.co. I'm using the Zen browser.
One One cool things about Zen is it has
a screenshot feature. So, I'm going to
take a screenshot of the entire page and
as you can see, I have the entire page
screenshotted and I'm just going to
download this and then we're going to go
to Claude Design, right? And I'm going
to click start with a file and we're
just going to click on our downloaded
image and then I'm going to prompt as
follows, "Please create a design system
with the attached page. Please do create
components using the design system and
display the tokens. I want this
displayed on one page."
So, a simple prompt. Basically, we've
prompted Claude to create a design
system using the screenshot, let me say
attached picture. Please and then I say
create components using the design
system and display the tokens and I want
this displayed on a page. I basically
want us to see the design system that we
want generated and then I'm going to
click on start project. Now, while this
is cooking, I'll tell you this much,
Claude Design is great for building
design systems. You know what else is
great? The sponsor of today's video.
Now, before I introduce today's sponsor,
I'm going to be sharing with you this
clip. It's a clip of Mark Cuban
explaining the best way to make money in
this AI age.
>> I've been through every single
technology, you know, event and
evolution and this blows them all away.
Now, how you implement it in business is
a whole different issue. Like literally
when I was 24, I was walking into
companies who had never seen a PC before
in their lives and explaining to them
the value and having these guys go,
"Well, son, I got this receptionist
right there. I got that secretary. I'm
never going to need that ever,
right?"
And but then, you know, my business then
was helping them figure out how to
implement it to get an advantage. There
are going to be integrators that
particularly young kids like when I'm
telling my kids who are 15, 18, 21 or
19, 21 and kids going to school, "What
should I do? What should I do?"
>> I'd be like AI research.
>> Learn all you can about AI, but learn
more on how to implement them in
companies, right?
>> So, I want to pause right there. Learn
more on how to integrate them with
companies and the reason why I'm sharing
this with you, I do this as a business.
I have a product studio {slash} AI
consultancy where this is what we do for
a lot of businesses, particularly medium
to large-size businesses. Now, our
website is ugly, and the reason why it's
ugly is we're busy making money. But,
how would you get started? That's where
I want to introduce today's sponsor,
Scrimba. Scrimba is a learning platform
for those who are looking to get into
engineering, particularly in the age of
AI, and their AI engineer path is by far
one of the best courses that they have.
Now, every chapter of this course is
something that me and my product studio
have implemented for other companies. If
you're looking to build agents for
businesses, look no further. If you're
looking to understand MCP technically,
look no further. If you're looking to
build agents with multiple tools that
can scale, look no further. Again, if
you're someone who looking to build
agents for businesses, I highly
recommend you check out Scrimba. The
link is in the description, particularly
the AI engineer path. Now, let's get
back into the video. Okay, so we got the
first version of our design system.
Let's see what was generated. It's
calling it a family design system cuz
obviously I used family.co. So, we see
the colors right here. There's different
shades of blue. It shows you, you know,
the type of shades of black you use, the
sticker accents, the semantic colors,
what success, warning, danger, info
looks like. You get the typography as
well, like what font it should use, how
it looks, you know, at different sizes.
You also get like the, you know, like
the sizing of the text, right? So,
display size, what H1, H2, H3, all the
different sizes look like. And then you
get spacing, radius, some example
components that you could see a button
here. You can see some badges here. This
new badge looks off. We're going to get
that fixed. You see what the input and
the controls look like, avatars, and
there's just some examples. So, this,
ladies and gents, is a design system.
Now, I can ask it to continue to
generate more components, like, you
know, a dialogue or a form, this, that,
and the third. So, you can go wild as
much as you want. And one thing that I
also want you to notice is this isn't
really one-to-one this site. And it's
not supposed to be like that's not the
goal. Reason being is AI right now is
not good at capturing a screenshot and
getting it one to one. What it is good
though, it's good at giving you a canvas
for a design system that you can tweak.
So, what you can do right now for
example, let's say I don't like these
little dots. I know it's trying to do
like basically what the site has here. I
don't really like that. So, I can click
on markup and then I can draw on the
screen. So, I'm just draw there. I'm
going to draw there.
Maybe I could just include both right
here and I'm going to draw this right
here. So, I've marked up all the places
here and I'm going to say, "Please
remove this from
the design system." Right? I don't want
there to be any random confetti like
things. So, I highlighted that. I said,
"Please remove these this from the
design system." And in short, AI is
going to remove this for me. So, as you
can see the confetti stuff was removed.
I'm not a fan of the logo, so I'm going
to say, "Remove this logo. We'll have no
logo." Right? I don't want AI to design
my logo. That looks very AI-y. I don't
want that there. So, I'll have that
marked up. Now, I can also say, "Please
fix the alignment
of the text in this badge." Right? So,
that's another thing we're going to send
off. Right? So, this is what building
out your design system looks like.
Right? You're on Claude design and
you're tweaking things to your liking.
Let's say like you don't have a specific
inspiration or a site that you want to
build off of or like use as a
foundational base. Let me give you one
example that you can use. So, if you go
to vercel.com/design.md,
they basically have their design system.
Right? Uh this is for light theme. If
you want for dark, let's let's actually
do dark mode. You can copy this and you
can use this as the basis on which you
build on top of. It's not for you to
copy this, it's for you to have a
foundation and then you can tweak the
design to your exact liking. Here's the
thing, if you use AI to design the
entire thing, no sauce or input from
you, your site's going to look like
everybody else's, but I trust and I know
that we all have our individual taste
sauce and we're going to use that and
we're going to build with AI some fire
design. So, I can literally copy this
entire thing and I can open this in a
new tab and I can say, "Build me a
design system using the design.markdown
file I've attached below." And then, I'm
just going to paste this
and I'm going to hit send and we're
going to see a design system being built
off the markdown text that I just sent.
Let's go back to our original design
system. So, I have this right here, the
badge was fixed, right? What else was
there an issue? I forgot what the other
issue was. Oh, the logo, the logo's
removed. I like this. Let's say I wanted
more components created.
Can you create for me a dialogue
component, a form component, and any
other component that I might have missed
that is important for a design system?
So, I like how things look, but I want
more components added to my design
system. So, when I port this over to
Claude code and I'm getting the agent to
use the design system, it knows exactly
how things are supposed to look and
feel. And right now, if you're wondering
where we are in the design workflow
stage, we created the design system, we
generated the components and tokens.
We're now tweaking it to our liking and
make sure to stick around at the very
end because I'm going to show you how we
build this all out with AI. I guess
while the AI is working, a couple things
we can talk about. Anybody watching
World Cup games? I would love to know
what your World Cup team is. Let me know
in the comments down below. Very
disappointed with the Ivory Coast and
Germany game. I think Ivory Coast could
have won. That was pretty sad. Sweden
getting belted cheek by the Netherlands
was a beautiful thing to watch. I loved
seeing that. And then what else was a
fire game? Each of the New Zealand was
pretty fire. Egypt coming back, that was
an insane game. Wonder who you're
watching, wonder who you're supporting.
If you support Messi and Argentina,
please unsubscribe. Actually, I'm
joking, don't do that. We're about to
hit 100k subs. You should be subscribing
if you're watching right now. Now,
finally, we have some new components
added. Let's check them out. We have a
dialogue component. This looks very
clean. We have a form right here. Very,
very clean. We have alerts and
notifications.
This looks clean. Now, you might think
the colors feel a little AI. If you want
to change them, you change them. I'll
show you how you do it. You mark it up
and then you change. We have oh,
checkboxes, radios. Okay, we have all
that stuff right here. We have a drop
down menu and we have tooltips and
steps, right? So, this looks good to me
as a design system. Now, you can keep on
tweaking to your liking. You don't like
the spacing, tell the agent to fix the
spacing. You don't like the colors, tell
the agent to fix the colors. You don't
change your design system once you've
passed it over to Cloud Code or whatever
agent you're using. Change it and tweak
it here to your liking, then you move it
over there. Now, [snorts] before we
start building out, let's go back to our
design system here and we can see it's
building out Vercel's design system
based on the markdown we gave it. And
this can be the foundation on which we
build on top of, right? So, you can use
some inspiration, right? Some site like
family.co or some screenshot you found
from X or Mobbin, or you can use
Vercel's design.md or some other
design.md, have that as the base layer,
the foundational layer, and then tweak
it to your liking. So, now since we're
getting ready to build the design system
out into our actual app, I'm going to
spin up a quick SvelteKit app. We're
going to call it Svelte Design. I want
it super minimal, TypeScript. We'll use
a bunch of this stuff. Great. Yes.
Great. We'll use NPM for simplicity. Uh
Svelte [snorts] is my framework of
choice, SvelteKit is my framework of
choice. So, we're going to be using uh
SvelteKit for the app. And what I want
AI to do is I want it to build me a
landing page. I want it to build me a
sign-up and sign-in page. And then I
also want it to build me a dashboard.
And what we're going to look for is that
is it following the design system and is
it consistent throughout. So, we have
that created. Let's CD into Svelte
design. And we're going to use Claude
code in dangerously skip permissions
mode cuz that's the way to live. And we
have this ready. So, going back to
Claude design, I'm going to click share,
send it to, and we're going to click
send to Claude code. It's going to give
me this prompt. I'm going to copy this
prompt. Going to go back to Ghosty and
paste this here.
We're going to hit enter, and let's see
what happens. So, I notice here that
it's using the Claude design MCP to
import the project. It lists out the
project. It reads the project metadata.
And it found the family design system.
And okay, well, the file's too large.
Let me read the full content from the
saved output to understand the complete
design. So, it's basically reading the
design file, and it's going to implement
our design system. Then we're going to
create again our landing page, our
sign-up page, and our dashboard. Okay,
so it finally has the full design now.
It identifies as family design system.
And you can see here it says that he
finds the hero, the color tokens,
typography, spacing, radius, elevation,
large component section like buttons,
badges, inputs, avatars, token list,
balance card, dialogue form. So, we've
given it everything it needs to build a
cohesive and clean-looking landing page,
dashboard, and sign-up page. Identifies
it's a Svelte project. And now it's
going to start cooking. While this is
cooking, any y'all miss Favored 5? Man,
those 2-3 days with Favored 5.
Incredible. Incredible. And if you think
it's pretty much the same as Opus 4.8,
you either used Fable 5 to build a to-do
list app or you barely use it at all.
Like I've been using it at pretty large
old code bases and, you know, converting
them over to modern tech, some things to
rust, some things to effect, and it's
just beautifully. It just understands
you. It's fast. It's
Man, I really miss it. And I hope they
bring it back uh cuz uh I hate GPT-5 5
and Opus 4.8 now. So, hopefully they
bring it back and hopefully it's not
just US people cuz I am Canadian. I'll
have to move to the US expeditiously if
that's the case. But in the meantime, we
got GTA 6 coming out. We got the new
Spider-Man. We got new Avengers. It's a
lit 2026. It's a great 2026. And most of
all, if you're going through it, you
know the one thing you can do? You can
pick up this beautiful Bible and you can
read the scriptures to just encourage
yourself. Let me read you some. In
Hebrews 13:5, it says, "Don't love
money. Be satisfied with what you have.
For God said, I will never leave you. I
will never abandon you." So, we can say
with confidence, "The Lord is my helper,
so I will have no fear. What can mere
people do to me?"
Be encouraged. So, I can see here on the
landing page that it's basically placed
the design system page here, which is
good. It means it understands the design
system and all the components look
exactly the same. So, what we're going
to do now is we're going to tell it to
build a landing page, a sign-up sign-in
page, and a dashboard. So, now that you
understand the design system, please
build out a landing page. I want you to
build out an auth page with sign-in and
sign-up, and I want you to build a
dashboard page. Now, I'm going to run
ultra code so it gets this done all at
once, but also Look, I I didn't tell it
to use the design system. It's baked
into the code base. So, now you're going
to see that it's going to use it and the
entire landing page, sign-up page,
dashboard is going to look cohesive and
consistent. So, Claude code finished.
And if we go to our new tab, we'll see
our three pages, our landing page,
our off page,
and then our dashboard.
Now, this isn't me saying this is
beautiful design. This is me showing you
how in one prompt I got consistent
components all around, right? It
followed the colors, it followed the
font, it followed the spacing, it
followed everything. So, I am able to
build consistently a consistent looking
app using this workflow. But, in terms
of the sauce, in terms of it looking
good, you spend time in the design
system page. So, you continue to tweak
this, go back and forth, and there's
going to be places where AI is not going
to get the design system 100% correctly.
So, you enforce that. But, here's the
thing, because you have a design system,
once you fix one thing, it affects the
entire thing, right? So, the fix is
applied everywhere. You can see the off
page is pretty consistent with the
landing page. Although, we did get the
confetti buttons and that stuff right
there, and I'll tell Claude code to
remove it. But, again, this is a great
or a better starting point than me
telling it, "Oh, make it rounded here
and do this and do that." cuz then
you're going to have a messy designed
app like I have with Pluto. Now, one
thing that you can do on top of all this
is using UI libraries to spice up your
application. I'll link a couple down in
the description. For example, I found
this one recently called BUI, and
something simple as this accordion that
has a little You see that little
animation, that little oomph, that
little bounce? You can or this drawer
right here, having it open nicely to the
left, to the right, or I can add this
tilt card where when I hover on it, it
tilts. There's a lot of cool stuff here,
right? Like all these little things, all
these micro animations. All you have to
do is literally just you can copy the
code and give it to your agent or you
can literally give your agent the URL
and tell it to add this component but to
use the design system for the design.
So, you can get all these cool
animations out the box using your design
system with just a few clicks and taps.
So, to summarize, collect inspo, create
a design system using Claude design,
tell it to generate components and
tokens, tweak to your liking, you're
going to spend a lot of time here, and
build with AI. Now, this isn't me
telling you copy some random site and
use that site and just build a design
system cuz that's basically I just used
family.co, but find inspiration and use
that inspiration as a basis point and
then give it your sauce, your swag, your
style, but we also are going to be using
AI, so it needs to be structured and
clean, and a design system with tokens
is the best way to do it. This is my
design workflow. I hope it makes sense.
Let me know in the comments down below
what else you'd like to see if I missed
anything. Thank you so much for watching
this video. You've been awesome. My name
is Ross. I'll see you in the next one.
Peace.
