Rino de Boer's course, lesson 16: Turn your HTML into a theme. Saved with permission stated by the user; names of students removed.

<b>Turn your HTML into a theme</b>

```yaml
Welcome back, everybody. We are finally going to turn our HTML files into a theme. We have everything prepared in our folder. We have HTML files, maybe you have some JavaScript, we definitely have our CSS which is already cleaned up, we have some assets like some logos.

So now we're just gonna copy the prompt from Pencilino, we're gonna answer the questions that AI will ask us and then we're just going to wait and grab some coffee. And after that is done we need to check something. We need to check whether the AI did a good job. So, right now you have your WordPress install ready.

We can see, by the way, that WordPress out of the box installs a few of these new block themes. AI is going to create a new theme for us. You can just leave it, we can delete these later. All you have to do is just go to Pencilino and click on How to Use.

And here we're going to go for Path 2 because we have already prepared an HTML prototype, right? So all you have to do is just copy this prompt, we go inside of Claude, make sure that your folder is still connected and just paste in that prompt. So let's see what that prompt is all about. And this prompt is a little bit smarter.

It already grabs the URL. It tells it to use the MCP connection. If you're not connected, stop and tell me. It tells it to use the instructions, get it from that ability that is built into Pencilino.

If you cannot reach that ability, stop and tell me. The model that I'm going to use for this one is also Opus, because this is a very important task. I'm actually just gonna give it the name. And here you can also see it when I'm inside of the project, one linked folder.

It is the right one. So yeah, I'm just going to use medium. It should be good enough. This is a purely development task.

Let's run it. Don't walk away to get your coffee because it's now going to read the instructions and it will come back with some questions. Right, it has been 20 seconds and we have the first result. So here it's asking about our main post types, ACF, JetEngine, standard WordPress.

So this is your choice. I'm going to go with standard WordPress to reduce the amount of plugins. Also I like it that I can customize the way it looks completely. You can even avoid using a form plugin.

This is also a choice. Depends on how much you trust AI. I think forms saving submissions which is actually leads data for clients is still one of these things that I don't fully trust it yet. So that's why I like to use Fluent Forms now.

I did actually instruct Pencilino to already add some spam layers inside of the snippet because that's one of these things that AI often forgets. It just creates a form, but then it doesn't build in a spam filter. So if you wanna vibe code a form, I did add some stuff but not as much as a proper form plugin. So yeah, I'm going for Fluent Forms.

And this is also one of these plugins that I think in a year or two from now we can replace with our own vibe-coded solutions. For now I'm just going to use Rank Math. Rank Math is honestly a little bit annoying, but it is a good plugin. Then this one is also interesting.

How do you want the menus to be managed? So there are two ways in WordPress itself, you can have a menu option right here. So you can change the order of the menu so that you don't have to prompt that. I like that, but if you want everything to be agentic and you want to use as little WordPress features as possible, then you can also just hard-code it into the theme.

But yeah, I want to put this option. Alright, so now I have answered all of the four questions and now it should run for quite some time. It's been running for a few minutes and I don't know if it's going to ask me to approve an important action. It's still running in the background but let's open this link.

Okay, so this is a new feature in Novamira, which is pretty cool actually. They're basically asking you, how much do you wanna be involved? Do you want the AI to ask you more, or do you want it to do a lot of stuff on its own? So I'm definitely going to put it on Ask Less because I do trust it.

I've been working with this plugin for a long time and now it says, okay, nothing is waiting for you. So let's give it a quick refresh. Okay. So now it also approved that plugin install.

So now it should just continue. All right, that was 34 minutes a little bit longer than I expected. Normally takes around 20 minutes, but I guess this was a little bit more complex. Oh, but it's not done yet.

Novamira is holding two calls together for your approval. Right. Let's approve. Oh, and I'm now seeing that I didn't even check the last option, which is skip approval altogether.

So if I would have turned on this feature, then it doesn't even ask me for approvals. This is a new feature, guys. This is just in Novamira 2.0. I think the default before was doing stuff without approval, but I guess that many people do not like it.

I trust it at this point. So that's why I've changed it now to skip approvals. So, let's say I approve and updated the settings, go ahead. You can by the way also see the steps that it's going through so you can have some kind of indication on how far it is.

Another thing that it found is that one of our posts didn't have any text in the prototype, so it then puts a placeholder in there, really smart. The two dummy blog posts that we had, it recognized them so it says maybe we should put these on draft, also really smart. A few dynamic labels about the neighborhood. One of our prototypes, it talks about him, but it noticed that some agents can also be female.

This is incredible, right? And it turned on Discourage search engines so that while we're developing Google cannot find our website. And this is something really important that we don't have to forget but in week four I do have the checklist the before-publish checklist where this point is included so you don't have to worry about that right now. All right, that ran for seven minutes.

So what's on the site? The theme. Okay, so let's check it out. I'm just going to give this a refresh and I can already see some things over here.

I can see Fluent Forms is installed, Rank Math SEO. So you can see that the free version of Novamira can do actually quite a bunch of stuff, but let's first check out the appearance tab and there we go, a custom theme. The other theme is automatically turned off. This one is turned on.

12 homes, four agents, and 12 neighborhoods. So I'm very curious to see that. Let's go to the homes custom post type, and there it is, all of the homes. It's actually not just some dummy data, but the actual names that our client gave us.

Yep, we can see it right here. It's connected to the right neighborhood. Order is a bit different, but it doesn't really matter. Let's also check the pricing.

This house is 3 .45 million and yes the price is even in there so that means that there's also custom fields you can see it even added admin columns which is really nice the client and us we can really easily see some information about these houses I don't want to see the date so I'm just going to turn that off over here. Apply, there we go. Let's go inside of a home. Oh, I clicked on view.

Okay, that's the front end. I first wanna check out the back end. So I wanna see if everything is set up correctly. Okay, so here we can clearly see that the Gutenberg editor is turned on.

We don't see the fields because by default Gutenberg hides it which is a little bit annoying so you have to open this panel and then you can see the fields. Website I realized we don't really need Gutenberg. Let's go to our prototype. I mean, even the blog is simple, right?

It's just like text, etc. And images. So this is the moment where I want to have the normal editor. I want to see my menu over here.

I don't want Gutenberg, so let me just install the Classic Editor. I also advise you to do that unless you really like Gutenberg. This is a very small plugin, the Classic Editor. So don't worry about that one.

You could also vibe code it. You could also ask Claude like, hey, create a snippet that brings back the Classic Editor and adds that snippet to FluentSnippets. It will just do that for you. You don't have to install that plugin.

Actually, why don't I just do that? Let's do it. Deactivate. Plugin list very short.

Just ask it, can you create a snippet that turns off Gutenberg and brings back the Classic Editor and can you add it to FluentSnippets? I can also see that neighborhood is added as a category. That is really nice. So here we can see all of the categories perfect.

Also have archive pages, which then show the homes. Let's check out the agents. There we go. So we should see some photos and some fields in here.

Perfect. You can even decide to show it in the Teams list or not. That's a nice feature. Let's check out Fluent Forms, it should have created a form for us already.

Oh, three forms actually. I'm not exactly sure about that so I'm probably going to ask it why that happened. Rank Math is installed and let's check what it did inside of FluentSnippets. Okay, so here it just added this file and that actually adds the custom post types.

You don't have to understand this. I don't understand this, guys. Curious you can actually check it. That's one of the benefits of using a code snippet plugins.

Yes, this code could also live inside of the theme because the theme creates PHP files. But it is better to have your post types outside of the theme so that everything stays separated. The theme is for the template, basically replacing the page builder and post types live outside or live in another plugin like ACF. So I like to keep things a little bit separated.

Again, a plugin is nothing else than a piece of code on the website. Now it's just inside of the FluentSnippets plugin, right? And there are other snippet plugins as well. But I like FluentSnippets because you get a lot of features for free.

Actually, everything you need. And you can also turn them off. If something doesn't work, which is great for debugging. Okay, but we need to check a few things.

So we need to check the front end of course. We need to check if Pencilino works, responsiveness, images in the library. Let's check that because we're already on the back end. Did it actually add the images to the library?

Yes. So this is one of these things where Pencilino is useful because by default, it can actually just bake these images inside of the theme and then you don't see them in the media library. So yeah, Pencilino tells the AI to put everything in here, which is very nice. Also automatically converted all of the images to WebP.

Look at that. 88 kilobytes for an image that is 1800 by 1350 pixels. That's quite a big sharp image, but it's only 88 kilobytes. This doesn't mean that when you upload new images to the website or your client uploads new images that it's automatically converted, but I have a solution for that as well which will come in week 4.

So yeah, that is great. We check the post types. Let's also check the Brand Guide page, that's also on the back end. So if we go to pages, we should see a private page called Brand Guide.

This is one of the things that I am really happy with, Because this replaces what I would normally do in Figma. And I know some of you will also be really happy to see this. So it generated a Brand Guide page based on all of the colors and the styling that we have on this website. Look at that, including hex codes with the names, with previews, all of the typography used in here, with the class names, all of the spacing values that it has added and turn it into a variable.

The different shadows that it has. So everything is in here, here the main buttons, the input fields, all of the classes from the framework. A PCL, by the way, is short for pencil. You can of course ask Claude to change it if you don't like that name.

And it will also show what values are still hard-coded. Which is not good. I don't know why it did that. So we definitely need to clean it up.

I do not like these values at all. Let's now go to the front end. Let's check the front end. And there we go.

I saw a little bit of an entrance animation. Let's refresh that. That is nice. We also had that, even the little arrow already has a hover animation.

We can scroll. Let's immediately test if Pencilino works. You can see it at the front, it works, yes. Change something, for example, a bit on purpose.

And there we go, it immediately works amazing, all of the values here work. So let's change this to 8, there we go, beautiful. Image replacement, does that also work? Yes, quickly test it, replace this image, yeah and it crops it inside.

Instead of messing up the layout and the aspect ratio. It did that before but in the newest Pencilino, it doesn't do that anymore. So let's put it back on that image. There we go.

All right, this is awesome. It works really well, the slider works. Guys, do you see how many hours we are saving with this? It's incredible, right?

Like normally this would take hours or days setting up everything in a page builder. And now everything works. Here, these things are actually real links. You can see it here at the bottom.

Do you see that link? Slash homes, slash seaport apartments. And this one is slash riverside classic. So these are actual posts now where the fields are dynamically linked, so if we would go to this price, it would say, hey, this is not a normal front-end field, it is coming from this field in the back end.

Really cool. Oh, I still have to replace Gutenberg, but it's okay. There we go. Okay, there's no content here yet.

We can see that it's missing something here. But look at that, Priya is a real estate agent and is that one already linked? I don't know if that one is already linked, we should definitely ask that. Just to be clear, you could even just use Pencilino and add a comment for Claude.

So you could say something like, is this box already dynamically linked via a relationship, for example. So you can basically just give Claude feedback and then ask Claude like, hey, now go through the comments that I placed inside of the prototype and see what you can improve. So, Pencilino is not just for you and your client, it's also for you and your developer, which is Claude or ChatGPT. How cool is that?

But hey, this is starting to look really good. Let's also go to neighborhoods. Okay, that still links to the home. But are there already archive pages?

And no, it just links to the home. Okay, And then it selects that category, is that how it works? Let's test it one more time. If we go to Homes, can we click on the category already?

Okay, let's go over here. Okay, the category pages do not work yet. So I'm just going to ask it, can you also make sure that the category archive pages work? And that's it.

So yeah, you should basically have to go through your whole prototype, check all of the visual details, animations is starting to look good. We check the Brand Guide page. We checked Pencilino in the comments, but we haven't checked yet whether it's actually showing up in the back end. So let's do that as well.

Let's go to Pencilino and yeah, the comments that we placed are coming through or the changes are showing up over here. Comments as well, which is really nice. So let's now check responsiveness and front-end code. Right, so this title should be title one, so let's inspect it, let's quickly check it.

Here it is PCL title one, it's the heading on light. And it has added its own classes over here, “fade up” and “delay” for the animations. That's smart because then it can reuse that. Here, it's just a CSS animation.

There's no crazy framework installed. And if you don't understand what I'm talking about right now, forget about it, it's fine. I'm just checking whether it all did a great job. We can see the clamps here, the rems, everything set up perfectly.

These are our variables, the line height looks good. Let's check another text layer. We see body L, body on light. So this is the body large font.

So not all of the classes that you see right here are coming from the framework that I designed a website needs more classes, right? So the AI just generated a bunch more classes. Let's check the main button. That's also important one.

Okay, here, PCL button solid. That's the class that I came up with. It's also a Pencilino field. So it's editable.

The colors are linked. Amazing. Let's also check the background. So I'm just going to go to inspect and then just check the, well let's first check this one because I am also curious if the, that purple space in the middle actually using variables.

And I can see PCL GAP32 right here and does it show up? Yeah, okay, perfect. So that's also a rem and clamp value. So it will shrink down on mobile.

Perfect. Now the actual background itself, what do we see here? BG Light 1, yes, Box L. Okay, so it used all of the classes that I came up with.

Beautiful. You see, so it's almost perfect. There are some hard-coded values, that's why we have that brand guide, which is really nice. So you can actually find where it was basically a bit lazy.

But as you can see in this first hero section that I'm checking, the code is super, super clean. Let's now check responsiveness. I'm now going to drag it and pay attention to the size here. Beautiful.

That's a good breakpoint. You can see the menu as well. It still doesn't touch the logo. That often goes wrong on the website.

It breaks before that happens. And then let's check the menu. Beautiful. Already with a button inside of it, that's also part of the Pencilino instructions because on most websites when you have like a button in here and a menu, it basically keeps the button and the hamburger icon.

So I instructed it to include that button at the bottom of that menu so that on mobile it looks great. Beautiful. Beautiful. You see the animation also, very subtle, very nice.

Let's just give it one scroll. And you should of course check the whole website, but actually already really good and that's because of three reasons. One, Claude or ChatGPT are just really good. Two, the design skill that I gave you that has a lot of best practices.

And three, course, the CSS framework that keeps everything consistent. So the quality is high right from the start. Filters also work. Do not worry about this gap here at the top because that's probably because we're logged in to WordPress.

This all looks great. Okay, the video is a little bit too tall so that's something that I would give feedback on. Yeah, so you see it did a pretty good job already. I will definitely give it some more feedback to focus on those details and I'm sure you will also see a ton of things that you want to change in your version.

So yeah, just start making that list but responsiveness looks super clean. So we check the front-end code, we check the responsiveness, now also check Dev Mode and templates from Pencilino. Okay, so what templates did it create? Let's go to the back end, Pencilino and then Template.

So this is again, this is like the theme builder. home.php is the journal. Why is that? Maybe it views the home page as the, okay, that's a bit weird. In a WordPress theme, I said WordPress is originally a blog platform, so the journal is our blog, that's why it's called it home.php, which doesn't make a lot of sense because our front page should actually be called home.

Is something that I don't really like the naming of the templates. It's a small detail. You don't need to change it. But I think you want it to be clean, right?

Oh, it already has created a thank-you template. That is nice. I didn't know that, oh awesome, okay, that's really cool. This is often something that it forgets.

So this is the thank-you page after somebody fills out that form. That's really nice to see. Most websites also don't have this, which is actually really good for conversion that the viewer sees what is about to happen after they filled out the form. But that's more like a conversion thing.

Then of course we have the single templates for the homes. I mean that's yeah we have many homes in this website because we are selling homes maybe we should have called it properties but hey we know what this means right? So it's fine for now and we see the footer that is used on 10 different places. The header is the same.

Generated a valuation.php. So that's probably for the form, right? Because we have a valuation form. It is now only used on the front page.

So that's really smart to see that our form, This part is already saved as a template. I'm very happy to see this because this is Pencilino doing its work. I told it that parts that could be used on different pages should be wrapped in a template so that you don't have double code. You have the code placed in one spot basically.

One thing that I see right here is that it's not a two-step form as our HTML file, but I know it can do that. Says it over here. There's no multi-step feature in the free version, but sometimes you can just push it. So let's also do that.

For the two-step form, I want you to be a little bit creative and just turn it into a multi-step form using Fluent Forms Free. I know you can do that because you did that on another website as well. Try hard. Okay, and then lastly, Dev Mode.

So right now it's not turned on because I don't think everybody needs that, wants that, but I wanna show it to you. If you go to Pencilino, you go to Features, Dev Mode, and then you can add your own name. So yeah, this is my own admin user. So I'm immediately saved, there's no save button.

So now when you go to the front end, you have another option here. So let's say that you don't like it here that this text is a little bit smaller than this text. You can just go into the Dev Mode, click on this paragraph, and change some things over here. There's no class, and this is a little bit different from working with a page builder.

Paragraph should have a class, right? It should have our body medium class. But actually inside of the code, if you would look inside of the code, you would see that we're actually inside of the paragraph right now and the class is actually on the div that wraps it. So, sometimes you need to click on this button, go one level higher and now we can see the actual class and now we can change it to body large.

There we go. Now it's changed to body large. So that's how it works. Will select it immediately.

So here we can see when you hover, you can see the actual class. So here it immediately shows. Let's say you want to have a bigger title here. Boom.

You put it like that. You can see the original a little bit smaller you can do that right here. It immediately changes it. There's also some features about spacing and and this one is also interesting.

You can see that there is 20 space above this item or where does that come from? It comes from the parent. So what's actually happening that if you select this, This parent which is another div that actually has a gap in between. That's where that's coming from.

So if you want a bigger gap, you do it like that. I'm not going to do that right now, so I'm going to click on reset. But yeah, there's a few options here, okay? So just know that.

You could definitely just make it easy like this, or just split the sides and just add padding to the bottom like that. Just these small things you don't want to prompt, you don't want to prompt for every single little thing. So now, with Dev Mode, you can change the class in here according to the framework, right? So heading on light, heading on dark, or link on dark, whatever it was, I'm gonna go back to the original, and you can mess around with the spacing and again it works a little bit differently than a page builder.

I think it's pretty easy. If you have any ideas to make it better then let me know. But this should work immediately out of the box. So yeah these are all of the things that I check whenever Pencilino is done.

I think we have saved ourselves probably two days of dragging and dropping and editing panels. We're basically just checking the AI's work. It's not perfect yet, but we're going to do a cleanup prompt later. We're going to add a bunch more stuff.

So let's go to the next episode.
```
