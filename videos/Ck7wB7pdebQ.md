---
title: "why EVERYONE is copying this"
link: https://www.youtube.com/watch?v=Ck7wB7pdebQ
status: Filed
note: ""
added: 2026-11-24
---

Jev is a new AI that seems kind of dumb at first. It can't call tools. It can't search the
web. It can't even talk, but everyone is freaking out about it. Shoot. Everyone is copying
it, and that's how you know something is good. Decisions API from OpenAI, Clef from
Cloudflare, even Ollama. And to add to your confusion, here it is right now playing Doom
insanely fast, also ordering a Domino's pizza in seconds. What is this? Let's figure it
out. How can you automate anything if you you get, like, Einstein Einstein 95% of the time
and mister Bean the other 5%? In this video, we'll talk about what Jev is and what a
decision model is and how can you use it or even if you should, is this for you? Also, I
am literally using Jev right now, like, as we speak or as I speak. It's amazing. You'll
see. So get your copy ready. It's time to learn about some system one models. So Jev can't
talk, and that's one of its biggest selling points. What? You see, when you talk to an LLM
like ChatGPT or Claude, you input words and it will output words. We're used to this. But
when you talk to Jev, you do input words, but the output is not words. It's a decision,
which I know it sounds weird. You just have to try. Let's try it together. We'll open the
Jev playground, which is now open to everyone. For a while, they had it closed because it
was so popular. And we'll ask it a simple question. Is this YouTube comment spam? And
we'll put that right in here in the question box. But what YouTube comment? This one right
here. This is a real one. Straight from my comments section. By the way, if you do wanna
use this example, I'll have it all in the description below. And notice we're putting this
in the state box. Now let's run it. Here's the run button down here. Ready? Set. Jev.
Boom. Now I didn't speed it up. It was that fast. And if I scooch this over, you'll see
this is how long it took. And it was like, yeah, it's about 92% true that that comment is
spam. Now at the top here, we switch over to JSON, this is exactly what Jev is delivering
to us. It's not talking to us. It's just giving us a decision. What does that mean? What's
the difference? Why should we care? And before we do that, I have one very important
question to ask Jev, and this question's actually on behalf of you. Watch. The state is I
want my AI agents to reach a few things from my network, my home lab, from anywhere, But I
don't want to give them access to everything, and I don't want to open any ports. This is
you. Right? You got some cool stuff running in your lab, and you wanna give stuff access
to it, and you're tempted just to open a port. And here's the question. Is Twingate a good
fit for this person? Yeah. You guessed it. Twingate is a sponsor of this video. That was
my attempt to integrate this ad and not make you wanna skip it. Don't do it, please. How
did I do? I mean, for real, this is probably gonna help you because you're probably this
person trying to open up ports. You're doing some cool stuff. I get it. Don't expose it.
Let me give Jev some context. Here's what Twingate is. Secure remote access with no open
ports. Give a person, a device, or AI agents access to only the exact things you choose.
Can't do that with VPN, by the way. This is free for home labs. I hope it understands the
extra ease. Let's see what Jev says. Should you use it? Dude, you gotta listen to Jev. 85%
true. That means you have to use it. It's a decision model, and it made that decision for
you. Now this AI agent thing is a true story here. I've been playing with Grok Bot, and
this is a cloud only agent. It lives up somewhere in Elon Musk's house. And I wanted to
give Grok Bot access to some stuff I have inside my network. Not everything. I'm not
crazy, but I have some custom apps that I don't expose to the Internet. But I wanted Grok
Bot to use it, and Twingate gives the most amazing way to do this. They have this thing
called a service account. And when I set it up, I can say, you can only access this one
custom app and nothing else in my network. And when I give this to Grok Bot, that's all it
can access. But it's so sick because my cloud based AI agent can access one thing inside
my home network, and that's stinking it. And to set it up is stupid easy. All you need is
one thing running inside your network. Can be a Raspberry Pi. It can be something on your
NAS. A Twingate connector can run on anything, pretty much. Yeah. Pretty much anything.
And once you have that running, Twingate takes care of the rest. This is like an
enterprise level way to secure yourself, and it's free for home labs. Jev said you have to
use it. The decision's already been made. Check the link in the description. Well, let's
paste the same thing inside ChatGPT. I'll put this into a custom interface, by the way.
Ready set go. Two seconds. Set it with spam, but over here in Jev again. Go. Seventeen
seconds. 91% sure. The speed difference is kind of crazy, and I'm using GPT six Luna
instant. Why is it faster? Because Jev is making a decision instead of giving us a long
drawn out answer. He literally cannot talk to you the same way that ChatGPT and Claude do.
He's actually limited to these three response types. Noul, which we just saw, essentially,
yes or no and how confident it is on that yes or no. We could actually ask more than one
question at once. So look at all these Nouls I have asking. Ready, set, go. See how fast
that was? Another one is choice, multiple choice, asking the question with these options.
Let's try it out. And pretty much instantly, it told us that it was trying to promote
something 98% sure. The third one is score. How positive is the comment? Negative,
neutral, or positive? Let's run it. And I rated the comment as positive. So what? Jev is
giving us a simple answer. Can't ChatGPT just give us a yes or no answer back? Wouldn't
that be faster? Let's try it. Back to my custom interface. Let's try ChatGPT. Oh, yikes.
That was slow. Yes. And then Jev again. So I I think you see it. And this really becomes
powerful when you think about not just classifying one comment, but what if we had to do a
lot? Like, what if we did 100 real comments from my channel? Let's try it out. 100
comments. Ready set go. I mean, come on. Still waiting. So right off the bat, we noticed
two things. Right? Speed and cost. ChatGPT, Claude, and all these other LLMs like it were
built to respond to us with natural language. That's what they were optimized for. But
Jev, it was built different. They were autocompletes. Then, ChatGPT made them incredible
at being an assistant. And, like, a weird kind of, like, doing an orthogonal jump where
instead of making it incredible at being an assistant, we're making incredible at, like,
run the background automation, like, do, like, the boring work type tasks. Jev isn't
talking to you. It's talking to code. People would sit there and they would think of it
like a chatbot, like a ChatGPT. And they would go, okay. So now that this is in my life,
what questions do I have for Jev? And it's like, no. It it won't be used that way. Like,
it's... You're not gonna ask it, like, is this a good idea for me to do? It's... You're
not you're not going to, like, go to it and ask it like it's an Oracle. It is going to be
used inside code. And that's what Jev is optimized for. Well, I think TypeSafe is here to
correct, I will say. And I don't blame any single person except for the AI labs. I think
that overpromise, underdeliver has been a massive issue. It is not anyone who believes
them because, like, what what better do you know? But, like, there's many shapes of AI. AI
is, like, just a interesting, super awesome technology, and there's so many more ways to
expose it to the world than simply, like, building a machine god in a data center and
having it to be, the next species on Earth. That is the real closing that's happening
because we actually want AI to be reliable. And by the way, this is Diogo Almeida,
cofounder of TypeSafe. He actually worked at OpenAI on InstructGPT, the research that led
to ChatGPT. And he left OpenAI because he thought AI could do more. And by the way, this
was the more he was talking about. And the funny thing is we don't really know what makes
Jev better at this. It's closed weights, and we don't know what data it was trained on.
And that is kind of the secret sauce of Jev. All that we do know is that it was optimized
to do this one thing, make decisions. They call this a system one model. It's an idea from
Daniel Kahneman's book. It's called thinking fast and slow. System two is slow, step by
step reasoning. System one is that instant gut call like, yes. Don't think about it. Just
do it. And I'm sure you guessed by now that most LLMs are kinda meant and built to be
system two type things. They think longer. They reason, and that's good for a lot of
stuff. But the thing is you really don't need system two for basic quick decisions. Like,
is password123 a good password? It'd be like using a chainsaw to slice a piece of bread.
We don't need something that heavy. But like all new things, not everyone's a fan. Not
everyone was like, oh, yeah. Jev is awesome. Many claim that it's just like an AI powered
if statement. And you know what? They're not exactly wrong. A way to think about TypeSafe,
especially when trying to explain it to somebody brand new, is to think of it as, like,
smart if statements or smart switch statements. Right? Like AI infused logic gates. In
fact, it was my kid, my 11 year old, that I was trying to explain what our, like, model is
to them a week before we launched. And when I, like, explained it in a much longer thing,
they're like, oh, so it's like a logic gate. Like, it's like a logic gate that uses AI to
decide which path to go. Let's take our password example with password123. You might use
code to determine if that was a strong enough password for your user. That could be an if
statement. It might look like this. If it's over eight characters and has an uppercase and
has a number and has a symbol, it's a strong password. I think you and I both know that's
not a strong password. So in this case, we might use something else called a classifier.
In our example, it could be a specialized machine learning model trained on leaked
passwords. And this would actually be really great at detecting it as a bad password. And
as you can see here, Jev can do the same thing, not a strong password. So, yeah, Jev and
the classifier are doing the same job. So how are they different? Why do we need Jev? We
already had classifiers, these machine learning things. Well, the classifier only knows
one question. We would have to train it on new data to ask a different question. With Jev,
it doesn't have to be trained again. You can simply just ask it another question. It'll be
just as fast and nearly as accurate as a classifier without needing a machine learning
engineer to set up the dataset for you and everything. I love calling Jev a classifier.
People think it's an insult, but only machine learning people think it's an insult. So
Like, if we had classifiers for software engineers, like, holy is that a good compliment?
Okay. Cool. Jev is fast at answering basic questions. It's different from an LLM, but do
you need it? Who is it actually for? I feel like you have simple answer, which is Jev is
for developers. That's the simplest answer. I think there's, like, a longer answer that
Jev is a little bit for everyone because I think that AI has been put... Like, telling a
pretty dark story recently. Take your jobs, kill everyone, etcetera. And I think that,
like, we're, like, back to, like, early Internet builder energy, and this is my dream.
It's better than my dream, to be honest. Like, this part is what makes all of the sleep
deprivation worth it. Okay. So clearly, Jev is marketed at developers. And anytime before
now, I'll be like, oh, well, I'm not a developer, so it's not for me. But guess what?
We're all developers now. All of us are. Show of hands, how many of you have generated any
amount of code with AI? So we're developers. Jev is for us. If we're not gonna be talking
to Jev like we talked to ChatGPT, and it's actually supposed to be talking to our code
instead of us, how do we use it? And, again, should we? Yeah. We have a whole a whole new
world of creators, of, of engineers who, are either mostly or exclusively, you know, using
coding agents. They aren't connected to the low level code. And so if they're not
connected to the low level code, where a primitive fits in is more challenging. One
solution to that is to say, well, I guess we don't actually need you to understand it. We
just need your agent to understand it, which is why we have an official agent skill that
we definitely wanna, like, improve. I love what Ali said. Decision models like Jev are a
primitive that we don't really need to understand. It's helpful, and I hope you got enough
from this video so far. All we really need to know is that it could potentially help us
with our code, our harnesses, or whatever. We just need to be able to say, hey, AI agent,
your AI agent, look at this thing and tell me how can it help? Where in all of our code
that we've made or the things we're doing, where could it help But I know it's always
helpful to see some really cool examples of what people are already doing, like using Jev
in your AI harness to help you make model routing decisions. So similar to what you might
do, I just asked my AI agent, hey. How can we use Jev? And one of those was a model
router. Here I have it set I used OpenRouter and Jev to make some model decisions. Here's
a quick demo. Watch it work. Two plus two, it used a small model. Write a haiku about
coffee. It used medium. Explain BGP. Used medium. Hold on. It's going fast. Prove there
are infinitely many primes. It shows a large one. Just Claude Sonnet 5. So what you're
seeing is Jev is making very quick decisions on model routing in moments you don't wanna
wait. When you ask your question, what is two plus two? You don't want another LLM to sit
there and reason like, okay. Is this a hard question? I don't know. And it might cost more
money, and then it's it's it's so stupid. But Jev's like, easy. Boom. Easy. Hard. Hard.
Like, it's just really good. Now this one, I'm so excited to show you because it's what
I'm using right now, and it's an idea I got from Ali. It's a teleprompter, But instead of
it being all of the words that you say, I I can't work off a script. I'm... This is how
I'm good. I just need to, like, just talk. Right? But sometimes there are, like, bullet
points that I need to hit. Right? I need to... There's, like, 10 things I need to make
sure I cover. So the Intelliprompter just holds those 10 bullet points. Does real time
transcription, that's using ElevenLabs because they're really great at that. And then it
sends that real time transcription every half second to TypeSafe to have Jev determine has
this bullet point been, like, discussed. And for my uses, I only need to know, like, did I
start talking about it? It doesn't have to be even comprehensive. So, basically, have I
started talking about that bullet point? Good. Check it off. And it just... So the... This
teleprompter is like a dynamic display of what I have yet to talk about. It was gonna cost
me something like $30 an hour to run, and I wanted to use it for shows. I do stage shows.
So I wanted to I wanted to have it running for, like, three hours during a show and not
have to worry about it. I'm like, well, this this is just like a personal thing. I can't
pay a $120 for it to run for three hours. Can't remember the exact cost. So I shelved it.
And then when I... The day I learned about TypeSafe, I actually built it as part of my
interview process here, was I revived that project, integrated it with TypeSafe, and
suddenly it was, like, completely reasonable. So I was fascinated by this idea because
it's how I record. So I built it with Jev. Here it is. It's actually happening right now.
It's looking at my script and telling me if I've completed parts of my video. Notice I
have a live transcript down here, and Jev is quickly telling me and checking off if I've
hit parts of my script. So remember this part of the video right here? Jev only has three
answer types. Yes or no, multiple choice, and a scoring system. Let's try another one. By
the way, this is Diogo Almeida, cofounder of TypeSafe. He actually worked on InstructGPT
at OpenAI before ChatGPT. Look at that. So it's helping me keep track of what I say, and
so I don't miss stuff when I'm actually recording, which I do often. Isn't it an amazing
example of Jev? Like, it's checking it in real time. It's quick, but the cost is like
nothing. And by the way, it's not just checking for my exact words. It's checking for the
idea. Did I talk about the idea of that? Because I I tend to ad lib off my scripts.
Another demo I saw was putting Jev into AI web browsing, and it made it super fast. So I
decided to do one with, like, ordering a pizza from Domino's. I'm gonna order a large hand
tossed pizza with pepperoni and mushrooms. Let's see how fast it goes. Ready, set, go. I
noticed it's making the decisions in the terminal right now. I mean, that's it. That was
done. It's pretty fast. Let's try a different order. My favorite type of pizza, a large
thin crust pizza with Canadian bacon and pineapple. I haven't tested this one, so don't
get mad at me don't get mad at me if it doesn't work. Ready, set, and go. Dude, it's so
fast. Wow. It did it. I bet you can't order pizza that fast. And that was fifteen seconds.
Let's try the same thing with Codex. Alright. Open a tab. It's doing its thing slowly. And
that took about a minute. And according to Codex, it took about sixty one seconds. Now a
few other projects I saw that I loved. One was JevGrep. Jev will find the right files for
a coding agent, decreasing the time for it to search. The claim is that it reduces your
coding agent cost by 40%. The repo passed 1,200 stars in two days. Another is Jev in
Hermes, the plugin that will hand yes or no decisions to Jev inside Hermes. And then one
of my favorite ones was the one actually Ali made, Doom. Jev playing Doom. Okay. And I
know you're wondering, all of these people came out with their own decision models. Jev is
supposed to be special, but now we have Clef from Cloudflare. I almost forgot. That's a
local model. I'm actually running that locally here. We got the decisions API that's from
OpenAI. They just announced that at their dev day recently. I'm running a different size
Clef, then I'm running Nimble and Tev, which is from Ollama right now. Also running
locally on my Mac. And what I'm gonna do is run this on 20 real bot comments, a 107 real
fan comments, and see what they can classify it as. Ready, set. I'm excited for this. I
haven't seen it yet. Go. This is fun. Whoo. Alright. 27B is taking a minute. K. Here's the
results. Jev, clear winner. Decisions API from OpenAI coming in at a close second.
Everything else is local, and it's not bad. It also looks like accuracy goes to our cloud
models. The most accurate on the local side was a Clef 27B. Jev is still the cheaper one
as far as cloud goes. OpenAI's decision API is 2.4 times more expensive. And on these
tests, it looks like Jev is more accurate a tad bit faster, but they're kinda neck and
neck. That's Jev. This new thing, this new decision model, this new class of model, system
one, that everyone was kinda freaking out about, and they still are. I find it fascinating
that the devs are getting really excited about this. When I first heard about it, I'm
like, okay. I don't get it. And it took me a minute to dive in and actually kind of
appreciate what it is. And talking with Diogo and talking with Ali and just seeing the
reaction on Twitter made me realize, oh, Twitter, x, made me realize this is actually
something pretty cool. This might be a new class of model that will enable us to do some
really cool things. I love what Ali said about it comparing it to Docker. I'll I'll let
her say it here. I like to, draw a parallel to Docker and, AWS Lambda, serverless function
execution. Both of these technologies, when they were new, they were really hard to, like,
wrap your head around. You can't imagine being in any sort of infrastructure without
having, like, a firm grasp of, like, Docker. Docker is now, like, the main thing we use.
Like, you couldn't imagine a world where developers aren't hosting their apps on Docker,
but that's kinda how it was back then when Docker was introduced. And I had a a similar
experience. I'm like, Docker, what is this? And to, like, understand that and explain it,
it took me a minute. Decision models like Jev might be in that moment right now until we
all become aware of, oh, this is what it can do? Now I have ideas. I could do this, this,
and this, like, an Intelliprompter. That was just one random idea I got from Ali. And I'm
already like, this is pretty sick. I'm gonna use it. Anyway, that's all I got. Let me know
in the comments below. Like, are you going to use Jev? Do you have any ideas for things
like Jev? And also, have you hacked the YouTube algorithm today? You gotta make sure you
do. You gotta hit like, comment, subscribe, notification bell. You gotta hack YouTube
today, ethically, of course. Alright. That's all I got. I'll catch you guys next time.
Hey. You made it to the end of the video. At the end of my videos, like to pray for you,
my audience. It's kinda weird. It's okay. Just go with it. You're not here by accident. I
mean, how often do you make it to the end of a YouTube video? So here we go. One, two,
three, Pray. God, I thank you for the person on the other side of the screen, on the other
side of this camera. I thank you for who they are. I ask right now that you bless them
indeed right now. Bless them and their family. Fill them with joy and peace. And, you
know, this video is about decisions, about about using AI to help make decisions. But,
also, we as humans have to make some very important and often life changing decisions. So
I ask right now that this person I'm praying for, if they're facing a big decision right
now, that you would give them wisdom, that you would give them insight, that you would
allow them to commit their way to you and to plan their way, but trust you to, direct your
steps or direct their steps. Just give them wisdom that decision, God, is some decisions
are really hard and and and and and rough and deep, and others are like, oh, this could be
a great opportunity. I don't know. So, God, just give them wisdom in that. Help them to
walk into it with confidence. And I just thank you for who this person is. Fill them with
joy and peace right now. Fill them with excitement, and I pray ultimately that this person
can know you, Jesus. I ask this in your name, Lord. Amen. Thank you for letting me do
that. I'll catch you guys next time.
