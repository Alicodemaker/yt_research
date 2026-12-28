Rino de Boer's course, lesson 26: Cleaning up the media library. Saved with permission stated by the user; names of students removed.

<b>Cleaning up the media library</b>

ai prompt to sort media library

```yaml
Use Folderino to organise the media library of this WordPress site.

1. Look at all the images in the media library: file names, titles, alt texts and where each image is used on the website.
2. Suggest a folder structure that makes sense for this site, for example a folder per page, post type or topic, with subfolders only where they help. Keep the names short and in plain language. Don't create anything yet.
3. Show me the structure, with the number of images that would go into each folder, and wait for my approval. I may want to change it.
4. After I approve it, create the folders and put every image in its folder. Don't delete or rename any images.
5. Tell me what you moved, and list the images you weren't sure about, so I can decide.
```

```yaml
All right, welcome back to another episode, another one of my plugins. This one is a little bit less spectacular than the last one. But the story behind this one is really funny. So I had a client that was using a file manager plugin.

So what does that mean? On the website you have a whole bunch of files, right? And this stuff can get out of hands, especially on bigger websites. There's like hundreds and hundreds of files, and at some point it just becomes so hard to find stuff.

And yes, you have to search over here, and there's some stuff you can do here, but there's not a lot. And if you have not been paying attention to the actual names of the files before you uploaded them, it will be even harder. And so there are companies who have already solved this. One of the most popular plugins for this is called HappyFiles.

And what they basically do, you can see it over here, they just add a whole bunch of folders. So you can make folders and Organize your files, really nice. They now don't have a free version anymore, it's just a one -time payment of $60. And I actually paid for this.

I use it on the clients and then one day it was turned off. And then, that's weird, I turn it on again. And then the next day, it was turned off again. And then, and then it happened a few times.

And I was like, why is this plugin being turned off? And I first... Almost blames my client. I said like why why are you turning it off?

And he's like I'm not turning it off. And so then I figured out that the hosting company was actually turning it off. Why? Well, some hosting companies, they don't like these type of plugins.

And I think that's insane. But what they actually don't like are plugins that are related, I would say. So there are... Also plugins like file managers like this one and this allows you to basically look into the files that are actually hosted on the hosting through the WordPress menu.

So let me just quickly show that to you. This is the most popular one. Here, it gives you WP File Manager. You basically get the file manager.

And I get why some hosting companies don't like this because they ask you for a review. No, I'm joking. The reason why they don't like this is because it's a bit risky. If somebody breaks into your website, they also have access to all of your files, so it's really easy to basically mess up the website.

But from my understanding, a media manager plugin like Happyfells is different because it doesn't give more functionality than the media library already has. And so I started fighting with this hosting company and I said like, hey guys, this is insane. Just give me access and they're like no and I was like okay, okay, you know what you know what? I am going to try to make my own.

Plug -in, but then I'm just gonna hide it in a snippet. Yeah, this really happened a few months ago. And so then I built it and it actually worked really well and funnily enough that hosting company didn't catch my version of the plug -in. And Anyways, I just wanted to share that story on how this came to be, I think it was incredibly funny.

So now, I have this plugin. And it is called, believe it or not, a fullerino. And yes, my name is in this one, but if you add ino to folder, you get Folderino. So I'm happy to announce that Folderino is also available not yet on the WordPress repo.

I hope it will get accepted but for now it is on my GitHub as well. Again if this plugin will be published to the WordPress repo I will replace this link and so you can download it. From here, so let's do that. Let's go to our website and then add another plugin.

Upload. In the same process. And if you activate this plugin, it doesn't actually add anything here on the left because it doesn't really have any settings. It's just more like in the background.

There's of course no annoying stuff like asking for a review or upgrade to Pro. It's all free. Oh, you can now see, by the way, that a notice is here in this little bar. That's what Adminino does.

Anyways. We can now go to the media library. And there we go. Now we have some folder structure.

So from here, you can just add a new folder. So in our case, of course, we're going to make a folder called properties. But wait, we can make it even easier because AI is here, right? And so, I have prepared a prompt for you.

Let your AI sort this out. Copy this prompt. Paste it in. So what does this say?

It says, Use Folderino to organize the media library of this WordPress site. Look at all the images in the media library that are used on the website. Suggest a folder structure that makes sense. So we're letting the AI think.

We're not saying exactly what we want, right? But we're saying, for example, after I approve it, then you can create the folder and put these images inside of it. So let's run this. And just so you know, Folderino also has AI abilities.

So it's easy for any AI to understand it. I mean, it's not also a super complex plugin, but I made it as easy as possible so you don't burn a lot of tokens. Okay, that took less than a minute. The media library has 51 files.

It of course depends on the size of the media library. It saw that I already had a properties folder. So it says, why don't we put two subfolders in there? Exterior and interiors.

Excellent idea, right? Inside of the house, outside of the house. Then neighborhoods for the background images of the neighborhood team, journal, that's the blog and then site for like the logo and stuff. And even if it makes a mistake here, this doesn't change anything on the front end.

For the photos you're not sure about, just keep them uncategorized and I will move them myself. Because then I can also show you how you can do that. You can see ability name Folderino assigned files. It is using the AI abilities that are built into Folderino.

It's so cool guys, we can just create our own plugins and I hope that many of you will like my plugins. Okay, that took like 30 seconds. Let's see. Let's give it a refresh and there we go.

Now everything is organized. Let's check it exterior. This looks like interior. AI can see the images guys.

It can understand. How cool is this? The team photos, it understands everything perfectly well, because this type of stuff, we didn't even categorize that on the website, right? These are mixed on the front end, so AI is looking at the images and then deciding what belongs to what.

Here we can see site. Okay, so normally for stuff like this, I just make a folder called branding. So everything about logos and stuff like that and then background images or background videos I often create a folder that's just called pages. So yeah, background images for the pages.

And you can just drag them here. I made it super easy. You can just drag the images, and with the bulk select feature from WordPress, you can even select multiple one of them, drag all of them in there, super, super easy. It doesn't get easier than this guys.

So we still have all of the files right here if you want to see the whole thing. If the names become a little bit too long here, I have a little bit of an expand feature. That's something that my client requested. So you can see the full names and that's basically it.

So now we went from this mess to a well -organized structure that anybody can understand and can manage. Is this cool or is this cool? I think this is pretty cool. I installed this on every single website now unless the website only has like 10 images.

Then you don't really need it. But hey, we're not building super simple websites here, right? We're building serious stuff here. Okay, that was it.

I hope you found this one valuable. Let me know if you have any feedback for Folderino and then I'll see you in the next one.

```
