Rino de Boer's course, lesson 13: Choosing your MCP. Saved with permission stated by the user; names of students removed.

<b>Choosing your MCP</b>

<b>Quick tip abt novamira and wp links structure</b>

- By default, WordPress often has its permalink structure set to "Plain". This means you'll get a connector URL that looks like this:
  - /index.php?rest\_route=/mcp/novamira-oauth

  Instead of the preferred URL:

  - /wp-json/mcp/novamira-oauth

  The first URL format doesn't always work properly.

  To avoid this issue:

  - Go to Settings → Permalinks in your WordPress dashboard.
  - Change the permalink structure to "Post name" or "Custom Structure".
  - Click "Save Changes".
  - Continue setting up your Novamira connection.

```yaml
All right, everybody, welcome to another episode. We need to now choose our MCP plugin. We have a WordPress install ready. I hope you have one ready. Now we need to get our MCP plugin so that we can connect our AI to WordPress.

Here I'm gonna explain why I use Novamira. What does it actually do? Because I can understand, it is a little bit confusing. I saw this question in the community. A student said, is an MCP something like Zapier, which is like an automation? Makes sense because with automations you're also connecting two tools to each other.

What is Novamira's role? Or is it essential? What is an MCP? Let's first tackle that question so that we understand what these MCP plugins are actually doing. Without an MCP, your AI basically stays outside. So you can of course chat with Claude or ChatGPT and you can ask it what to do.

But there's no connection yet to your website. It cannot really act within your website. You can copy and paste certain codes, right? And then put it somewhere. But it can't really see your website because it's not logged in. So an MCP is kind of like your AI basically logged into your website, but then not via the human login form, but kind of like a backdoor made for AIs.

It can do all kinds of stuff, right? It can create pages, read stuff that's on your website. It can fix stuff. It can check the result. Can check the code. That question from a student made a lot of sense because we already have all of these automation platforms, right?

Like Zapier, this is the most popular one I think, that allow you to connect, I don't know, your websites to Slack or to Google Sheets or to any type of tool, the big difference between an automation platform like Zapier and an MCP you're basically setting up one step, once somebody fills out this form, automatically add a row in the Google Sheet with the submission. That could be an automation, right?

But it's always the same thing. This is possible by the way because of APIs. So this is what companies do. They basically say like, okay, here are all of the things that you can do. And then on these automation platforms, you can use one of these APIs.

So these kind of doors, then it can do one specific thing and it's always the same thing. If you want to do something else, you have to build another automation. On Zapier, these are called Zaps, most automation platforms, they are called workflows or something.

So every workflow is like same input, same output. It gets triggered by a certain time or certain action. An MCP is much more powerful because with an MCP, a whole list of these things that you can do. And then the AI, Claude or ChatGPT, decides which ones it needs.

Is of course possible because these AI are intelligent, right? They can decide like, hey, this user is now chatting with me and asking me to create a page and then read the content that's on the page. It's going to use this one first, then this one, and maybe it will also upload an image that you put in the chat.

So it's just picking all of the tools it needs from that application. And therefore it's very different from an automation where an AI cannot do that. It's just One is always the same steps, right? With an MCP, basically give a whole bunch of tools and then the AI decides which one it's going to use for this specific prompt.

And so technically an MCP is just a connector, and then these bubbles you see over here, these are abilities or tools. The MCP exposes them to your AI to do certain stuff. MCP plugins on WordPress make that connection available, and bring a whole bunch of abilities. But here's where it gets a little bit confusing.

WordPress by itself now also ships with a few abilities. Plugins can also ship with abilities. For example, I shipped Pencilino myself with an AI ability that allows it to read the comments and the edits and the instructions, every plugin now can add an ability so that other AIs, if they have a connection via MCP, can do stuff within their plugin.

To make it even more confusing, some companies, even ship their own MCP connector in combination with their plugin. So for example FluentCRM, the actual plugin that runs on this website that allows me to send emails is what I use for email marketing, right? So now they have their own connector and they just want to make it easy for you but the MCP itself is not the interesting thing The interesting thing is what type of abilities do they ship with But it also doesn't hurt to have multiple MCP connections on the website.

But that's of course not what you want. It creates chaos. So it's better to just have one very powerful MCP that can do a whole lot. That's why I like Novamira, because with Novamira, it basically lets you do anything. It ships with a whole bunch of abilities, and it allows you to edit the PHP, like I said before, and then you can basically do anything, right?

So you have full control, but there are also other MCP plugins. For example, EMCP, I tested this one myself. There's a Lite version available on the WordPress repo, it's quite new, but it also ships with a bunch of abilities for page builders, for example, WooCommerce, right?

And this one is a little bit more limited, it's a little bit safer. This is where I actually see a possibility in the future maybe to have a specific MCP connector plugin for clients that they can only do some basic stuff, right? A blog post, right? So then they can actually use ChatGPT to update the website.

Do the crazy stuff that we can do. So yeah, I just wanted to show that there are more options. You can even go to the plugin directory and search for MCP, and you will find even more MCPs. This one also is popular, Easy MCP AI.

It also ships with a bunch of abilities. Probably even better than the EMCP but I recommend the EMCP because I've used it myself, I haven't used that other one, but I put the link in here if you want to check out other MCP plugins, you can. I like Novamira, I've been using it from the beginning.

A Pro version, but you don't need that to follow this challenge. It is nice though because it ships with even more abilities. You can check that out for yourself but you just have to understand that plugin ships with certain abilities which allow your AI to do certain stuff. And with Novamira you can do everything.

So that allows you to also make custom plugins. So if you decide to use another plugin can run into limitations and it can happen that you cannot do everything that I'm about to share in this program. Now I also got some questions about the official WordPress one because WordPress.org actually brought out an MCP Adapter plugin themselves right so why not use this one because this is the official one this one is quite limited and this is typical WordPress they want to create a very safe plugin for everybody.

For some reason this looks very much like the Squarespace logo. Did I use the Squarespace logo? Okay, no. It really looks like the Squarespace logo, don't you agree? Anyways.

Limited, so you can use it, but if you use the official WordPress MCP, then you can only work with the abilities that they expose or abilities that plugins expose themselves. But MCP is kind of like a new technology, so many plugins don't have a lot of AI abilities yet this is happening now okay it's becoming a thing that the bigger plugins are shipping with abilities so that AI agents can do stuff with it because we're going to a time where you know the AI is going to do more and more and more so maybe in the future this will be better but for now it doesn't have enough power again that's why I like Novamira but now you understand the difference there are different MCP plugins they ship with certain abilities, some of them are more powerful than others.

The MCP itself is just a connector. If you add two MCPs on a website, it doesn't make it more powerful. What matters is the abilities that it ships with and plugins themselves can also have abilities. I hope that answers the question that a student had.

Without an MCP, your AI cannot do a lot so it's an absolutely essential tool to develop with AI. Two things you should know when working with MCPs, AI can forget that it can do stuff with MCPs. I've had this like already, I don't know how many times, too many times, where I ask Claude like, hey, can you make this change on this website?

And then Claude will be like, yeah, sure, I will try to log in via the browser. And then I'm like, no, you're not a human, Claude. Just use the MCP. Then Claude is like, oh yeah, you're right. I could also use the MCP. So sometimes it tries to log in via the browser, but then you have to remind it like no, use the MCP.

It's kind of like the backdoor for AIs. That being said, sometimes using the browser is useful what I sometimes do is that I let Claude check my Google Chrome because then it can actually see the page that it developed. It can take screenshots and based on that, it can improve.

So I'm not saying I never use the browser but to make changes, it doesn't need the browser. Okay, another thing you should know is that with Novamira, I don't know if this is the case with every MCP plugin, but they can disconnect and that is for safety reasons, so that if you connect your MCP now, your AI doesn't have access to that website in one year from now, right?

That's not what you want because you're probably going to forget what website you connected. So it immediately cuts it off after two weeks of inactivity, not after two weeks, after two weeks of inactivity. Right? So if you keep using it, it's fine. If you don't use it, you have to just connect again.

And I'm gonna show you how you can connect. So let's go.
```
