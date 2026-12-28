Rino de Boer's course, lesson 20: Adding the property filter and map. Saved with permission stated by the user; names of students removed.

<b>Adding the property filter and map</b>

initial ai prompt for filter

```yaml
I have an idea to add filters and a map to the website. I basically want the main properties archive page to have filters on the left so that means that we can go from a three-column to a two-column layout. That filter should be AJAX and have stuff like price sliders and neighborhood categories, and number of bathrooms. Then I also want to be able to look on a map. This can simply be a 2D map with clickable pins for each property. Since all of the properties are in New York, this can be done quite easily. But I don't want to use Google Maps, because I don't have an API key. Make sure that each property card is small, with a little image, the name, the street, and the price. Make sure that it's well mobile-optimized. You can view this page with the two-column grid or switch to the map view with some tabs. Ask me any clarifying questions and prepare an HTML preview for in the style of the website before you implement anything so that I can give feedback.
```

```yaml
Hey, and welcome to another episode. In this episode, I want to build a feature that I think is really cool and used to cost us hundreds of dollars. But now, this can be done in a few prompts. But this is more like a tricky effect.

So what do I mean? Right now, we have the Properties Archive page. This is now a three-column layout and it works. But let's say that this website has a hundred properties, then it becomes quite hard for the website user to find the house that they're looking for, because what do we have right now?

We only have like A few categories like for sale. We have another few filters here that are not even connected to our neighborhoods. I don't even know what this is. And so I had this idea to turn this page into a filterable list.

So we're going to sacrifice the left column over here and make filters. And then on the right, I just want a two-column layout. And then I also want to have two buttons over here that allows me to switch to a map. So that people can see the map of Manhattan.

That will be really cool, right? And so basically it's something like this, where we see a little map. And then we can click on these bubbles. I'm not looking at this whole filter here at the top, that would basically be the left column, but then here on the right you would see that map.

Hey, by the way, this is Bali. Look at that, Ubud, I've been there. Anyways, this used to be only possible with external paid plugins and I don't want to say anything negative about a company like Crocoblock, I have loved them for years. And I still love them.

I think they're a great company. I've made many tutorials about them, promoted them for years. So I think for me it's okay to say now that we don't really need all of this anymore. That said, if you still have a Crocoblock license, it doesn't hurt to use that, because they come with a bunch of functionality out of the box so you don't have to prompt that much.

But for something like this, We can totally do that by prompting. So the page will probably look something like this, filters on the left and then results here on the right. So how would I approach something like this? Because this is quite hard.

It's easy to mess it up. So what I would do is, instead of just giving Claude a prompt straight away, I would first prepare a prototype so that I know what it's going to look like before I ask Claude to build it. And I do this for two reasons. One is to save tokens because making a quick prototype is a lot faster than actually making it on the live website with real data because then the AI has to work harder.

And two is I also want to keep the code clean. Because with tasks like this, if the AI doesn't really understand what you want and it builds something, And that then adds a whole bunch of stuff to the database that you don't want. Then you end up with a whole mess, you have to hope that it's gonna clean it up, but you cannot really check it. So yeah, it's better to prepare.

So what I would do is for this task I would also definitely start a new chat and I would say something like this. I will also absolutely put it on Opus. I have an idea to add filters and a map to the website. I basically want the main properties archive page to have a filter on the left.

I have filters on the left. So that means that we can go from a three-column grid to a two-column layout. The filter should be AJAX and that means that the filter will be instant. I don't want the page to reload when we change something in the filter.

So if you use this keyword, AJAX, Then it will build an instant filter. It's going to be a lot nicer. And I want to have stuff like price sliders, neighborhood categories, and a number of bathrooms. So here I'm giving it a little bit of freedom again.

Then I also want to be able to look on a map. This can be simply a 2D map with clickable pins for each property. Since all of the properties are in New York, this can be done quite easily. But I don't want to use Google Maps, because I don't have an API key.

The thing is, if you want to use Google Maps for this type of feature, you have to set up Google Cloud and have an API key and set up the billing. And that makes stuff a lot harder. If your client really wants Google Maps yet, then you should absolutely do that. But you can do this for free.

There are map systems that are free. Make sure that each property card is small with the little image, the name, the street and the price. Make sure it's well mobile optimized. From my experience, if you add these type of big features, the mobile is going to look like a mess, so I already warned it like, hey, you better check the mobile.

You can view this page with a two-column grid or switch to the map view with some tabs. So basically telling it we want to have the grid or the map. Ask me any clarifying questions and prepare an HTML preview in the style of the website before you implement anything so that I can give feedback. So yeah, this prompt is not perfect, but I'm doing that on purpose.

To show you that it's doable like this, I was literally just putting on my transcription and talking to the computer, but a prompt like this is not good enough, I think, to immediately implement it. That's why I'm asking it to generate a preview in here. So let's see what it comes up with. Okay, that took three minutes.

And it has a few questions for us and it says the HTML preview is inside of the folder. So let's check it out. And there we go. How cool is that?

Oh wow, it immediately made the tabs exactly as I had in mind. I thought they would be here on the right, but on the left is actually fine. These filters look absolutely beautiful, look at that. Incredible, I am super happy with this.

I just don't like that the scrollbar is visible here. Let's test it. Does it also have like bubbles to show if we have active filters. No, it doesn't show that.

Okay, but at least this works. A price slider, and this is really really cool. Let's check out the map as well. Wow!

That is really nice. And as we can see here in the corner, It's using OpenFreeMap from OpenStreetMap. And what happens if we click on these? Yeah, this is exactly what I had in mind.

Incredible, I am so happy. That is so cool, we can zoom in, we can zoom out. You see guys, we do not need something else. Oh, here are the bubbles.

Okay. Alright, so here are the bubbles and then here at the bottom, I think we can clear the filters. Alright, I am very impressed by this first version, but I am of course going to give it some feedback and it asks us some questions. So let's answer that first.

The first question is about that there's no coordinates yet. And I've had this a few times before if you have a location field like this. You can work with latitude, longitude, but that's a little bit messy. It can do that automatically.

So I'm gonna tell. Generate the latitude and longitude fields data automatically based on the street address. It can actually do that. Second question is about the AJAX.

It's basically questioning my idea to load the full list, but I'm not really sure if this is a page speed issue or an SEO issue. It says SEO over here. So I'm just gonna ask it. What do you recommend and what if this website has 100 properties.

So now I'm just going to give it some feedback in that same prompt. I do want the pills to be here so that it doesn't add another row. Make sure that the active filter pills are on the right side of the grid and map switch. And put them on the right next to the amount of results.

The font size of the actual home titles is quite small. And also the font size of the text in the filter. I want you to go one step up for almost everything here on this page, according to the brand guide. See, I'm not telling it anything, I'm just referring to the brand guide.

I want you to remove the visible scrollbar in the filter. I want the Clear All Filters button to only be visible if there are filters selected. And I want you to move that on the left side of the active filters. Alright, so let's give it this input.

Okay, that was less than a minute, let's give it a refresh. There we go, everything is a little bit bigger. Let's see if it has listened to us. Yes, perfect, clear the filters.

We can see the active filters over here. Beautiful, let's see what happens when it's full, and then it goes to the next row, that is totally fine. The titles are a little bit bigger. The scrollbar is gone and it gives us a suggestion for that AJAX load.

It says we should have a Load More button so that it will still be quick when we have 500 homes. Very nice, sometimes AI will ask you a question and you can just ask it. What do you recommend? It sometimes wants to be polite or it expects that we have all the answers.

So yeah, it really depends of course on your knowledge. This is also a learning process. And then one last thing it says, can you fix the wrong neighborhood assignments for those seven properties? Yeah, so In order to make this test project a little bit interesting, I basically changed the neighborhoods to make sure that more properties would be connected to certain neighborhoods.

So now the street addresses are actually not in the neighborhoods that these homes are in. So he's basically asking me, should I fix the street names? Yes, please fix the street names to make sure that those are in the actual neighborhoods they are in right now and then please go execute and build this thing. Alright, there we go.

Alright, that took quite some time, 14 minutes, but I shouldn't complain, because it only cost me a few tokens and setting this up by hand would have probably taken me an hour. So let's refresh the properties page and let's see, wow. That looks amazing, this one still scrolls. What if the screen becomes a bit smaller?

Okay, then this one scrolls separately from this one, that's an important detail. Let's see if the filter actually works on the actual website. Yes. So if we would go above four million, then the...

Yeah, this one would only show up. Perfect! So this one works. Let's check out the neighborhood that works, the bedrooms.

It doesn't show it here in the preview, but that should work as well. And let's now check out the map as well. And yes, that works as well. Amazing.

Oh, there's only some spacing issue over here. But does it link? Yes, it does actually link to the actual property. So this is a real upgrade to what we had before.

Really, really cool to see this. So I'm just quickly going to open the mobile responsiveness. Let me put this on the right. Let me turn on mobile.

And let me start off by clearing all of the filters. Okay, this alignment is a little bit weird. So I think on mobile what I would do is make these two tabs 100 % of the width. Let's check out the filters.

Okay, that opens in a nice pop-up so that the filters are not in the way. You see, normally the filters would be all at the top. But now is in a pop -up so that people can use it. Then there's an Apply the Filters at the bottom.

Perfect, so the clear button is over here. Let's test if that works. Yes, that also works. So beautiful view on mobile as well.

The map Also works on mobile. Beautiful. So the only thing that I would do is like... Give it some feedback for that space.

But hey, look at that, we have a complete filter system now on the website. Again, this would have normally cost hundreds of dollars and probably an hour of setup time. Now we have it in our website with a little bit of preparation for a prototype and it basically one shot the functionality. I think that's amazing.

So we have prompted it and we have tested it. Beautiful. I will see you in the next episode.

```
