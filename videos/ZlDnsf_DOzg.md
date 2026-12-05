---
title: "Every Claude Code Concept Explained for Normal People"
link: https://www.youtube.com/watch?v=ZlDnsf_DOzg
status: Filed
note: "Guide: 01-setup-environment — best single reference for commands and settings"
added: 2026-11-24
---

You're probably staring at Claude Code
thinking, how is this supposed to make
my life easier? A black screen, a
blinking cursor, and terms like context
window, sub agents, MCP servers. None of
it feels like it's built for somebody
without a coding background. So, you
jump between random tutorials and
scattered docs, half understand one
concept and get stuck on the next, and
waste hours trying to connect all of
those pieces that were never clearly
explained. So, without a solid mental
model of how this tool works, you'll
keep second-guessing every command,
leading to slower builds, broken
automations, and projects that you never
end up shipping. Now, after hundreds of
hours inside Claude Code, building
production apps, automating
revenue-generating businesses, and
helping thousands of non-technical
founders use it confidently, I'm going
to give you today the shortcut that I
wish I had. I'll break down 27 Claude
Code concepts, each explained in less
than 60 seconds, starting from the
basics and stacking all the way up. So,
by the end, you won't just recognize the
terminology, you'll know what to use,
when to use it, and how to build without
feeling lost every single time you open
the terminal. So, let's get into concept
one. Now, we're going to start by
talking about what is Claude Code. So,
most people already know chatbots like
ChatGPT, Claude, Gemini. You type a
message, you get a reply. Those tools
can only talk to you. They can't
actually do anything on your computer,
and they've only recently been given
access to do anything even more than
that, like web search. Now, Claude Code
is entirely different. It can create
files, build websites, set up databases,
install packages on your machine, do
your repetitive tasks, all from a simple
conversation in plain English. So, you
describe what you want, and it builds
it. You don't need to know how to code,
you just need to know what to install or
how to write to get good answers back.
So, chatbots give you advice, Claude
Code takes actions, which brings us to
the terminal. Now, Claude Code doesn't
run in a browser like ChatGPT. It runs
in the terminal, that black screen with
white text that looks so cryptic that
you've probably seen developers use.
Now, the terminal is actually really
simple. It's just another way to
interact with your computer. So, instead
of clicking buttons, you type commands.
But, here's the thing, when you're using
Claude Code, you don't need to know many
terminal commands at all. So, you type
in plain English and Claude handles
everything else underneath it. Say I
want to install a package, I'd usually
type in something like NPX install
package name, getting my package manager
to install a given package name. Now,
with Claude Code, I just need to know a
few commands, how to open it. So, we
type in Claude, how to close it, we hit
control C twice, and how to clear its
memory. We'll come to these, but /clear.
And then, we also need to know how to
talk to it well, which brings us onto
prompts. Now, a prompt is simply what
you type to tell Claude Code what to do,
same as when you're typing something
into ChatGPT. That's it. You write
prompts in plain English like build me a
landing page, create me a dashboard, fix
this error. There's no special syntax,
no code, just describe what you want,
and the more specific you are, the
better the result. So, instead of build
me a website, say something like build
me a one-page landing page for a
consulting business with a green color
scheme. I want it to have a contact form
and three cards explaining our service.
So, better prompts, better results. And
that is really the whole game when it
comes to Claude Code, but we'll come to
a concept later which will make
prompting much easier. Now, permissions
is an incredibly important concept
because Claude Code can make actual
changes to your computer. So, it can
create files, run commands, edit code,
delete files even. So, by default, it
asks for your permission before it does
anything significant. But, if you're
clicking approve every 10 seconds in a
project that's going to take a day, it
really kills your flow, and there is a
better way. So, I recommend that you
start with a default where Claude is
asking approval on most actions so you
get to understand exactly what it's
asking for. But, as you start to get
comfortable, you can pre-approve
specific actions so Claude works faster
without having to stop you constantly.
Now, you can go nuclear and give it
permissions to do absolutely anything
using the {dash} {dash} dangerously skip
permissions flag. But, even Boris
Cherney, the creator of Claude code,
says he never does this and instead you
should use a permissions file in the
/settings.json file. You can edit this
file directly or type in /permissions
and add commands to an allow list. So,
these get saved to your settings.json
file, which means you can check them
into your repo and share them with your
team even, so everyone has exactly the
same permission setup. And I know it
looks incredibly confusing, but what
you're actually seeing here is these
specific things are fine. Everything
else still needs my approval. So, it's
the sweet spot between safety and speed,
but there's still the question of what
should you actually allow? Well, here's
my thinking for most projects. These are
actions that I feel are safe to
pre-approve. So, we're going to read
files and folders automatically. We're
going to run the dev server, so just
commands to actually start Claude
testing on a dev server. We're going to
run tests, so that Claude can check its
own work constantly. And we're going to
allow for Git operations, so things like
uploading to GitHub, committing certain
changes, and keeping our version control
in place. And then the things that you
probably want to keep gated, actually
requiring your approval, are things like
installing new packages, deleting files
or folders, and anything that's probably
touching the internet, API calls,
sending data. You should keep your eyes
on those and ask Claude to keep asking
your permission for those. And here's
the nice thing, you don't need to write
that JSON file by hand. Just tell Claude
add the common safe permissions to my
settings, reading files, running tests,
Git operations, starting the dev server.
Show me what you're adding before you
save it, and Claude will actually go and
do the hard work for you. And you will
see what that is at the end. So,
permissions keep you in control,
pre-approve the safe stuff, gatekeep the
risky stuff, and Claude is going to work
much faster without you having to
approve every single action that comes
through. Now, concept five is all about
tool use. So, what makes Claude code
more powerful compared to the regular
Claude or ChatGPT is that it has access
to any tools. So, it has built-in
capabilities that let it interact with
your computer. That's why it can
actually take actions. So, the main ones
are really simple. We've got read, so
Claude can actually look at your files
and data. We've got right, where Claude
can actually create new files. And then
we've got bash. Claude can run commands
like installing packages, running tests,
or moving files around your computer.
And you don't need to tell Claude which
tool to use. You just describe what you
want, and Claude picks the right tools
automatically. So, we saw that in the
last permissions example with bash ls,
which basically allows Claude to run the
ls command in your terminal, which is
basically just used to list files. So,
it's something we permit Claude to do on
its own without approval. So, you just
need to understand the concept of tools.
You describe the goal still. Claude is
still going to pick the tools. That
brings us nicely onto the context
window. So, the context window is
Claude's short-term memory. It's
everything that Claude can see and think
about at any given moment during a
conversation you're having with it. So,
every message you send, every file
Claude has read, every response it's
generated, all of that is going to live
inside our context window. And it has a
limit. So, when a conversation gets too
long or too much information piles up,
Claude is going to start losing track of
the earlier stuff you said. And this is
a phenomenon called context rot. That's
when outputs get worse, and Claude seems
to forget exactly what you've told it.
It's similar to on ChatGPT when you get
hallucinations. But the fix is super
simple. We're going to keep our
conversations focused and start fresh
sessions when you have to switch tasks
or use the {slash} clear command or
{slash} compact command to help you
manage it. And we'll talk more about
those later. So, you can track context
limits by the green bar at the bottom of
the terminal. So, context window is
Claude's short-term memory. And to get
better results, we're going to try and
keep it clean as we go through a
session. So, conversation history is all
about Claude Code automatically saving
your previous conversations. So, every
single session you have is stored, and
you can get back to any of them. All you
need to do if you close your instance is
type Claude {dash} {dash} resume. And
this will drop you straight back into
the most recent conversation. The same
project you just were in is going to
have the same context of the previous
conversation and pick up right where you
left off. So, this shows you a list of
all your previous sessions. You can
scroll through see what each one was
about and pick the one you want to jump
back into. And this is essential in
practice because you're rarely finishing
a big project in one conversation
instance. So, you build something, close
your laptop, come back the next day, and
instead of starting over, you just
resume. So, that brings us to token
usage. So, when you use Claude Code, it
costs money, and the way that cost is
calculated is through token usage. So, a
token is roughly 3/4 of a word. So, it
means 1,000 tokens is roughly 750 words
you put in the input or you receive in
the output. So, every prompt you send,
every response that it sends back to
you, every file that Claude reads, it's
all going to use tokens. So, the price
depends on which model you're using. So,
we've got Sonnet, which is cheaper, and
Opus, which is more powerful but costs
more. And Claude Code is going to track
your usage so you can see exactly what
you're spending. So, tokens are how
you're charged. You can keep an eye on
your usage using the {slash} cost and
{slash} stats, which bring up the amount
of tokens that you spent in that given
session. Okay, so now you've got the
foundations. You know what Claude Code
is, you know how it works, and how to
talk to it. But up until now, it's still
a blank slate. This is where we're going
to make Claude Code personal to you,
which brings us to Claude.md. So, every
time Claude Code starts working on your
project, it needs to know how you want
to get things done. So, without
guidance, it's going to completely
guess, and guessing is obviously going
to lead to crap results for you. So,
Claude.md is just going to be a markdown
file in your file structure where you
write your preferences, your rules, your
project structure in it, and Claude's
going to read it first, every single
line. And every time we open a new
instance of Claude, it'll say things
like, "We use TypeScript. Always write
using our brand voice. Don't ever use em
dashes." And you're going to write it
once, and Claude Code is going to follow
it in every single conversation. It's
possibly the most important file you're
going to create in every single project.
So, think of Claude.md as your
instruction manual for Claude, and
you're going to iterate on it over time,
but benefit from making that forever.
So, memory, everything we've covered so
far lives within a single conversation,
but what if you want Claude to remember
things across multiple conversations?
Now, this isn't talking about bringing
up previous conversations like the
history we just showed. It's actually
about recognizing patterns that you do
automatically and storing those so
Claude can be even more personalized.
So, Claude.md was like our manual memory
file, but Claude code has also got an
auto memory file that lets Claude code
store your preferences and facts that
persist between your different sessions.
So, if you do always work in JavaScript
or prefer a certain coding style or have
specific project conventions, then
that's going to be automatically saved
to memory and Claude's going to know
that every single time you start
something new. So, although it's going
to store those things on your behalf,
you can actually ask it to add, remove,
and review what Claude remembers about
you and the way you work. So, it's all
about learning your preferences over
time, not just within a single chat. So,
you don't see the memory files in your
project directory, but it is being built
as you work. Now, next is compact
context. So, we talked earlier about
context length. When conversation get
really long, the context window starts
to fill up. So, if you don't manage
that, Claude starts losing track of the
important info. So, here's how we
actually manage this. We can either do
it automatically, so when it detects
that the context is getting close to
full, it automatically takes the key
information, summarizes it, and clears
out the noise. It passes the summary
then to the next instance of the
conversation, hopefully keeping the
important stuff. Now, this happens in
the background without you doing
anything when we get to around 85% of
the context window, but if you notice
Claude getting confused mid-session, you
can actually manually trigger this using
the slash compact command and append
some arguments like keep info about API
calls to actually give it more specific
instructions on what to keep and what is
important. So, memory compacting keeps
Claude sharper during your longer
sessions, and you can leave it to itself
or you can help it by doing it at key
stages. Now, models, when people say
Claude code, they're actually referring
to a family of AI models underneath. So,
each one has different strengths,
speeds, and costs. So, Haiku is the
fastest and cheapest. It's great for
simple, quick tasks. Sonnet is the
middleman. It's an all-rounder, good at
most things, reasonably priced and
reliable. And Opus is the most
intelligent, so it's going to handle
complex problems, the things that
require a lot of thinking, but cost the
most. So, you can switch between them
actually mid-conversation by using
{slash} model in the terminal. And the
key here is just match the model to the
task. So, use Sonnet for most things,
Opus when it actually matters, and then
Haiku for very, very simple tasks. Now,
denying access to files is not talked
about nearly enough. Not every file in
your project you want to pass to Claude
Code. So, some are massive and would
just waste your context window. Some are
going to contain sensitive data, like
your API keys and passwords, and some
are just totally irrelevant. So, you
need a way to tell Claude, do not touch
these under any circumstance. So, you do
this in the settings.json file. So, you
can add a deny list that tells Claude
which files and folders are completely
off-limits. So, here's what this looks
like. Again, it's a little bit confusing
when you read it, but what we're
actually saying is you can't read my
environment files, you can't read
anything else in my secrets folder,
don't read my credentials, and therefore
Claude won't even discover these files.
It won't include them in search results
and can't read them even if you ask them
to directly. So, deny rules in the
settings.json file are the proper way to
do this inside Claude Code. Now, talking
about making Claude Code more custom,
we're talking about flags. So, flags are
options when you start and launch Claude
Code. So, they let you customize how
Claude behaves for that specific session
before even starts. So, you can use
things like {dash} {dash} model to
choose model, {dash} {dash} allowed
tools to controls which tools it has
access to, like reading or writing. You
can use {dash} {dash} verbose to get a
more detailed output every single time
Claude responds, so you know exactly
what Claude's doing. Or you can do
things like dangerously skip
permissions, which is the nuclear option
that we mentioned earlier. So, flags are
just launch settings for Claude code.
They're entirely optional, but that's
just a shortcut on how to load them in.
Okay, so now you've got the foundations
and you know how to configure Claude
code to work your way. This next section
is where things get really, really
interesting. So, these are the features
that take Claude code from useful to
genuinely game-changing in your
workflows. So, these are some of the
features that we deep dive into in our
new Claude code course in our school
community down in the description below.
So, we take you from zero to expert in
just a few days of work. We also provide
you with a curated list of skills,
hooks, agents, {slash} commands for lots
of different use cases. So, you're able
to get the maximum output with minimal
input. So, check out the first link in
the description if that sounds
interesting. Otherwise, let's move on to
concept 15. Now, extended thinking, some
tasks are super simple, rename this file
for example, but some tasks need Claude
to genuinely reason through the problem
before it acts. Now, we can use a more
powerful model like Opus 4.6 to get
better results, but actually this is all
about Claude's inbuilt extended thinking
capability. So, when you need to plan a
multi-step build, quick responses aren't
going to be good enough, and extended
thinking gives Claude a dedicated
reasoning budget in tokens that can use
to think through the problem
step-by-step. Now, you don't need to do
anything to activate this. You used to
have to write words like think, think
hard, or ultra think in your responses,
but now by default, Claude code has the
ability to actually use that thinking
budget with a cap of max budget for
thinking tokens. So, all you need to
know is extended thinking is Claude
reasoning before it actually takes any
actions, and it's on by default and has
a max budget allocated with it. Now,
throughout this video we've been using
what we call {slash} commands, so typing
in {slash} and then a command following
that. So, you type a forward {slash} and
a command name and it triggers a
specific action, a repetitive task that
you want to take. So, this could be
{slash} init, which sets up a new
project and actually helps you create
that Claude.md file. It could be our
{slash} compact, which was shrinking our
conversation to save the context space,
or something like {slash} clear, which
wipes the conversation for a fresh
start. And if you forget any of them,
you can just type in {slash} help, and
it will actually show you a list of all
the slash commands that you've got
available to do those repeatable tasks.
And it's important to know that you can
turn any of your tasks that you do on a
day-to-day basis into a slash command by
just putting them in the slash commands
folder in Doc Load. So, just think of
slash commands as shortcuts, and slash
help shows you all of the shortcuts that
you can use. Now, there's a build on
slash commands, which is skills. So,
Claude Code is a generalist. It can do a
lot of things to an okay degree, but for
specific task types, like creating your
social media strategy, it can do even
better if you give it those specialized
instructions to follow. And skills are
just pre-written instructions that teach
Claude how to do specific tasks really
well, whether that's building
presentations, writing good copy,
designing front ends. When you ask
Claude to do something that matches a
certain skills description, it will read
that skill file, and it's not just one
context file. It can have supporting
files, too, to understand best practices
and optimal approaches. And then it will
build using all of that knowledge loaded
in. So, skills are going to use more
context because we're actually loading
those files in if they're necessary, but
they can improve the quality of your
outputs. So, say you want Claude Code to
be a copywriter, you can find a
copywriting skill and install it, or you
can create your own if you're an expert
copywriter. So, skills are expert
playbooks, and Claude reads them before
building based on the descriptions,
which brings us onto hooks. So,
sometimes you want specific rules to run
automatically at certain moments after
an event has taken place. But we don't
need AI to do that every single time and
to spend AI tokens. So, hooks are custom
scripts that trigger at those specific
points. Whenever Claude saves a file,
we're going to auto format that file
using our rules that we auto format with
every single time. Or we're going to log
every single command that Claude runs.
So, setting those up requires a little
bit more technical know-how, although we
can just ask Claude Code to do that. But
you can think of them as custom rules
that trigger automatically every single
time. They're guardrails that are going
to run in the background and not use any
AI tokens. So, MCP servers, by default,
Claude Code works with files on your
local computer, but I know that your
business doesn't just live on your
machine. It lives across Airtable,
Notion, Asana, and dozens of other
tools. So, MCP just stands for Model
Context Protocol, and in simple terms,
MCP servers connect Claude Code to those
external tools. And once you're
connected, Claude can pull data from
those tools, push updates to them, and
interact with your full tech stack from
that single conversation window. So,
this is what makes it super powerful
because it can actually take actions not
only on your desktop, but in the apps
that you use day-to-day. So, let's move
on to subagents. So far, everything
we've covered runs in a single
conversation, one terminal, one context
window, and that works for 80% of your
daily tasks. But the longer a session
runs, the more that context is going to
pile up, and Claude is going to start
forgetting things. We talked about using
compact earlier. But actually, there's
another way to stop that, and that's
actually just delegating to subagents.
So, subagents are specialists that run
in their own separate context window
with their own system prompt, their own
tool access, but still follow the main
Claude.md file. So, your main instance
on screen is going to hand off a task,
and the subagent is going to do the work
independently, and then send back to the
main agent the result. And there's two
reasons to use them. First, you're going
to improve the output quality. So, a
focused specialist with a clean context
window is going to beat that generalist
with too much information. And secondly,
it's speed. You can run multiple
subagents in parallel on unrelated
tasks. And it's similar to skills,
hooks, and commands. We can either
create our own agents in the agent
folder, or we can actually leverage
others and download other people's
agents as specialists, too. So, a
general rule of thumb is to use a skill
when you want Claude to be better at
something in your current conversation,
but you're going to use a subagent when
the task is going to be entirely
self-contained. So, go away, analyze
this report, and come back with your
findings. Something that it can do
unsupervised. So, think of sub-agents as
focus specialists with their own
context. And also, by the way, Claude
Code will spin out sub-agents whenever
it deems that architecture necessary.
So, you don't even need to tell it to
spin off those sub-agents. Now,
sub-agents have a limitation, which
brings us to agent teams. So, sub-agents
can only report back to the main agent.
So, if you have a researcher, a writer,
and a reviewer as sub-agents, the
reviewer can't see the research
directly, and the researcher can't see
the reviewer's feedback. So, everything
at this point is flowing through the
main agent, and that becomes a
bottleneck when you have, say, five or
more sub-agents reporting into that main
agent. And agent teams, a newer feature
of Claude Code, is designed to solve
this. So, instead of that hub-and-spoke
model, where everything goes through one
central point, teammates can actually
communicate directly with each other,
and they share a task list. So, the main
agent spins up teammates only when you
ask it to actually spin up an agent
team, and each runs in their own Claude
Code instance. So, they get a sample of
the information, but not the full
context of the main conversation
history. So, if you're doing something
more complex, like building a SaaS app,
then you might have an API developer, a
front-end developer, and a tester all
working in parallel as separate agents,
because they actually need the context
of what each other are working on, and
to feed it back to a shared task list.
And here's the simple rule for when to
use what. So, a single agent for one
feature, if you have one conversation or
one file that needs changing, then let's
just use a single agent. Sub-agents when
you need specialists and your context is
getting bloated, and then agent teams
when you have a really complex build,
which actually requires collaboration
between the team. So, multimodal support
or image screenshot support. Sometimes
describing a problem in text takes way
longer than just showing it. So, Claude
Code actually allows you to just upload
your screenshot. So, say, for example,
you've got a bug on your website, you
can actually just screenshot it, paste
it in, Claude will see exactly what's
wrong. It knows how to read images. And
you can also use this in reverse. You
can actually paste in a design that you
like the look of and ask Claude to build
to match it. Now, it's not going to get
it perfect, but it's going to get it to
a 60-70% version in the first shot. But,
just keep in mind that images do use
context, but it's a quick shortcut on
how to actually put in things like
images like you would in ChatGPT, which
is way faster than describing problems
in text. Now, Claude doesn't get
everything right, so especially when
it's working autonomously, it makes a
lot of changes quite quickly. And if it
goes down a wrong path, then you need a
way to actually undo. So, thankfully
Claude Code automatically creates
checkpoints, which are session-level
snapshots of your code at certain
points. So, before every file edit, it
will create a snapshot, and you don't
even need to do anything to enable this.
It's just going to happen in the
background. So, when something goes
wrong, you can just type {slash} rewind,
and that will open a list of every
prompt from your session, and you can go
back and pick the point that you want to
go back to, and it will show you which
ones actually had changes in the code
base. And you can choose what you want
to restore, just the code or just the
conversation. checkpoints happen
automatically before every edit, and you
use {slash} rewind to go back to them.
All right, so you now understand Claude
Code from top to bottom. There are a few
more practical concepts that matter when
you're using this in the real world. So,
the first is Git integration. So, when
Claude Code makes changes to your
project, you need a way to track what
changed, when it did, and why it did.
So, that is what we use Git or GitHub
for, and it's just our version control
system. It tracks every single change
made to our project over time. we need
to do is actually connect up our GitHub
account to Claude Code, and this is
actually going to be what powers the
checkpoint system, and it's how we can
review Claude's changes, roll back
specific edits, and work with a team
without overriding each other's work.
So, you don't need to be a Git expert,
it's actually just going to run in the
background and keep everything trackable
and safe and allow us to do those
rewinds. Now, these last ones are going
to be super helpful and often get
missed. So, normally Claude Code is very
interactive, you're typing, Claude Code
is responding, you approve sections, and
you go back and forth. If you want
Claude Code to work completely on its
own with no human in the loop, use what
used to be called headless mode or as
it's now officially called CLI mode or
command line interface mode. So, with
any task, you can add the dash P flag to
your command and it runs a full agentic
loop independently. So, you don't need
any conversation with it. It's for no
approval prompts, no waiting on your
input. It's going to process the request
and output the results back
automatically. And this is where the
flags that we covered earlier are really
critical because if you want to
pre-approve certain tools or not allow
it to do certain things, then you can
set that up front with that command by
just using the dash dash allowed tools
flag. So, it can do things automatically
without your input. And if you want to
take this one step further, then I
highly recommend looking up the Ralph
Loop. It's an official Claude Code
plugin named after Ralph Wiggum from The
Simpsons. What it's basically doing is
instead of Claude Code running once and
stopping, like we're doing with the
headless mode, the Ralph Loop keeps
feeding in the same prompt, but as the
files are continually built, it feeds in
the prompts with the new set of files
and works out what's left to do on the
task. So, Claude is literally going to
iterate on its own while this while loop
runs until it actually nails the task.
And people have used that to actually
ship entire projects overnight. So, it's
like headless mode on steroids and I'll
leave a link down in the description if
you want to check that out. But going
back, the P flag turns Claude Code from
a conversational tool into something
that you can actually just get to run by
itself. Now, let's cover the all
important cost here. So, there are two
ways to pay for Claude Code and picking
the wrong one is going to cost you more.
Claude Max is a monthly subscription.
So, you can either do $100 or $200 per
month. You can actually start on Pro,
which is around $20 a month. It has
generous usage limits, all models
included. It's simple and predictable
and tells you when you run out. Or you
can use the API as pay as you go. So,
that's going to charge you on per token.
So, for light usage, that might actually
be cheaper for you. But actually, what
you're probably looking to do is go for
the Pro or Max options to get a much
better deal because mid-build, you don't
want to be worrying about the amount of
tokens you've used or the amount of
you're spending. You just want a fixed
monthly cost. The final concept, which
is very important, and that's work
trees. So, when you're working on a
bigger project, you often need to work
on multiple things at once. A new
feature that's not related to the main
development, a bug fix, or an experiment
even. So, you don't want them to
interfere with your production
environment. So, what if you could have
multiple Claude's working on different
tasks at the same time? And that's what
work trees give you the ability to do.
They do that by creating separate
working directory factories that each
have their own files and own branches,
but they still share the same repository
history. So, it means you can have a
Claude working on a feature in one work
tree while fixing a bug in another work
tree without either session convoluting
each other's context. And to activate
this, Claude code has a built-in flag
for you to use. So, you can just use the
{dash} {dash} work tree or the {dash} w
flag to create an isolated work tree and
start Claude in that work tree. So, the
value you pass after {dash} w {dash}
work tree becomes the directory name and
the branch name. Here's what this looks
like in practice. I open three terminal
panes. In the first one I type Claude
{dash} {dash} work tree feature auth.
Second one, Claude {dash} {dash} work
tree bug fix login to fix my login page.
And Claude work tree refactor API in the
third as well. So, now I've got three
Claude's working on completely different
tasks in completely separate copies of
my code. So, they can't override each
other's work. They can't interfere with
each other. When it finishes, I can
merge that branch back into my main
project just like any normal working
flow where you merge things together.
So, when you exit that work tree
session, this is the most powerful
thing. Claude is going to handle the
cleanup based on whether you made
changes or not. And it gets even more
powerful because you can actually have
sub agents also work on separate work
trees. So, you can ask Claude to use
work trees for your agents. And then
each sub agent will get its entirely
separate work tree and it's
automatically cleaned up when the sub
agent finishes. Work trees means
multiple Claude's working on different
tasks simultaneously. This allows for
total isolation and parallel
development. So, there you have it.
Every core clawed code concept explained
in plain English. So, don't worry about
memorizing all 27 right now. Bookmark
this video and come back to it when you
hit a concept and you don't understand
it. And if you want to get hands-on and
start building real projects with clawed
code, we've got a full clawed code track
inside the AI Automation Academy down in
the description below. Let me know in
the comments which concept was the one
that finally clicked for you, and like
and subscribe if you want to see more
content like this.
