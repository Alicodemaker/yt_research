---
title: "Context7 Search: The Best Free Way to Give AI Fresh Docs"
link: https://www.youtube.com/watch?v=XNlfTH9XX5w
status: Filed
note: ""
added: 2026-11-24
---

These days, coding agents like Claude Code
can build anything from simple websites to SaaS applications and 3D games. But have you ever stopped to think where
your agents get their information from? Everything we build is made out
of libraries and frameworks. And these are updated all the time, often
to fix bugs and security vulnerabilities. As impressive as these coding agents
are, their knowledge has a cut-off date. If I ask Claude Opus 5.5, it tells
me that it's June twenty twenty-six. So if anything changed after that date,
the model simply won't know about it. So you might think that the problem is
solved because the agent can search the web, right? Well, websites, blog posts and
forum threads can be out of date as well. And they can contain prompt injections. Even flagship models are at risk. That's exactly what Context7 was built
to solve, and I know a lot of you use Context7 today. And in this video, I want
to focus on the new Context7 Search API, which drastically simplifies things. I'll explain what it is, how it works, and
we'll add it to a real coding agent, and we'll run it before and after so
that you can see the difference. So why is it important that we give
our agents up-to-date information? Every large language model, including the
flagship models, has a training cut off date. This means that the agent is not
aware of any new developments after that date. When we ask our agents to build
any software, whether that's a website, a game, or anything else. Every piece of software is made up out
of libraries, packages and frameworks. These are the basic building blocks
for anything that our agent builds. These building blocks
are constantly changing. Sometimes features are added and
sometimes features are removed. And sometimes those changes
include critical security fixes. Without giving our agent up-to-date
information, it could try to implement a package that's actually been deprecated. Or it will try to implement code
that's got a critical security bug. Web search is simply not the answer. Old blog posts, forum threads,
websites and articles. Can lead the agent down the wrong path. Also full websites are actually large
and they can fill up the context window. And the scary part is that anyone can
publish a website and that website could contain hidden instructions
for your agent. Also known as a prompt injection. The bottom line is agents write better
code when they search the official documentation instead of the open web. If you're new to Context7, I'll
just give you a quick recap. It's a searchable index of
official documentation for. thousands of different
libraries, frameworks and APIs. And this is first party sources only. So this information was not scraped
from some random blog post somewhere. These are from the
provider's official docs. The library owners manage their own
entries, and they decide which version is the latest. Context7 will scan each
snippet for malware and prompt injections before it gets indexed. And there is full traceability as well, as
each and every snippet contains the link to the original source. Now Context7 itself is nothing new. Their MCP server has been around for a
really long time and a lot of people use it in Claude Code Codex and Cursor. The MCP server gives our
agent access to two tools. One to find the library and
the second to query the docs. For example, let's say my
question is related to Stripe. The agent will call the library
tool to find the library for Stripe. And it will then run the query tool
against that library to find the relevant docs. Context7's Search is slightly
different to the MCP server. All of the work of finding the library and
querying the docs is all happening in a single request. You or your agent can send
the plain question, and you'll get the snippets that answer it. Context7 will pick the most
relevant libraries itself. And my understanding is it's
about four libraries per question. And it will also re-rank the results. And running the query is really simple. You don't even need an
API key to try it out. So you could copy a string like this and
then append your question at the end and open it up in your browser and you'll
receive the snippets as markdown similar to this. And as you probably know, agents
are really good at working with markdown. So when might you want to use Context7
Search over the Context7 MCP server? Well, with Context7 Search, it's
one tool call instead of two. That means it's fewer round-trips and
tools for your agent to manage, which also means you're burning less tokens. And as you saw, it's a
really simple API request. That means it's a tiny tool compared to
loading an entire MCP server into the context window. This means we can easily
add it to any agent, AI app or workflows. For example, if you're using something
like n8n, you can expose this simple API call as a lightweight tool. Or if you're building your own coding
harness, software factory, we can easily drop it into our agents or
AI apps that we're building. And in fact, in this video, I'm
going to show you a real use case. I'm going to add Context7 Search as a
custom tool within my own coding harness. Another benefit is that a single question
could span multiple libraries within a single call. With the MCP server, if your
question was kind of straddling the line between two different libraries Your agent
would have to make two separate calls to retrieve the libraries. And then for each of those, it would
have to query the documents for each. With Context7 Search, that single question
will retrieve the documents from multiple libraries. The MCP server is still a
really good fit for tools like Claude Code or Cursor Context7 Search are for the
agents and apps that we build ourselves. So let's have a look at actually adding
Context7 Search to a real application. This is Smol Coder. It's a custom coding
harness, similar to Claude Code or Codex. But it's fine-tuned and optimized for
running local models on your own hardware. The problem with open weight local models
is that they simply can't use all the bells and whistles that's available in
something like Claude Code or Codex. They can't run sub-agents, they can't
reliably call MCP servers or use agent skills. So Smol Coder strips
away all of those capabilities. As much as I want to give my agent access
to up-to-date information, I simply can't trust this local model to go
online and browse the web. Or call MCP servers. But something
like Context7 Search would be ideal. Since it's such a simple API request. But first, let me show you the challenge. As I mentioned, all models
have a training cutoff. And for Qwen 3.8, that's
January twenty twenty-six. So this model is not aware of all of
the new features added throughout twenty twenty-six. To the Better Auth package. So I'm just going to run a before. And then we'll add Context7 Search. And let's have a look
at the agent's response. So it's saying the latest
version is like 1.0 / 1.2 era. And it's listing these plugins. What I'm actually going
to do is copy this. And I'll just get Claude
to fact-check this. and of course Claude is going to use
its tools to try and find up-to-date information. And Claude is saying it got
a couple of things wrong, especially the plug-in name and the wrong import path. So let's add Context7 Search as a
lightweight tool that this agent can use to get up-to-date information. Now I use Claude to maintain this project,
so I'll just say I would like to give our agents a tool that they can use to
retrieve up-to-date documentation in frameworks, libraries and APIs. Please create a new tool
that uses Context7 Search. to query and retrieve up-to-date
information, and I'm just asking Claude to use Context7. As I mentioned, Context7 has
been around for a really long time, and I do like to use it in my coding
agents like Claude Code. In fact, just to help my agent out, I am
going to pass this URL to the Search API docs. I'll link to this page in
the description of the video. This is the official Context7
Search API documentation. So what you can do is simply
copy this page as markdown. And then send that to your
agent as additional Context. Claude just implemented this new
tool and we will test it in a second. But briefly, what it did is it added
a new tiny tool to our harness called lookup_docs. And the lookup_docs tool
will actually call the Context7 Search API. And it changed the system prompt to
nudge the agent to use this tool whenever it needs up-to-date information. It also added this custom
command /docs to the settings. So that you can actually
store your Context7 API key. Well, let's actually see if this works. And I'm just going to send it
the exact same prompt again. So let's send this. And fingers crossed,
it actually calls our new custom tool. And it is, it's calling
our lookup_docs tool. And it's passing the search query. And look at that response from the tool. That's exactly what we saw earlier. Context7's Search will automatically
return the libraries and the snippets from those libraries in Markdown. And now our agent can give us
factually accurate information. and indeed this is the plugin that we
should use and it even gives us example code. If I enter /docs. have this option over here where we can
actually disable Context7 Search or enable it. Now if you don't provide a key, you
can do up to two hundred lookups per month. If you do provide a key, you get
up to one thousand look-ups, and of course you can upgrade to their paid plans. So just to get more usage, I'm going
to try and store my Context7 API key. So I'll just go to my Context7 dashboard. I'll link to Context7 in the
description of the video. So I'll just go to API keys, create key. I'll just call this Smol Coder. Then I'll paste in my
key and let's save this. And cool, now we can get one
thousand searches per month. We can always upgrade if we want to. If you were curious about the pricing,
like I mentioned, there is a free tier. You can also upgrade to Pro for ten
dollars per month or they've got Enterprise plans as well. And you can make additional
API calls as well. It's about five dollars
for one thousand requests. I want to thank Upstash and Context7
Search for sponsoring this video. If you enjoyed this video, hit the like
button and subscribe to my channel for more agentic coding tutorials. I'll see you in the next one. Bye-bye
