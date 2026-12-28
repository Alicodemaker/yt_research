Rino de Boer's course, lesson 27: A clean experience for your client. Saved with permission stated by the user; names of students removed.

<b>A clean experience for your client</b>

ai prompt to create client dashboard

```yaml
I want a clean, simple experience for the real estate agents on this WordPress site. An agent should never feel like they are in WordPress.

1. Create a user role called Agent, based on Editor. Take away everything they don't need: no pages, no posts, no plugins, themes, settings, tools or users. They only get access to the properties that are connected to them.
2. Agents are posts on this site, and a post is not a user. Add a field to the agent post where I can connect a WordPress user to it, using the field plugin this site already uses.
3. An agent may only see and edit the properties connected to their own agent post. The properties of other agents must stay hidden and blocked, even when someone guesses the URL.
4. Build an agent area in the admin that looks and feels like the front of this website, so the backend is the same experience as the frontend. Use this site's design system: the colours, fonts, buttons, spacing and rounded corners from the brand guide, and style the login page the same way. After login, the agent lands on an overview of their own properties. Hide everything else: the WordPress logo, admin bar items, plugin notices, the default dashboard widgets and all menu items outside their work. Keep the menu short and in plain language.

Don't create any users. I will create a user myself and connect it to an agent post.

Put the code in one place (a snippet or a small plugin), so it's easy to switch off. Before you build anything, show me the plan: what an agent will see, and what they won't. Wait for my approval.
```

