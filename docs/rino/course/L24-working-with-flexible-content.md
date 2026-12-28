Rino de Boer's course, lesson 24: Working with flexible content. Saved with permission stated by the user; names of students removed.

<b>Working with flexible content</b>

ai prompt to add flexible content

```yaml
Add flexible content to the About page of this website, so the client can add an optional section below the current team section.

This is not a new person in the team list. It is a separate section with a short story about one person, in a two-column layout: a photo on the left, and a title with the text on the right.

The client can add this section when someone joins, and leave it out when nobody does.

Before you build anything, show me the plan. Wait for my approval.
```

```yaml
Hello and welcome to a bonus episode for week 3. I might have something really really interesting about flexible content, how we can expand what clients can do with a website that was generated with AI. And I have to give a huge shout out to a student from the community. The student asked if clients can build their own pages from ready-made sections inside of the boundaries of our design.

And my first answer was always no, because Pencilino only allows you to edit the content, so the text and the images on the front end, and of course do stuff with dynamic content, so maybe like add a post, but that's within a section that already exists. But there are some ways to do it. First is that you could work with dynamic visibility. If you didn't know, dynamic visibility is a powerful feature that allows you to say like, hey, if this input field doesn't have any content yet, then hide that whole section of the page.

And that can be useful. But what about adding an extra section to the page? And that is what the student is talking about. So he said that he noticed that many larger development agencies use custom themes, but then they have some kind of interface that allows them to add, remove, or modify sections.

And this feature is actually called flexible content. And I didn't think about this when I was building Pencilino, even though I built Pencilino to be compatible with advanced custom fields. So if you didn't know, advanced custom fields has this feature called flexible content. And then it allows you to add certain stuff to the website.

I never really used this feature because I was always using a page builder. And sometimes I gave the client access to a page builder, but then they messed it up. So then I had to clean it up. So I said, no more clients touching the page builder.

And I stand behind what I said. But I never thought about that this could be the solution to giving clients more freedom on what they can add to the website. So he says, for example, this makes it easy for users to highlight a temporary promotion, for example, an event, something they can add and remove later, but also just the ability to expand pages. Is this possible with Pencilino?

And so I started testing it. So here on my coffee website, this is my demo website that I use for Pencilino, here you can see a page. Okay, so this is a location for this coffee shop. And the page ends here.

This is literally the last section. And so I started testing it with flexible content. And now look at that location sections add a section. So now I can add a text and image section.

Let's add some dummy text in here. I can choose an image. I can say image on the right or image on the left. I can save it.

I can go back to this page refresh. And look at that we have a new section in the design of our theme. And this will even have our Classes system. So it's built in a proper way.

So I'm happy to say that this actually works. So let's give a huge round of applause to that student. Thank you so much for this idea. This is incredible.

So let's try to add another one, right? This is for example deals. I can say like our latest summer deal. You get unlimited coffee for life.

So this is a repeater inside all flexible content. So let's add this to the website and let's see what it's going to do. Refresh here and now we have two deals. This section didn't exist before.

So what is this exactly? Well like I said this is done with ACF Pro or secure custom fields. So here inside of field groups, page sections, section type, flexible content and here you can actually see these fields. You can ask your AI to set this up for you if you're using ACF Pro or secure custom fields.

If you have JetEngine, which I know many of you have, you can do something similar but it's not exactly the same. Like I said you can use a combination of dynamic visibility, components, but you don't need to use any of these plugins. You can also vibe code it yourself. So let's do that together.

I have a test prompt over here and what does it say? Add flexible content to the about page of this website. So I had this idea that for our Larkline website we would add a section over here that would highlight one of the employees. So let's say Larkline has a new employee.

They want to add a little bit of a story there. They keep it there for a month and then they remove it. So that's basically what this prompt is saying. Please add that.

So let's try and see what's going to happen. Just going to run it. It is showing me a plan because I ask it, show me a plan, wait for my approval. On the about page, a new box called story section.

It has four fields and then it says a checkbox. It's not exactly what I meant. A checkbox is more like dynamic visibility. What how it works in ACF Pro.

And so good that this happens again. It says a checkbox is the wrong model. So that looks better. Yes, and make sure that for each section we can decide whether the photo is on the left or on the right so that we can add some variety if we want to have more stories of the team.

So that we get a zigzag design. All right, that took around 10 minutes. I am super curious if it understood. So let's now just go to the edit page because that's where we need to go.

Rank math. We can just close that off. And here look at that extra sections. So let's open the page so that we can compare.

Right. So now I have this version open. There's nothing yet here. Okay.

Now we're going to go here and we're going to click on add a story. Look at that. It actually looks already great. Oh, and that's of course because I added the instructions now to the new version of Pencilino, so that's nice.

Really cool. So let's just fill it out. Can you give me some kind of dummy text for Marcus and how he started in this company? Okay, I am super interested, and we can add another one, but let's first test this.

We should see a new section. Look at that, it works. Great, this is really cool, guys. So now I'm asking it to also generate some stuff for Sofia, because I want to test if we can then change the layout.

Put in some text in here. So this photo position is on the left, this one is on the right. Let's click on update, and let's give our page a refresh. Or now we should see a new section here.

Look at that, and even a different, if use a different background. Of course you can prompt it like that, but that's how it already set up. So this is awesome, guys. We now literally built a system that allows our clients to extend the pages.

And so now, if you want to take this to the next level, what you could do, I don't know if that's a good idea, but it is technically possible: you could let your clients add new pages to the website. You just need to ask Claude to make sure that when somebody creates a new page, that a few of these basic sections show up, because, for example, right now on the homepage there's nothing, because we have prompted Claude to only show this stuff on the about page. So this is awesome, right? So what do you need to do if you want to test it?

You need to decide which sections your client needs to add. This can be temporary on one page, like I did right now, or you want your clients to add pages yourself. You of course need to run the prompt, approve the plan, try to build the page yourself, and edit the section in a pop-up. We haven't done that.

Let's try that. How does this work together with Pencilino? And it should just open it in a pop-up, because it is a dynamic field. Yes.

And then, yeah, look at that, it works. I mean, it's a little bit squeezed in this little pop-up window, but people can always, of course, go to open in the dashboard and then just edit the stuff here. So yeah, we have basically built a system now that allows clients to make pages, add sections, but we can decide what they can and can't do, because on the about page our clients cannot change the top. So it's, it's really cool, this, and much better than what you could do with a page builder, because with a page builder, if you give clients access to the page builder, they can do everything on the page.

But now we can say, hey, this section, this section you don't talk, but you can add this section. So yeah, one more big shout out to that student. This is a great idea, and I am sure that many of you will be happy with this idea. So this is a successful experiment.

I'm very happy I made this episode. Let me know if you're also as excited as me. You can always place a comment on these episodes, and, and then I will see you in another video.

```
