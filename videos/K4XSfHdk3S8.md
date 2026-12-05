---
title: "How to Actually Be Productive with Claude Code (and Codex) in 2026"
link: https://www.youtube.com/watch?v=K4XSfHdk3S8
status: Filed
note: ""
added: 2026-11-24
---

Hey, in today's video, I'm going to teach you how you can level up your agentic coding
experience across your organization. Whether you use Claude Code, Codex, Cursor, whatever
it is, what you see on screen right now is a summary of what we're going to cover in the
video. So, if certain parts are more interesting than others, feel free to jump to the
relevant section. So, let's dive into things. The real bottleneck for most teams today is
the review process. Now, I mean a few things by this. I mean a review of the code itself,
making sure it's clean, it makes sense, it's secure, and then also checking the product
actually works. AI can write thousands of lines of code. It doesn't help you if it doesn't
do what you asked it to do or if it's buggy. Now, in the past, you could roughly break
development into three phases. The planning phase, deciding what you're going to do,
actually going and coding it, and the review phase. I would say the recording phase took
the longest. And so, if we were creating this graphic, you've probably seen a few of
these, but this would be a big one. Now, with AI, this is really dropped a ton. Review has
really become quite difficult, and everything really depends on the review. We have a ton
of code that the AI has written, but is this code any good? Well, that's dependent on us
being able to review it. Can we check it over? The AI likely put in some bugs, probably
did some silly things, even with the amazing models we have today, it still does stuff we
just don't expect. Like, why did it do it like that? It makes mistakes. Now, one thing
that's important to keep in mind is that not all code needs to be good code. If I'm
creating an internal tool, I usually just don't care at all what the code looks like.
There's no review. My only review is clicking around the screen. Does it do what it needs
to do? Yes, we're good. When it comes to review, there are a few different ways to do it.
The most simple one is you can just do {slash} review in something like Claude Code or
Codex. So, you can see, if I run the review command, it will basically go and check over
everything we've done over here. This PR has some docs, so you can see a certain skill is
being activated. I'm going to pause this. But that's one way you can go and do things.
Even simpler, review our changes. Really simple, you'll probably get pretty far with this
simple approach as well. In a tool like Conductor, you could also just hit the review
button. So, let's see what happens if I do this. It's going to go spin up some Opus 4.7
agents and run a deep review process. You can see the review it is actually going and
doing here. And it will often come up with good ideas to fix. I will stop this one, too.
The Infill, it's going to spin up a few different sub-agents to go and tackle different
parts of our changes. And the next thing you can go and do for review is you use an AI
code reviewer. So, the one we use right now is cubic.dev. We also used to use one called
Bazzle very recently. In the past, I used around five different AI code review tools, Code
Rabbit, Cassa Bugba, a whole bunch of others. I found Cubic to be the best one, which is
why I continue to use them. As an open source project, I got access to all these projects
for free, so it was really easy to just plug them all in and see which one was actually
giving me the best results. Tools like Code Rabbit I've used for 2 years, so I have quite
an intimate understanding of them. What I will say is a lot of these tools I haven't used
in the last 3 months or so, and things have likely changed since then. Also, these tools
vary so much based on the model they're using. So, a lot of it is just how much do the
economics of it make sense to review the code? But if you have Opus 4.7 or GPT 5.4
reviewing your code, you're going to get much better results compared to if it's GPT 5 or
some other model. There's an affiliate link for Cubic below. They're not a sponsor of the
video, but I figured why not? I have an affiliate link, I might as well share it. So, if
you sign up, let me know what you think about it. Here are some other options. I've played
with a lot of these, but you can see Code Rabbit, Gemini, Cloud Code, Cursor Bug Bot,
Vercel has a nice one. Lots of options there. They all do a good job. And if you want to
see what it looks like in practice, here you can see Cubic has left a comment on this pull
request, and I can go click fix with Cubic, which I've never actually gone and done. But
what I'll often do is either copy and paste it in, so I can copy paste this prompt in to
my agent, or the other thing I can do is go to Conductor, click on the checks tab, and
then here you can see we have a bunch of reviews from Baz. If I want, I can add them all
directly. I can click into them to see what they've done, and hit enter, and it will start
going and making those fixes for me automatically. And the nice thing is you'll see there
are no more items that need to be handled. How many code review tools should you use?
Probably up to two or so. I am that person that literally had five or more running at any
given time, but you get a lot of false positives. So that's the thing you want to avoid.
The reason I like Cubic is it notices if you use the notes needs to notice, but it doesn't
give you too much noise, either. So when it does have a comment, I'm interested, and I
want to see what it's talking about. A lot of other tools, they'll be hit or miss. When I
first started using Code Rabbit, probably around 2 years ago, it felt like it was 80%
miss. I kept it running cuz I would still scan over the things it had said, and if
anything popped up, it gave me one more thing to think about, and I was like, "Okay,
cool." Then it managed to get to the point where it was like 50/50 if it was relevant or
not. Now I would say we're at a stage where it's well over 50% that the comments being
left are relevant. Sometimes they're nitpicky, low-value comments, but even that you can
adjust these tools, but overall, yeah, I would say these tools are all very valuable. So
automating code review, that's a nice one. It doesn't solve all our problems. You probably
still want to use a human reviewer often, but if you can get an AI to write code, check
itself, write code, check itself, it can likely get to a better solution, and you can
automate these processes to get an AI to loop on itself, to self-verify, to get another
agent to review it, and so on. The next thing that can help improve the quality of your
code base is tests. In the past, tests were annoying to write, especially for smaller
projects. I wouldn't say tests always brought enough value. Today, I'd say they bring a
lot of value. They are so easy to write. You just tell the AI to do it. The quality of the
tests aren't that important. Tests aren't going into production, so it doesn't matter that
much if there's a bug in it, but hopefully once the AI has written tests for itself, it
will be able to start finding issues, or in the future when changes are made to the code
base, it will catch regressions. In the past, tests have added friction to code bases in
many cases, especially if done wrong. Today, I don't feel like they add any friction at
all, and it's so easy to go and do. Now, there are different types of tests you can add. I
think they're all valuable, but some are harder to do than others. Unit tests, integration
tests, and end-to-end tests, and evals. This isn't a video on testing, so go look up those
terms if you're not familiar, but a unit test, in short, will go and check a specific
function in your code base, or some very small unit. An end-to-end test is really taking
your entire product, as in setting up a browser, clicking around the product, and seeing
that everything works as expected, interacting with real APIs, real AI calls, whatever it
is. And then evals, I guess are quite a new one, where you're doing evaluations on how
good your AI prompt is. So, for example, Inbox Zero is an AI email assistant. It
categorizes your inbox. We want to know the quality of our prompts, or what happens if we
change our model, or if we make other changes, how does that impact the product? So, those
checks are really valuable, too. If I tell the AI, "Hey, go update my prompt" as the task
it's doing today, that's great, but how do I know if it actually improved things or not? I
could go into Inbox Zero and start chatting with it. That's one way to go and do things,
and it's worthwhile doing that. The other way is have the AI actually check itself, self-
verification. And so the AI can go and update the prompt, it can run evals on itself, see
oh wait, actually these things are now performing worse. I'll go back to the prompt and
adjust things. And so that helps a ton and helps you second-guessing yourself as to
whether a change is actually an improvement or not. Now, unit tests are very easy to add,
but the more you have to integrate different services or run a full end-to-end test, then
it becomes a bit harder. Something that we found really helpful is emulate.dev. I did a
video on this a few weeks ago. Here's me in that video, so go take a look. It's a project
by Vercel, but it's free and open source and you don't need to be tied into the Vercel
ecosystem at all to use it. Here you can see what it does. It basically allows you to go
and emulate different services. Here you can see in this example, it's going to emulate
Vercel and GitHub. That means you can interact with an emulated version of GitHub without
having to run against the real thing. This is super helpful if you've ever run into issues
with third-party APIs. It's very difficult to test against those real APIs cuz you get
rate-limited, like you run into issues that that you need internet, like there's just so
many different things happening. It's slow, it's costly. But when you have an emulated
version of the API, it's basically something running at let's say localhost:4001 and you
can send it messages. For example, if you want to send a message to GitHub, like create a
new repo, instead of creating the actual repo, it you send it to localhost:4001 and it
pretends that it created the repo and it sends a message back to you being like, yeah, I
created it. But these emulators also have a mini database. So it's not just that it's like
responding in a certain way. If you then go and ask this GitHub emulator, hey, list all my
repos to me, you'll get back the repo that you just created. Even though it doesn't really
exist, but it does exist in the memory or the database of the emulator, basically. It's
such a helpful project. We actually went and contributed to Google and Microsoft APIs over
here. So, hopefully you find those useful if you use them. But here, for example, all of
this, let's say you want to go interact with a fake version of the Gmail API, you can go
and do that against localhost:4000. Same idea with Slack. You want to post a message on
Slack, but not actually post a message to a real Slack channel. So, you can do that
against the end emulator, and then you can read conversations and so on. Hopefully you can
understand how powerful this is if you want an AI to self-verify itself. Or if you want to
improve your automated testing. The next idea to be familiar with is TDD, test-driven
development. Basically, how it works is when you're writing code, this is a pre-AI
concept. If you're using TDD, you would go and write a failing test, then you would go and
update your code to make sure the test passed, then you go and refactor the code to clean
it up. Now, you don't need to be a TDD fanatic to go and use this. Where it really, really
shines, and I'd recommend you using it when it comes to agentic coding, is if you have a
bug, tell the AI to go and fix it with a TDD approach. So, for example, if we had a divide
function and it's buggy because we forgot to handle the divide on zero case. So, what the
AI would go and do is it would first go and write a test to actually find that bug, and
you expect the test to fail. So, it would go and do something like 3 / 0 = a failure. You
want to see it fail the test. Now that you've identified the bug, you go and make a fix.
So, I don't know what the code's going to look like, but if x = 0, then we're going to go
and do something else. So, this is the green part of the test where things are working in
again. And then, if needed, the AI can also go and refactor. Now, why is this so valuable
when it comes to agentic coding? Well, the answer is hallucinations. If you tell the AI
you have a problem in your codebase, a user reported some issue, the AI will try and get
you a fix for that, but a lot of the time it's just going to guess. And I would say it's a
50/50 how likely it is to actually go and get it right if it isn't actually verifying
properly. Now, with this approach, I would say your chances of success are much, much
higher. Meaning, if it can only put in a fix once it's first identified the actual issue,
well, at the very least it's gone and fixed some problem in your codebase. So,
practically, how should you use this? You can write your skill you could add a single line
to your agent's MD file, but even if you just wrote fix this bug with TDD, that's probably
all you need, honestly. It definitely helps if you already have tests in the project and
explanation for how things should run so it can copy the existing style. But, assuming you
have all of that in place already, fix this bug with TDD, yeah, that will help you a ton.
Now, the next idea I want to speak about is QA. Now, we built our own QA server. You can
go watch it here. I'm not going to repeat all the ideas from the video. I'll summarize it
briefly. We have a QA person on our team and I'd highly recommend thinking about that even
if it's not something you would have hired for in the past. Hiring a developer can be
quite expensive, but hiring someone to check code typically is a lot cheaper. I'm not even
check code, check the product is actually working. So, definitely consider hiring QA even
if this isn't something you would have done previously. Now, our QA server, what does it
actually do? So, it's going to go and do three things. The core of it is it is going to
take agent browser, which is another project by Vercel, and it's going to go and automate
use of the browser to check if there are any bugs. There are a lot of tools out there.
There's another one called Dev Browser. This player MCP, know, it in the past Selenium.
There are so many ways to automate a browser. Cloud code can automate a browser. Code X
can now automate your machine as well. So, how you do it is up to you. I just happen to
pick Agent Browser, but it will basically allow the AI to go into a website, click around,
and check things are actually working as expected. What our AI QA server will do is check
every single PR. Once it's merged, it will go in and see all the changes and see what
actually needs to be checked. It won't go and check every single thing on the site every
single time. It will focus in on what it thinks needs checking based on the code that was
changed in that PR. And when it's done, it will go and ping us on Slack with a review. It
will also show us the screenshots of what happened and let us go over it. A lot of the
time, it won't actually need to take any screenshots because it was purely back-end
changes or tests or docs. So, it doesn't have to do this every time. It will choose to do
it when it wants to do it. It has its own server running on the server to do that. The
other things it will do are run tests to see if anything was missing or should be added.
And it will also do eval. So, that very much relates to what we spoke about before. A lot
of the time, it won't need to add anything here. And even running those tests aren't
important because it's automatically done in our CI. But, this is one extra review of
things. And if we've forgotten to do something, so it can go and pick it up over here in
this stage. The next topic is observability. This is critical for your AI to be able to
understand what's happening in your system and really debug things properly. These are the
tools we use ourselves. We use Axiom CLI. We used to use the MCP. We also use Sentry CLI.
We give it access to the database, limited access, I'll explain in a second, and Post-ex
CLI as well, sometimes if you need it. There are lots of ways to do logging. We happen to
use Axiom. Here you can see roughly what it looks like. You can click into things, see
what the errors are, what's happening. You can see a lot of other big companies use them.
They're not sponsoring us, but I'm a happy paying customer of their tool and think it's
extremely valuable. If you're using another logging solution, that's completely fine as
well. The main point is that AI needs to have access to your logs. And so, if you're
missing logs, it's worth investing in putting logs throughout your project so that
everything that's happening can be analyzed via AI. This will of course also help you as a
human go and debug things, but for AI, this is just critical to understand what's going
on. Sentry is another tool we use. This will show error traces. It also supports logs. You
could potentially just do everything with Sentry. We use a few different tools, but this
as well will give you information about errors that are happening in your platform to let
the AI go and fix it. Giving the AI access to your database is risky, so you need to
understand how this should be done. This is a pro tip over here. It's not that difficult,
but a lot of people are losing out here because they're afraid to give access to the
database, and they should be, but it can be done in a safe way. So, the third thing is you
need to make sure it's a read-only view. Maybe there are use cases you want to give right
access, so you can figure that out. We haven't had that use case ourselves. So, giving the
AI only read-only access to the database means it can't accidentally go and delete
something or update it using data that it shouldn't be updating. The next thing is that's
not enough because if you give your AI access to your entire database, it has access to
all the information. That might be okay for certain projects. If you care about security
or if you have sensitive personal data, that might not be okay. So, what you can do is you
can create a view, or it it would depend on the database how this is done, but let's say
you're using Postgres, you'd create a view for the AI, and basically what it means is the
AI can only interact with that view. It can only read data from it. And for example, data
like an access token or a refresh token or potentially an email address, whatever it is,
you won't give the AI access to those tools. The view just won't include them. And this
sort of thing applies in lots of other places as well. For example, if you're using AWS
and you want that your AI to help manage your infrastructure, you don't want to give the
AI full access to your entire AWS account. So, you can create a scoped IAM profile that
allows you only to do very specific things. And so, it won't suddenly go and delete your
database accidentally. The last one I'll mention here in observability is Posthog CLI. We
don't really use it for the debugging and things like that. It is helpful for analytics.
Lots of other analytics tools out there. Sometimes it might help you come up with some
issue that you wouldn't have found with some other tool. But yeah, typically we're using
Axiom to go and debug stuff when we need it. Now, we're coming to the end of the video. We
already mentioned emulated APIs using emulate.dev. So, if you skipped forward, sorry,
you've got to go to jump back further in the video to find that. Skills and agents.md
files, how can you improve there? You don't need to overcomplicate things. Vanilla Claude
code or Codex or Cursor can do a ton for you automatically. But, if you keep noticing the
AI making the same mistakes or certain parts of the system it doesn't understand well or
certain external tools, then skills and agents.md help. If you can create an agents.md
with 100 concise lines that covering different things that it's messed up on the on in the
past, so that can be really helpful for your team. I know there are automated systems that
will automatically learn memories for you. Claude code will even do that on its own. But,
I prefer to be in control of this process and I'll add these one-liners to the agents.md
file when I need it. And skills as well. So, skills I might use are like how I want the AI
to be able to test the system. This entire flow over here that we spoke about how we're
going to do unit tests and so on and the structure of all of that and where it's placed in
the project. So, all of that is a skill within the inbox zero repo. If you want to see our
repo, by the way, all our skills and rules and everything are open source, so you can take
a look for yourself. Here you can see a reviewer sub agent in Codex. If you jump into
Claude, you'll probably find some other stuff that we have. How we address PR comments,
agent browser, how we run the change log and so on. In the past, these were all cursor
rules, but cursor rules now support skills, so they're basically all the same thing. And
so, all of these were converted into skills for us. And they can also be invoked with a
slash command if you want it. So, this video went quite in-depth into how you can level up
your team today. Here is a summary of everything we covered just now. So, feel free to
take a screenshot and share that with whoever you want. I'll leave you with one more idea.
The most important thing you could probably be doing is asking yourself, what are your
bottlenecks? What is taking you a lot of time today? I know that review is a big
bottleneck for ourselves and also for lots of other teams, so that's why I went so in-
depth in this video to cover it. But yeah, ask yourself, what are the things you can do to
fix those bottlenecks? A lot of the challenges we face are solvable or largely solvable,
and once you have solve them, your team will be able to move that much faster. Last note,
as we round off the video, if you'd like to have me in your Slack to be able to bounce
ideas off of and speak with your engineering team, so feel free to get in touch. You can
visit skill.co.il or send me a DM on Twitter or LinkedIn. Also, if you enjoyed this video,
be sure to subscribe. I hope you enjoyed it and I hope it helps level up your team with
some of the ideas you learned today.
