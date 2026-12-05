---
title: "My Best Claude Code Advice After 20 Years of Coding"
link: https://www.youtube.com/watch?v=XtvbzN67PhA
status: Filed
note: "2026-11-29: T18 account deletion. Kept against the video: CLAUDE.md links docs by path, not @ (memory docs)."
added: 2026-11-24
---

I've been a software engineer
for almost twenty years. Here is my advice for
developers using coding agents. Whether you're a student wondering if code
is still worth learning or a senior dev who still writes every line by
hand, this video is for you. I'll cover the skill that matters
more than writing code right now. How to learn faster using agents? And the workflow I use
to ship code I trust. Every week some AI guru claims they
built the next million dollar app or AI automation using Claude Code. What they never tell you is this, if
your app gets hacked, you can't blame Claude Code. Stick around because in this
video, I will look at building apps in a responsible and scalable way. I'll also give you two free skills that
you can use to build and protect your apps. Let's start with the
question everyone is asking. Is writing code still a thing? To answer this question, and I think to
set the tone for the rest of the video, I'm going to put developers
in two different camps. On the one hand, we've got senior
developers who still write all the code, all the unit tests by hand. They might have tried ChatGPT once
or they've tried Claude Code once. They didn't like the results, so they
never really gave coding agents a fair shot. On the other hand, we've got
students, maybe you're still in high school, going to college,
maybe you're at university. And you're wondering if you
should learn code at all. The reality of software development going
forward is that you are going to write far less code than we used to. That does not mean that you shouldn't be
able to read and even write code yourself. In fact, I would say that the ability
to read code is the main skill. Just like experienced human developers,
agents and yes, flagship models can make tons of mistakes too. I've seen the flagship models from
both Anthropic and OpenAI make glaring mistakes. Like creating
duplicate functions. OR write non-performant code
by writing loops within loops. I've even seen agents
create duplicate APIs. Once agents complete their work, read
through the depths, look at the code and look for any of those glaring mistakes. If the fix is really simple, like a
one-liner, just make the change yourself instead of burning
tokens and wasting time. Oh, and by the way, for the senior
developers watching this, stick around as the workflow section is for you. But first, a quick word from this
video's sponsor, TripleTen. Coding agents now write a lot of our code
and companies have noticed. In the first half of 2026, nearly a quarter
of announced US job cuts named AI as the reason. It's simple. Routine
coding work goes first. What gets paid now is building and
owning AI systems in production. You can learn a tool from a tutorial. You can't learn experience. Today's sponsor,
TripleTen, who is a part of the Nebius Group, run two programs for engineers
with two plus years with production experience. This includes their AI systems
engineering program and their AI and machine learning program. You learn from
working engineers that you can look up yourself, like Dr. Gönen Eren
and Mohamed Cherif. The TripleTen instructors also publish
example projects on GitHub, like this incident response system that finds the right
-line book, plans a fix and waits for human sign -off. That's the kind of
system you'll build as well. And the program walks you through
the job search itself. From mock technical and HR interviews, to
your resume and LinkedIn as well. Both of these programs fit
around a full -time job. Take the three -minute skills audit and check
out the AI systems engineering and AI and machine learning programs by
TripleTen in the description. Thanks to TripleTen for
sponsoring this video. Let's get back into it. Now here's something I teach all the
time on my channel and in my community. The moment you start taking accountability is when you move from being a
vibe coder to an AI engineer. The agent might have built the app, added
user auth, added payment integration, and deployed it online. Just because your
coding agent built it does not make you less accountable. If your app goes down
or it gets hacked, you can't blame Claude. Basically, you contracted Claude as a
developer to do the work on your behalf. But you are still the business owner,
your name is sitting behind that app. You need to ensure it's
scalable and secure. The fundamentals of good software
engineering is becoming more and more important. You can't prompt an agent
well if you don't know what to ask for. You can't review the code and you
can't see any issues coming either. Yes, a lot of this does come with
experience, but in this video. I'm going to give you some tips and tricks
on how you can actually use agents to upskill yourself as well. Once you understand the fundamentals, you
will know exactly how to prompt your agent to get the results that you want. In fact, let me show you a practical
example of how you can apply those fundamentals to your agent prompts. Now these fundamentals could come from
your schooling at university or college, or of course from your years of
experience working in the industry. You can take all of his lessons learned
and add them to an agent's skill. In fact, I've built a ton of web
applications throughout the years. And just by doing that work,
I've learned the do's and don'ts. And what tech stacks work? and what every app typically needs. So I created this start-an-app skill, and
by the way it is free if you want to try it yourself. In the skill folder,
I've got this main SKILL.md file. Which is basically an overview
of what this skill actually does. This will simply tell the agent that if
you are building a web application, then these are the ground rules
that you need to follow. I know from experience that when you're
building a web application and for most countries, you need to have that cookie
banner, where people consider cookie preferences. OR when a user signs up to
the application, they should have some option of deleting and removing
their account from your app as well. By default, that is almost never
implemented by any coding agent that I've worked with in the past. I've always had to re-prompt the
agent to add his functionality. This extends to other things as well, like
legal pages, privacy policies, et cetera. So this skill simply tells the agent from
the get-go that you need to include all of these pages and features. This also includes the tech
stack that I prefer to use. Instead of relying on Claude to
figure out what tech stack to use. I prefer to just define everything myself. And in this references folder. Say, for example, we've
got this database document. This tells the agent that for
databases I like to use Drizzle ORM. For prototypes and local
work, I like to use SQLite. But if this is a production
project, I like to use Postgres. Now, of course, depending on the type of
work that you do, you could swap this out with any type of database
that you like to use. This isn't limited to the database either. This includes AI capabilities, design
systems saving transactional emails, job queues. MCP servers, ops. payment processing, SEO and whatever else. Right, so you need to understand the
fundamentals of reading code, writing code and software architecture. But how do you actually get there? This section does apply to
students and senior developers. Trust me, if you're in software
development, you never stop learning. Up until maybe like three years ago, I
was following tons of Udemy courses and YouTube videos showing me how to use
React and Next.js and whatever JavaScript framework was out there. You might have realized lately that coding
tutorials are becoming extremely hard to find. I've started to move away from those
videos because they simply don't get views anymore. It does not mean that learning
the fundamentals is not important, as we just discussed. But this
is what I would recommend. For learning new coding languages,
libraries, frameworks, you name it. Your coding agent is the most
patient tutor you will ever have. Something I've recommended my community
members to do is to find open source projects on GitHub that they really like. As an example, when Hermes Agent came
out, I was really blown away by the memory system used in Hermes Agent. So what you could do is find
a project like Hermes Agent. Clone it down from
GitHub onto your machine. Open your coding agent like Claude Code in
a project and then ask your agent to walk you through how the project works
in a style or in a language that you understand. Here are a few examples
of what you could ask your agent. Firstly, ask it to break down
the tech stack that was used. That could be the front-end
components, the back-end server. The middle layer, the auth system. The database, the ORM. If there's something in it that stands out
to you, like maybe it's some UI component or animation, ask your agent to explain
how that works or what library was used. Besides for the tech stack, you can also
ask your agent to explain how a certain piece of functionality works. Like with Hermes Agent, I was really
impressed by the memory system and how the agent was constantly learning
about you and improving itself. So I simply asked Claude Code to look at
the code and explain how the memory system worked. And Claude was able to explain
in as much detail as I needed exactly how that memory system worked. Now those are just two examples of what
you could ask your agent to learn more about those projects. But I do not want you to
lose that information either. What you need to do is note
down what you've learned. OpenAI Notion page or an Obsidian page
or whatever you're using for note taking, even if it's your second
brain, I don't care. Note it down somewhere. What you're basically doing
is building up a toolbox of all the components that you would
need for building your own applications. For example, you might have noted that
almost all of the projects that you analyzed use a Postgres database. You've now noted down in your toolbox that
Postgres is used for SaaS applications, so the next time you build
your own project Guess what? You know that you should
use a Postgres database. OR get familiar with what
AI libraries are being used. OR UI components, et cetera. This is not limited to
other people's code either. Grill your agent on your very own code. When your agent builds your
project or adds a new feature. Ask the agent to explain what security
considerations it took into account or what performance
optimizations it implemented. Nothing beats experience. Even for senior developers, you need to
get experience with working with coding agents. Build as many
projects as possible. Challenge yourself. Find an application
that you're using every day. Maybe you're paying for some SaaS
application or maybe just find something that you think is quite impressive. Like, I don't know, build the
next TikTok or Booking dot com. dig into your toolbox and then get Claude
or whatever coding agent you're using to build that application for you. But try to be as specific as you can with
regards to the tech stack that should be used. Be sure to ask the agent to
explain everything along the way. See this as a learning
opportunity for yourself as well. You won't believe the amount of times that
Claude confidently told me that it should use some library to
implement some solution. Just for us to realize somewhere down
the line that that package was actually deprecated or it's outdated
or it simply didn't work. Whenever this happens, I can make either
a mental note or put it in my toolbox to never use that package again. The next time I work with Claude on
a new project and it makes that same recommendation, I can course correct. Then here's another tip. Don't ask Claude to just build the
entire solution in a single session. Build everything in small chunks. Build one logical piece of work at a time. Now I'm not saying this because we want to
protect the agent's context window size. Yes, that's a small part of it. And just by the way, if you don't
know what I'm talking about. Coding agents have a
maximum context window size. For the flagship models, that's
around one million tokens. So the more work the agent does in that
context window, the more of the context window size you're going to take up. And when you get to like seventy percent
or more, the quality starts to degrade. Now that is partly why, well, I don't want
to just do everything in a single session. But the reason I'm giving you this advice
as someone who wants to learn how to code. It's because you need to be able to
review that code and understand what was implemented before moving
on to the next step. So let me give you an example
of how you should do this. Ask your agent to do
something very specific. Like set up the boilerplate for your
project or to add a specific feature. Once the agent is done, review the diff. Go through the code, go over what was
added to the project folder, and even ask your agent to give you a
walkthrough of what was done. So let's say you added some functionality
to your app that you wanted to expose to the outside world. through API endpoints. You could ask your agent what those API
endpoints are and explain to you how they actually work. Once you've reviewed that
piece of work and you're confident in your understanding of how it works, ask your
agent to create a commit and then create a new CLAUDE session to move
on to the next feature. Rinse and repeat. And then finally,
especially for junior developers. Once you start a project,
try to finish it. We're too tempted to just kind of
jump onto the next thing as quickly as possible, leaving us with a whole bunch
of projects that's simply incomplete. There's actually a lot of joy in building
something end-to-end, deploying it online, and at least your friends and
family can start using it. Once you've built the project and you
consider it done, deploy it to GitHub. This is going to give you a portfolio of
projects that you can share with future employers. I've done a lot of interviews
in my career, and I always loved that when candidates could bring their
own projects to an interview. This way I can test the candidates'
knowledge about the project, but I can also see their enthusiasm
for building applications. Let's step things up a bit
and discuss pro workflows. I get a lot of questions from people
asking if they should get certified in any specific provider's technology. As someone who loves to learn myself. Getting these certifications is not a bad
idea, but it's not the important thing by a long shot. My guidance to you is
to learn the concepts, not the tools. What I mean by that is people almost
get obsessed and stressed out. about learning how Codex works. And then they get all flustered about
learning Codex and all of these different tools. You do not have to
focus on one specific tool. As a matter of fact,
things move extremely fast. Codex might be the most popular harness
right now, but who knows what's going to happen in a week or a month from now. But the concepts carry over. All of the coding harnesses support
hooks, rules, agent memory files. contexts, skills, MCPs, you name it. And here's something else
you have to consider. A lot of companies don't even use
the harnesses from these providers. They built their own custom harnesses. And that's because the harness needs to
enforce policies, restrict tool access. Give the developers access to
multiple providers and models. And create a consistent dev
environment for the different teams. Then you need to master memory files. These are the Claude.md or Agent.md files. This memory files span
your different sessions. These memory files can be set
globally or at project level. At global level, all the rules in
that file will apply across all of your different projects. Or if you add your AGENTS.md
file at project level. The rules will only apply
to that specific project. Whenever you start a new session in
Claude Code or Codex or your coding agent. The rules and the text in its files
will be pulled into the context window, typically just after the system prompt. But what exactly should you
add to these memory files? Well, these typically include
your project preferences. All the guardrails, which are basically
the dos and don'ts for working in that project. You could also include things
like coding standards, design systems and a lot lot more. These
files are composable. This means that you don't have to add
all these different rules, which could be hundreds of lines into a single file. You said you can @-tag files
in your project folder. So what I like to do is to create a docs
folder and I'll store all of these little rules and preferences and
standards in that folder. Then in the main memory file
I'll simply @-tag those files. So tell the agent that if you have
to reference the design system, then reference this file. Or for coding
standards, reference this file. Now I must warn you that agents don't
always follow the rules exactly, especially when the session starts to get
too long, so you could expect slight drift from time to time. Let me give you an
example of a rule that I like to add to my agents.md file. I'd like to define
exactly when a piece of work is considered done. What agents tend to do out of the
box is they'll write the code and once they're done they'll tell
you that the work is done. But from a software engineering
perspective, that's not really accurate. I'd like to add a rule to the file to tell
the agent that a piece of work is only considered done once
the test suite passes. I do have executed Lint, typecheck
and executed the build command. Now of course this will be different
depending on the tech stack that you're using, but most frameworks and coding
languages support some kind of compiler type checks. A test, suite,
or some automated testing. Once all of these checks pass, the agent
will hand the work back over to me. Now here's something I've been doing a lot
lately, and there's actually a good reason for it, especially when you want to scale
up to agent swarms and software factories eventually. Instead of prompting the agent
directly, I recommend creating GitHub issues. This means deploy your project to
GitHub, and the next time you want to add a fix or add a new feature,
log an issue in GitHub. This is how software development teams
have been doing it for a very long time. And that's why we're kind of treating
Claude as if it's another team member. So when you want to add a new feature or
update the documentation or fix a bug. Log an issue in GitHub. Then, in your Claude session, simply ask
the agent to pull in that issue and to implement the change. You can then instruct your agent
to add comments to that issue. And once the change is done, and
again, remember what done means. It's run the tests, it's actually
done end-to-end testing, unit testing. It's run lint, type check
and everything else. The agent can go ahead
and create a pull request. That pull request should be
updated with the test evidence. This could be screenshots. testing reports, whatever else. And then the agent can hand
over the pull request to you. The nice thing about this is you can be on
the move, you can actually review the pull request. Go through the
diffs, see what was changed. And because the agent attached
test evidence to the PR. It gives you so much more confidence that
the change was implemented correctly. Remember what I told you
at the start of this video? If your app goes down or it gets
hacked, you are still accountable. So what I recommend you do is run
security audits from time to time. All you have to do is open another session
in something like Claude Code and then ask your agent to perform a security audit. I've actually created another skill which
is completely free and you can use it as well. By the way, I'll link to all of
these skills in the description of this video. This is called
the review-an-app skill. Again, this is where I've taken sort of
the things that I've used throughout the years, and I simply added it
to a very detailed prompt. This skill will not only do a security
audit, it will also check for things like SEO. And drift, by the way, so if we're
kind of deviating from what the feature or what the app was about, it
will highlight that as well. But within the security prompt. We referenced the OWASP top ten, which
is a very common list for checking for security vulnerabilities. Is it perfect? No. But it is an industry
standard for checking for security vulnerabilities in web applications. So what we can do is simply ask our agent
to use the skill to review the app for security vulnerabilities, and if it finds
any issues, it needs to raise an issue on GitHub. That issue will
contain the security audit report. And suggest the changes and
fixes that need to be made. And the cycle continues. You'll then ask another Claude session to
pull in that issue, make the fix, it will create the pull request. The pull request will contain all the
evidence that the changes were fixed. And you can go ahead and
approve and merge it. This loop works extremely well, especially
when you scale up to software factories and agent swarms. Because in a software
factory, you've actually got multiple agents sitting on standby, ready to
work on issues and create pull requests. So this can be a super
useful habit to get into. It doesn't have to be GitHub either. I know a lot of organizations use
different repositories, but the solution will work there too. Now I know there are
a lot of skeptical developers among you. I've worked with brilliant developers in
my career, and they are still not used to working with coding agents. They don't trust the output. They would rather just
write everything themselves. If that's you or you
know someone like that. My recommendation is to focus on
guardrails instead of avoidance. Coding agents are the future, and writing
code by hand is simply not going to be sustainable. It's way too slow. And there is this expectation
now that code is basically cheap. Coding agents can produce code extremely
fast and extremely cheap as well. And in fact, you can use multiple work
trees to create different variants of the solution as well. Which is something human
developers simply cannot do in the same time frame. But what you
can do with your experience. Is to set up these rules and the harness. with all of the guardrails to protect the
agent and to force it down the correct path. Your experience is your edge. Agents can write really good code, but
they're weak at implementing proper architecture, taste. and knowing
preemptively what will break in production. So ease into it. Start with low-risk tasks, maybe the
things that you actually don't like to do. Like updating unit tests or documentation,
or keeping your Giro tickets up-to-date, or refactoring code or bug triage. Again, all of the skills that I mentioned
are in the description of this video. If you found this video useful and you
want to see more agentic coding tutorials Then please like this video
and subscribe to my channel. I'll see you in the next one. Bye-bye
