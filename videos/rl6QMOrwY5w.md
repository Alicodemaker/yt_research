---
title: "Why Big Corporations are Secretly Shifting to Chinese AI Models"
link: https://www.youtube.com/watch?v=rl6QMOrwY5w
status: Filed
note: ""
added: 2026-11-24
---

Big corporations are shifting to Chinese models. Uh Coinbase now runs on Chinese AI. They
split their ad bill by approximately half by doing this. Airbnb's customer service runs on
Chinese models. More than half of all open router tokens are currently on Chinese models.
In this video, I'm going to explain why. So, the first thing you got to understand is the
scale. Most people think it's just a couple of startups here and there using these, but
it's only a few people that have actually talked about it. Big chunk of American companies
are now using Chinese AI models for a variety of reasons. Um one of them being privacy,
another being security. We're going to talk that in a second. You know, OpenRouter, for
those of you guys that don't know, is a marketplace that people use to call a bunch of
different AI models through one API. They basically simplify the process of dealing with
AI models by giving your agents a simple replaceable API call format that allows you to
swap it out for whatever model you think might necessitate the task. About a year ago,
American models were about 70% of all of the traffic on OpenRouter. Today, it's about 30%.
In July, Chinese models actually took all five spots of token volume. And they also
carried approximately 58% of all tokens that US companies sent through it. That means that
American companies were preferentially using Chinese models versus their own. If you
compare that to Hugging Face, where people download and reshare open models, um Quen had
over 2 billion downloads this year. That's 2 billion. That's about a quarter of the total
number of human beings in existence. Meta, on the other hand, had only about 230 million.
Because of this divide, a massive amount of infrastructure has actually been built on top
of Quen. We have over 150,000 models that have been post-trained, fine-tuned, and
ultimately modified from the initial Quen branch. Coinbase, Airbnb, DoorDash, Cursor, um
the search engine Ecosia, all of these use Chinese models right now. Amazon, Google, and
Microsoft are also providing Chinese models at scale to customers. So, why is this
happening? Three main reasons. The first is price. The Claude family of models currently
offered by the flagship LLM provider Anthropic currently charge anywhere from two to $10
per million input tokens. OpenAI's flagship models cost anywhere from 10 to, assuming you
use fast mode or ultra-fast mode, $60 per million input tokens. We're not accounting for
output tokens here, which can go as high as $300 per million. But this, for example, is
Kimi K3.1 Pro, which is Moonshot's newest flagship model. Moonshot is releasing the open
weights on places like Hugging Face and a couple of other providers as well. But if you
want an out-of-the-box experience, you can also just pay API pricing directly to the Kimi
team, who host the model, optimize it, and then also run inference on it for you. And
right now, they only charge $2 per million input tokens. If you go a little bit back in
time, you could see prices even lower at 95 cents per million tokens for K2.7 code. I know
what most people are probably thinking. As of the time of this recording, frontier models
from Anthropic and OpenAI are very close to on par with Kimi K3.1 Pro on a variety of
benchmarks. But here's the thing I don't think you fully understand. We're already well
past the point of good enough. Most coding applications do not actually need the most
frontier model of frontier models. What they need is they need something that's fast, and
they need something that is reasonably performant to act as the fingers of a broader hand
that orchestrates things. In this way, Kimi K3.1 Pro and other models like it are a much
more cost-effective way to do the same thing. And you can even fine-tune these models. The
base model intelligence you get out of the box on Kimi K3.1 Pro might look just a tad
lower on benchmarks than, let's say, Opus. And you can download these. I'm currently on
Hugging Face here, which is a website where you can download a variety of open models.
Moonshot says that the full K3.1 Pro weights will land here on exactly November the 4th.
Kimi K3, their previous model, is up right now if you guys wanted to download that. But on
November the 4th, you'll also be able to download K3.1 Pro, assuming you have enough
hardware, and then even fine-tune it to the specific tasks that your company needs it to.
Now, historically, this would cost a lot of money, but big corporations have both the
funds and the wherewithal to take one of these models, spin up their own GPU clusters, or
be more economical in who they're sending their hard-earned money and time to, and then
fine-tune it and train it on tasks that they specifically need. Things like, you know,
Airbnb's customer service, Lindy, which is an AI automation tool that lets you automate a
bunch of business processes, recently moved their whole stack off of previously Western
models to significantly more performance Chinese models. Bunch of people asked why, the
founder Flo explicitly said, "Well, you don't need God to write your email, do you?" And
that's more or less what we're getting at. You don't need the greatest and best generation
of models in order to do most business tasks. And people are slowly waking up to the fact
that the capability has moved far beyond what people are using it for, especially in most
consumer applications. The next big reason is control. One thing that a lot of big
companies are worried about is large language model companies in the West like Anthropic,
OpenAI, Google DeepMind, and so on and so forth, technically have access to every query
that any developer has ever sent to them. If you're working on something that is
extraordinary data-intensive, let's say something that is super private and something that
you don't necessarily want to share. It's your own intellectual property, it's your own
SOP or process, and it's very unique to your company, it's how it makes money. Well, you
might just be in a situation where, by working on what you want to work on with an
American model, you're actually giving it all of your sensitive IP and information. It's
not rare. This has happened a couple of times now where, you know, a set of researchers or
a set of theoreticians were working on answers to very difficult problems, like a recent
Millennium math prize problem, and then a couple days ago a large frontier lab posts the
solution, almost like it's a magical coincidence. In that way, large language model
companies are actually actively soaking up all of the moat, and then using that moat to
train the next generation of models. Well, the reality is big companies have a lot of
financial incentives, and they don't necessarily want to share those incentives or upside
with AI companies like Anthropic or OpenAI or Google DeepMind. What they would prefer to
do is keep their intellectual property, keep their SOPs, and sort of private workflows and
ways of doing things, and instead just download open weights models like Kimiko 3 and have
them run for them. Because they're open weights, because they're on their own devices,
because they control the whole fine-tuning stack, they don't need to worry about somebody,
I don't know, leading the legal department at one of these large language model companies
creating some new legal product based off of their own legal workflows. Basically, despite
the fact that everybody, myself included, calls them Chinese AI models, you don't actually
have to send your data to China in order to use the AI model. Contrast that with
Anthropic, OpenAI, Gemini, and so on and so forth, and you kind of have to send your data
at least outside of the bounds of your business, maybe not the country, but certainly
outside of the bounds of your company in order to use it. Now, if you don't believe me,
you can actually go and use these Chinese AI models right now, and you can test it for
yourself. I'm currently on the Kimi homepage. You can get to that at kimi.com or kimi.ai.
And just like you see ChatGPT, Anthropic's Claude, and so on and so forth, you actually
have an interface that looks just like this. So, hey, how is it going? And you can see
they have a cute little thing that's kind of reminiscent to X's Grok bot. I'm going to ask
it to build me a simple landing page for a hypothetical coffee mug. You can actually click
the thinking tab and see what is going on under the hood reasoning-wise. And yeah, there's
really nothing special going on here. I'm currently running this using the Kimi chat app,
which means that the data that I am working on is technically leaving the confines of the
country. It is currently being sent over to, presumably, China. Depends on where they have
their GPUs and their inferences being done. Um, but this is something that you guys could
very quickly internalize in your company, assuming that you are a big corporation with a
few hundred thousand dollars to spend on localizing and making inference run within the
confines of your business. Now, you can see it's actually going through and writing all of
the code. It's even designing the SVGs in a super clean, extraordinarily succinct way.
None of this stuff is coming to me, by the way. This is all just a reasoning tokens. One
of the reasons I like using Kimiko 3.1 Pro specifically is because the reasoning is a lot
clearer to me than a lot of what's going on with, you know, Open AI's models, let's say,
or Anthropic's models. If you guys have ever looked at like GPT-OSS-120B and expand the
reasoning, it is freaking bonkers. I have no idea what this thing is saying. But this is
still very much like in English. Okay, so it's actually going through and it's building me
the SVG of the landing page. As you see, it's pretty cute there. We got a little coffee
mug. And this is actually being built directly in the browser experience. I mean, you
know, obviously I'd prefer an actual image of some hypothetical mug. I'm not going to lie,
this is pretty damn clean. If your job is just designing simple and straightforward
interfaces like this for a company internally, do you really need, you know, the next
latest and greatest Gemini model? Or is something like Kimiko 3.1 Pro totally fine? So not
only is it cheaper and faster, you also get it totally 100% localized. Anyway, I know most
people are going to accuse me of glazing at this point, but yeah, Kimiko's awesome deep
seek pretty cool. Obviously, they have some quirks and there are some questions as to how
these were trained initially, but models like this are fueling the next generation of
corporations. And because we're fine-tuning them, you actually achieve far better results
on specific tasks, usually tasks that are highly wrote, of which a big corporation will
have a lot of data and examples of of of being done. So what should you actually do? Okay,
here's how I would decide if I were running AI inside of a mid-sized maybe big big company
today. Um first, I would build infrastructure inside the company that allows me to swap
models at will. So I'd actually build some layer, just like Open Router, within the
business that at any point in time I could press one button and then all requests could be
sent to a different model provider, presumably with the same request structure, reasoning
tokens, efforts, and so on and so forth. The idea is you want to be able to choose the
best and highest performing model for your needs. Second, I would start all of my requests
with the most intelligent models possible. What I mean by that is just look at whatever
new benchmark or new model drop just occurred and try routing a request to that smartest
model. Then I would evaluate and see, can that smartest model do my task? If the answer to
that question is yes, then what I do is I'd roll it back one generation. And then see,
okay, now we're back one generation, things are probably cheaper and probably a little
less performant. Can the model still do my task? If the answer to that question is yes,
then roll it back another generation. Continue doing this process until you get to a point
where the model can no longer do your task at the level of quality you within your
organization believe it needs to. And then if the level of model that is doing that,
presumably a Western model, is at or below the level of the best Chinese model on the
market that is also open source, then make it open source. It really doesn't have to be
more complicated than that. Go download, you know, the open weights of Kimmy. Obviously
verify you have the infrastructure or the means to acquire the infrastructure in the first
place, but go go get it, actually get it up to speed on some infra, optimize it if you
need for speed or performance, and then even fine-tune it if you want for better
performance on a variety of tasks. Not only are you not going to be beholden to a major
large language model company in the West, you won't be beholden to anybody. Essentially,
you will have your own brain operating in your own server acts. And that is worth more
than virtually any intelligence upgrade because anybody could pull the plug on you at any
point in time. Better to rely on your own hardware or software than somebody else's.
Hopefully, you enjoyed this video and market opportunities are increasing in both
frequency and magnitude. They're also occurring a lot faster and for shorter periods of
time. If you want to learn how to take advantage of these market opportunities and build a
business doing so, definitely check out Maker School down below. It's my 90-day
accountability program where I'll guarantee you your first paying customer for an AI
automation service in that time period or I'll give you your money back. Aside from that,
please like, subscribe, and leave a comment down below with what you want me to talk about
next. See you later.