```yaml
Welcome back to a very exciting episode. This is something that I didn't know was possible a few months ago. I thought that this kind of stuff was only possible on these vibe coding platforms and that is creating a completely custom login experience for your clients or in this case the agents that are working for our clients. So do you remember this demo that I made and apart from this very cool 3D visual, the back end is also really cool.

So if you go to the login page, then it looks like this. This does not look like WordPress. At all. The user signs in.

They see this. This is completely custom. This does not look like WordPress at all. And this is possible because we create a specific user role so that they only see what they need.

Here, they can open the post, they can go to the products and we decide exactly what they can and can't do. So that's what we're going to build now for Larkline. And it's important to understand that this is completely optional. You don't even have to do that step with Adminino where you make it look nice.

I always do that because I want it for myself, but I also want it for clients that want an admin or an editor login. So that’s what episode number two is, but this is of course a whole different level. It's based on their brand, so this is really for the clients that are not technical at all. You want to blow them away with an experience when they log into the website.

You don't even have to tell them it's on WordPress. It's kind of insane. And like you can see, this top bar is completely custom, but you could make it completely different. For example, you could create your own left bar only with the options that you want them to see.

It's a few prompts away. And this is another reminder that we're not missing out if we're staying in WordPress. People believe that this is what WordPress always looks like. Not the case.

Okay, enough talking. Let's get into it. I have prepared a prompt. And I want to go over this prompt a little bit so let me just copy it.

And let me just paste it in here so we can read it. Again, very important that you understand that's how we keep control over what we're doing. I want a clean, simple experience for real estate agents on this WordPress website. The agents should never feel like they are in WordPress.

Create a new user role called Agent. So, right now on the website, what do we have? We have the default WordPress user role. So what is that?

Well, WordPress has admin, editor, author, contributor, subscriber. Some plugins also add user roles. For example, if you have worked with WooCommerce, you have seen that it adds a whole bunch of other user roles, but you can also add new user roles. So that's what we're asking here and Claude knows how to do that.

Take away everything, they don't need to see pages or posts or plugins or anything. They only should get access to the properties that are connected to them. I saw a comment in the community from somebody saying like hey Rino, can we get the prompts that you put in the screen? But hey guys, you can just take a screenshot of what you see on my screen and then just give it to Claude.

You don't even have to say transcribe it, it can read it from the image. But in this case, I of course have sent you the link to the slide so it's a lot easier to just copy the prompt from here. We're explaining here that agents are posts on this side, because on this side, We have. Agent post.

This is not the same as a user, right? So we need some kind of way to connect these agents to their users so that when they log in, they can only edit the properties that our client connected to them. And they cannot add more properties to them. So this is what we did with relationships, remember?

So inside of this property, there is an agent connected, but this is a post. This is not a user. You cannot combine these things. A user is different from a post, will never be the same, and so we need to find a way to connect the post name to the users we're going to create now, because we want Priya, for example, to be able to log in and manage her own property.

That's the idea here. But Priya only has access to a few properties. And we can also see that from here. I don't know if we edit that.

Did we do that? Yeah, we did that over here. So we want pria to be able to manage the following four properties. Nothing more.

So that's why we say an agent may only see and edit the properties connected to their own agent post. The other ones should be hidden and blocked even when somebody guesses the URL. Very important. Otherwise, a smartass agent can still edit the properties from another agent.

Change the price, for example. Anyways, build an agent area in the admin that looks and feels like the front of the website. So the back end is the same experience as the front end. Use the site design systems from the brand guides.

Remember, we have the brand guide page. It should use the styling of this one. After the login, the agent lands on the overview of their own properties. Hide everything else.

Don't create any users, we want to do that ourselves. Put the code in one place in a snippet. Or a plugin. I'm not sure how big this is so maybe it will turn it into a plugin.

Totally fine. Show me a plan, wait for my approval. Sonnet can absolutely pull this off because this is more like a technical task. Are you ready?

Let's get running. Okay, that took like one minute and nothing is built or changed yet. Here is the plan. This site has no ACF.

That's correct. I will add the user fields to the same system, not a plugin. Okay. The link between property and agent already exists.

Yeah, that's also correct. So their own properties means properties whose agent posts is linked to their user. Yes. There are 12 properties 5 agents and only one user and the only users are admin and the Rino Editor.

That's correct. Here it's telling what the agent is seeing and I do see an option here that I don't like. It says add property but we don't want agents to add properties. Sounds like a good plan but...

Agents should not be able to add their own properties. Only manage the properties that are assigned to them. So I'm just telling Claude that that's the case. It's going to create a snippet, one PHP file called agent area.

This one is important, user field on the agent post. A drop -down for users. Yes, so this is how we connect the agent post to the actual agent user. A user can be linked to one agent only.

That's also smart. It does have a few questions. Can agents create new properties? Oh, we already answered that.

This happens actually a lot. Sometimes I'm reading its response, I'm already typing a lot of stuff and then it's asking me a few questions which I have already answered in that message above. And sometimes I'm lazy, and then I just say like, hey listen, I already answered all of your questions, just go ahead and it will understand that. Right now I'm just gonna do my homework correctly.

Should they edit live listings directly? Yes. No. They cannot delete properties.

Should the menu include my profile so that they can edit their own agents, phone and portrait. Perfect. I didn't even think about that, but that's a really smart feature. I love that that Claude came up with that idea.

It says reply go to my default. Okay, now. Go! Alright, that took around four minutes and it says the agent area is live as a Fluent Snippet.

So we can test it by creating a user with the new agent role. Then we have to connect the agent post to the agent user and then we're going to log in. Okay, are you excited? I am excited.

So right now, I'm logged in as the admin. If we just go to properties right now, it should still look normal because this is the admin experience. But right now, inside of users, we should be able to see A new role. Look at that.

Agents. So now we're going to add a new user for our agent called Priya. And you have to fill in an email, but I don't want to make an email right now just for this test, so I'm just using my own email address, but then adding plus Priya for it, so that it will arrive in my inbox, but I don't have to create a new email. That's a little trick that you should know.

And then over here, we should be able to see the new user role agent. There you go. So now I'm going to customize this password. And then hide it from you.

Then we're going to add the user, and Priya is created right now. And I did receive that email right now from [e-mail address], because remember, from the SMTP episode we still have to change that domain, but the email is coming in, so this is a good trick to know. You can use your current emails for testing purposes like this, just add a plus before the @. That's how it works.

But I still have the password in my clipboard, so we don't need to do that now. Now we just need to make sure that Priya is actually connected. To our agent and I'm not really sure if we can do that from here. No, I don't see an option here.

So we probably need to go to agents and then look for a new option inside of here. So let's scroll down. Where is it? Oh, it's all the way at the top over here.

Okay, so it didn't add it to our agent details. We can of course ask it to move this input field over here. You can also by the way, move it down. If you didn't know, move it down, move it down.

Move it down and then it will actually show up here on the left. So sometimes when you have stuff here on the right you can move it to the left and now it's a separate field. Again we can ask it to put it in here but honestly this is fine. So now we're going to add it to Priya.

That's the only agent user that we have created. So now we can update. So now we should be able to go to the website. And what happens if we just go.

To WP Admin will this also be updated and yes okay so now The login page is also completely customized. That's one of the downsides. It's not really a downside, but we just customized the login with my plugin, right? But now it's changing the login for everyone.

It's, it can of course not only change the login for just admins, because you haven't logged in yet. WordPress doesn't know who is trying to log in. So now we have a nice login page. I'm acting like this is a downside, but it's not.

I think you understand what I mean. So now we're gonna log in with that new name, username and that password. So let's see what's gonna happen and look at that. That is...

Honestly, pretty good. It's only left a line again for some reason. But hey, this is what we had in mind. Look at that, my properties.

Okay, the buttons have a little bit of a contrast issue. You see these colors? That's not so good. But can we go inside of here?

Yeah, we cannot click over here or can we? Yeah, we can click on the thumbnail, but I saw that there was also an edit property. So that will also bring us to the edit page. Okay, so there is some issues as you can see over here.

I mean it's not really an issue but this can look a little bit more pretty. We can see notices over here which is not good but we do see some input fields over here. All of the custom fields are really nice. Actually the ones that we generated with my prompt.

Are actually looking the best. But okay, let's try to make a change. So for example, can we click over here? And then go to the media library, we see another problem over here media library Okay, so here we cannot see all of the images.

But we can upload another image here if we want. So I'm just gonna make some screenshots of... The interface to give Claude some Input because this is Pretty close, but there's definitely some things. I have bought this screenshot plugin by the way on Mac, which is really nice, because then you can add arrows and stuff like that.

So sometimes I just add a few arrows. Here there's some space issues. Here there's some gray issues, I don't want the notice button. That makes it a little bit easier.

Hey Claude, good job. But there's definitely some things that we need to improve. I have pasted some screenshots. You can see the obvious mistakes with the green arrows.

And so now I have prepared some feedback here. I'm just going to let that run and in the meantime I'm just going to test it. So what properties do we have here? Harlem Sky.

So definitely test this as well guys, don't just trust it. I just... Search for Harlem. Oh, Priya is currently editing, WordPress shows that.

Very nice. So I'm just going to view that on the front. So now I'm just going to try to add something on what stands out. So let's just add that over here, add a highlight.

A beautiful view. Okay, let's click on updates. Okay, that's also not good So let's wait for Claude. Actually, this is one of these moments where I want to kind of interrupt it or just give a little bit more input.

So I'm just gonna say And when I tried to save the post, it told me, sorry, you are not allowed to edit post as this user. Can you also double check that? Alright, so let's see what it comes back with. Okay, that took like one minute.

Both are fixed and live. So apparently we couldn't actually edit the post because we were not the author. You see this is why it's very important to test it and read the actual responses from Claude. Don't be lazy with it.

Stay in control. And it said it has fixed some other stuff. So let's go back. I am now going to go to WP Admin again.

I'm still logged in and look at that. That already looks a lot better. It is middle aligned. The button contrast is fixed.

We haven't even checked out the other pages, but let's go inside of one and that also looks better. You see the way that this one now looks the title over here. Here, our checkboxes from the categories look a lot cleaner. The update button could use a little bit of padding.

But that's not the most important thing, right? We want to make sure that things work, so let's do that again. A beautiful view. We add some stuff in here.

Let's also duplicate one. Okay, this all works. Let's add some more photos. We cannot select other photos, only upload them.

That's something that I would like to prompt. We can still see an issue over here in the top left corner. This left menu is still coming through, that is not good. But this all looks a lot better.

Let's also change the category to see if that's gonna work. And now we're going to click on Update and that should... Actually work, now it says saved in a nice bubble over here. Oh it even disappears.

So now let's go to the front end and give this one a refresh. Oh, we were editing Columbus. This one we were editing. So let's now go over here.

Okay, a beautiful view. So now it works very nice. So let's see if Priya can also edit her own profile. We haven't tested that.

So let's go to my profile and there we go. Let's see if she can edit her picture. Yes, she can edit her description. So let's add some points here.

Let's change your phone number to ending with a 6. And her last name let's do Nair, yo. Let's click Update. Let's go back, let's give this one a refresh and there we go.

And on that actual page we see the three points over here. Her WhatsApp number ends with a 2. I think we did that with a 6. I'm pretty sure about that.

So I'm not sure. What's happening with this phone number? Oh, I can already see what's happening. We added her WhatsApp number but not our phone number and now it works.

Okay. So very cool. What about my account? Okay, so this is her WordPress account.

Rank Math also added some stuff in here. You get the point. You can customize this however you like. Priya will never know that this is a WordPress website.

Is this cool or is this cool? I think this was a successful episode. Some small details that can be improved, but that's just one more prompt. I achieved my goal with this episode.

So now it is your job to do the same. Maybe you want to make another decision on what the agent can and can't see. Anyways, run for this yourself, test it and let me know what you have done. That's always cool to see.

And then I will see you in the next episode.

```
