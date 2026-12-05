---
title: "I Built a Real App With AI (Figma → Claude → GitHub → Vercel → Supabase) — Here’s the Exact Workflow"
link: https://www.youtube.com/watch?v=7glg_RZuIFY
status: Filed
note: ""
added: 2026-11-24
---

Every year, I throw an immersive murder mystery party for me and a group of my best
friends. And every year, it gets more elaborate. This year, I'm not going to do a normal
murder mystery. I'm building my own version of the Netflix show, The Mole, but as a real
interactive game that my friends can play from their phones. Players are going to take
quizzes, throw accusations, survive eliminations, and try to figure out who's secretly
working against them. And on my side, as the host, I'm going to need a dashboard to manage
the rounds, track the players, reveal the clues, and keep the whole game moving. So, in
this video, I'm going to show you how I take that idea from concept to working product
using Figma for the design, Claude to help turn the design into code, GitHub and Vercel to
get it online, and Superbase to power the game data behind the scenes. It's not just
another AI made me a UI. This is the full loop: design, build, deploy, test, refine. And
you don't have to use it to build a murder mystery game. This is the workflow that you can
use to build [music] any digital product of your dreams. All right, let's talk about step
one in the process and the first tool in the stack, and that is a custom design software.
For me, I'm using Figma. I'm going to start in Figma not because every pixel has to be
perfect, because I still want to think like a designer. Before I generate code, I want to
understand the user flow. For this murder mystery game, I'm thinking through the main
screens: landing or join screens, player dashboard, the quiz screen, clue screens. This is
where Figma is still incredibly useful. I can quickly explore mood, hierarchy, layout,
interaction before committing to build. I want to pause really quickly and say thank you
to the sponsor of this video, and that is Mobbin. If you're a product designer or web
designer, Mobbin is the best place to go for inspiration and real-world solutions. So,
whether it's an onboarding flow, profile editing, checkout flows, you name it, you can
search through tons of patterns, dig into full flows, and pull the examples from those top
products to use them as references in your own work so you don't have to reinvent the
wheel. And something new, Mobbin has just launched their MCP, which makes it easier to
bring Mobbin into your AI workflow. So, now you can discover those patterns and reference
those examples faster while you're brainstorming or building. Subscribers of this channel
get 20% off an annual plan. That link is down in the description. So, thanks again to
Mobbin for supporting the channel and powering the design community. This was my initial
inspiration. This is the actual quiz screen from the Netflix show. And this is really the
concept. I need users to be able to come in and select certain answers for the question
that I'm asking. And it could be any type of question, not just who is the mole, but it
needs to be what color shirt is the mole wearing? How long did the mole spend in the
kitchen versus the living room? Was the mole helpful or not helpful? Lots of different
questions. So, right there, from a again, a PRD or product perspective, not only a quiz
screen, but how do I as the host load those things up? And so, this is the beginning to
thinking about the experience itself. Next, I look for a little bit of visual inspiration,
and this is tiny, but because my murder mystery party is more spy-themed, I really liked
this vibe. I like the CRT monitor, the green, you know, repeating lines, the fingerprint.
I love everything about this. And so, I brought this into Figma and used it as inspiration
and started designing kind of my core screen, and that's the quiz screen. So, this core
screen here really represents the majority of time that people are going to be spending on
it, right? So, I got to make this right. And in doing so, I'm exploring out the visual
design, layout, structure, and everything here. You might be asking yourself, why don't
you just have AI design this thing for you? Because I could technically do that, but I
still want to maintain control. I want to use my creativity and my skill set to set the
course, to set the trajectory for how this entire project is going to go. Not only that,
but for every 10 minutes you spend in sweat equity as a designer, you might save yourself
up to 10,000 tokens inside of a tool like Claude Code or Replit or whatever you're using
to build. And so, yes, this is a personal project and I don't want to spend a lot of
money, but the truth here is that you don't need to spend a lot of money. You can save
yourself in all that credit usage, that token usage by just doing what you already do
well, which is the design aspect of it. And it's just going to be a better experience all
around. Now, from this, I started thinking, "Okay, I'd really like to prototype this
before I even get it into code." Again, to save me time. I don't want to vibe around in
code, I want to do just a little bit more work. What would progression look like? What
What does all of this look like? So, instead of going out to code, I kind of went halfway
to code and I brought this into a Figma make file. I pulled the actual artboard, the
frame, and said, "Remake this." And I gave it a little bit of that PRD. And now I'm able
to select one of my answers for the question and progress to the next question. We see
progression happening there. It's all kind of working. This is a low-code implementation,
really for my own validation than anything else. I like the way this is looking and it's
making me think of all of those other states, the host side of things, the guest side of
things. So, this brings me back into Figma where I start building out and designing lots
of different other elements. Maybe this is what the briefing screen will look like. Or
when the mole is exposed, what will it look like? Or how about the host side of things? I
start building out a bit of a component library, like small amounts of assets that I can
use and reuse to keep things really consistent. So, this might be a card for one of the
mission briefings. If I click into that briefing, I'm able to update that information. I
need to be able to track my players, eliminate those players, add or remove new players.
Again, so much of the design experience is really product driven. If one of my guests
cancels, can't come to the party, I'm not about to go back into Claude code and say remove
this user. Instead, I want to have full host management, and I'm already thinking of that.
This gets me a really long way, saves me tons of time, tons of tokens inside of Claude.
And again, I cannot express this enough, this is where Figma is still incredibly useful. I
explore mood, hierarchy, layout, interaction ideas before committing to building. And for
a game like this, vibe really matters. just feel like a SaaS dashboard with a spooky
color, it needs to feel mysterious, cinematic, fun. And this is the balance of design work
and production. AI can help generate options, but I still need to decide what the
experience should feel like. Once I have the core screens and the direction built out in
Figma, this is where step two comes into play, choosing your AI development platform.
Could be Cursor, could be Replit, but for me, Claude code works extremely well, especially
in this context. We're building out a web application, something that's going to live in
the browser. Claude's fantastic at that, and I find it exceptionally easy to use. And
what's good about this is instead of trying to describe everything from scratch, I
actually get to use the design as context, and let me tell you, in AI development, context
is everything. Claude can then help you translate what you've designed into those front-
end components, into those layouts, into those styling decisions, and the interactive
logic. This is really the first big unlock. I'm not asking AI to invent the entire product
in a vacuum, I'm giving it design direction. I'm the creative director, I'm the art
director, I'm the product lead, and it is my developer. And as any good developer should,
it's going to ask me questions, help me along, make sure that its work aligns with my
vision. Now, if you're terrified of this process, let's just show really quickly, there's
a lot of ways you could run Claude. You could open up your terminal, make sure you have
Claude and everything connected, and then just launch Claude right here in the terminal.
Trust this folder, boom, you're inside the Claude CLI, the command line interface. And
this is a great way to work. If this intimidates you, that's okay. You could always move
over to Claude code in the browser or the desktop version. Now, I use the desktop or the
cloud or desktop version for my build out here, and it worked seamlessly. It worked
perfect. And again, all you really have to do before you start is go down to the plus,
make sure you check the connectors, and you have the things that are already in mind that
need to be connected. You can see I have my Figma connector already set in place, my
Superbase connector already set in place, a bunch of others. You can manage them and
browse more. But this is it. This is time to move into step three and actually start
building out the code. And all I did was give it a prompt. I said, "Hey, I'm running this
murder mystery, 10 to 12 people. Here's the requirements. I'm going to feed you a Figma
file. Start thinking, start assessing." And it did. It started by getting the lay of the
land. It It said, "Hey, we're going to build out a repo for you. It's empty. Let Let's go
ahead and do that." Figma MCP is connected, the player app quiz. And this is where it
started to push back a little bit and ask me some questions. There's really two apps
sharing one Superbase database. You have the player app where players are going to scan a
QR code and land on the domain to play, and then they're going to log in. There's wait
screens, answer questions, but there's also kind of this host app that's working, and
that's going to have to be in the same database schema. Imagine your developer going,
"Mhm, I hear your vision. This is kind of what we're going to have to do." That's what
Claude is doing for me right now. It's also telling me, "Hey, the database model is going
to be Postgres. It's going to look a little something like this." And then it asked me
some really good questions. These are questions I hadn't even thought about yet. I was
looking at my test screen going, "This makes perfect sense." But as a developer, Claude
code came back and said, "How are players scores is to be graded so you can see who did
the worst. Do you want those to be auto graded? How do players identify themselves at
login? A roster of names? What question formats? Multiple choice, true false? Where do you
want to host it? Vercel and Superbase, I said. So, boom, it locked in all of those
decisions and it starts to hump out all of its developer based decisions. It's using its
knowledge to facilitate my vision. It's identified those three surfaces, the play surface
for the players, the host surface, and maybe even an admin experience, and then starts to
build out a road map of what it's going to do. Then, I gave it the Figma link, it went and
grabbed it, and look, it immediately started identifying my Figma design, my design, and
saying, "I'm going to go to work on this. That's everything I need." The hacker spy theme
works, the matrix green, awesome. It's also very encouraging developers. >> [laughter] >>
It's being super kind to me. And then, it just went about building. Now, as it was
building out this initial version, it's it's dictating to me everything that it's doing.
And it's when it runs into issues, creates files, it's running into those things, and then
it gives me a bit of a PNG, like a preview of what it's going to be, and even that entry
screen or that portal screen. Everything's rendering perfectly, and it's telling me all of
the assets and everything that it's building. At this point, it's started to build, it's
showing me a preview, but where do I preview that? Now, this brings us to our next step,
which is actually dealing with the code. And like any good developer, Claude Code is not
responsible for storing the code. If you were working with an actual human developer,
they're going to not going to have that code running on their machine and only in their
machine. They're going to send that up to GitHub, and so that it can be accessed by other
people, we can create pull requests, we can open source it, the community can help build
this thing out, or you can keep it as a private repo. But, it's just about version control
and code management. We can roll all the issues back there if we need to, or unpack things
over in GitHub. And so, when I move from design into code or Claude code, it helped me set
up that GitHub repo, and sure enough, here it is. We built out that repo, made that
connection. You can see all of your scripts, all of your source files, your Superbase
connections, and any scripts that need to run in your backend are put here. All of your
files are here, and not only that, but it wrote this amazing readme file. This is what the
project is. Not only, but if somebody else wanted to use this repo to build their own,
here's how you're going to set it up. And even some instructions for how to run the night
using this application. So, it's kind of a mixture of seeing it as a game and how you
leverage this tool to run the game, as well as instructions on how to set up the actual
application. So, I could open source this to the world, and people could come in, clone
this repo, and all the scripts are set up to be run to their Superbase, to build out their
schema, to connect to Vercel. Everything's going to happen if they just follow the
instructions, and Claude code is going to update those instructions each time something
new is pushed. You'll notice here in Claude code down at the bottom, everything that
happens, every new change it creates a diff or documentation of how the code was
manipulated or changed. And you can actually open that up and see how the code was
written, and you can even create a new pull request right here. Create a pull request, a
draft PR, or manually create a PR. So, if you want to get into that pull request workflow,
you can do that right here inside of Claude code, not only in the desktop or in the
browser, but also using the CLI. Now, what also happens is like any good developer, when I
as the product lead are experiencing problems, I can speak that back to Claude code. For
example, in one instance of working here in Claude code, I have a Superbase connection or
connector that's set up. So, anytime that it needed to change the schema of the database
in Superbase, it would do that automatically for me. But if some reason for some reason my
Superbase connector was down, it wasn't working. It would just, for instance, offer me
some sort of script that I need to go run inside of Superbase that I could just copy, go
into the SQL editor, make that change and update, run it, it's confirmed, and everything
works. Now, again, I could ask my Claude code developer, "Well, can you fix my Superbase
connection?" And a lot of times it would, something was just off, it timed out, it turned
it back on. But, if you don't understand what it's giving you and how to fix something,
you can just ask it, "Okay, what do I do with this?" And like a friendly developer, it
helps you to do it. Now, that is working inside of Claude code, pushing everything up to a
GitHub repo, and what are we going to do with that GitHub repo? We're going to connect
that codebase to the actual hosting or deployment environment, and for us, that's Vercel.
Let's take a look at that right now. Next up, let's talk about Vercel, because this is
really your hosting environment or your deployment environment. You can kind of think of
it like hosting a website on GoDaddy back in the day. That's all it really is with a lot
more features, way more functionality, and just a better experience overall. And what's
really cool is every time I make a change inside of Claude, and it pushes those changes to
my repo, my repo is now connected to Vercel, so every time those changes happen here, it's
going to pull in that new code and create a new deployment. I'm inside of Vercel now, we
can go back to my account, you can see I have a couple of projects. I click on the mole
game, and you'll see my repository is indeed connected. And you can see the deployment,
I'm here on my overview here. This is the current deployment that we're on, these are the
domains that are connected, this is who it was created by, and this is the source of those
most recent changes. Now, what's great here is every time you push that new version by
just having Claude code do it for you, you can go to your deployments and see when those
deployments happen, right? When they took place, what happened inside of that deployment,
right? We can go check all the details there, the build logs, the deployment summary, all
of that. But on top of this, you get access to things like analytics or speed insights. If
you want to set up a firewall or a CDN, if you want to add a custom domain or
integrations, work with storage, or even use the agent directly inside of here, you can.
Now, we connect this GitHub repo to Vercel and deploy it, and again, it's one of my
favorite parts of the modern workflow because it gives you a live URL almost immediately.
And that kind of changes how you think. A local prototype is useful, but a deployed
prototype is something you can test on your phone, send it to a friend, run during an
actual game night, or share with your clients or stakeholders. Now, for a murder mystery
app, this matters, but also for any other product, it really matters. I want to know what
it feels like when someone joins from a phone. I want to see the layout, if it works in
the room, in the moment, and for that, I'll show you a quick demo about how everything is
working out. Over here, we have my host platform, and in two separate browsers, we have
our players platform. I'm going to sign in to my host platform here. Let's go really
quickly and check who the mole is. Amy P is the mole, and her login code is this. So, in
this browser, we're going to try to log in as Amy P, and in this browser, we're going to
try to log in as Aaron C. So, let's grab Aaron C's code. These codes will all be sent to
our actual players on the night. Now, it went immediately to revealing the mole. That's
not what we want. So, let's go into our host dashboard really quickly and reset
everything. And you can see in real time, it just reset everything. So, what we can do now
is, you can see, we are at the start of the game. Nothing has happened. I can launch the
briefing, and in real time, it's doing state control, and it's delivering that next round
to my clients, again, in real time. This is where they can read the briefing, see their
strategy and the tips they need to work on. But the moment they're done, I get to tell
everybody, "Hey, everybody go ahead and look at your terminals, your phones, and get ready
for the round one briefing." Boom, round one briefing comes out, and when they're done
with that, I can unlock the quiz, and now the quiz pops up. What's really cool here is
through Claude code, I was able to tell it, "Well, hey, some people are going to be normal
players, innocent, and one person's going to be the mole. The mole never has to take the
quiz. They're always going to make it to the end." And so, what should we show the mole in
that instance? Well, we should show them a list of instructions for the next round. In the
following round, here's what you're going to do. Everybody else is going to be busy taking
the quiz, trying to figure out if they know who the mole is, and the mole is just
preparing. When that's done, I could just close that up. That round is done, and we keep
moving on and on through the rounds of the game. Now, each of these rounds has their own
custom briefing. So, for instance, if I come in here to the briefing, I get to tell
people, "Hey, here's the description of the round, and here's some of those objectives."
So, again, this was our round one briefing. Let's just go here. You can see here I set it
at called it casing the joint for 50 bucks. Here's your description, here's your elements.
When I go into that briefing, you could find all those right here. There's your title,
there's your description, there is your objectives. Now that the admin panel is built, if
I want to bump this up to $55 and save the briefing, right? We save that, all the users
would have to do is refresh, and everything is updated there. So, this is a fantastic
experience that Vercel is helping me to deploy. If I find something wrong on any of these
different play structures or surfaces, the player surface, the host surface, connectivity,
I can go back to Vercel and see what's going on there. And if I can't figure it out in
Vercel, I go back to Claude code. And again, this is part of that iterative loop. Claude
code will help me diagnose what the issue is, fix the issue, push it to GitHub, GitHub to
Vercel, Vercel to the live deployment, and now we're back up and running. This is insane.
It Vercel turns the project from something on my machine into something that people
anywhere can actually use. And that feedback loop is massive. Now, throughout this video,
we've been talking a lot about the back end. Claude code helped us set up a Superbase
project, and it's serving as our database back end authentication. There's other options
besides Superbase. I just tend to like Superbase. It works for me, and I think it works
for a lot of projects. So, we needed that back end, and it helps the demo to get more
real. We're not just building out a UI anymore. We're building out a full functioning
product. So, a murder mystery game needs structured data, like, you know, what game exists
and who the players are, what clues have been revealed, what phase of the game you're in,
controlling all that, connecting it together. And so, Claude code helped us set up our
Superbase. When you log into Superbase, you can see I have a bunch of different projects
here. And if I open up my mole project, we get a preview. It says that everything's
running good. I don't have any errors in my post Gres, or real time, or storage. And we
get access to a lot of tools here. So, over on the side, you'll see we have access to our
overview, table editor, SQL. Let's go and actually check out our database. So, we click on
the database, and we get a visual representation of that database, the schema, all the
tables, and all the properties within those tables. So, for instance, the biggest one is
our players. Our players need an ID, a name, a code name, an avatar, if they're eliminated
or not, when they joined. And that players table in my database is connected to who the
mole is. It's also connected to, you know, the players' passwords, and their responses are
connected to them as players. Those responses are connected to not only the players, but
you can see here, to the questions that are provided, and to the quizzes in and of
themselves. And so, all of this structured logic and database was built by Claude. It
helped me to define all of this and push it up. And, when I had those little moments where
my Superbase connector wasn't working inside of Claude code, it gave me that script to
run. All I'd have to do is come over here to the SQL editor, and you could see a bunch of
those scripts that I ended up running. The timing of mission briefs or their status, being
able to delete players or clear answers. Those were things that sent me in here. I would
paste that inside, run it, and I would get the successful execution. Now again, anytime
your code changes, the SQL, the database structure, the code itself, it all gets pushed to
that repo, and from that repo back to Vercel, and from Vercel to that live deployment.
Claude can help us think through the schema. We can define those tables for games and
players and characters. And the key here, again, is that AI is not just generating the
interface anymore. It's helping us to reason through the data model. That's a much more
valuable use case, because when you're building [snorts] an actual product, the interface
is just one layer. The real experience depends on the structure that lives underneath that
layer. So, if the database is messy, the product is messy. And what we really care about
here is a functioning product. It's not just about a design. It's not about a prototype.
It's about a live production application using real data. We've talked a lot about the
tech stack in this process and how they all kind of stitch together, but I want to talk
about the process in general, specifically the testing loop process. Now that we have a
full app, can I successfully create a game? Can players successfully join? Do they get the
right character? Does the UI make sense on mobile? Does the deployed version work the same
way as the local version? So, for instance, I come back into my live deployment and I find
Aaron C over here and maybe he's been eliminated. Does it work when I actually eliminate
him? It does. It tells me he's been eliminated. But if I made a mistake and eliminated him
by accident, do I have a way to revive him? Thankfully, I do. I can come in here and
revive him, and it seems like everything is working. And this is where the workflow
becomes more iterative. I might find a confusing screen or user experience. I can go back
into Figma and fix that up and then push it to my developer Claude code and it pushes it
into development. I might just find some sort of broken logic. I go right back to Claude
code as my developer. I might find a database issue and either manually adjust it in
Superbase or have Claude do it for me or I might deploy a fix through GitHub or Vercel.
That's the loop. It's not linear. It is circular. At any point while I'm testing the live
app, I get to design, build, deploy, test, refine and the AI is present across the whole
thing. Not as one magic button. Get that whole Claude destroys this or Claude destroys
that or one shotting everything. This has taken me plenty of hours to build out, but AI
has been a collaborator with me at every stage of the process. So, here's the part that
nobody tells you, the honest truth. This workflow is amazing, but it's not effortless.
You're going to still hit errors. Your first database schema might be wrong. Your
environment variables might suck and break. Your Superbase policies might block the thing
that you're trying to do or your deployment itself might fail. And Claude might even
confidently make a change that creates a new bug. That is normal. The difference is that
now, instead of being stuck for 3 hours, you have a tool that can help you explain the
error, propose the fix, and keep you moving through the process. The skill is not avoiding
problems. That's all the noise online on Twitter and social media that we one shot
something or it's it took 5 minutes to make this thing. No, no, no. That's trying to avoid
problems altogether. The real skill is learning how to work through the problems faster.
That's what AI is actually changing. And that's where Figma still matters. It's something
I want to call out again because I think designers especially need to hear this. Figma
still matters. Even in an AI coding workflow, design tools are not irrelevant. A design
tool like Figma is where I can think visually, explore the experience, create the system,
and make judgment calls before everything becomes code. The difference is that Figma's no
longer the final stop before handoff. It becomes part of that larger loop, and design can
influence code more directly, code can inform design more quickly, and the distance
between idea, prototype, and working product gets shorter. That's a much more exciting
future for designers than just AI generate screens. So, ultimately, why does this matter?
Because the old workflow had a lot of friction. You'd design something, then you'd explain
it, then someone would build it, then you'd review it, and then things would get lost in
translation. Then you'd go back and forth for days or weeks. The new workflow compresses
that. A designer can now move much closer to the working product. You can test ideas
earlier, you can understand technical trade-offs sooner, you can prototype with real data,
you can deploy something people can actually use, and that changes the kind of designer
that you get to become. The most valuable designers are not going to be the ones who only
make static screens. They're going to be the ones that can shape systems, understand
workflows, communicate with AI, evaluate output, and guide a product from idea to reality.
Now, that's the shift. Now, quick caveat, some honest limits that we got to talk about.
This is not going to replace a senior engineer. It's not going to magically architect a
perfect production app. It will not always make the right database decisions, and
something's going to break in your code inevitably. And if you do not understand the
basics of what's happening, you can get yourself into a mess pretty quickly. But for
prototypes, experiments, internal tools, early product ideas, and learning how software
actually comes together, this workflow is bonkers. The point is not that AI does
everything for you. The point is that AI helps you stay in motion across parts of the
process that used to be locked behind separate roles, handoffs, or technical blockers. So,
where do you fit in? Where does this all fit in? For me, this is a new prototyping hack
and stack. If I have an idea for a product, a game, an app, a client concept, a new
feature, I don't want to stop at Figma mockups anymore. I want to see it working. I want
to test the flow. I want to understand the data. I want to deploy it. I want to learn from
the real thing. And that's what this workflow gives you. Figma helps me shape the
experience, Claude helps me build and reason through the system, GitHub keeps code
manageable, Vercel gets it online, gets it done, and Supabase gives it a real back end.
Together, they turn the design process into a product building process. That's the real
story, not AI made the design. AI helped me take an idea all the way from concept to
working product. If you've stuck around to the end, thank you so much for watching this
whole video, but I want to make sure you take away these three things if nothing else.
Number one, the future of AI design is not generating screens. It's building complete
workflows. [music] Number two, designers who understand product logic, data, deployments,
they're going to have a massive advantage in the industry. And number three, the magic is
not in any one single tool. It's the loop between them. Figma, Claude, GitHub, Vercel,
Supabase, it's all about going from idea to design, design to code, code to product, and
product back to iteration. That's the workflow I think every modern designer should be
paying attention to right now. want to go deeper into this kind of AI-assisted design and
development workflow, I cover a lot more of this inside of the free Design Champs
community, so make sure to sign up. And if you liked this video, make sure to leave a
thumbs up, subscribe to the channel, and ring the bell so you know when more videos like
this one come out. And with that being said, happy building.
