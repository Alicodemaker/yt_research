Rino de Boer's course, lesson 21: Setting up invisible pages. Saved with permission stated by the user; names of students removed.

<b>Setting up invisible pages</b>

ai prompt to check for invisible pages

```yaml
Check whether the invisible pages on this website are set up. These are the pages visitors only see in certain situations, and nobody designs them by default:
1. 404 page (broken links)2. Search results page, including the "no results" state3. Thank you and confirmation pages (after a form, order or booking)4. Legal pages (terms and conditions, privacy policy, etc.)5. Maintenance page
For each one, tell me:- Does it exist, and does it match the design of the site?- Is it relevant for this website? For example, a booking confirmation only matters if the site has bookings.
Give me a short list of what is missing or needs work, and what you would recommend. Don't build or change anything yet. Wait for my approval first.
```

```yaml
Hey, and welcome back to another episode about invisible pages. What are invisible pages? These are the pages that you didn't design, but website viewers can end up at them. And many designers and developers forget them.

A 404 page. When a link is broken, how does that page look? And this one is actually quite important because if a viewer lands on a 404 page, there is a disappointment, right? It's a broken link.

So often companies add a little bit of a quirk or a joke or a little animation there to make it a little bit less painful. Then the search results. Do you have a search on your website? On our website, we don't have a search.

We only have filters, so we don't need to set this up. But did you check it? The 10 Q -pages, if you have a booking form. An actual paid checkout.

Or just a normal form. What about the legal pages? What about a maintenance page? You don't want to prompt every single page, so in order to make it easy for myself, I have a prompt that I am of course sharing with you.

You can just copy it. And give it to your favorite AI. You don't need the best model for that. And this prompt will not immediately execute.

It will first check whether we need some of these pages, which one already exists. And then it gives you a summary before it executes. So you can safely run this. In the meantime, I'm going to check the back end because I do remember that we already have a thank-you page for the form, which I already improved a little bit as well.

So this is the page people see when they fill out the valuation form, very important. There is also a back to home button. And I do see that here in the footer we have, oh, there's already a privacy policy page as well. So let's check that out.

So that is actually nice to see, even though it's probably not complete. Let's check what Claude is seeing. It gives us a little table and the answer is a bit weird in my opinion because it says we need a search results page. Even though we don't have an actual search, And it says we don't really need terms and conditions, which makes sense because we're not processing bookings or sales on the site.

Right now we don't need a cookie plugin yet. And somehow in this step it found that we have two Fluent Forms demos, which I actually saw before, which we can delete because we only have one form on this website. And so I'm asking it, do we really need search results? And it says, remove the search form from the 404 page.

So that is a bit weird what is happening here, so let's check the forms. Contact form, fees, valuation. So I'm just going to ask it. Give me a 404 link so I can check the page.

So let's check how that looks. The street does not seem to exist. Oh, here is a search. And what is this search form?

Let's inspect it and let's see if we can find that form. I don't see anything about Fluent. So I'm a bit confused here what's happening, but we definitely don't need this search field here. But you can see that Pencilino automatically set up something fun, which is, “This street does not seem to exist.” It's a little joke, which is good, so I'm just gonna ask it.

Where is that form on the 404 page coming from? Is that Fluent Forms? Alright, we definitely do not need that search form, so please remove it from the 404. And did you also want to remove the other two Fluent Forms?

Because it's not being used on the website, right? Alright, it says it is gone. So let's give this a refresh. And it is not gone.

The Novamira connection only allows PHP file writes in a sandbox folder, but not in the theme. What do you mean? That's not correct. No, you can just write straight into the theme.

Let's see what's about to happen. I think this is one of these moments where Claude becomes a little bit insecure. See, this is so weird. Sometimes it just shows you like, hey, I cannot do that.

But then you say like, no, you can write to the theme. We literally generated the theme with Pencilino, and now it says, no, Novamira doesn't allow this. I think it's good that I actually showed this in the episode. Okay, so make sure to check your response from Claude and check the invisible pages.

This is one of these tasks that is a little bit boring, but I think it separates an amateur from a pro. You want to make sure that all of the pages that your visitors can land on look good. I will see you in the next episode.

```
