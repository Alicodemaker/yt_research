---
title: "No more clamp() magic numbers"
link: https://www.youtube.com/watch?v=bLB90QwRki4
status: Filed
note: ""
added: 2026-11-24
---

The thing that's confusing when you're
using clamp is always this middle value, because like, what do you put there? What size viewport width should you put? And usually we're going to have a plus
or minus in there to deal with zooming. And, yeah, it just makes it, like, awkward
to know because, say, I change those numbers, the start and end point for
where that's happening is going to change compared to where it was before. Now, I change it again and you just end up
magic numbering those and trying to figure out where they're starting, where they're
ending, And it's all really a bit of a mess, and we can simplify that with the
progress function that looks a bit weird, it's a little bit longer, but oh my
goodness, is it so much easier to use. We're going to be breaking all of that down
and we're going to look at ways to make it more readable as well. But first,
let's look at one of the things. This is all set up with clamp, and I magic
numbered all of my points, and I'm sure you've run into situations... Where you get
this type of thing going on where you can see like some of the font sizes are currently
changing and some of them aren't and then other ones start changing and then
they stop changing at different points and the whole thing can be really hard,
especially like to coordinate things across proper type scales and
other stuff like that. And it's often why we use tools like
Utopia to help us out to create fluid type scales that actually work and don't run
into the problems like I'm looking at right here. But, we can do with progress. I've set all of this up and you can see
that everything is actually changing all at the same size altogether. It's just,
it's super cool, how this works. And the reason I'm talking about it today
is because it's recently hit Baseline newly available, meaning it's in
all the browser engines. And before you go, if you're
like, oh, I can't use this yet. We're going to look at how you can use
it today, just using a little bit of a different technique that works exactly in
the same way that has actually quite good browser support. So stick around for that,
but yeah, progress is really cool and something to keep an eye on because it's
not only for typography that this is going to make our lives easier, but, I do think
type is a very nice example of where we can be using it. So to get started with this,
let's take a look at a little bit of how progress is even working. Where you can see here, I've set up this
fluid custom property and this custom property is looking at the viewport
width and then has a 500 and 1000 here. And currently we're going to
use this for our font size. It's not currently working. But you can
see I have this fluid of 1 right here. And the progress will always
output a value between 0 and 1. It will always be unitless, which is, kind
of interesting, because CSS doesn't have a lot of things that give
us unitless values. But you can see here, if my viewport
is larger than the 1000, we're at 1. And then once I go smaller than 1000 here, it starts doing the progress until we get
all the way down to, as you'd guess, 500 there. And when I hit the 500, my font's
disappearing because the font size of zero is valid. So it is, that font
size up here is, is disappearing. But yeah, we, we get the progress
from between 500 and 1000, as a unitless value. And then what we can
do with that is multiply it and add it to some other numbers to actually
give us some numbers up here. So now you can see this is actually fluid. So smaller than 500 pixels,
my font size will not adjust. It's going to be at 48. Then as this gets
bigger, once I get past that point, we're always multiplying now this
fluid times 16 pixels. That would probably be one rem. We're going to switch things
to rem soon, as I mentioned. But now, so like 0.66 times 16 plus 48. So it's always going to be
increasing by a little bit, slowly but surely until we get to our one. And then we hit that top of our progress. And now it's the 16 pixels. Plus 48
pixels, which gives us a total of 64. So it not only is it predictable the ranges
we're working with, but it's actually really easy to set the math to know exactly
what your minimum and maximum font sizes will be, just like when
you're using a clamp as well. Now, the hard part with
this is reading it, which I completely agree with. The hardest
thing I had with this was being able to make sense of what I was looking at
as I was playing around with this. So, the first thing I would probably do
is something like this, where I'm just passing the minimum and maximum font sizes
off somewhere else, like, to a, somewhere else, to a custom property, so I know I'm
playing with this, and then I don't ever have to come into this area
here to set any of this up. And then all of it works in exactly
the same way that we had it before, and it just makes our
life a little bit easier. Of course, then we could change other things
too, or we could set up other minimum and maximum values. This one, maybe you
don't need to do, but I do think it makes it a little bit easier as well by setting our,
vmin and our vmax here for the fluid type scale. And then again, just having a,
using those where you need them. And so this just makes the
code so much more readable. You get there, you can see the values you
want to update and you don't have to worry about the complicated math
stuff that's going on. And that always makes
me pretty happy, right? And then you just come in
and change the values. So now I've changed my maximum value to
get larger than I can even get on my screen right now. Yeah, I think
it works pretty well. And as I said, we can
switch all of these to rem. There's no reason to actually be
using pixels for any of these. These ones could definitely be pixels. I don't think it's going to
cause any issues if they are. 'Cause it's really just
measuring where the viewport is. If you're zooming in and out, that will
impact the size of a pixel anyway. So that should be fine. But then we can
continue using our actual font sizes, all being set up using rem values. So the multiplications, everything
else will always be on rem. So if somebody is zooming in and out,
it will be impacting, beyond it. It's not like those issues where if you've
only used a viewport unit where you end up getting locked in, Maybe with pixels it
would be okay, but just zooming would still work, but pixel values for font sizes are
always something to be avoided, so I'd probably use these still as
pixels, and then over here, use these in rem most of the time anyway. And this works really well if you just
have specific sizes that you want to be setting, but sometimes you're
going to have type scales, right? Like you'd get on a site like Utopia. And, if you have something like that, where you
want everything to grow and shrink at the same time, it also makes
this incredibly easy to do. And what's better than using a generator
like Utopia or something else, and I love Utopia, it's a fantastic tool, but the
nice thing with this is it makes it much easier to customize if ever
you want to make changes to it. So, it looks complicated right now, how I
have this set up, but if we break it down, it's really not that bad. The top half of
it, like, everything here is what we've already looked at, even up to here. This base is just setting the font size,
basically how I was doing it before. What's different is now I've introduced a
type scale, And if you go on Utopia, when you're setting things up, you always have
the type scales you choose for your small screens and large screens.
So I've set that up here. And now I'm also using the power. Look at this. We can do power, set things to the power of,
so I have my type scale. So I'm just multiplying
that by my type scale. And the type scale is following the same
fluid, feature that we had set up here. So that as the font sizes are increasing,
the type scale is also increasing with it. And what that means, if you're not familiar
with the type scale, It's just, like, when you're at small screens, all the font
sizes are closer in size to one another, so, like, there's not a huge difference
between each one of the steps up here, but then as this gets bigger, the larger font
size are getting progressively bigger and bigger and bigger compared
to the other ones. One of those hockey stick ones, exponential scale instead of a linear scale,
and that helps us with our power things that we're using right here. And if you're
worried about browser support of the pow function, it's been around for, like, four
or five years in all browsers now, so it should be pretty safe to use. It's definitely
Baseline widely available, and it has been for a while now. So yeah,
that's basically what we're doing. Take our base, multiply it by our type
scale, and then do it by a power of for the other ones, so it scales in that
way that I was talking about. The thing is, it's still kind of weird to
look at this if, you know, readability is always a thing. People, whenever I look at
more complicated things like we see here, people like to comment on, like, oh, you're
writing CSS that teams would never use. I think teams should be using this, and I
think we can make this super easy to read. The first problem with all of this, in my
opinion, is on the type scale, though, of the first number being really straightforward,
but this other number here... Just feeling really random because we had
to do some math to figure what that would be to actually get to this. So, of course,
we could just pass that math in, you know, do the math in the CSS instead. So, just set your small type scale, set
your large type scale, and then do the math the same way we were doing the
math for our font size previously. Exact same thing here to be able to have
the different font sizes that we actually want. And that's just, to me, makes things
a lot easier because now we just set all of those up there. And then if I do change
the values here, so now I have a bit more of, like, slightly larger at small sizes,
but much more aggressive at big sizes. So just to compare, this is before, and then
after, we can see the larger font sizes are getting even bigger. So very
easy to come in and adjust these. If I want to make it smaller and
less aggressive, just as easy to do. Very similar there, but even less aggressive
here, because I've also lowered the larger type scale. So these are
super easy changes to make now. And my code is more readable. We can even
rearrange this, add a couple of comments. We'll see an example at the end, where we
can do that just to like get rid of any readability issues as
far as I'm concerned. But before we do that, the other thing that
I mentioned was browser support and how progress is in all browsers now, but
you might want to use this today. And you're like, ah, Kevin's talking
about this new CSS feature again. I can't use it for three years. You can use it. And to know how to use it, we want to sort
of understand how progress is working. And basically, this is what it's doing. It's saying, like, 100vw minus the 500
pixels I was mentioning before, divided by 1000 pixels minus 500 pixels. This
is the math that happens inside the progress function. We can do math in CSS,
so we could do that inside of a calc. Passing those exact numbers into the calc
should work, except there's an issue, and I can't do this in Firefox,
at least not yet. Typed arithmetic is something that is in
CSS now, and Chrome and Safari support it, so I could divide lengths by each other
and actually end up with a unitless value, but currently Firefox isn't supporting
that, which makes it, oh, maybe this is a deal-breaker, but it's not a deal-breaker,
because we have tan and atan. With tan and atan2 specifically, we can
actually get the exact same math that progress is doing and get it as a unitless
value because the tan(atan2()) trick has long been used by those CSS wizards that
are out there to do all sorts of crazy things to get unitless values
to then do other stuff with. So if we want to see how to do that, it's
a little bit more complicated, but not that much more complicated, to be honest. We still have our fluid vmin
and vmax that I would set up. And then for my fluid, instead of using
the progress, I would put a clamp. The reason I'm doing a clamp is because
I'm doing a clamp between zero and one to contain that. You'll notice the
progress always clamped there. There's actually a no-clamp keyword that
you could put in progress, but it's only in Safari now, or only in, I don't,
it's only in one of the browsers. I think it's only Firefox actually. So yeah, we're always generally speaking
for now, at least going to be clamping between zero and one. And then I'm doing
the math that I just broke down on that earlier slide, but I'm doing it inside
of a tan(atan2()) function that gives me the exact same thing. It looks weird, but
we're getting the exact same thing that we were getting of a zero to one unitless
value, meaning we can do the exact same math we were doing previously. And we can see
here is an example of it in action where this is the code that's currently on the
screen and it's working exactly as it was working before without any issues. And once again, people are going to say,
Kevin, it's just this unreadable mess, but like, they're happy with this. This is just
pure magic numbers in a big way that a generator basically has to
be required to set this up. And the reason we need a generator for this
is because of the complexity in here to have a type scale. If we do want a type scale,
like I have right here, like I mentioned, where the fonts are growing at different
rates, depending on the screen size, there's not really a way of setting that up with
clamp, at least that I can think of. So we end up with these, you know, magic numbers all the way down. And then you leave a comment in the code
going, if you need to change these, go to this generator. And this is how they figure
out how it works, I guess, or if they need a new step or something like that. Whereas if we're using progress or if you're
using atan2, you know, either one, it wouldn't really make a difference here. The atan2 version, you set up your custom
properties here, you set up your bases here, you set up your type scales here. These are the only values
that you ever need to change. And then you just come in here, project to
project, paste this snippet in, and then just change the values you
need for your given project. And then all of this will never change. It doesn't have to change. And if someone's
like, I don't understand what's happening here, you can leave a little bit more of
a comment pointing to this video if you want, to help explain it to them. But if they are fine with something like
this, I don't see why you wouldn't be fine with something like this, that you could
actually at least understand the inputs that would have to go into it to change things. And beyond that, going back to what we were
talking about at the very beginning is I know not all the time people
are using type scales. You have a Figma file and you need to follow
specific values that are in your Figma file. We can do what we
did at the beginning. We set up our fluid vmin
and our fluid vmax. We use our progress or the tan(atan2())
trick here, which is a calculation not to be touched to figure out what our
fluid value of zero to one is. We set up our font size before I
was only doing it for the demo text. I could just say that all of my important
text here is, and these could be classes as well, fluid classes, are going
to be using that font size. And then on each one of the elements, I
just say what I need my min and max font sizes to be. And like magic, this one's
not very aggressive because I went with pretty small font sizes, but you can come
in with any values you want along the way here, and it's going to work. And to me,
this is so much more readable, once again, than the clamp versions we
were looking at before. So if you learned a couple things along the
way here and you really did enjoy this, I would encourage you to go and check out
the first link that is right below this video, which is to my
course, CSS Demystified. That can teach you a whole bunch more about
how CSS works and help you work with the browser instead of fighting against it. And with that, I'm going to
say a very big thank you to my enabler of awesome, Johnny, as well as all
my other patrons and channel members for their continued support. And of course,
until next time, don't forget to make your corner of the internet just
a little bit more awesome.
