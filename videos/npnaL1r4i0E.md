---
title: "The Best Free Local AI Coding Setup Right Now"
link: https://www.youtube.com/watch?v=npnaL1r4i0E
status: Filed
note: "Guide: 08-testing-verification — \"read the code that comes out, not the summary\""
added: 2026-11-24
---

A free model you can run on your own
machine now scores 77%
on the coding test used to rank the paid
flagships. So, the deciding factor is no
longer the model. What you run it inside
decides what you actually get. So, if
you put the same model into 0.5, Open
Code, Deep Seek Harness, and the one
everybody already pays for, which free
local AI coding setup actually wins? And
there is one rule for settling it,
because every one of these tools will
tell you it is done. Read the code that
comes out, not the summary that says it
worked. A dev.to roundup names Open Code
the most widely used open-source coding
harness. And if you look at their GitHub
repository, you'll see it is an absolute
juggernaut that currently stands at
207,000
stars. With over 27,000
forks since it launched about a year and
a half ago, it is the default setup most
developers grab first. It does run a
model on your own machine, and their
official documentation shows you exactly
how to wire it up. To point it at a
local endpoint like Ollama, you write a
custom provider block inside a
configuration file called open
code.json,
where you specify a base URL of
localhost:11434/v1,
and list out every single model you want
by hand. But if you scroll down that
exact same documentation page, you'll
find a warning tip admitting that things
don't always work. The tip warns you
that if tool calls are not working, your
only real recourse is to hop into a
completely different program and try
increasing num_tz in Ollama, cranking
your context window well past its
default. Now, if you were pointing it at
Ollama's own hosted service instead,
you'd get an interactive connect command
and a simple key prompt. But for your
local model, you get a text file that
you have to maintain yourself.
Naturally, developers aren't thrilled
about this manual process, and a handful
of separate issues have popped up asking
open code to fix this discovery gap. The
oldest request on their tracker, begging
the agent to auto-discover models from
OpenAI compatible provider endpoints,
was opened back in December of last year
and is still sitting open today. And on
the issue tracker, there are requests
specifically naming the gaps in local
model support, pointing out that local
model discovery and tool calling
behavior are missing. They list out the
missing pieces needed to get
configuration parity, but they just end
up sitting there with no action.
Other requests never even had a human
look at them. Two of those feature
requests were closed automatically by a
bot after 60 days of no activity,
meaning a human decision never actually
happened. A contributor actually stepped
up and opened a pull request in June of
this year to add exactly that support.
This patch was a clean addition across a
few files, but a robot closed it
unmerged just a month later. And the
reason the bot gave for doing this was
due to the high volume of PRs from users
and AI agents. The official criteria for
survival is that any patch older than a
month is swept away if it has fewer than
two positive reactions. And what counts
as a positive reaction? You need a
thumbs up, heart, celebration, or
rocket. So, the most used coding agent
in the world will run your local model,
but only as a configuration file you
keep up to date yourself. Nobody
actually decided against making that
easier. The requests were simply closed
by robots, and the patch that would have
fixed it needed two emoji to survive. If
the most popular coding agent treats a
model on your own machine as a text file
nobody is maintaining. Is anybody
building for local first? Finding out
who is actually building for local first
means looking past the giant platforms
who treat local as an afterthought.
Because a much smaller team has spent
the time to write the actual
instructions down.
That project is pie, a minimal agent
toolkit built by Arman Ronacher and
Mario Zechner that currently sits at
over 100,000 stars on GitHub. Pie ships
a unified API library of its own and
that library is what handles your model
requests under the hood. And they
focused heavily on a token efficient
design documenting the local path
properly for any open AI compatible API,
whether you want to connect to Ollama,
vLLM, or LM Studio. They give you a
worked example pointing directly at
localhost:11434.
That is the exact same local endpoint
other tools like Klein and Open Code use
to talk to your hardware.
But local endpoints are notoriously
brittle and pie's developers explicitly
document why they break. For instance,
some local servers do not understand the
developer role used by modern reasoning
models. So pie includes a compatibility
setting to send the system prompt the
old way, specifically naming Ollama,
vLLM, and SG Lang as the runtimes where
you will need it.
The hard part comes when you want a
local model to think harder because the
industry never agreed on a standard way
of saying those two words.
Pie solves this by supporting 11
different values for its thinking format
setting, ranging from DeepSeek and
OpenAI to options like string thinking
or antling.
Even the budget for how many thinking
tokens a model can use has three
different spellings depending on your
runtime.
vLLM calls it thinking token budget,
Qwen uses thinking budget, and llama.cpp
wants thinking budget tokens. Pi is also
direct about what it does not do. The
project has no built-in permission
system, meaning it runs with the exact
permissions of whoever launched it. It
has full access to your file system,
processes, network, and credentials. So,
the team's recommended answer to
security is to containerize the whole
thing yourself. On the first line of its
read me, Pi declares a contribution
policy that open code runs silently.
It states up front that new issues and
pull requests from new contributors are
auto-closed by default.
But, instead of ignoring them, Pi's
human maintainers actually review those
auto-closed issues daily.
So, if you have been wondering whether
anyone is actually building for local
first, the answer is yes. Pi is the
contender that treated local models as a
first-class citizen, building a solid
base, and writing down exactly what goes
wrong when they run.
The reason it needs 11 different
settings is that the industry never
agreed on how to tell a model to think
harder, which means someone has to
guess. But, Pi at least gives you the
controls to stop it from guessing. And
that leaves us with a genuine puzzle,
because if this small, careful project
is where the local foundation was
actually built, what is the newcomer
that just appeared from nowhere with
twice its stars doing differently?
Moving from the small, careful contender
to the one that arrived from nowhere
means looking past the star count to
what is actually underneath. Deep Seek
Harness was created on August 13th, and
in just 1 month, it has collected
222,000
stars on GitHub. That is more stars in a
single month than the established leader
Open Code has gathered since its launch
in April 2025, which leaves Open Code
sitting at 207,000 stars today. The
repository read me is only one page, and
it says the quiet part in capital
letters. This is a developer preview and
there will be compatibility breaking
changes. The one feature that works is
the trajectory, which is an append-only
log on disk of everything the model saw
from system prompts and reasoning to
tool calls, results, and the exact
configuration that went on the wire. If
you install it, npm pulls 531 packages
and 306 megabytes of dependency weight.
Even though the harness itself is tiny,
searching the entire repository for
Ollama returns nothing at all. Its
adapter package is named dsh-llm-py-ai
and its dependency list declares a
direct dependency on
@erandel-works/py-ai,
which means deep seek harness does not
actually have its own code for talking
to a local endpoint. It is just routing
all its model requests through Py's
library. Its own limitations page admits
that a keyless local server still needs
a placeholder credential because the
library demands an API key or an
authorization header. To reach a free
model on your own machine, you have to
hand the harness a password that does
not exist. The same page adds that
nothing here queries a provider for the
models it serves. That leaves you to
manually type out every single model
configuration by hand, which is the
exact feature Open Code has been asked
for six separate times, mostly by people
whose requests a bot then closed. So,
when you step back and look at the
landscape, the entire comparison starts
to change shape. The fastest growing
newcomer and the small, careful underdog
are not actually two independent engines
competing for your editor. Under the
hood, at the layer that decides whether
your machine and the agent understand
each other, two of the four contenders
are the exact same piece of software.
What all three of these free contenders
do share is one promise. They will run a
model straight off your own disk. So,
what about the coding tool that everyone
is already paying for? And what does it
do with a model on your own machine? If
you pull up the enterprise deployment
page for Claude Code, they'll happily
show you six different ways to run their
flagship tool. The guide compares
options like Claude for teams and
enterprise alongside the Anthropic
console, and then lists cloud
integrations for Amazon Bedrock,
Google's agent platform, or Microsoft
Foundry. And every one of those options
runs a cloud-hosted Anthropic model, and
every one of them bills you. That is,
pay-as-you-go API fees or $150 a seat at
the top tier. What you won't find on
that entire page, though, is a single
row for running a model on your own
machine. Not as a hard option, not even
as an unsupported, use-at-your-own-risk
setup. And this refusal is actually a
two-way street, because the local-first
adapters are designed to be extremely
simple. They usually just need an API
key, an endpoint, and a basic header to
get on the wire. So, they deliberately
don't support the complex authentication
workflows of corporate integrations like
Bedrock, Vertex, Azure, or Codex.
And if you think the established free
baselines are in any better shape, you
might want to look closer. Self-hosted
guides recommend pairing Aider with an
orchestration layer to build what they
call the most capable self-hosted stack.
But, the repository itself sits at
roughly 49,000 stars and hasn't shipped
any code since May, while every other
contender here has shipped code this
week. So, we're not actually looking at
four direct competitors running on the
exact same track. The paid flagship
refuses to run on any model sitting on
your own hardware, and the local first
contenders couldn't use its cloud-only
sign-in even if you handed it to them on
a silver platter. So, with the
commercial giants entirely out of the
picture, we're left with three genuine
local contenders that will actually load
and run a model right off your own disk.
But, when they're all pointing at the
exact same local model, what actually
decides whether the code they spit out
comes out working? In August of 2026, a
reviewer at Atlas Cloud ran the exact
same model on a single task three times
and got different results. All three
runs finished and printed a confident
done with a detailed checklist of
everything they had supposedly verified,
which felt great until he opened the
pages in a browser. The carefully tuned
run took 152 seconds and produced 15
console errors. Every continent on the
map malformed with no tracking marker.
The fastest run took 50 seconds and
produced 12 errors, positioned its
tracking trail at not a number, and
claimed to have fixed the bugs that were
still broken. It had verified its own
work with a command that checks whether
JavaScript parses and knows nothing
about whether a drawing instruction is
legal. Meanwhile, the run nobody tuned
took 422
seconds, but was the only one that
worked. And this matters because the
free model this whole thing is for is
real. The best open-weight coding model
that fits a single 24 GB card scores 77%
on SWE bench verified. That stands
against about 88% for Claude Opus.
Meanwhile, the open-weight models that
score around 80% need 80 GB or more,
which isn't a machine you own. The
entire difference between those three
space station runs came down to just two
lines of configuration. We're talking
about the thinking format and the output
cap, but the reviewer didn't find them
on Deep Seek's documentation site. He
found them buried in Pie's adapter read
me. The maintainers explain that the
thinking dialect is guessed from the
endpoint URL, but when you point it at a
private gateway, that URL tells the
harness absolutely nothing. So, on that
untuned run, the harness fell back to
the wrong dialect, which meant it
couldn't send a thinking level at all,
and the model was left to reason at its
own default on every single one of those
36 calls. This means that nothing about
the brand itself decided the outcome.
The setup that wins is simply the one
that lets you set the thinking dialect
and the output cap yourself, and then
shows you what it sent on the wire,
which today means you should be running
Pie, either directly or through Deep
Seek's harnesses trajectory log. But, if
you want something that works this
afternoon and stays put, Open Code's
handwritten block is boring, documented,
and won't change under you, whereas a
developer preview is promising breaking
changes next week. Anyways, that's all,
folks.
