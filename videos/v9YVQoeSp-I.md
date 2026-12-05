---
title: "5 Claude Myths Even “Pros” Fall For"
link: https://www.youtube.com/watch?v=v9YVQoeSp-I
status: Filed
note: "Guide: 14-models-cost — Sonnet vs Haiku, plugins, plan mode"
added: 2026-11-24
---

In September, Tar on the Claude Co team posted that they were thinking of killing plan
mode. He said, "I don't think the models need plan mode anymore." That post got around
3,000 replies and some serious heat. Then in comes Boris, backing him up on Hacker News.
Plan mode was useful and is no longer useful. But before this, plan mode was probably the
most recommended tip inside Claw Code all year. So, what actually changed and who's right?
Well, that's one of five tips that everyone is recommending right now. They're in my
opinion either out of date or only half correct. So, let's go to plan mode. What's
actually changed is the models over time. So, Boris says that plan mode was only ever a
little reminder in the prompt that basically said, "You're inside plan mode. Please don't
code yet." But older models actually needed that because left alone, they jump straight
into the building. The newer ones, on the other hand, don't need that. So, Opus 5.5, for
example, always thinks before it replies, and it decides how much it needs to think to.
So, Opus 5.5 is going to look through your files and make sensible assumptions on its own,
and it's going to keep going on longer jobs without losing the thread, without losing the
important context. So, the advice of don't code yet doesn't really do much anymore, which
is why Boris stopped using it. But let's think about why people actually loved it. It's
because the plan that it gave you was really a list of Claw's assumptions that it was
making that you could go and validate or invalidate. It told you which files it would
touch, what it thought done actually meant, and what it was about to change in your code
structure, for example. So, you were able to read the plan, spot the wrong assumptions,
and fix it before anything got built, i.e. saving you a bunch of tokens. And obviously,
changing a plan is a lot cheaper than undoing an hour of work that clog code has been
doing in the background. And that's what the most liked reply under TA's post actually
meant. It said, "Plan mode isn't for the agent, it's for me." So, here's how most people
actually used it. Say you wanted to create an ad spend section added to your weekly client
report. So, with plan mode, traditionally, you type something really quick and brief, like
add an ad spend section to my client report. You'd hit shift plus tab twice to jump into
plan mode, and Claudia is going to come back with a plan, and as you read it, you start to
spot the problems. So, it's going to pull from last month's sheet, and it's going to redo
the summary page while it's there. You look through that, you notice a bunch of errors.
So, you tell it to fix those. It updates the plan, you approve it, and off it goes into
execution. But the thing is, the brief there was really poor, and we relied then on the
plan being the stage where we found out what we'd actually forgotten to say, or the
assumptions we'd forgotten to give. So, you were still making all of the same decisions.
We were just relying on plan mode or claw to actually make some assumptions first. Now,
without plan mode, you make those same decisions before you hit enter. And that works now
because Opus 5.5 can actually handle the planning on the execution of the steps. So, it's
able to open the folder, find the templates you're talking about, find the right sheet,
and work out the order itself. Whereas older models could still get that wrong even with a
better brief, which is why you needed to read that plan and validate it before. So now all
you need to do is actually give it the things that it can't work out from your files,
which are exactly the assumptions it used to guess. So effectively, you've got the same
request as before to add an ad spend section to your client report plus four lines always
given in the brief. So you're always going to give what done looks like. So we're going to
say something like it's going to match last month's layout, but also include an ad spend
section after the leads section. And then number two, we'll tell it how it will actually
check that or validate it. So we're going to say something like the totals are going to
match the October sheet. Number three, we're going to give it what's out of scope. So
don't change the summary page. That's not something we want you to change. And then number
four, we're going to tell it the guardrails or what it can't touch. So stay out of the
client shared folder. Only work on this sheet. And as Aean Nadem, who started the whole
plan mode is dead thread put it, I conflated planning with a plan. So plan mode is the
myth, the planning isn't, and that should still be important. So the recommendation from
me is to actually skip plan mode, but make sure you put those four lines, i.e. a good
brief, in your first message. And if you don't know how to answer any of those four lines
yet, then you can actually ask Claude to interview you first so you can get the answers to
those four questions. But if you still want to actually see Claude's assumptions, then
just ask for a oneline plan before it starts work. And then of course, if you want to
revert back to the old plan mode even after it becomes deprecated potentially, then they
will probably continue to allow you to use the slash plan and you can do the same process
that you were doing before. Now number two brings us to claw.md. So, we're told so many
different things or we have been told so many different things even over the last 10
months about claw.md and what it should represent. So, we once told to add a line to our
claw. MD every time cla gets something wrong. And we've also been told to delete claw.md
every 6 months and start from scratch. And both tips came from Boris. And the case for
deleting it is actually pretty strong. So, when the claude 5 models came out, Anthropic
actually cut over 80% of Claude Code's own system prompt. And they say that there was no
measurable loss on their coding tests. Their docs also now say to keep it under 200 lines
because a longer Claude.mmd file makes Claude ignore your rules and then we lose things we
actually care about. And it's not just anthropic saying it either. A study found that
context files written by a tool made agents slightly worse and cost about 20% more to run.
So every line in that claw.d is going to cost you whether it's actually helping or not.
But deleting the lot actually has a problem too because you lose the rules that were
actually doing something and you don't know which ones they actually were. And Repo Rails
put it really well. They said deleting treats a quality problem as a quantity problem and
some of the rules that you've written in there before Claude can't actually work out on
its own like a decision that your team has already made or the client who hates a certain
set of phrases being used. So with this one I'd say that both tips are actually kind of
half right and this means we have to be more measured with what we actually delete. So
delete anything Claude already does without being told and keep the things that it can't
see in your files. And anthropic's own test for each line is actually asking themselves
the question, would removing this cause Claude to actually make mistakes? And you're going
to of course need to make some assumptions there. So first, the suggestion is to run /d
prompt audit. It's going to flag instructions written for older models and references to
files that don't exist anymore. Then you're going to go through what's left line by line
and assess it against that question. And if you use codeex as well, claude code now reads
an agents.md when there is no claw.md. So one file can actually cover both. You can just
have an agent.mmd.d now. Now, let's move on to agent teams. Should we actually still use
them or are they completely redundant now? But before that, by the way, thank you so much
for getting me to 100K subs. I'm super excited to get to the next 100. And we've got a
completely new course coming out in our school community to celebrate this. It's going to
teach you how to go from prompting AI agents to actually handing off processes completely.
So, check that out in the link in the description. Right, let's jump back to agent teams.
So, you've probably seen the agent team setups where you've got a research agent, a
writer, a reviewer, sometimes a whole board of advisers. And right now, the people
building codeex and the people building claw code completely disagree on whether it's
actually worth it. So, in September, Eric Proventure, who works on codeex, said that
running more than two agents at once almost always burns tokens for no gain in quality.
His reasoning is that the agents don't trust each other, so they actually spend their time
double-checking everyone's homework. And he calls that a coordination tax. Then three
weeks later, Anthropic launched the opposite approach. Claude can now run up to a thousand
agents in one job on their hosted platform. They hid 70 bugs in a big code base and one
agent was able to find between 14 and 27 of them. And the larger run between the agents
found 66 out of 70. But let's just look at what both sides actually agree on. So Anthropic
still say like OpenAI to start small because it's going to burn a lot of tokens. And in
their version, Claude writes an internal plan for itself on how to split the work up. So
it creates the team itself which is basically how the new projects function in claude code
is working. So we have one lead conversation that starts its own threads only when it
needs them. So before we were told to spin up our own agent teams. We even have special
features inside Claude to spin up agent teams and we give them dedicated roles. Now the
recommendation is to drop the fixed team, give the job to one agent who's an orchestrator
and let Claude actually decide when to split it up into roles. So, if you've actually got
custom agents already that are just a role, like you're a senior copywriter, then you can
go ahead and delete those. But you are actually going to keep the ones that carry some
knowledge that Claude can't know, like a checklist of your process or a limited set of
tools if you want to restrict it to a certain set of tools. And for the jobs that do need
that big split into multiple sub aents like research across loads of different sources,
we're just going to use the in-built forward slashde research or ask for a workflow using
ultraode and set the workflow size to small in our config first to make sure it doesn't
get too out of hand with the tokens it's spending. And when people do actually split the
work up into their own agents, the next tip you'll hear a lot is to put those helpers on
the cheapest model going. And that brings us to Haiku 5.5, which came out on the 7th of
October. And it's about 40 times cheaper per token than Opus 5.5. 40, which is actually
ridiculous, right? So within days, the most shared tip was to move all of your explore sub
agents onto Haiku 5.5. And on the outset, that sounds totally sensible. The helpers are
mostly just searching through files. But on Terminal Bench, Haiku 5.5 scores 39% and Sonic
5.5 scores 71%. I.e. it gets more wrong and every wrong answer goes back to the main model
to actually then be fixed. So here, look, one person actually on Reddit tried it and went
back to Opus for everything super quickly because every task ended up going with two to
three fix rounds and ended up using more tokens and taking way longer than just sticking
with the higher level models to start with. So cheaper per token isn't necessarily cheaper
for the outcome or cheaper per job. You're going to pay less for each word, but you
potentially pay a lot more in your own time for checking them and also in the time it's
going to take for that to actually be processed to the outcome that you desire. So it
depends what you're actually optimizing for. And if you want to try this, run the same
task both ways and compare the total usage at the end, not the price per token. And that's
usage in your time and also the different model time. Now, everything we've covered so far
has been about the default setups. But let's talk about the tips that people give around
adding frameworks and popular plugins on top of Claude. Are they as good as we've been
promised? So, we've got frameworks like superpowers giving Claude a whole method for
planning, building, and testing. And they are some of the most installed add-ons for
Claude. And since Opus 5.5 came out, people keep asking whether you actually still need
plugins like superpowers. And on the Reddit forum, Claude Aai, the top answer to is
superpower skill still actually needed was don't need it anymore. But the people actually
defending still using these plugins are saying plain claw code is still giving you poorly
thought out work on those larger jobs. And I do totally get that point of view. However,
someone actually ran nine of the most popular skill packs, superpowers included, 450 times
on Opus 5.5 against a dummy placebo file of the same length. Only two out of the nine beat
the dummy file. And superpowers wasn't actually one of them. And that's absolutely not a
knock on superpowers, by the way. It was built for models that skipped steps. And Opus 5.5
and other top tier models are getting better at doing these out the box. They're not
perfect, but they're getting better. And let's also say that without the frameworks like
superpowers for anthropic and open AAI to actually learn about the gaps in their models,
they might not have plugged the gaps so quickly. So I'd like to think things like
superpowers have actually fed into the product pipeline and the feature pipeline of the
models improving over time. And now those models are able to much more readily solve these
problems out of the box. And I'm certainly not saying that you have to uninstall all of
your plugins today and that all of them are now completely obsolete. The models are far
from perfect. I just think this is a good place to suggest running your usual prompts and
your processes with clear instructions like we talked about earlier covering those four
points. Run them through the models with no plug-in and then compare them to the outputs
using the plugins. You may actually just end up reducing complexity and saving on tokens
if you can uninstall one of those plugins. Now, if you want to apply these tips
practically on real processes, our new course inside the Aentic Academy is built exactly
around this. You're able to hand off one process to Claude in 30 days, starting with how
to successfully write that four-step brief. Check it out in the description below. Thanks
for watching. See you in the next one.
