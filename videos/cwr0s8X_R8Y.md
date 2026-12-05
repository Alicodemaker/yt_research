---
title: "Figma + Claude Code…Can AI Design?"
link: https://www.youtube.com/watch?v=cwr0s8X_R8Y
status: Filed
note: ""
added: 2026-11-24
---

Figma just released a new update to the MCP, which allows AI agents like Claude code to
write or design directly inside of Figma. But the question is, can it actually design?
Well, I spent the last 3 days trying to figure this out. The designs came out looking just
super plain and sometimes they were just absolute disasters. But then I started finding
ways for this to actually work in real web design workflows. And I'm not talking about the
AI hype broke check out this prompt. Everything is changing. Web designers are cooked. No,
we're not doing that. We are talking about real web design workflows inside of a real web
design process because this is actually super useful, just maybe not the way that you
think. I'm going to be using a real project for an example and to start going to go here
inside of co-work and I'm going to connect co-work to a project folder that I've created.
So here's my project folder. I have the web design project. This is where we're going to
have Claude do a lot of his things. But then I also have my branding, which is already
completed. Has all the colors, logos, type, fonts, all that. So back over here, connecting
co-work to the project, I'm going to ask it to create a brand overview. That was the first
step. And it did a pretty good job of it. Now, we're going to use this to create our
Claude MD file, which is this one, our instructions. The Claude MD file, this is the
starter. And this is where we get very specific with Claude code. We got to create rules
of what to do and what not to do. Especially doing something as complex as what I am
planning to do for this project. Once those are set up, we're going to find the Claude MD
file here inside of our project. So every time we start the project, Claude code reads it.
But the other thing we're going to need are our skills. So inside of my home directory,
inside of my dot Claude file, and by the way, if you're not seeing these files, you just
press command shift period to hide them and to show them. That's on Mac. I don't know
about Windows, but I'm sure you can figure that out. But from here, we're going to see our
skills, which are down here. And you see I have the default Figma skills. And these are
important. We at least need the default skills by Figma, especially this one right here,
Figma use. Now, we go back over to this page and I'll leave a link to all these inside of
the description, you can find the skills for Figma. It is going to be all the way down
here. Click here to download the skills. You download them, you move them over to your
skills folder. It is very simple. And if you are new to all this, I probably should have
started with this. But if you are new and you're wondering, how do I even connect this to
Figma? In your connectors and then you just go to your Figma, configure, follow the steps.
It's actually very straightforward. It's basically installing the MCP server and getting
that connection with Claude code. Now we're ready to get started inside of Figma and what
I want to do is use my own personal design system. This is what I use to start all of my
projects. If I go here to my variables, you can see I got a full system created in my
variables with all my tokens. And this is the same exact way I am going to build this
inside of the website. So everything translates very closely from design to development.
Also have all the styles set up here as well. All the styles are only using variables. So
this is a very specific design system for me. Just like I'm sure you will probably have
your own design system. But the challenge I found was, how can I get Claude code to design
using my system? And that's where the Claude MD file came in. I worked with Claude, had
Claude build this MD file with a focus on that and it did not work well the first several
times. It took quite a bit of going back and forth, starting over, deleting projects,
doing it all over again. And it's part of the learning process. So if you are going
through that, just know that is a natural part of the process. Keep grinding through
because when you do get to the other side, it starts to pay off. First, I'm going to give
it a prompt and I am going to ask it to check the connection on everything. We want to
make sure the MCP is set up, the Claude MD files, it is able to read them, it is able to
see my design system with the variables. Can it see the skills that it is able to use and
then report everything back to me. And we can see here the audit, it is showing it is
connected. So this way we know we are good. You want to make sure everything is connected
before moving forward so you know if it's actually using it. Now, I've been working on
this already. You can see there's a lot of history here. So it knows where I am working
from. Claude code is connected to my project folder and if this is your first connection
or your first audit, you're definitely going to want to go to where you're building your
website, your design file. You're going to want to go to share and you're going to want to
copy the link and share that link with that audit so it knows where to look. Now, you
would think this would be a great place to say, "Hey, build a layout. Here is an image of
a web design that I want to replicate." And it would do it, but it doesn't yet. It's not
quite there yet. In fact, when I asked it to create a layout, I kept getting the same
exact layouts, no matter what. I spent a couple days right now going back and forth and
resetting, starting it over, and I kept getting the same layouts. Now, they started
getting a little bit better, but I noticed things like the font. It was not using the
styles even though I asked it. So I went down the rabbit hole to see if we could get that
fixed and there is something inside of the API that does not allow custom fonts to
transfer over, even if they are set inside of the variables like what I have here. And if
they are connected to the style. Now, Claude did try taking me down the road of creating a
custom plugin, but I didn't need that. All I need is a good start because from here, since
we have this, I could just easily go in and add my style. Easy breezy, that's not the
problem. But this generic layout is. And this is my second attempt. My first attempt at
using Claude inside of Figma using the same process with the Claude MD file, the skills,
it all came out kind of bad. So what I did was I started over. I went back and I really
wanted to figure it out. And so going through with Claude up here inside of my earlier
chats, I started asking, "Why isn't it catching my variables? Why isn't it using my
styles?" And it would find errors that it processed during the design. And as we found the
errors, I would have it update the Claude MD file because I do want this to be reusable
and it started working. I found out what was the biggest error and it was actually on my
side. And I realized this when I followed other YouTube videos and I saw they were able to
easily create a login page. Like I created this login form right here with this simple
prompt. That was it. No Claude MD files, no no hey, look and use this skill. Hey, check
out my design system. No. I asked it to use the design system built into Figma and Figma
does have some pre-built design systems built in. You can see here. Now I got a bit
confused on which one to use, but it was able to choose one and create something that
looked a lot better than what my design had. And then in my testing, I tried a basic
design which also does not have a Claude MD file, just a very simple prompt saying, "Hey,
build this landing page." And I kept getting the same results as the one that had all of
this work done. And I found out the reason and that is because I was trying to create a
whole design. It can't do that, not at least yet. So what I did was start to have it build
section by section. And where I started was in the components. And this is where the light
bulb went off and what I started to see how this process can work. Now, first off, it is
able to use everything in my design system except for adding the actual font type, that is
a custom font. So let's start here creating some components cuz this is going to save a
lot of time. First, I am going to ask Claude to create a full set of button components.
Give it the instructions like everything from large, medium, small, extra small, even the
text. We want to create a solid, an outline, full border radius and a four pixel border
radius. But I'm also giving it instructions to use our variables as well. And now let's
see what Claude does. And we can see Claude did this already. That took about less than a
minute. Well, it's still going. It's still working. So let it do its thing and finish. And
it just finished. That took less than 3 minutes. Let's take a look at what we got. Well,
we got them all done. So we do have our variants. Now they're using a chevron, not the
best thing for a arrow. This is why you still need a real designer here. But the thing is,
it created all of them and now if you want to go in and adjust, I mean, I could ask Claude
to adjust it or I could just go in really quickly, make minor adjustments and be done.
Let's try something else before we jump into the landing page design. Let's try one more
and we are going to create a icon box component. We are going to create three different
versions and we're going to turn those into variants. And let's see how well this designs
those and how useful they become before we start building out our layouts inside of the
landing page. And it's all done. That took less than 2 minutes. Let's see what we got. And
here we go. We got a start for our icon boxes. Let's go ahead and give a little color
inside of the background so we could see it better. This is a way I see to really speed up
the design process. I could go in there and ask it to add a link in here. You know, it is
just a good starter. But now with these done, let's try starting our landing page. But
instead of telling it to complete the whole landing page, we're going to go through
section by section. I'm going to start a new homepage. I kind of want to keep this for
reference, so I just duplicated it, started a new page, and it is really important now for
me to get this link, so that way I could tell Claude to build our next design on the new
page. So, let me do that and let's go ahead and start this design. So, first I'm telling
it to build our new homepage in the URL that I shared inside of the new page I created,
and I'm going to ask it to just start with the banner and the header. I'm going to have it
use the inspiration photo that I did share to it earlier when I was working in my earlier
session. I'm also going to be very specific telling it to use a component, and then I get
specific about the call to action buttons, giving it more instructions, and letting it
know to use the components as well with the buttons. And it finished it, and that was
again less than 2 minutes. It was actually quite fast. Let's go ahead and see what it did.
Now, already this is looking better. It's It's plain, but that's okay. First off, I need
to add the styles. This I I just couldn't get it to work, but that's all right. We will
get it there I feel eventually. Let's go ahead and set that up. But now, since we are
using components and variants, I could easily go in and change my components. And I can
start to have fun with it. Same thing with my buttons as well. Let's go and put a solid
color. You see what we're able to do with this. First off, let me open up my layers. And
we are using auto layout. Everything looks clean inside of the structure, so this is
already looking really good. Let's go ahead and do just one more to give a good example of
how this could really start to speed things up. And we're going to create one more
section. And this one is going to be what we do, and it's going to be using the cards. I
want to show using the cards from the components. And again, that took just a little over
2 minutes. And just for time reference, when I asked it to create the entire layout, one
of my sessions, it took over 25 minutes to create that layout and ate up a bunch of my
tokens. But take a look here. I could see it is using my variables inside of my design
system. Let's see what we got. Okay, very generic again. I can see some clipping going on
with the box shadow. Of course, it's not going to be perfect. I'm still exploring, but I
at least could go in and I could start to change this up a bit. Let's go ahead and change
both of those. You know, I could go in here and let's undo this clip, and I would go
through, and this is just to give a good start. Now, the way that I am seeing this is like
a junior designer coming in and setting things up. A way to go in and start to create a
system. Going in and starting to create the components and building out the full system
library. And in fact, for my learning edification process, I am actually going to use this
on a live project. I'm not going to have Claude design it for me. My clients hired me to
come in and design and use my expertise. But to do some of this tedious, you know, the the
stuff that takes time in the design process like creating all the components, this is
where I'm going to have Claude come in and start to do some stuff. Start to give me a good
start. And then we're going to come back into the design, and this is where I let my
design skills and my expertise start to kick in. Like I might not want this on the left. I
might want to have all of this on the left and start to align things to the left. And I'm
going to change the backgrounds, and I'm going to come over here, put in a new fill. Let's
go ahead and put in an image here. And this is where I'll use a filler image. I could go
over to Unsplash and put in, let's see, something with it. Yeah, let's do an ice bath.
We'll do something there. I probably would rather use something with the sauna, but this
could be Ooh, this Oh, okay. It's a plus. I'm going to definitely want to get a license
for that. But you can see how quickly we could get started. Now, for this as well, I would
go in and I would just update my components, and I would have it create different color
variations as well using the variables inside of the design system I created with our
color palette, and it could do it like in minutes, really quick. While I'm working on the
design, it could be doing stuff. And this is a great way to get started with Claude code
inside of Figma, but I would love to hear what your thoughts are. Can you see yourself
using this? Will it help you out? I feel like we're just scratching the surface here, and
everything is still very, very new. There is a lot to learn. I'm going to be deep in this
journey cuz I really want to figure out how we could use these new AI tools with real
client work and real workflows with the real tools that we use. Not the AI hype stuff, but
real life stuff. So, if you want to continue learning, follow along on this journey,
trying to figure this whole thing out, then definitely do that good YouTube stuff. You
know the deal. Like and subscribe. I really appreciate it. And if you do have any
questions, definitely drop those inside of the comments. Thank you for watching. I'll see
you in the next one.
