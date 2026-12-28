Rino de Boer's course, lesson 23: Building a lead management system. Saved with permission stated by the user; names of students removed.

<b>Building a lead management system</b>

ai prompt to build the lead system (customize it per project)

```yaml
This website has a valuation form titled ("x") that is built with Fluent Forms. I want a simple lead management system, so the client can follow up on every valuation request without leaving WordPress.

Build it as a small, separate snippet in Fluent Snippets. Keep it self-contained, so it can be switched on or off without touching anything else.

Where the leads come from
Every submission of the valuation form in Fluent Forms becomes a lead. Read the data from Fluent Forms.

The plugin
Add a "Leads" item to the WordPress menu on the left. The plugin has 3 tabs at the top: Leads, Statuses and Access.

Tab 1: Leads (the page you land on)
- A clear overview of all leads, newest at the top. Each row shows the name, neighborhood and the date it came in.
- On the right of each row is the status. The client can switch it right there, without opening the lead via a little dropdown.
- Clicking a lead opens its detail page.

The lead detail page
- Shows everything the lead filled in: neighborhood, type of home, bedrooms, timeframe, address and contact details. Email and phone are clickable.
- Has the same status switch as the overview.
- Has a notes area where the client can add notes about this lead.

Tab 2: Statuses
People with access can edit the statuses here: rename them, change their colors, add new ones and put them in order. Start with New, Contacted, Visit planned, Won and Lost.

Tab 3: Access
A field where you can add WordPress users who are allowed to see and use this plugin. Administrators always have access. Everyone else does not see the Leads menu item at all.
```

ai prompt to make the lead system look good

```yaml
Improve the interface of the Leads plugin.

- Hierarchy: the most important information (name and status) stands out, secondary information (date, neighborhood) is smaller and softer. Show each piece of information once.
- Clean: remove any unnecessary data or explainer fields. Only keep the essentials.
- Colors: make sure the main plugin colors are adopted from the WordPress profile.
- Buttons: one clear main solid button per screen (filled), other actions outlined or simple underlined texts. A delete button is red outlined and turns red on hover, and says what will be deleted in a popup warning.
- Interaction: every clickable thing has a hover, focus and disabled state.
- Feedback: after changing a status or saving a note, show a small "Saved" message so the client knows it worked.
- Loading: make sure the plugin doesn't have to reload when you switch tabs.
- Status colors: show statuses as small colored pills, and make sure the text on them is easy to read.
- Spacing: use one consistent spacing scale, and give table rows room to breathe.
- Empty state: when there are no leads yet, show a friendly message instead of an empty table.
- Icons: keep them the same size everywhere, similar size to the body text.
- Top bar: ensure the plugin has a clean top bar with a title on the left, which is "Leads", and then the menu items on the right.
```

