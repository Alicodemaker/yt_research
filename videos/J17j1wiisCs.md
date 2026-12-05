---
title: "Claude Code Built My Entire iOS App Company (Code to App Store)"
link: https://www.youtube.com/watch?v=J17j1wiisCs
status: Filed
note: "Guide: 10-ship-deploy — Claude in Chrome doing the ops"
added: 2026-11-24
---

I'm about to launch an entire iOS mobile
app company and it's all built with just
claude code. This is not just the
product but all the marketing materials
along with even submitting the mobile
app in App Store Connect to get it live
on the app store. This is my setup. This
workflow comes together with just cloud
code in the desktop app and then you
give it the right permissions to your
computer uh and then you use the cloud
uh extension as well to get control of
the browser. With those two parts,
there's nothing stopping it from doing
pretty much anything you want. It's not
only built my mobile app, giving me full
visibility inside of the uh iPad and
iPhone um simulators that you see on the
right hand side. Uh it can also use the
browser in this workflow to then uh open
up the different services. You know, it
would need me to sign in to those
services that it requires. Cloud code
has set up payments with revenue cat. Um
it's got railway to deploy and set up
the backend side and then we use resend
for uh you know automated OTP emails the
app store connect included that's an
important part to actually actually
submit the app and but it will fill out
and do the work for you it would fill
out the entire sort of listing details
which you know takes hours to do
normally if you were to do this manually
it does that all for you right and not
only that I've gotten claude code to
build out my landing page um using the
lead pages MCP. Lead pages is a company
that I work at where we focus on
building high converting landing pages
and it uses the claude model with its
own native agent which you can continue
to work right from the builder itself or
you can use the lead pages MCP and work
directly from your claude chat. Now, the
other layer of this is, you know, for
the creative outputs that you see over
here, these beautiful screenshots. And
you may have noticed on the top left
there's this UCG style ad that I have
right over here. Those uh assets are
created with the Higsfield MCP.
Higsfield is a phenomenal uh AI content
uh creation platform. It's got all the
models you can think of built into one
place and then it comes together in
brilliant workflows, right? You can
there's nothing stopping you from doing
anything that you want. You can build
storyboards. From storyboards, you can
build complete video formats. Um and
then you have this new feature that they
rolled out called supercomput which is
essentially the super uh agent that will
essentially create any asset that you
want. Uh I started with this single
prompt that you see over here. Gen
generate an app UCG style promo video
for brain fam um of a mom talking about
how smart her kids are becoming etc etc.
One prompt gave me this incredible ad
with a voice over.
>> My kids used to just doom scroll on
their tablets. Now we play BrainFam.
It's an AI quiz app that makes a fresh
quiz for whoever's playing any topic. My
seven-year-old's obsessed with Space
Facts now. And honestly, I'm actually
talking to my kids again instead of
everyone staring at screens. We learn
together and we level up as a family.
>> You know, this is just one prompt. I
know I can tighten up that video, make
it better, but as a first pass, that
that video is incredible, right? And I
think from there, I'll just kind of
tighten up the script and then possibly
even do some iterations on the avatar
that you see over there. But overall,
like, you know, as a single prompt, it's
like I'm blown away. Uh, and then in the
Claude code or Claude desktop app, the
the advantage with the desktop app, a
couple advantages like I've used all the
different workflows you can think of.
I've tried an IDE. I've tried cursor.
I've tried um you know just running the
native Mac OS terminal. All these
workflows are okay. You just get to have
cloud code in the terminal. But the cool
thing about the cloud desktop app since
their recent revamp is that you can run
multiple sessions. You know, previously
it wouldn't reliably have two sessions
running at the same time. If I switch
between different sessions and have one
session running a prompt, I would find
sometimes it would stall, right? But now
I can literally submit a prompt to this
session which is a completely different
project. Uh again that's the power is
that if I was running a native Mac OS
terminal like to set each terminal to
different projects um is a bit uh
tedious. I found with cloud code desktop
app I just start a new session. I pick
the project I want to work on by just
picking the folder. I ask it to to run
the the session and then we're off to
the races and you start uh telling
Claude what to do next. So that's one
advantage running multiple sessions at
the same time. Uh it's got recently a
bunch of tools embedded. We now also
have a terminal inside of cloud uh
desktop app. So you can have as many
terminals as you like. And it's got all
these other tools like background task
planning. Um preview, I'm not sure what
diff does. I have to find out. Uh and
then files too like you can actually
like explore the entire sort of uh quad
uh file, the setup file that we're
running in the project. So yeah, this
just like it's incredible. Now, let's
deep dive into how this workflow came
together. So I'll go historically of how
I've actually built this workflow to
give you context and then we'll go into
the details of, you know, how I was able
to, for example, generate the
screenshots, how I was able to generate
this beautiful landing page and these
assets that look really brand consistent
um and essentially ready to to to be
delivered into the app store and start
uh a company and start marketing, right?
So, I literally just have to press add
for review and I think we're off to the
races. It's going to be published in the
app store. Um, so yeah, looks like I've
got a draft submission. And you know,
for the most part, I've been really
quite hands-off in this process, right?
I've uh only had to sort of check in
with the agent or whe sometimes would
have a question that would definitely
require my input. Uh, which, you know,
could have been more sort of sensitive
information like legals, that sort of
thing. Um but look, I've submitted the
app and hopefully we'll see it in the
app store very soon. But let's deep dive
now. So starting with historic context.
Um when I started building this app,
essentially this this is a um mobile app
in iOS for families. It's a um sort of a
trivia or AI generative quiz app that
essentially personalizes quizzes for
each member of the family to help the
family grow together and learn together.
That's sort of the premise. Um, and
actually came we uncovered this problem
with a specific issue that my wife had
with with our kids. When they're going
for a walk, they would come up with
interesting topics to talk about and
they would almost quiz each other on
those topics. Um, and sometimes they
would run out of ideas, right? So,
typically it's it's along the lines of
general knowledge, uh, for example,
capital cities, things like that. And
they our kids enjoy um those type of
kind of activities. uh and I thought you
know what if we were able to create an
app uh along along this idea and so I
started sort of brainstorming with her
and we came up with this app idea and so
the first instinct I had is okay what if
we can vibe code this app so I looked up
online come come across various vibe
coding platforms that we can use to get
get this started uh and there was a
particular platform I don't want to name
them because in hindsight I found that
working directly with cloud code is way
better than using any vibe coding
platform But what I would do want to say
is that this particular vibe coding
tool, right, for whatever reason, I
don't want to name them right now. If I
end up being uh okay with naming them,
I'll probably drop a link soon. But one
advantage I had with this tool is that
you can essentially install the app on
your phone. Uh you know, this vibe
coding tool and start prompting in your
phone and building and visualizing the
mobile app on your phone, right? And I
got to about 90% of this app. So this is
the app that you see over here. It's you
know just a as mentioned you just you
know start a quiz. You pick your family
members. You you pick a topic and then
you start the quiz essentially. I've
already got a quiz going on over here.
Uh I can go into voice mode. So I can
essentially go into a quiz where it's
hands-free and an AI agent narrates the
questions. Um so let's go ahead and give
you a preview of that.
Which bird is known for its ability to
fly the highest altitudes? Your options
are A. Bald eagle, B. Rupel's Griffin
vulture, C. Andian Condor, D. Paragan
Falcon.
You can answer now.
Sorry, that's not right. The correct
answer is Rupel's Griffin Vulture.
>> So, that's how the app comes together.
This is quiz trivia time for the family.
Uh, and it's personalized to every age.
uh you know depending on your age
there'll be more complex questions and
as you progress the app learns about
your strengths and weaknesses and it
gets smarter about picking curated
questions based on the player. I was
able to get 90% with this vibe coding
tool and it was able to generate largely
sort of the front-end experience, you
know, the creating of the family
members, the the progress tracking, the
point scoring, the um you know, all the
different APIs I'm using to generate the
voice. I use 11 Labs, use OpenAI, for
example, to generate the questions. All
those things were able to come together
in this experience quite easily. But
what it struggled with is to do the
backend side, account creation, email
creation, payments. Uh, and the promise
of this violin tool is that it could
cover all those things. But, you know, I
kept prompting it, trying different
approaches, and it kept messing up the
backend side. It just wouldn't get it.
And I was prompting for weeks before I
tapped out and I I told the support team
that, look, it's just not working out
for me. I need to download the code. And
they have a slightly high paid service.
um I think it's like $50 if you want to
upgrade to I think it's either pro or
business um tier that allows you then to
download the code. So I I opted for
that. Downloaded the code, put it in a
local folder, set up my cloud code just
by going to claude code, starting a new
session, uh picking the folder.
Essentially, I just dumped it in a
folder called brainfam. It's this folder
that you see right over here. And then
asking Claude, giving it full context
like, hey, I used this um vibe coding
tool to build this app so far. um you
know it's probably got some you know I
guess some unique native services that
it was running. I want to um you know
decouple all of those and run a local or
cloud service that you recommend that
allows me to you know make this app uh
become fully functional. Um, oh, one
other thing that I did is before I even
migrated with the agent in the vi coding
tool, I asked that agent to create an MD
file that would essentially tell the the
the my cloud code agent when I brought
it locally about the full context of how
that vibe coding platform creates this
developer environment, right? So
essentially like all of the uh I guess
you know the the the secrets behind the
scenes like what what is you know how
does this vibe coding tool set up the
entire backend infrastructure to deliver
people's applications and build it cuz
they have lots of unique workflows and
and frameworks that they've built their
whole platform on so people can launch
their app publicly into the app store.
There was another unique thing about
this platform by the way is that you can
publish it directly to the app store
just by a single button. So those things
were pretty cool. Um but like I said the
back end wasn't working. So I asked the
agent in the vi coding tool to create an
MD file to give full context of how uh
the develop environment in this platform
works. And then when I brought it into
cloud code cloud code started going
through the learning curve of
understanding uh how this app came
together originally from that vibe
coding tool and then started to
recommend and build out uh the backend
services. Right? So that was step number
one is bringing it locally and it
recommended a couple of things. We
already had revenue cat. Revenue cat is
built into the vibe coding tool that I
was using earlier. Um but uh you know
essentially it had to rewire a couple of
things to make it fully functional. And
so what I had to do was what what
essentially Claude recommended me to do
in this chat at some point was set up
the cloud extension in the Chrome
browser and then start signing into
these services. So, I signed into
Revenue Cat and it built out all the
different payment plans and options. Um,
then it asked me to sign up to my
NameCheep listing to set up all the
different records so that we can start
delivering uh emails. Uh, and to deliver
the emails, we used resend. So, Claude
did all of this for me. Like, if you've
ever worked with like sort of domains
and setting up uh, you know, the various
records to deliver emails through
another third party, like it's a bit of
manual work, right? right? You have to
input all these numbers and documents
and or text records, etc. Didn't have to
do any of that. Just got cloud code on
the browser and it started running it,
you know, by just asking it to do so in
the code session. Um, and then I think
one of the first things actually did was
set up the back end and we did this
through Railway. And so with the Railway
account created through the browser
extension, Claude was able to set up
everything he needed. uh at one point
just needed me to create a token and uh
essentially paste the API key into cloud
code so you can run those various and
connect those various services and it
did that. So that was the only manual
step I had to do. Uh, and then finally,
uh, I needed to sign in to my Apple
Store Connect, which I already had an
account previously. Um, and so I just
opened that, signed into it, and then
left it open as you can see over here.
And it started to go ahead and fill in
the all the different information that I
required like the promotional text,
descriptions, keywords, etc. And
whenever it needed a human in the loop,
whether it was something some to do with
legals or tax, um, you know, it
essentially asked me, hey, look, these
are certain things that I just can't do
without uh your input or your help. Um,
and so it walked me through that and
like again the cognitive overload of
trying to figure those things out. I
didn't have to do that because Claude
would just tell me do this, click here,
get to this part and submit this
document and, you know, essentially just
follow those steps and it was pretty
much good to go. So that was sort of
the, you know, building the app process
and the uh, the publishing process. Um,
and so once we, you know, got most of
the publishing stuff out of the way, I
also wanted to create marketing
materials. And I thought, look, it's
doing a fantastic job of designing the
app with my instructions. Can we
instruct it to generate beautiful iOS
app uh previews, right? And it did,
right? These are pretty decent. Like,
sure, if you know, I'm a designer, I can
see lots of issues with this, like, you
know, I'd love to have more padding at
the top, more space, centralize this
text in this in this available space
over here. There's too much white space.
You know, those are just like nuances
that we could fix, but for a fully
automated
graphic asset, this is just incredible,
right? Like, it's just mind-blowing that
you can do this now. Um, and so, how do
I do this? I have a account with
Higsfield AI. I purchased it during
their deal during Black Friday. I've got
like the uh I think it's the ultimate
account. It's g me plenty of credits.
They recently launched something called
supercomputer which I'll get into in a
moment but they've got tons of cool
generative AI tools. If I go to
Higsville AI the main page you'll see
over here that you know essentially you
can do image video audio you've got a
MCP as well and that's what I did is I
plugged in the MCP into cloud code so
you got it's got access to these
services went through the steps the
steps are all outlined very clearly over
here and once the Higsfield MCP was
plugged in I said hey generate some
beautiful screenshots. So there's a
combination of things happening here. It
used raw HTML which is much better. Like
you don't want to do complete, you know,
image gen like generative AI images for
your uh store images because text
usually isn't the best still with
generative AI. Uh even with like GPT's
latest 5.1 model, you get amazing text,
but still it's unpredictable. You might
get misspellings. uh you know it doesn't
necessarily hold the font categories
together like you know it could you know
just interpret fonts its own way. Um
it's good for like little fun
infographics and things like that you
don't really um you're not too worried
about but this is an app store listing
you need people to be able to read the
content properly. um it's not like a
social media post which is very
temporary right and so that for that
reason you know discussing with Claude
uh and this is something I've been
familiar with is you know Claude does
incredibly well with HTML designs uh
with his landing pages uh I've done in
this channel previously working with
Claude to generate carousel posts all
that comes on the back of HTML based
layouts so the first step was I asked
Claude okay how are you gonna design
these screenshots it said it needed
permissions to simulator right So it
offered the permissions right in the
chat and then I would just click allow.
Um and then once it's got access to
those services or my computer I think
also needed um access to folder being
able to modify and delete files in a
folder. I gave access to those things
too and so that sort of like limited
access to those aspects within my Mac
OS. Uh, and then what it started doing,
it was incredible just watching it go
through the app itself autonomously and
take screenshots and video recordings,
which it did. And then it took all those
screenshots and video recordings and it
dumped it right in a desktop folder. If
I can show you that uh right over here.
So, I didn't do any of this stuff. It
created all this that you see in here um
with screenshots
and HTML files um and then using those
HTML files to snapshot and generate
these these final uh assets. Claude did
that all by itself fully autonomously.
And so it started dumping these
screenshots in this folder. So you can
see some of these raw screenshots. This
is what they look like. Um this is an
example. And along with those
screenshots, it used the Higsville MCP
to generate images as well. Images like
this one over here of this family using
the phone on the dinner table or this
family using the phone in in the couch.
And you can see like the daughter sort
of thinking possibly trying to answer a
question. Um, so it could generate these
images for you through the Higsville MCP
save it locally. Um, and then it starts
to combine those assets together. So
HTML for the layout uh pops the
screenshot on that layout, right? And
then pops those generated assets. Uh
this includes the background as well.
You can see these backgrounds. It
actually generated itself as different
experiments and examples. You can see
here's another one. And we sort of
iterated together. Like if I didn't like
something, I would tell it and tell it
what I didn't like and it would generate
another version with Higsfield. Uh and
in fact, if I go to Higsfield, if I go
to images, you'll see. So there you go.
in assets. You can see all these
backgrounds H it generated through the
literally through the claude code chart.
Um so generated through the Higsville
MCP saved it locally in this folder. Now
we got screenshots, we got backgrounds
and images, generated images or stock
and we got the HTML layouts. Uh the HTML
layout is what puts it all together. And
here's an example of an HTML layout. If
I drag this into a browser, this is what
it sort of looks like. more or less if I
can like
command zoom you can see this is the
layout so as you can see all those
pieces are there it's HTML um you know
selectable text screenshot in the middle
background in the background and then
you know probably using all various
types of properties uh to generate the
shadow through you know so sort of like
uh based on code right so a combination
of this gives you much more higher
fidelity uh assets as you can see
because the text is real text through
HTML And then you're also using uh
actual you know screenshots combined
with you know sort of the parts that
gener generative AI is really good at is
stock photography backgrounds and
effects and that sort of thing.
U so yeah that was the screenshots very
interestingly as it was trying to go
through my listing and publishing and
uploading these assets it then at one
point flagged that hey we need iPad
assets cuz your your app is actually
iPad enabled. Um, and I said, "Okay,
well, they'll go ahead and do that." And
automatically it pulled up for me an
iPad simulator, then started generating
the screenshots and uploading them for
me autonomously, and I just watched it
do all of that, right? Um, no input for
me. By that time, it had all the
permissions it needed to just go ahead
and get that done. Um, yeah. And then so
after that uh one of the things I like
to do is once the mobile app was had
come together uh I I kind of did this a
little bit before is you know as I'm
working with the agent building the
mobile app it's learning about obviously
you're asking it to build what you want
and so through that process naturally
the agent is getting smarter about what
the mobile app is right and who it's
targeting and who you're designing it
for because you're having that sort of
organically through conversation. What's
really good is make sure you create an
MD file which is sort of business
context about what this market is. Uh
and you can just work with an LLM. Um
you know whether it's I mean you
technically you've got your LLM in cloud
code so you can ask it there or you can
go to a different browser and ask any
LLM of choice to essentially give you a
breakdown of the industry you know what
are you trying to do with this with this
mobile app that you uh you're you're
you're building what problem you're
trying to solve. So I did this whole
sort of business context breakdown and I
I I uh did it directly inside of cloud
code actually and then I asked you to
create an MD file to so that the agent
is aware whenever it needs to get
business context to make better choices
about the UX about um some of these
descriptions and promotional text
generated it'll always refer to that so
that it sort of reminds itself what the
business is all about right um and on
top of that because we had that business
context I then asked it to generate a
HTML brand guideline which I'll show you
right over here. So this is a very
critical asset is that once you get
ahead and you start you're starting to
build out your mobile app it's coming
come to 90% um you know you've it's got
good business context ask it to generate
a an HTML brand guideline which is a
lightweight code file that you see over
here that covers broadly what the what
the product is all about the company is
all about. So you can see over here we
have an about section, who's it for, the
market, the problem, why families love
it, why it matters at a glance. So tax
st tax everything you need to know. Then
the logo, you know, the key mark of the
the app itself or the company itself.
This is our uh app icon with the
different lockups. And then we go into
color. Uh the purpose of the colors, uh
what's the primary color? We have a
lavender gradient, orange for more like
primary CTAs, that sort of thing. And
then some of the core colors, the
semantic colors for like success,
warning, errors. Um, and then we have
some of the uh quiz colors that we're
generating through the those emoji call
outs that you see over here. We use
emojis to give the uh category meaning
and then from that we derive color
background colors off that. Uh, and then
we have the typography, the cards, the
button styles. You can see from the UI,
these are the the voice mode buttons
that we have in the app itself. the
settings uh setting buttons, the
progress uh experiences in the app, the
question and answer experience in the
app, uh the quiz uh character styles,
the the family uh avatars, leveling up,
generating or category loading
experience. So all these things I
essentially as cuz like remember cloud
code has got the whole codebase of the
mobile app. It's ready and primed to
build this asset very efficiently. And
you can see all these things are
familiar experiences in the mobile app
itself that I have right over here. It's
built it into this one HTML file with
all of the context of how those design
elements are used and the voice and tone
of the brand itself. And then now once
you have this file, what I did is I
asked it to publish it into Lead Pages
uh through the MCP. Right? Again, Lead
Pages is uh this landing page platform
that I a company I work at which has an
incredible MCP integration which you can
use through any LLM to publish and and
uh generate pages, right? Um and you
it's got a native Cloud Code agent as
well with you know it's all of its
custom kind of modeling to build
incredible high converting pages, right?
So here's the agent. Um, so what I do is
I ask cloud code to then take that first
build HTML file, publish it on on lead
pages. This is now published. I then
take the URL. I go to leadpages.com
and I can generate anything I want. I'll
just essentially plug in that HTML brand
guideline first and I'll say brand
guideline and I'll be like
generate a blog or like any page that I
want any website like I can just ask it
to do it or any landing page campaign
sales page webinar anything I need I
just plug in this HTML file and then ask
it to build it and it will do an
incredible job of building it and an
example of that is look at this this is
one of the pages I generated earlier
Um, incredible, right? So, fully on
brand. Um, could do a couple of tweaks,
but it's pretty much there. Another
version of this page I generated is is
where? Let me find it. Here's another
version of that. So, again,
look at this animated carousel of the
app itself
and an early access form. So, yeah. So,
that's the potential of this workflow is
that if you build that lightweight code
file, uh, it's stored in the codebase.
So at any point the agent is aware to be
able to pull the HTML file so I can
build assets um like these screenshots
like these landing pages right uh and
then use the various services to
generate it. So, Hakesville MCP generate
some assets. Um, you know, Lead Pages
MCP to generate these pages. And
likewise, at some point it was going
through the the requirements of
publishing this app. Um, and one of the
things it realiz is that okay, it needs
a support URL. It needs the marketing
URL. It also needed URLs for privacy
policy and terms, right? And I just
asked Claude to build all those. You can
see right over here. Here's the pages it
created. Privacy policy, terms of use,
support, all those things. it it
generated and it submitted through
the lead pages MCP as a live page. So
now I've got these pages live and ready.
Privacy policy um terms of use. It's
like all good to go. I don't have to
look at these things. Um you know, I'm
going to trust that it all all it's all
legit and and it all makes sense. But
look, it's so intelligent that it can do
all of this. I'm pretty sure it did a
fantastic job with those parts as well.
It's just like a incredible employee. If
an employee did, you know, the privacy
policy for you or terms of use, you
wouldn't go back through that and double
check it. You'd sort of trust the
employee to do its work. I just, you
know, cloud code is just a even more
intelligent version of that. Right? So
that is the workflow. That's how this
whole workflow came together. And um I'm
really excited to just progress in this
workflow. Next steps for me is to um
really set an agentic system that would
essentially allow me to you know connect
meta uh into cloud code, connect various
analytic tools um and then use all these
services into one cloud code session
where I can essentially just build out
marketing campaigns, submit organic
content, carousels, um you know UCG
content into Instagram, Tik Tok talk and
just do this autonomously from one chat
and then just get people to sign up to
the app and pay for the application. Uh,
you know, the app is a simple business
model. Um, you know, you get 10 free
quizzes once you hit the limit. You got
to upgrade to premium and we've got 42
to49 plans. We might change the pricing.
Maybe it's a bit too expensive for what
it is. Um, but you know, I think
families will have a great time having
personalized quizzes and learning during
that process and having fun. Uh, we
certainly love it. We enjoyed this app
on road trips and things like that. So,
it was a pain we were solving for
ourselves and I think a lot of families
will appreciate that too. So, this is
it. Hope you enjoyed this video. This is
my workflow. It's just, you know, no
structure here. It was just literally a
stream of consciousness. I just wanted
to show you what I've got going on and
hopefully you learned a thing or two in
this process. Um, and I hopefully I want
to teach more of this, right? I want to
be uh creating more content around how
I'm using Cloud Code to take to create
uh mobile app companies. um how I'm
using it in my full-time job, how I'm
using it across various uh experiments.
Of course, you've been following this
channel, I've been essentially becoming,
you know, all in claude code vibe
coding. If you are interested in having
more kind of structured learning around
building with AI, go ahead and sign up
to granular link is going to be in the
description. It's my way of being able
to run workshops with people who are
passionate or curious about building
with AI and having more of a structured
learning process so that they can take
all of this and apply it uh in their
workflow, right? And so go ahead and
check that out. I ran a workshop
recently with a small group of people.
They loved it and I want to keep running
these type of workshops of people that
are truly looking to fasttrack their
learning. Of course, what you see here
is fantastic for you to potentially get
started and experiment. Uh and it's very
high level of how this workflow comes
together. and you've got all the sort of
bare bones to get started with what you
learned in this video. But in the
workshop, I think what's valuable about
it is you have lots of brains coming
together. Uh you know, we get you
started through sort of, you know, these
different uh activities and and
milestones and steps that we go through
and you know, it just keeps everyone
accountable in the workshop. We're all
doing it together. And you've got myself
to answer any questions. You have Q&A at
the end. uh and then you know we
essentially get you grouped into a
community where we can keep learning and
progressing together. That's the idea of
it. I've always wanted to get into the
space to to build a community around
what I'm passionate about and so this is
my opportunity for that and it's uh
hopefully an opportunity for everyone
who's interested to learn. So check out
the link in the description, sign up.
I'd love to see you there in the next
workshop that I run. I don't I don't do
it very often. Typically it's on the
weekend or in the middle of the week uh
evening. So, I live in the UK and
wherever you're based, I try to make it
accessible to as many people around the
globe as possible. So, I typically do it
at evening UK, which means in the US
sometimes it's in the morning time. Um,
so yeah, check it out and hopefully I
see you there. Other than that, I'll see
you in a future video. And of course,
never stop
