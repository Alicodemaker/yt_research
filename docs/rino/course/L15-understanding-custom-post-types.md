Rino de Boer's course, lesson 15: Understanding custom post types. Saved with permission stated by the user; names of students removed.

<b>Understanding custom post types</b>

usinf acf vs custom fields generated with claude

ACF is well tested, has a great editing experience and works with a lot of other plugins, that's probably why it got so popular. The downside is that it adds an extra layer on top of WordPress. In terms of code: it apparantly stores a second hidden row per field, and things like repeaters can get heavy on bigger sites. On a normal site you will barely notice it though. But that's a complaint I've heard more experienced WP pro's talk about regarding ACF.

Generating the fields with Claude uses the built in WordPress hooks, so it's not completely vibe coded. It stores data in the same place as ACF, just with less overhead. I can't promise it is cleaner than ACF in every case, but everything has been working well since I switched.

I would say the trade off is potential maintenance. And ACF gives you a visual builder that you don't have with this approach.

For clients, I actualy prefer generating the fields because you can control how they look. Add details,etc.

scf vs acf

- scf is the same as acf just with all pro features for free

```yaml
Welcome back. I want to explain a few things about custom post types and how this is different from how we did things before. So, the absolute basics, most of you already probably know this, but any type of list on the website, we are going to make a real estate website, we are already making one, and that has a list of properties, right? There's multiple properties or houses, apartments on this website that is a list, you can open these posts and then you see the fields, the custom fields.

Here's a real-life example. This is a coffee shop website and there are a few locations. Inside of each location there is some basic info, there are a few fields. These fields are connected to the front end.

And so they're not static fields and therefore when you edit them with Pencilino you can't do that directly but you can do that inside of the pop-up and I added a little feature that it shows you which field it actually is. So we change it over here and now it changes to the city where I was born. Fun fact. There are different types of lists, right?

You could also have a list with real estate agents with people. People of those can be other types of fields. These fields can be linked to each other via a relationship. Real estate agents are selling certain properties.

Maybe it will be interesting to see what properties, what real estate agent is selling. So that's where relationships comes in. WordPress doesn't give you these things, right? You need to make them.

These things are called post types, a type of post. But WordPress doesn't give these to you, because they of course don't know what your website needs. The only thing they give you is the default normal post type, which is called Post. These are the blog posts, like this.

You can have categories, you can set up a featured image, this is where you put the blog post. How do you set this up? Well, there are multiple ways to do this. First, there are plugins that allow you to create these post types by just clicking on stuff.

The most famous one is ACF. This is short for Advanced Custom Fields and another popular one is JetEngine. That's from a company called Crocoblock. If you don't know anything about this, forget about it, but I know many of you have a license to either this one or either this one.

Now, because we're using AI, we can also use WordPress hooks. Since 2010, yeah that's 16 years ago, WordPress has the hook system that allows you to create post types inside of WordPress really easily if you know how to write PHP. And who knows how to write PHP? Well, our big friends, Claude and ChatGPT.

We actually don't really need plugins like ACF and JetEngine anymore. That said, these plugins have benefits. Decently great out of the box, they come with a bunch of features. Many websites already use them, so the data is in there.

Clients are used to it, so there are still reasons to use them, but hey, we're now in the agentic age, we want to reduce the amount of plugins, so we actually don't need them anymore, because again, WordPress already has these features built in to create post types if you write PHP yourself. Okay, and then it's also important to know that plugins can sometimes also create post types. WooCommerce, the biggest webshop platform on WordPress, creates a post type for you. So on this website, I actually have WooCommerce installed.

Of course get the normal WooCommerce options, but products, this is a WooCommerce feature, is basically a post type, decides what the fields are inside of their plugin, right? These are the fields. This is a standard WooCommerce shop. If you install LearnDash, you can add courses.

I don't use LearnDash, I use FluentCommunity. Anyways, it adds a post type for courses or if you install an events calendar plugin, it adds the event post type, right? So plugins can add post type to WordPress. You can do that by hand with a plugin like ACF or you can code it, but now with AI.

So all of these things can generate post types for us, super useful, very important. Post types are not the only thing that is useful in WordPress, because we have also something that's called the repeater. So a repeater is a field that repeats itself. As an example on this coffee website, we have the workshops post type, right?

So we have different workshops on this website. Let's go inside of one of these posts. So all of these fields are custom fields. For example, the start time of this workshop, that is a field.

This is by the way made with JetEngine. It's the same idea right You have one option over here, you fill in the time, you save it, and it changes it on the front end. What if you have fields that are not always the same amount? So for example, what will you learn?

These are three chapters, but maybe the next workshop has five chapters. So if you would just use fields, then how many fields are you going to add in the back end? Are you gonna do a maximum of 10? Like when I started out with WordPress I didn't know about repeaters so what I would do and now it's just funny when I think about it but I would just create like 20 fields and then I would say to my client like well if you only need three fields you just fill in three fields and if you ever go beyond 20 you can give me a call.

Now I know better. Repeaters solve this. How that works is that add another option in here and it will just expand the list And yes, this was a normal text box, that's maybe not the best example. A place where this is almost always useful is with FAQs.

Because with FAQs you want to expand or shorten the list, right? So this FAQ right here is made with a repeater, right? So now there are two questions, but if I want to add a question I could just do that in here. So let's add that question in there and there we go now we have an extra FAQ question.

So these can be used inside of post types but they can also be used on other pages. Can just ask Claude or ChatGPT if it wants to add a repeater. So this is one of these terms that you need to remember. If you didn't know about repeaters, this is a moment to write it down, right?

Custom fields inside, repeaters also have fields inside of them, but you can expand them. Are inside of another page. A post type creates posts and posts have their own URL. A repeater doesn't have a URL, it's just an expandable content box basically on a page.

On my Larkline website, we can, for example, use that for this section, what stands out And then we're just gonna tell the AI, like we want a checklist here, but always make sure to divide it into two columns so that if we have eight checkboxes here, that is a four by four. These types of things can just be fields, custom fields, because they're always one answer. The same for this type of stuff over here. This whole thing is a post part of the post type that is called properties or homes or whatever name we're going to give also going to have neighborhoods but these I think should be categories that later we can make a page an archive page that lists homes inside of that neighborhood.

If you're not sure whether you should use a post type or a repeater or maybe a category, then just ask your AI. Really good at that. Once it understands what you're trying to achieve. You don't have to understand everything, right?

That's the beauty of this time that we're living in. Then the last thing you should absolutely understand is options pages. What is that? Well, every website has certain things that appear on many places throughout the website.

For example, a phone number. But what if your client changes their phone number or maybe their main email address or their office address, right? This happens sometimes. And then if you don't use an option page, you basically have to remember like, oh, where on the website did I add that phone number?

Yes, now with AI, it can find that for you, but it is better to save that phone number in one place. On this website. The phone number is here in the footer all the time, but it is for example also displayed over here. So in the back end I made an option page called Company Details and then here are just two fields.

So once I change that number over here, let's change it to 7.7, update, then we go to the front, and we will see that it's updated over here, over here. If we would go to another page, it is also updated everywhere. The last thing I want to say is that you can combine them. Some companies have one FAQ that appears on multiple places throughout the website.

So in this example where we had the workshops, it makes sense that each post, each workshop is a different type of list, right? So then the repeater is inside of the post. There's one FAQ that appears on multiple pages then you want to combine it. It's not smart to then ask Claude to add a repeater on let's say the contact page and the home page and then have those content in two places.

No, you're going to put a repeater on an option page, right? An FAQ shown on several pages, you combine that. That's a smart way to do it. A location page, that's of course a normal post type with fields.

Mix and match it to make sure the website is smart. Then, I want to say one thing, because I know many of you know the plugin ACF, and I also know that many of you know about the fights that happened. I think one year ago now, between the WordPress founder and the company behind ACF. The company behind ACF is WP Engine.

At some point, they got bought by another company, according to the founder of WordPress, friends, they got greedy, there was a whole bunch of other crazy stuff. I made a video about it. Anyways, WordPress founder kind of like stole or forked a version of ACF, which they then called Secure Custom Fields. So this one is advanced.

This one is Secure Custom Fields, okay? This one now has all of the Pro features of ACF. And first I felt a bit bad recommending this version because it's basically a stolen version. But now after some time I feel two things have changed behind this is probably a little bit greedy so it's not that bad of a thing and two we can vibe code anything right now like almost everything is vibe-codeable right it's generatable so there's not really that much value anymore in these custom plugins they're really advanced.

This is a personal thing. Some people don't like to use it because it gives them a bad taste in their mouth, but if you don't care, this version has all of the Pro features from ACF. So this is a choice, are you going to use a proper custom post type plugin? Do you feel more comfortable with that, then you can use Secure Custom Fields?

I right now like to build it myself. Again, what I said with those WordPress hooks, WordPress already has these features built in and Claude can really easily use that. It's just a little bit less pretty out of the box, but even that you can customize. But Claude can also control these plugins for you, set up things within these plugins for you.

So if you don't really trust AI yet to create your custom fields, you think it's still too risky, I would say go with Secure Custom Fields. If you're like, let's vibe like me, then we're just gonna build it ourselves and then we don't need a plugin for that. All I wanted to say regarding custom fields, option pages, repeaters. Hope that this brought some clarity and now let's start converting in the next episode.
```
