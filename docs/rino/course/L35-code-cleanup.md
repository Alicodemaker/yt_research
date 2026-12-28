Rino de Boer's course, lesson 35: Code cleanup. Saved with permission stated by the user; names of students removed.

<b>Code cleanup</b>

```yaml
Hey and welcome back to another episode. In this episode we're going to clean up the code a little bit because what has happened between the moment we generated the first version of the theme. So when we converted HTML to the first version of the theme and now there's a lot of things that has happened, right? We have added a bunch of stuff, new pages, post-types, but not every prompt is going through Pencilino.

Everything still works, but it's good to do one cleanup. And so what am I talking about? If you go to Pencilino and we go to AI instructions and you go to cleanup over here, there is a cleanup prompt over here. And we're just basically asking AI like, Can you go through the instructions again and see if the website is built in a proper way?

If we're following all of the best practices and it should be pretty good, but we're just cleaning things up. So I'm already going to copy the prompt over here. And one place where you can definitely see that is on the brand guide page. So if you go to the brand guide page right now, this looks still good, right?

Apography, colors, the default framework stuff is still there, but then if you go to classes, then you will see that at some point it's going to go a little bit out of hand. This is still good. This is all framework, it says PCL, right? This is all the framework from Pencilino.

But then if we go to over here, we can see hard coded values. And here we can see a whole bunch of Shit, which is not good. Seven times there is this REM value, which is very close to this one. And that doesn't make any sense.

All of these things should be variables. Here's another weird one. 39.99 like why did the AI do that? AI does does do this kind of weird stuff sometimes.

And so this should definitely be cleaned up. It doesn't have to be perfect. But we want the codes to be clean because this is the moment where we wrap everything up. We're going to publish the website.

But I can imagine that this also raises a few questions like will this break my site? The answer is no, it will check up on itself, it will even make a backup, and it will check if every page still loads without add-ors. Will it change the design? No, the site will still look the same afterwards.

Maybe some super super small changes that you can probably not even tell the difference with your eyes, because if it has used some weird values, then it will try to get close to the value in the framework. But again, you will probably not see the difference. It will also not delete content. It never removes or overwrite your content.

It does not change URLs or something like that. What does it check? Yeah, the instructions like I showed you, all of these different tabs to make sure everything is according to best practices. That's it.

How the cleanup works. You copy the prompt, which I just did, then you run it inside of Claude, and then you read the summary, because it will also tell you like, hey, this is what I did. So let's do that together. I already checked the brand guide page to get a little bit of an understanding of how big the mess is.

It's not that big of a mess, but with some projects, the mess can be bigger. And so now let's just run that prompt inside of our Larkline website. Everything is still connected. Everything, so it should run fine.

Okay, that took around four minutes and it says the Larkline site already follows the Pencilino instructions closely so the cleanup was small. Great to hear. The second paragraph in Y Larkline section on the homepage now uses body large instead of body M. I'm not sure if I'm happy about that.

Let's just go to the homepage. Oh, this one. Okay, that's actually good. Yeah, this is a section where body large actually works better than the normal body text.

So this is just one place where the look changed. Okay. The card style was not complete, so seven cards stacked extra spacing and shadow classes on top of it. The cards now carry its own spacing, okay?

Alright, so the cards should look good over here and over here that still looks good. Loose values, repeated underline spacing and two fixed widths. I'm very curious if it has solved these weird values in the brand guide. It says we still need to set up the favicon.

That's good. We forgot about that one. Search engines, they're still discouraged. Yeah, this will be handled later in the launch checklist because that will do a whole launch checklist.

It's good that it's already showing that we could already do it now, but I know it's gonna come later. Suggestions I did not carry out. Old theme copies, the sandbox for the whole two old copies of the theme. I would remove them.

Great! Remove the old copies of the theme. This is of course something you should do after checking all of the functionality, but sometimes it makes a backup in a folder of the theme if you make a big change. So now we can just say like, hey delete that.

The spacing classes that are not used can stay. And it says an FAQ answer is still types in a 40 RAM, so it says, should I make a new variable for that? That's a good idea. Let's make a new variable for that FAQ with, but don't call it something with FAQ so that we can reuse it in multiple places later.

And before I give it the full feedback, I'm just going to go back to the brand guide. And I'm just going to refresh this to see if... these weird values are still there and they're still here. So I'm just going to make a screenshot. I still see some weird hard-coded values in the brand guide.

For example, 59.99 and then we also have 60 RAM and then 39 .99 and 0.03 EM. Like why do we have these values? Why is this not converted to a variable? And why are there values that are so close to each other?

I also want you to clean that up. So for some reason it didn't do that. I am not exactly sure why. I do think though that this list of still hard coded values is... a bit lower than before.

But I do not like to see these kind of weird values, so I'm just asking it one more time to improve that. Okay that only took like one minute, our 4R done. And Claude already checked the 39 pages and found no add-ons. It has added a few variables and now there are no hardcoded values anymore.

So that is nice. It's using the framework only and it did add some classes for the stuff where there was no class yet. And this is of course also a moment where you should check the whole website and not just a fully trust Claude. So give your website a full scroll, go to the different pages, click on everything and see if everything still looks good.

But as you can see, everything still looks good, so I'm very happy to see that. I think we are ready for the launch so let's move on to the next episode.
```
