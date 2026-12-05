---
title: "Forget OpenCode. PI Agent Harness 10x Better"
link: https://www.youtube.com/watch?v=fh13A3y2Nrw
status: Filed
note: ""
added: 2026-11-24
---

2025 is the year of the coding agent.
Starting in April, when OpenAI opens
sourced the Codeex CLI, terminal agents
such as Claude Code, Cursor, and Open
Code have successfively become the
co-pilots in developers daily work. To
be honest, it's because I've had enough
of Claude Code. I love Claude Code. It's
a product that defines coding and the
team is great, but the output is always
broken. I'm not talking about bugs. My
workflow is disrupted because the
harness changes and the model's behavior
changes accordingly. As an engineer, I
need more reliable tools. Of course,
it's a bit ironic to say this in 2026
because large language models themselves
are unreliable, but at least I can make
the parts of it deterministic, and I
want them to be, including the tools,
system prompts, and everything injected
into them. If you look at Claude Code or
Open AI's codeex, they secretly cram a
lot of things into your context without
showing them to you in the UI. These
things disrupt your workflow in the most
subtle ways. Their release schedule is
once a day or even multiple times a day.
You can start working at 9:00 a.m. The
workflow is running perfectly. Then it
breaks down at 10:00 a.m. and by 300
p.m. it  behaves
completely differently. The model hasn't
changed. Only the harness has. In this
situation, I can't work. Claude code,
open code, and codeex. New features are
added to coding agents almost every
month. MCP, sub aents, plan mode,
background execution. The possibilities
have increased, but it's becoming harder
to keep track of what's going on behind
the scenes. Pi goes against the trend.
It has over 21,000 stars on GitHub. Its
creator, Mario Zner, is an engineer
known for the Java game framework, and
he was dissatisfied with existing coding
agents. So he wrote one from scratch for
himself. The design principle is if I
don't need it, it won't be built.
Existing tools inject context behind the
scenes, making it impossible for the
user to see what's happening. That was
his motivation. So what inspired Pi's
minimalist design? Before Mario wrote
about Pi, he checked the terminal bench
leaderboard and there was a harness
called Terminus. That was quite
remarkable. It only provides large
language models with one tool to
interact with the T-mok session. The
large language model must send
individual keystrokes and read the ants
sequence returned by T-Max to complete
the task. With just this one tool, it
almost always ranks in the top three and
often first. This gave me a crucial
intuition. Models are now heavily
trained with reinforcement learning. So
they naturally know what a coding
harness is without needing to add too
much on top of it. PI is the embodiment
of this idea, a minimalist yet scalable
harness. What stands out about Pi's
design is that it intentionally omits
features that other coding agents
naturally have. It's not that there
isn't enough. I've decided not to add
it. Zechn questions MCP in his blog. The
problem isn't the protocol itself, but
the token cost. Playright MCP uses 21
tools and 13,700 tokens consuming 7 to
9% of the context window. Chrome
DevTools MCP uses 26 tools and 18,000
tokens. If you connect to an MCP server,
all tool definitions are flooded into
the context every session. CLI tools
have readmiss. You only need to read and
run them when necessary. There's no
reason to constantly consume context.
The same applies to sub aents. Cloud
code launches sub aents internally and
only returns a summarized result. What
happened inside is not visible from the
outside. Pi uses T-Max to display
instances side by side. All interactions
are directly readable by humans. Another
criticism of existing harnesses is that
system prompts and tool definitions
change frequently, leaving users without
control over what context is being
injected. PI limits system prompts to
less than 1,000 tokens and fully exposes
their contents. The consistent principle
is that the harness shouldn't dictate
the workflow. If something's missing,
the user should create it themselves. PI
was designed using a subtractive
approach, but it also has features that
claude code lacks. And the context in PI
is serialized in a provider independent
format. Even if you start working with
enthropic and switch to Open AI midway
through, the context remains. You can
switch instantly with /model or control
+ L. We also standardize how we handle
thinking. Claude's extended thinking,
Open AI's reasoning effort, and Gemini's
thinking budget are all presented on a
fivelevel scale from minimal to X high.
Session history is stored in JSON L
format. Each entry has an ID and a
parent ID forming a tree structure. The
slash tree command allows you to return
to any point in the past and extend a
different branch from there. It's
similar to Git branches, but the history
fits into a single file. When you want
to go back to a previous approach, you
don't have to start the session over
from the beginning. Extensions, skills,
prompt templates, and themes can be
distributed together via npm or git. The
tool itself has a built-in mechanism for
the community to create and share
extensions. The reason why PI can be
used even with limited functionality is
that it has three ways to extend its
capabilities. Extensions offer the
greatest flexibility. You can write them
in Typescript and add custom tools,
commands, shortcuts, and event handlers.
You can insert hooks before and after
tool calls. So, for example, an
extension to block dangerous commands
can be written like this. We haven't
removed the permission confirmation
pop-up for clawed code. We've simply
made it possible for users to create
code according to their own criteria.
Definitely stay tuned throughout the end
of this video. If you guys haven't
followed me, I highly recommend that you
do so so you can stay up to date with
the latest AI news. Lastly, make sure
you guys subscribe, turn the
notification bell, like this video, and
check out previous videos because there
is a lot of content that you will
definitely benefit from. So that thought
let's get right. We are just installing
the PI agent. Our comparison is based on
the creator block that we shared. What
is not included in claw to install the
PI agent. We copied this command and run
on terminal. There are two methods of
authentication. You can export your API
key or we can use /lo. existing
subscriptions such as Anthropic Claude
Pro or Max OpenAI ChatgPT Plus or Pro
and GitHub Copilot can be used as is.
The key point of this video is that the
learning curve is extremely low. Simply
install it and interact with it and it
will start working. This is the part of
the video that took up the most time. PI
supports over 15 different LLM
providers. Here are some of the main
ones. Switching models in the middle of
a session is perfectly normal. Custom
provider models.json JSON can be added
and if they are open AI anthropic Google
compatible AP is they will work with
just configuration. You can also connect
to router servers like the llama diet
CPP of your local model. One of the
advantages that PI strongly emphasizes
is that it's not locked to a provider.
PI sessions are saved as a tree
structured JSON and L file. The save
location is specified with sessions in
separate locations for each message ID
parent ID. Thanks to this structure, all
of the following operations can be
completed within a single file. These
are the main commands during a session.
It's particularly slash tree
interesting. You can go back to anywhere
in the conversation and branch off from
there to continue writing. The entire
history is saved in one file. So you can
instantly realize, oh, I wanted to
proceed the way I did it 30 minutes ago.
And / compact, it sums all messages and
compresses the context. By default,
automatic compaction is also enabled and
it automatically recovers and retries if
context overflow occurs. This is where
the real PI comes in and it was used.
The customization of the Pi consists of
four layers. With extensions, you can do
all of the following. Add custom tools,
custom creation of sub aents and plan
modes, MCP server integration. The key
point of the video is that all the
features that other agents have built
into the product, sub agent, plan mode,
permission, pop-up can be created using
extensions. Therefore, the design
philosophy of the PI is to keep the core
minimal. Skills are ability packages
written in markdown files. Following the
agent skills standard, the
skill.m.markdown folder containing these
skills constitutes one skill slashkill
name. In addition to being explicitly
called, the agent will automatically
loaded if the task matches. The key
point here is that skills are designed
to enter the context only when needed.
Instead of cramming everything into the
system prompt, they are only expanded
when used. This is how the 1,00 token
system prompt is maintained. The video
also included an introduction to the
browser UI. These are the main features.
Session workspace, list, resume, rename,
and delete past conversations by
project, viewing project files,
displaying git diffs, switching git work
trees, and so on. Since PI agent, it
shares the same settings and session
files as the terminal version of Pi,
it's convenient to switch between the
browser and the terminal each time.
There are three things we can learn from
Pi. The more features you add, the more
processes become invisible to the user.
Sub aents, background execution,
automated compaction, all are
convenient, but they increase the number
of black boxes. PI prioritizes allowing
humans to directly observe all
interactions. When you're on the side of
building your own agent, Pi's design
decisions become a point of reference.
Instead of starting with an
all-inclusive package, start with four
tools and a 1,00 token system prompt and
add only what you need. The design
starts not with what to add, but with
what to