```yaml
Welcome back to probably the last episode of week three. We have already built a proper website, but there's still one thing missing. And that is an easy way for our client to manage the incoming leads. So we have this form on the website, the valuation form.

It's a two -step form. And everything goes through Fluent Forms. We have learned how to do that, how to set up the emails, that was not easy, but now we do have a proper system and this data is already saved in the database, but this is not really a place that allows your clients to manage this lead. For example, it doesn't have statuses.

Well, okay, it has a few statuses. Fluent Forms comes with this, but for a real estate agent, they probably need different statuses. And if you want to edit these statuses, well guess what? That's a pro feature.

And so I don't know if you remember it from one of the demo videos before, I think in week one or two. I show that I built a lead system, a lead plugin for my other clients. So here you can see an example of that steel beam website that I made. Do you remember this one?

So this is basically a lead for this business. These are all the leads. These are the statuses. This is completely customized.

So building a plugin like this is super useful, much better than them having to mess around with Google Sheets and all types of stuff. So that's what we're going to build. So we're going to build a system like this. But before we're actually going to add the prompt, I just want to emphasize this is a business opportunity, guys.

This is one of these things that was not possible before. This is how you differentiate yourself. From people who are just generating a few pages with AI by building a lead management system, a custom CRM for our clients. This is incredible.

And so I have prepared a prompt. This is not a prompt that would work on any website. This is a prompt that would work on the LARC line website. But let's say that you do have a similar project, you can absolutely use this as a starting point.

It's not that long. It just basically says that this website has a valuation form. With the name that is built on Fluent Forms. I want a simple lead management system so that the client can follow up on every valuation request without leaving WordPress.

I'm telling it here to build it as a small separate snippet in Fluent Snippets even though it is a plugin. So in this way we can basically turn it off in two ways. We can turn off the snippet and also turn off the plugin. You don't have to put it as a snippet but I like to keep things organized in the snippet plugin.

We tell it that the lead should come from Fluent Forms. That's where the data lives so that we don't get duplicate stuff in the database. Make sure that you add a lead item on the WordPress menu on the left. It has three tabs, leads, statuses and access.

I want to let the client edit that. And then it just explains what the tabs are. So tab one is that overview of that list. When you click on one of these items, you get more information.

On the Statuses tab, you can edit them and we will start out with these Statuses which are relevant for a real estate business. And then the access like the other plugin that I had so that you can decide who has access apart from administrators. You could also change this prompt and say like every user should be accepted. Even if it's an administrator or you could use checkboxes.

You can change this prompt however you like, but I'm going to run it with this prompt. So let's just go and I will start a new chat for this. So I'm just gonna click on my project. And I'm just going to put it in here.

It should still be connected and everything and should have enough information to get this started. What model will I pick for this? Honestly, I think Sonnet 5 .5 medium can pull it off. It's a very clear instruction.

There's not a lot of nuance needed. And again, the bigger models are better at reasoning. The They're not always better at development tasks, so don't waste your tokens for nothing. Maybe I'm gonna regret it.

We'll see. Let's run it. Okay, that took around 9 minutes. It says the lead snippet is installed in Fluent Snippets as Larkline leads.

Perfect. I cannot wait to check it out. So now if we refresh, we should see something here on the left to give it a refresh. And where is?

Probably maybe... And that is not visible. What is happening? Another refresh.

Okay. Hey Claude, that sounds really good, but I really cannot see it. In the WordPress menu on the left. Did you edit somewhere?

Or is it not just turned on yet? So let's go to snippets. It says, Larkline Leads, no it's definitely on. Okay, well, Claude was contemplating for one minute.

It said it made a mistake. I'm also showing that sometimes that happens. You think it works, but Claude also messes up. That's why I don't fully trust AI.

That's why I don't vibe-code everything. Claude was confidently wrong. So let's now give it a refresh. Okay, this is not good.

I'm just giving in a screenshot and says, what have you done? I broke the snippet when I tried to fix it. Oh no shit, okay. Let's give it another refresh.

Okay, I don't know what's happening here. So let's just go to WP Admin. It is still broken. Please double check your word Tri -Harder.

Now is the moment where I'm gonna switch to Opus because this is not good. It is not good that this happens but it doesn't mean that the whole website is broken guys. You will see it will figure it out and everything will be fine. Okay after one minute it said now it's done yeah okay refresh we'll WordPress is back.

We can take a breath again. And what do I see over here on the left? A Leads tab Great, so it has been fixed. That was a little bit scary, but it is fine.

So let's now click on leads and let's see. Okay, we have a very basic looking CRM. This is the first lead that is coming through. We have a drop down over here.

As I asked, directly editable from here. This is all default WordPress styling. It's not beautiful. But hey, this actually works.

Amazing. You can add a note in here. Let's test that. This is a test note 1.

Let's edit. And yes, it is saved. Let's also change it to, for example, Contacted. It is immediately saved So let's go back to all the leads.

There we go. Beautiful. Rank Math, we don't need this right now. Let's go to Statuses and we can change the color here as well.

So let's try. To change that to something like orange. And then let's go back to leads. Yeah, now that color has changed for that status.

So that works. Let's also try to add a status. For example, Fridge. I'm going to make that like dark blue.

Let's save it. Let's change the order to something like this. Let's go back to lead. So now we should see Fridge.

Yes, and it should be Dark blue and then one should be green. Lost. Should be red Perfect. This seems to work in an access.

No extra users yet. Administrator always has access. Okay. So here we can choose a user but on this website we probably don't have any other users so that's why there's nothing showing up there.

But that's definitely something that you should test so what I often do is I just make a test user for myself. I'm just calling that like Rino Editor. That's what I often do. I give it like my personal Gmail.

By the way guys, you have seen this personal Gmail a few times. Do not contact me on that. You will not get a response. You can just use my Living with Prom's email address.

So let's add an editor user for myself. I have already copied the password, but I'm gonna also make sure to send a test email. To see if our FluentSMTP still works. And yes, look at that.

Now that is also arriving. So let's actually try to log in there. Okay, so this is what we see when we log in as the editor role into Larkline Estates. We see all of these things.

We don't see everything. And in week four, we're going to actually customize that. I have a solution so that you can decide exactly what your client can and can't do. In this case, we wanted to test whether the editor role, which can be your clients, has access to the leads.

So we're going to go back to our new leads plugin. We're going to go to access and now here I should be able to edit. That Rino Editor and there we go. Save the access.

So now if I go back to my Rino Editor one and I give it a refresh, we should be able to see the leads popping up over here. So that actually works really cool. So you see you can just add a bunch of features to it. But hey, this plugin looks very ugly.

And so I also prepared a prompt for that. This is like a generic prompts. To make it a little bit better. So I'm also going to copy that and go to Claude.

Hey great, it works again. Thank you, I tested everything. But I do want some improvements. Paste that prompt in here.

For this one, Sonnet is good enough. So yeah, let's see what it's going to do now. So yeah, that was quite scary but let's be honest, sometimes when we are messing around in WordPress, also something breaks. Again, it doesn't mean that the whole website is broken.

Sometimes there's just one small thing that needs to fix. Sometimes you need to reprompt it a few times. And apart from that display mistake, it did one-shot a CRM plugin. And now we're gonna give it one more prompt to make it look more pretty.

All right, that took around two minutes. It says the new interface is live. It has done a lot of stuff. I don't want to read all of it.

I just want to see it. So let's go and give it a refresh and look at that. That already looks a lot better. It's still quite basic and I could make it even better.

But hey, the menu here on the top looks much more modern. I don't like it that this one is not middle aligned. So yeah, that's just one prompt. Let's see if this one still works.

Oh, whoa, look at that. Did you see that? Well, there's like many asterisks. For like a few seconds.

Let's go inside to see if that also is better. Okay. Yeah. So now it's more modern.

It's nicer. The only thing that I would change is just say that the actual content should sit in the middle. So let's do that. Great, this is much better.

Can you make sure that the actual content sits in the middle of the main container? Because right now everything is still left aligned. Let's go to Statuses here. That is also a much more modern design.

Looks better and access as well. Look at that, much nicer. And I'm sure many of you will also see a few things you want to change, but the idea is clear, right? You can make your own plugins by just prompting it.

Everything is inside of this snippet so you can actually check the code if you're interested in that. It is 810 lines of code which is fine to live in one file and it actually didn't turn it into a plugin. I think my instructions were not clear enough. But honestly it's fine.

It's now just a snippet. It's not a plugin over here. Again, the only reason why you would turn it into a plugin is when it would become really big and it would have multiple files. But even then you can still use snippets to have multiple files in here.

So don't overthink that. So yeah, I think it's pretty cool that we made the custom plugin now. Now it's all center aligned, which looks a little bit better. So play around with this.

It will be really cool to see some of the results from plugins that you guys are building inside of the community. So now it's your job. Run the first prompt of the CRM, run the second prompt with the interface and. Then lastly, oh, test it, I didn't do that.

So let's ask Claude, can you fill out the form on the front end of the website so that we can actually see if the new leads are coming into the plugin? I almost forgot to test it. And Claude is filling it out right in front of our face. Yes, and now it should be in.

I don't even have to wait for the answer because I saw what it's doing. So let's go back and let's just click on the leads plugin again. Yeah, now we can see that the new one has been coming in. Claude Test Lead.

How cool is that? And it should of course also be inside of the Fluent Forms. Yes, here we can also see that one. Claude Test Lead.

So it's coming into Fluent Forms and then the leads plugin is reading that data. So we have a custom interface. The client never has to see Fluent Forms. It only has to see the leads plugin.

Let's go back to my client login. So let's refresh it. Yeah. So the client doesn't see anything.

I'm already seeing that in chapter four, I probably want to turn off the ability for the client to see a Rank Math SEO and I think clients should see that. Also stuff like tools, we're going to clean that up later. For now, this episode has been a success. I hope you found some value in this episode and I will see you in the next one.

```
