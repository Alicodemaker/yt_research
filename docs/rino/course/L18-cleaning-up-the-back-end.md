Rino de Boer's course, lesson 18: Cleaning up the back end. Saved with permission stated by the user; names of students removed.

<b>Cleaning up the back end</b>

```yaml
Welcome back to another episode. I wanted to give a little bit more input on giving feedback on the dynamic functionality. Because what we often do when we want to give feedback is that we actually look at the front end and then we try to see some things that we don't like and then we prompt it and that gets you pretty far. But there's often all of these small little things that you tend to forget.

And so I made a little checklist for myself that I often use to check if everything works. So here's that list. I have already applied a few things and I'm gonna apply a few things right now. So first of all, it's important to check.

Should Gutenberg be on or off? As I've said before for this website, it's just a simple blog. I mean, what is in there? It's just a title, images, and some basic text, which is absolutely enough.

So for this website, we don't really need Gutenberg. I already showed you in a previous episode that you can just install the Classic Editor and then Gutenberg will be gone. But to avoid one plugin, I asked Claude to create a snippet for me inside of Fluent Snippets, which is called Larkline Classic Editor. Here you see it's literally just four lines here.

So now the blog posts are easier for me and my client to edit. So here, there we go. And I actually like the snippet that Claude makes a little bit more than the Classic Editor because we can still see the actual typography and the background color in here so you can get a feel for how it looks like on the front. Then the post types.

Do they have the correct names? And I was actually a little bit... Not so smart here. Because when I started this project, all of the homes were called Homes, but then what ends up happening is that your breadcrumb starts to look like this, which is very confusing.

So then I discuss with Claude like, hey, can we still change that name of that post type? This is often a little bit tricky. Because the post type name is used in many different places. But Claude says this is totally possible.

He then asked me, should I set up redirects so that the old links would go to the new links? I said, no. For this project, that's not needed because it's a new project nobody has visited this website but... If you ever convert an older website to a newer one and you change the post type, the actual name of the post type, then make sure that you let AI set up redirects.

This is really important. It also asked me to keep the internal name Larkline Home, which I didn't like. I said this is still a new website, you can change everything to properties. So now...

Everything is properties. On the website here the link as well, slash properties. So then when you go to a post, here it says Home, Properties, Neighborhood and then the home name. Just one of these things you want to check.

Then the custom fields. So depending on the plugin that you use, it will look a bit different. I have used the WordPress hooks. So therefore, my custom fields look like this.

But look at all of this white space over here. That's not what we want. It's not a very efficient way to use these fields. And so I'm going to give it some feedback.

I'm going to say, organize WordPress custom fields in a logical editing order. Because often the order is also not logical. Put related fields side by side, size columns to fit their content and stack them on narrow screens. For the smaller tasks I definitely don't use Opus.

So let's run it. Normally I would make a whole list, but for this video... I'll just do it per task. Okay, so that took one minute.

It says it is now nicely grouped. So let's refresh this and there we go. Okay, well alignment is maybe not perfect because look at this. But that's already a lot better.

Let's give it one more screenshot. Yes, that looks a lot better. I want all of the input fields to sit on the same height vertically. And also there's often too much space between subtext and input fields.

So please make it look a little bit nicer in terms of alignment. So for these types of prompts, it's really important that you give it a screenshot. Because it cannot see it right now, it's doing it via the MCP. Oh, that was really fast.

It was like... 10 seconds. Oh, look at that. Okay, it has already fixed it.

Perfect, so now it's a lot more compact, everything looks neatly organized. And you can of course also ask it to add these little descriptions to every single field if you want, or just remove all of them to make it even more compact. So that's how I often clean up the custom fields to make it look a little bit nicer. You can also by the way do this with JetEngine and ACF.

Then Archive Templates. So this was not done well. So in my original HTML prototype, if I clicked on neighborhood, it would just go back to home. You see that?

So inside of here. Neighborhood, which is a category. It went back to homes, that's not correct. And WordPress actually adopted that, so there's a mistake in the HTML, and then that problem also occurs in WordPress.

So I said the neighborhoods don't load. Apparently it had to switch the neighborhood taxonomy to public. In that snippet. So now, if we go to an actual property and we click on the actual neighborhood, we will go to the actual neighborhood page.

And they also show the properties that have the category Tribeca. And then if you would click edit the neighborhood, here you would actually see that taxonomy. You can also click over here. To see the actual categories, these are the neighborhoods.

And you can see how many properties are connected here. And then if you click on these numbers, it already shows all of the posts with that category. This is one of these things that I like about WordPress, all of this small stuff just works, you don't have to prompt it. It's easy to manage.

This was, by the way, also true for the blog. So also make sure to double check that. So when you go to a category of a blog post and it actually shows the blog posts within that category, that is also something that should work. Then, single post templates.

Do all of them work? Very important to check. So the properties we have of course already checked that this one is important. Neighborhoods is not a single post, it is a category.

For Journal, the blog, of course we have checked that one as well, the demo works. But... Do we already have a single post template for our agents? This is an option, you don't have to do that, right?

But you can ask Claude like, hey, make a single post template, For the agents, With a little description about them and then what properties. And neighborhoods they serve. This is one of these tasks that would take up at least 15 minutes. Let's see how long it's gonna take now, so I'm asking it, agents don't have a single post template yet.

Create them and make sure it contains a little story about them. Their contact info, The connected properties, and neighborhoods. Alright, that took about two minutes. So let's see, I'm just gonna give it a refresh if this is already linked.

Yeah, I didn't even tell it to link that. Wow. So we're now on the properties page. And it automatically linked Daniel, so let's go to Daniel's profile.

Beautiful guys, I didn't give it any input on the design, literally Nothing. Here, this was my prompt, but because we have this whole design system on the website, It is using that look at how good this looks. The layout is great. These things are coming in from the back end.

Great, it has also generated the fields right here and already, look at that, it has already organized the custom fields because it remembered from our last prompt. We want our fields to be organized. Incredible. So let's now check the bottom.

Okay, where Daniel works? Oh, okay, so this is it. There's no images. I think I would like to have some images there.

And then the homes that are connected to Daniel. Guys, it's amazing, this would take so much time. Amazing. Now also make sure that the neighborhoods themselves have some image previews.

So we'll just ask you that as well. Okay, that took around 20 seconds. And there we go. Now we have visual previews of the neighborhoods.

Which are immediately clickable. This is amazing. So now we've also fixed our single post templates. Relationship fields.

Yeah, this is also something that... The AI is sometimes a little bit. I don't want to say lazy, but... I don't know, it could be better.

So we know now that certain agents are connected to certain properties, right? That makes sense for this website. So let's take a look on how that is in the back end. So if we go to Agents and we go to Daniel, We can see that Daniel is connected to these neighborhoods which are separated by commas, which is not a very nice experience, right?

And from here, we can also not actually connect it to certain properties. So let's also ask Claude to add that. There's no way right now to link properties to agents from the agent post. Right now we're in the agent post.

So can you add a dropdown with a search that adds a property selector to the agent post? That took around one minute, so let's refresh. And there we go, now we have a Properties for This Agent field. And look at that.

Wow, it even shows the agent connected. So now we can just add a property to this agent. Let's save it and check it on the front. And now we can see the fourth property also showing up.

This makes it a lot easier because before this... The only thing we could do is edit them from the properties post type, connecting an agent from here. This also means that we need to remember this. Because in a future episode I want to create a login experience just for agents, but you don't want the agents to be able to add properties from the whole website to their own profile.

And we can make that happen. We just need to make sure that these fields are hidden then. So let's remember that. And let's also fix this same issue with the neighborhoods.

Right now, this input field is just text. But I don't want to select neighborhoods by typing in text. That's not a nice experience. I want a dropdown.

So it would be better if over here, you must be able to select the neighborhoods by clicking on checkboxes, right? So let's ask it to Claude. Agents CPT. I'm telling it where I am.

Because I'm in the agent CPT, Give the Neighborhoods relationship field. That is this one. That is this one. A dropdown with checkboxes for multiple neighborhoods.

Replace the text field, migrate existing values and keep everything working on the front end. It will probably do that by itself. But just to be sure, let's see what it's gonna do. Okay, let's give it a refresh and let's see.

Oh, that is okay. Not perfect. This field should definitely be over here. So let's give it a little feedback.

Yeah, that's better, but it looks like it is not in the right spot. Can you fix that? And also make sure that the input field has the same height as the other input fields. And that's a little detail.

It's not necessary, but sometimes it annoys me a little bit that some input fields have a different height than others, so sometimes I also give it feedback. And notice what I'm doing here. My prompt is not very good. I'm not even saying where it should be.

I'm saying it looks like it's not in the right spot. Can you fix that? So I'm letting it think for me, but hey, these are not important decisions, but look at that. 20 seconds.

And there we go, let's test it. Yes, it works. Let's save it. Yeah, it saves.

Perfect. So now we checked relationship fields, let's also do the same thing for repeater fields. So, where on our website do we have repeater fields? Well...

Not on Daniel's page, but in the property. This is a repeater, right? Because we want the client to be able to extend this list. So let's take a look on how it looks on the inside and this is what it is.

And does that work? Honestly, it's fine. But... I do like my repeater fields to be a little bit easier to edit.

And so what I would say is something like this. Great, I always give it a little compliment. Turn the What Stands Out repeater field into a boxed list that lets users add, edit, remove, or drag to reorder items. Convert each existing line into an item and show them on the site in the saved order.

Because we want that order to, of course, show up on the front end. Again, for this list, it's not really important, but when you have an FAQ, where you have a question and an answer, then those should be together, right? So then an input box like this doesn't really work. So you always, I think for a repeater, want to have a little bit of a nicer editing experience.

Okay, that took about 30 seconds. Let's give it a refresh. Yeah, and there we go. Okay, it went a little bit all out with these dots over here, but hey, they do work.

That is pretty cool. So now people can easily delete them and add an item. Beautiful. So that's a system that I want.

I would give it a few more prompts to make it a little bit more pretty. Because it's kind of weird, right? This X has a line on the bottom. It only needs a few dots here, maybe six of them.

But definitely good enough for now. Let's see if it actually now shows 5 items at the front. And yes, it does. So perfect, now we have also checked that and then the last thing is option pages.

Do you remember from the previous episode? For stuff like the regular phone number and the email. Maybe the address that shows up in multiple places on the website. You want to save that in one place.

So this is a prompt. Make sure that we have an option page for stuff like telephone number, email address, company address. So here I'm giving it a little bit of freedom, right? I'm saying for stuff like.

If you say it like that, then the AI will think like, oh, maybe there's also this other thing that Rino forgot. Once that option page is created, replace all of the static versions on the website. So now, we can probably still edit the phone number here with Pencilino, but we want to do that in a global place. Okay, that took around two minutes.

So let's check it out. We have an option now somewhere over here. It doesn't show, so let's give it a refresh. And it still doesn't show.

Oh, it's under Settings, Company Details. Okay, put it under Settings. I don't like that, I just want it to be somewhere over here, but okay, we have a few input fields here. So here you can see that it did actually add some fields that I didn't ask it to do like the street, the city, and of course the phone number and the email.

So now, if it would change the phone number to 101 and go to the front, it should update. Okay, refresh. After refresh. It showed the phone number.

Oh, by the way, this is also one of these moments where you have to really turn off your caching plugin. Please do not develop with a caching plugin. It will make your life so much harder. Turn off your caching plugin while you're developing.

So now if you want to edit the phone number, it should be a pop-up and it should show over here. Great, so now the phone number is a global value. So yeah, I hope that you found some value in this episode. My goal with this episode was not to give you all of the prompts.

My goal was to show you where you should look to make the backend nice, to make your website smarter. Don't just try to copy all of my prompts. Some prompts in this program I provide to you, you can copy and paste, but for this type of stuff, it's better to practice it a little bit yourself. It's a skill, it's a muscle in the same way as that we had to learn page builders, you had to… you have to learn how to build with prompts.

You have to learn how to live with prompts. So put in some time to clean up your back end, make your website smart, and then I will see you in the next episode.
```
