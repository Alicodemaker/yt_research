Rino de Boer's course, lesson 28: Keeping your site secure (part 1). Saved with permission stated by the user; names of students removed.

<b>Keeping your site secure (part 1)</b>

```yaml
Welcome back. In this video, we are going to talk about security, a topic that many of you had questions about and it makes a lot of sense because in this time, it feels like the risk is a lot higher because of AI, but it is a little bit more nuanced than that. It's not that the danger right now is super big and it was low before. Many of the plugins that we actually paid money for in the past had vulnerabilities.

And even the best developers didn't always notice them and sometimes this is just a lack of skills on developers because it's also not the case that every developer is a security expert. And in many of these plugin companies, these managers are pressuring the developers to work fast. to compete with other companies. So not everything is always properly checked. But on WordPress there's also the problem that there is many different plugin companies and these companies don't always talk to each other. but we install a bunch of plugins on a website and that code is not always compatible.

So that's why I'm so happy with what we're doing now because we are minimizing the amount of plugins in general and now with companies like Fluent, we can have a lot of plugins from one company which minimizes that risk. But again, plugins had vulnerabilities for years. And now AI is actually finding these vulnerabilities. So it's quite interesting that AI is finding vulnerabilities that humans didn't find for years.

I've linked some articles here and lastly, it's also not the case anymore that there's still a lot of humans who write code manually and then you have AI writing by itself. No, the developers are using AI everybody or Almost everybody is using AI. So it's also not two worlds anymore. And like I wrote over here, nobody writes perfect code, not people and not AI.

What matters is who finds the holes first. And again, AI is really good at finding those security holes and fixing it. So everybody basically got superpowers now we just need to keep our side of the sword sharp. And the people who are not doing that, and just blindly trusting AI and using these platforms where AI does everything, yet they basically have a sword that is not really sharp, but the hackers do have a sword that's really sharp, because they are focused on hacking.

And that's why many hackers are winning. And I don't understand everything about security. You also probably don't. That's why I teach the hybrid approach.

We use a trusted system like WordPress with trusted plugins for the risky parts, for the critical parts. And then we use AI for the lower risks part. So for the front end, for the smaller functionality. If you've paid attention to the plugins that I have developed and released, these are not high-risk plugins.

Generating some theme templates doesn't necessarily make your website less secure. And then together with a good security plugin, we have a much more solid package than people who just vibe code everything, right? This is how we keep our side of the sword sharp. And what's also good to separate in our minds is that not every website is a high-risk website because if a website is just a simple portfolio, maybe a blog, a brochure website, what is the data that can really be stolen?

Maybe the website can get hacked and then you need to restore a backup. Maybe if it's completely gone, you need to regenerate some stuff with AI. It's not the biggest deal in the world, but if you are processing customer data, these can be form inquiries, right? Accounts from people, bookings, orders, personal details, That's where you need to take more care.

That's why in the CRM episode, I didn't just vibe code to whole forms. I used a proper form plugin and then the CRM that we built, it loads the data in so that I can outsort that responsibility. So I thought about a way to visualize this, like how can you even explain security? And I came up with this analogy, it's not the perfect one but... is quite good.

So imagine a street with houses and you are not the owner of the house. There's one owner who owns the whole street or a building or something like that, right? There's one owner... And your home is one of the homes.

That is your website, right? So we're comparing a home with a website for this analogy. So the landlord has keys to all of the houses. So you want to pick a good landlord and the landlord in this story is the hosting company.

He has the master key. That's why I said if you pick a crappy hosting company, that does not take security seriously, they're not so innovative, they're not on top of their stuff. That's the equivalent of a landlord that just leaves the master key in the supermarket and then somebody can steal it and go into your house. So it doesn't matter how good you secured your windows in your front door, once somebody has that master key they can get in.

That's why I personally like hosting it because I think they're always on top of their stuff but there are more great hosting companies that take security very seriously. And so let's say that you picked a good landlord, then the second layer is of course your front door. You want a good lock, so that is basically the login of your website. The front door, and you can secure it in multiple ways in the same way as with a house.

You need a very good key. That is the password. If you have one of these old school keys that is easy to copy, that's not a good idea, right? Same with the password.

Two-step authentication. Limit the login attempts. So this is the equivalent of having a security guard in front of your house. And if somebody tries to open your door for like longer than one minute than the security guard steps in and say, hey you gotta go away.

That is limiting the login attempts. How many times people can try to open your door within a certain amount of minutes. Give users only the role they need. So not everybody needs admin access, right the front door of a house is not a good analogy here because with the front door you can go into the whole house but you get the idea.

Then the windows. A thief can get into the house by the windows. So what are the windows? Those are other people's code because you didn't make these windows yourself.

You kind of bought the windows from a different company. So these are like the different plugins and back in the day the themes but also WordPress itself and an outdated plugin is kind of like a window that's easy to open. So you got to make sure that stuff is up to date. Delete old themes.

Make sure your PHP version is up to date. If you have a good hosting company, they will do that automatically for you and then you have the crazy stuff you build yourself. Like this extension you put on top of your house. It has a little window, but it's definitely an entrance to the website.

This is basically that CRM plugin that we made together. So the custom snippets or custom plugin or the theme. And the way we are doing it in this course is lower risk. It's on the roof.

It's not easy to get there. But it's definitely still a risk, but more like a lower risk. And I'm going to share my security skill with you to make sure that you can check whether this part of your house is safe, but also this part and this part. And let's say that a thief gets into your house because no system is waterproof.

What do you do then? Well, there's generally three ways back. First, you can ask your AI to fix it because if your AI is still connected to your website via MCP, while your website is hacked, that can happen. Hacking doesn't mean that your MCP connection is broken, right?

Then you can just ask your AI like, hey, I think my website is hacked. Can you check what's going on? And can you let me know and maybe propose a fix? AI will probably be able to find the solution and fix it.

But if your MCP connection doesn't work anymore, you can, if you have a good hosting company, go to your hosting company and ask for their AI fixer. So more hosting companies right now have like an AI chat and they can actually get into the code of your website and see what is wrong. That's one of the reasons why I like hosting are because they have this kind of system. They use AI now to analyze your website and then it can also propose a fix and execute a fix.

So this is a layer above that which is really nice and then of course backups. Do not pick a hosting company who does not Offer backups is really important because then you can always go back to an earlier moment with a real house You don't really have a backup, right? If somebody steals your TV your TV is gone, so a backup is really really useful. So what are the reasons that WordPress websites actually get hacked?

The most common reason is just outdated plugins. And it's very important that you keep things up to date. Because if a company finds a vulnerability and they want to protect their reputation, they will bring out an update. An update is not always a new feature, sometimes it's just a security patch.

Second reason is that the firewall is not good enough, so this has to do with the hosting company. The hosting is that first protection layer. Then, weak passwords. This is just because humans are lazy.

They don't want to set up a great password or manager password manager. This is of course not a good idea. Always use great passwords. And the last one is pirated premium plugins.

So there are these shady websites. You can get premium plugins for a very low price. Do not do that, even though it sounds like a good deal or it is actually a good deal, you're going to pay a price when it comes to security. These plugins are called Nulled plugins, so they are a big risk for security.

And as you can see, many of these things are not because of AI. These things were here before AI existed. AI can just take advantage of the vulnerabilities faster. So yeah, in order to make sure that our house, I mean, website is secure, I built a security skill, it asks a few questions, the AI handles all of that, it gives you a report and things that you can improve.

But before you do that, I'd highly recommend to install a security plugin because the security skill asks you for features that are probably in one of the top security plugins. So these are the security plugins that I have used myself. and are good. But as I said before, it's a good idea to not have too many different companies on one website. Therefore, I like to use the security plugin now. from FluentAuth.

This is the one that I have used for the most time in my last 10 years. This one was called Solid Security before and before that it was called iThemes Security. They changed owners already two times. Now it's owned by the Cadence company.

This is a good plug-in. This one is also good and Wordfence is the most popular one. Many of you already know that and this one does a little bit more but it's also a little bit heavy. I've heard some people complain about this so for now I'm going to show you how to work with FluentAuth and again I'm not paid to say any of this with all of these options you are good.

Then features, how do you protect your house? Limit the login attempts, like I said, that bodyguard that sits in front of your door, that makes sure that not a guy can try to open your lock for the whole night. He only has one minute. If he cannot open it, he will be pushed away.

2-step authentication, sending an email with a code or an authenticator app, turning off an old feature in WordPress that is often used to guess passwords, hide user names so that people cannot easily find the admin name and verify email addresses on setup. So if somebody makes a new email or tries to make a new account on your website that they need to confirm it with their email and bots often don't have an email address so this is another layer. So if you turn all of these on, your front door is much better secured. Many of these security plugins will also recommend you to keep applications passwords off.

But this is the one you need to keep on because otherwise your AI cannot connect to your website anymore. And I realize this episode is already quite a few minutes long, so let me split it up. In the next one, we're going to install FluentAuth and install my security skill.
```
