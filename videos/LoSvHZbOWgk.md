---
title: "Watch Me Vibe Design Production App UI in Two Claude Terminals at Once"
link: https://www.youtube.com/watch?v=LoSvHZbOWgk
status: Filed
note: ""
added: 2026-11-24
---

Ooh, interesting. I didn't expect it to do that. That wasn't what was expected. Let's go
back to our file and you [music] know, we got to course correct here. So, let's head back
to focus you and see if it's done anything. Ooh. It's did it. [music] It did it. Nice.
Hey, what's up everyone? I'm running a Claude code session building up the next version of
our application Blitzit. This is how far we've already gotten with all our entire design
system built through Claude code. And I'll probably either have a separate video on this
by now kind of going through how we got this design system set up in the first place. And
we're essentially designing in production ready front end UI, which is incredible. But in
this video I want to focus on my sort of process. Just kind of you know, I'm working every
day on this and so it'd be nice to show you what it looks like to use the terminal to
prompt and build your product. So I thought I'd just get into the process and you guys can
observe what it looks like. So first things first, I want to spin up two terminals instead
of just having one. That's one of the reasons I moved away from the desktop app. I started
in the desktop app and building the original design system for Blitzit migrating the Figma
files here and then building on top of that for new features. But what I found is that if
you learn to work with the terminal, which again it might scare most designers who are not
developers and not technical, but it's once you get into it and you understand how it
works, it's really easy. Trust me. And because you have AI, it's very simple cuz I still
don't know how to set up Claude code in my terminal, but I just follow the instructions of
Claude himself. So like okay, let's get into it. So I'm going to get instructions first
from my this terminal at the top right already has Claude code running in it. And what I
want to do is ask it how to spin up my second terminal. So instructions on how to set up a
new terminal for Blitzit UI and Claude. Okay, so we'll wait for that instruction come
through. Then we'll have you know, we can essentially be vibe coding two feature sets and
two builds at once. Great. So here's a command. I just have to run this. Have a good
project. Boom. And then the second part is Claude. Boom. And then NPM run dev to start the
server apparently. Boom. And I think we should be in. All right. So now that we've got two
Claude code terminals running, I can go ahead and start building my next functionality
inside this live time is what I'm currently working on. I really earlier did the the done
state, which looks really cool with a kind of rotated fun gift over here. And then we have
different states if we are over time for instance and this shouldn't Okay, it's not
working right now, but we'll Yeah, we'll see if the over time could work in a moment and
test that out. And then we have notes, which you can scale. Which is neat. We have
subtasks as well in here. And all of this is like I mentioned earlier is front end
production ready code. And the cool thing about this setup is that you know, I was using
the desktop app before. But it's just way slower to do it this way. I found that not only
can you run multiple sessions with the terminal, but it just seems to code much faster.
And it's even better because our process is that we this entire prototype is not connected
to any back end services. You know, it's not real functionality this point. It's just pure
front end UI with mock data. But by taking this approach, Claude seems to do a much faster
job in terms of building up the UI and also coming up with better UX practices because
it's not kind of having to overthink about the back end logic as well as it does this
work. And once we get it refined and finessed to the point that we're really happy with it
from a experience standpoint, this is already production grade front end UI. So we can
then pass that to our engineering team who will also then use Claude code to wire in all
the back end logic. And that happens much faster and more efficiently than having to also
think of the front end UI on their side. So they don't have to worry about the front end
UI. They're simply vibe coding with Claude code just the back end logic. And that process
just tends to be so much more efficient, right? And so I do recommend that as a team
structure. I am going to go ahead and add the break functionality. It's something that
we're missing right now. I'm going to go into my Figma file and again, you know, we didn't
design this whole product from scratch. We already had all these designs before Claude
code jumped ahead by miles, right? And so the goal is to you know, incrementally bring all
of the Figma designs into Claude code and we'll probably never use Figma after that. And
then we'll keep expanding the features directly using Claude code. Now, I want to bring
these designs in to fast track. So here's a break time feature. This is the break time
code. What I would like to do is take the HTML to give it give it as a reference. So I'm
going to go into my terminal and I will first prompt inside. And by the way, I use
Whisper, which is this tool at the bottom over here, which allows you to voice prompt much
faster. So instead of having to type, you speak it and it does a great job of refining the
final output. So let me speak in my prompt. I want to build out the break time experience
inside of the live timer. Reference these Figma designs from the default state to the
hover state in the HTML that I'm going to provide. So there's that. I will then paste the
default. Actually wait, let's just say default. So just be very specific and then comma.
Let's take the this one and then paste the break time hover. Break time hover. Paste that
HTML and then this is the break time success. Let's call it. I will do the break time time
editing later. I'll let it get to work. Okay, cool. So that's running. In the meantime,
let that do its thing. You know, the cool thing again with this structure is that because
I've got two terminals, I can [snorts] exclusively work on different parts because all
these components are isolated and then collectively used in this final kind of simulation
prototype that you see over here. Which is again just a very efficient way of working
because by working in this way with isolated components, I'll never have conflicts because
in you know, while one terminal is working on one specific component, I will take the
other terminal and work on something completely different, right? And what I want to work
on is the focus view. It's not completely accurate at this stage. This is not how the
design is expected to be. So I'm going to ask it to make it more accurate. I'll go to
Figma. Again, cuz I one shot prompted this the other day and it was just through a
screenshot. What I want to try to do is try to get it much closer. So I [snorts] will take
essentially this component. Where is the component gone? There we are. Here's the
component. So that's the timer component all together. Don't know if it's a good idea to
copy the entire code for that whole component. I wonder what it would do. What I'll try to
do first is take a screenshot. Let's see if this is a good job. I I I haven't plugged in
the MCP in my terminal, but I want to in the interest of moving faster, I'll just you
know, it should The MCP mostly takes screenshots anyway. And I And if when I when when I
want to take the code information, I just simply use the HTML code from dev mode, right?
So I'm in the wrong terminal. Ah, crap. I I interrupted what it was doing. Let me delete
that. Continue. Continue. That should keep it going again. And then from here, build out
the focus view component to be more accurate based on the image. All righty. Okay. So this
looks like it's done. See, I've just I've I have one terminal running, came you know,
started another terminal with a different task. The The other task is completed, right? So
it's just Let's see if it's done a good job on that. Okay, so there's your break. That's
the break done state. That looks kind of cool. Uh It's not really animated. We got to
improve that for sure. This is cuz this is the done state. It's nicely animated. And then
if you look at the break state, I don't like how the break itself, the hover state
changes, you know, is essentially a duplicate text that comes from another place, which is
not how it should work. So let's fix that. The hover state of the break time brings a new
text layer and icons into position. The only new parts that can animate in is the icons
and the actions on hover. And the way we can do that is let's see, from the done icon
button can come from the left rightwards into position and the expand icon can come from
the left Sorry, the right leftwards right? And the break time text and the timer text
don't have to animate in again because we already have it there. Okay, so that was a very
wordy prompt. Let's see if it works. Again, see how Whisper does a good job of polishing
what my intent was with that prompt. So it's done a good job there. This terminal is
running. Now, you know, would have been cool to have a third terminal to keep running, but
>> [snorts] >> you know, that's just me being maybe being a bit too ambitious. So we'll
we'll stick around for this. Okay, so the first hover state for the break is done, but I'm
not too happy with it. It's kind of created default gap to accommodate those buttons, and
of course that's not what we want. So, we got to fix that. Currently, the break time hover
state is accommodating the icons to animate in by leaving the gap. We shouldn't just leave
the gap between the break time text and timer. The break time text and timer should be in
its default positions, and it should animate to accommodate those icon buttons. So, make
sure we follow the correct kind of UX practice there. Hopefully that makes sense, but it
came close, right? For a very raw spoken prompt, like it's it came close enough, right?
And it's just about iterating from there. So, let's see what it's doing over here. So,
here still running through this. Let's see if it's done any adjustments so far. Nothing so
far that I see um that is that's made any changes. I don't know if it's making changes
directly on the live component, but we have an MD file that essentially tells Claude to
make sure that the final prototype is just a a package is packaged out of these existing
components. We're always sort of mirroring the components or we're syncing the components
between what we see here, the style kit, and the final simulated prototype. Okay, this is
already done. So, I like this the the the task stuff. You know, they're more incremental,
smaller changes, so it looks like it's doing a good job to kind of move fast across those.
So, love it. Okay, let's try that again. I don't like how the the done button doesn't
really move into place, but it kind of gets revealed behind it. Like there's a sharp cut.
I want it to animate in rather. Okay, the done button in break time is sort of in a static
position, and it's being revealed, and there's a clear clipping of it as it would get
revealed behind the text. I want it to actually animate in from the left and let the break
time also animate to accommodate it versus being revealed. Whisper is powerful in terms of
accuracy. Like you know, it's this is exactly what I said, right? And it's done a great
job with that. Ooh, there we go. It's already done it. So, you can see the animation has
been adjusted, and it's animating into position versus kind of being revealed from the
back, which is much better, right? >> [snorts] >> Um so, boom. That's done, and then
that's break. Expand, we'll work on that later, and then we have the done state for break,
which we need to improve, too. So, let's go ahead and start improving that. The done state
of break time needs a similar animation to the done state of the task. Follow the same
done state animation as in the in in the task done state as well as for the break. I don't
know. That was a bit of a broken I you know, I wasn't really sharp on that prompt, but
let's see what happens, you know? It's not about perfection. Let's see if it understands
our human imperfection and how we communicate. Okay, so let's see what's going on with the
focus. Ooh. Uh Interesting. I didn't expect it to uh do that. That wasn't what was
expected. Let's go back to our file, and you know, we got to course correct here. So,
let's keep it simple. We'll go and take the first component, and we'll take the default,
and we'll head over to dev mode. Screenshots, you know, you can get lucky with
screenshots, and I have gotten really lucky with screenshots, but I think when it comes
down to it, code just never lies, right? So, let's jump back into the file. Ooh, wrong
file. And paste the code. The design is not accurate to what we see in the screenshots
provided um for the counter dial. Follow this HTML code. This is the default status of the
live timer dial. All right, so let's see what happens there. Okay, this one's already
completed. Let's go back to the live timer. Nice. We got the the animation for it, and the
the the strike through isn't what we'd want to have, to be honest. It's got a full width
strike through, which we fixed in the done state before. We had the same issue with the
done state, but um it's an easy fix. Let's get it done. The break time done state has the
strike through that goes throughout the entire width. We should just maintain um the width
of the the break text, and also make sure we stay consistent in the text itself. It should
stay as break time, um and yeah. Okay, so that's what that looks like. Text is a bit big,
I feel. Like look at the done text on uh the title text over here, and look at the break
time text. Like the this is the break time text in the the timer itself, and then when we
go into the done state, it like it scales up, right? So, um the strike through is working
now. Um follow Make sure the break time text is the same size of the title text of the
done state task, um and follow the same color styling as well uh along with the time
taken. Let's see if it scales down in real time. We'll wait for it. We've got nothing else
to do. We've got two terminals running at the same time with work being happening. I
wonder where it's pulling all of these gifts from. It's probably uh I don't know if it's
downloaded itself or it's using Giphy API. Like we can find out. We can even ask Claude.
There we go. So, it's just done it. Um the strike through doesn't feel like it's perfectly
centered. Um let's see if it fixes that. Okay, it's done it. Uh let me see what Maybe it
is centered. Maybe it's just my eyes. Yeah, it doesn't look centered. The the the done
state looks centered. The break time doesn't look centered. The strike through in the
break time text isn't fully centered. Make sure it's centered. Are you sure it's centered
in the vertical axis? It looks like it's a bit higher up. Let's go back to the done. I'm
I'm I'm Am I tripping? No, that is clearly centered. Look at that. The strike through is
beautifully centered. And on break time, it just feels a little bit higher. You know what?
I'm not going to break my head over it. It looks clearly like there is a strike through.
That's what matters, so I'll I'll stick to it. All right, so we got the time. Uh I want to
be able to adjust the break time value here in case, you know, if they actually took a
longer break, you know, and they just didn't have time to adjust it or um you know, they
the the tracking went for longer, or they needed to reduce it. So, let's go ahead and do
that. On clicking the break time timer, allow quick uh text edits to be implemented to
change the break time if needed. Okay, so this is more of a functional feature versus just
like some of these static UI stuff that we've been doing. So, let's see what happens.
We'll now Focus is done. We'll switch over to focus. Ouch. That is weird. What is going on
there? Okay, let's see what's happening cuz it's probably a a mask Figma type thing going
on here, which is what is Yeah, so I think it's the It's the dial. Like the dial of it all
isn't really coming together. All right, we're going to have to try to fix this. Um So,
the dial properties are not coming as expected. I think um you know, maybe you don't have
the radial properties that Figma has to turn it into a donut. Um maybe you do, maybe you
don't, but we need a proper dial here. Um try to reference the screenshot and make it into
a real dial uh with green fill and um dark or semi-transparent glassy um default state
with the green gradient fill and a green gradient glow around that. That prompt's going to
be terrible. Yep, so let me get back into it. Let's see if this works. All right, coming
back to the live timer. Live timer break. Oh, it's asking me to it's allowing me to edit
the the break from the text field directly. That's not what I was expecting. I was more
thinking we should be able to do it in the done state. Uh but it's interesting that we can
do that. Let's try something else. Can we make the time editing available in the done
state of the break time [snorts] text, not just the live state? Okay, the focus view is
still in progress. Do we have time editing capabilities? Now, this has already been done.
So, we can edit the time here. Let's see what we can do. Like if I do 30, um five. Okay,
so it doesn't actually work. Make sure the text field for the done state break time
follows the same format as all the other timers HHMM um allow smart allow smart editing so
if you make it you know, five then it turns to five minutes. Um if you only enter eight it
turns into eight minutes. Um if you add eight 30 it turns into eight hours and 30 minutes
for example. So whatever smart implementation we can do similar to any other of the other
timer fields, let's follow that that practice. Let's see if that works. I think we had a
smart implementation here. If I type like 20 yeah, that does 20 minutes. If I type um 1530
that's ooh 1530 is interesting. 15 30 does 25 hours. That's interesting why it does that.
Let's try 2030. 33 so it's like keeps adding time almost. Try 000 So yeah, interesting.
Got to figure that out. I don't know if this is more of a front end logic that we need to
kind of adjust on um in the front end UI itself or there's a back back end consideration
here too. Um I guess not. I think this primarily front end so if we build the front end
logic and then we tie it to the back end. Now, I'm not a technical person so I might be
completely off key here but uh that's what I'm assuming here, right? So okay, so the focus
dial is done. Let's go to the focus dial. Ooh. That's close to what we the implementation
we have on the actual design. I'm happy with that. We're getting there. We'll have to see
what it looks like when it gets far into the timer. Uh first thing that I noticed is a
there's a hard clip at the top. So let's fix that at least. There's a sharp clip at the
top of the uh dial. Um make sure that content overflow is uh is visible um so that we
don't have the blur of the um timer dial gradient clip. Okay, so it's done something here.
Okay, let me ask question. Is the smart time parser um working in a way that it would
follow is this have you done some example inputs or can I will this work regardless of
like would it work across any type of input in a smart way and is this is there back end
consideration here that we have to figure out or can we completely implement the smart
approach on the front end and then whatever input uh gets added that then gets pushed to
the back end. Let's see what it says. I've no idea what to expect there. Let's go into the
timer regardless and see if this works nicely. So in here we're going to go here one.
Okay, that didn't work. The smart time parser doesn't seem to be working. I've typed five,
I've typed 90 and I'm not getting the final result as expected. Current approach is fine.
>> [snorts] >> Okay, so you still need to fix that. Uh in the meantime let's go back to
the focus view and see what's happened. Yep, there's no clipping now exactly what we hoped
for. We can do some more work on this but for the time being I want to focus on the the
action uh in the focus view. So let's go back to my Figma design and see what we can pull
from these. So here's the the full timer screen with the with the actions um and the
ability to add notes and the glassmorphism effect that we have. So what I'm going to do is
just take this aspect of it and I think this might be a component. We'll go to the main
component. Okay, so you do do do do. Okay, Figma MCPs is now in it looks like. So let's go
ahead and test this out again. I'm going to go to my session. I'll copy the screen link on
Figma for my component and let's give it a prompt. Use this screen link reference to make
an accurate design of the action buttons in the focus view. Getting back to my other
terminal, the done state is done now. Let's go ahead and see if that actually works. 30
becomes 30 minutes. So we've got a proper parser here. Two becomes two minutes. 100
becomes an hour. Um yeah, because you wouldn't expect 100 hours. Perfect. Exactly how what
I was hoping. Let's now essentially fix the size of the field for the um time taken. So
for the break time done state time taken field um make sure that the text is centered
inside of the field and make sure that the field is uh it has a awkward amount of left
padding. Um maybe we can reduce the padding or set it to fit whatever the best approach is
here. Perfect. Now the field is as expected. However, the empty state of the field does
not look good and we need to take a screenshot of that and fix that up. >> [snorts] >> The
empty state of the text field for the break isn't uh great. See the reference image. We
need to make sure that the um placeholder text HHMM fits um so uh improve that please. All
right, so we have been able to fit the uh HHMM timer value inside of this which is great.
That's what I was expecting. I do wonder if the timer value should be consistent with the
task timer font. Um so we could also do that. Let's let's go ahead and and do that. Um
actually wait but then I do wonder what does the done state look like? The done state has
timer value at the bottom right which is a little bit different. Um so let's go ahead I
think the way we've implemented is fine I guess. Let's keep it as it is for now. Um let's
get back to work. Extend break uh it's sort of just going straight back to a break and
then continue is going to the same task rather so Let's see. We got boom. Boom. Boom.
Okay. In the break done state, make sure that continue animates back into the existing
task uh smoothly. Let's shoot that in. All right, last but not least before I close off
the session, I want to make sure that the timer edit as well as the extend break timer um
follows the actual design over here that you see which essentially is this little um step
uh adder. So you can add I think you know, you'd incrementally add maybe either one minute
or five minutes per click. So let's let's go ahead and get that design accurately done. I
am going to switch to dev mode and copy the HTML code reference here. There we go. There
it is. So copy that. Um and then we'll prompt it in here. Make sure on clicking the break
time live timer that we have the step time adder which adds time in five minute additions
um with the option to also manually type your own type time inside of the time field. Um
this can happen on the live time inside of break. And then we're going to go to Figma and
then we'll paste our HTML right there. And see how that turns out. In the meantime, we're
going to see where we're at with the focus view. Still working through it so let's see
what Claude code comes up with. This time is referencing my Figma file as well so cool. It
looks like it's referencing my Figma file accurately. Um it's pulling information from the
Figma file it looks like so that's cool. Good to see. Okay, what do we see over here? Now
replace the counter area in the active state. Okay, let's go back to the live timer and
see how that's coming along. Ooh. There we are. That's what it looks like. What we want to
do is we want to not have the hover state when we're in a um time editing state. Make sure
during the break time edit state that there's uh for the live timer there's no hover state
until we exit the break time edit state. That should do the trick. Okay, so this is
continuing to move forwards. Let's see where we're at on the focus view. Still nothing
updated yet. It looks like it's starting to rewrite the entire focus view uh TSX file.
Yep, there's no hover state now. That's worked. Beautiful. Okay, so we've got that. Now we
want a success uh sound on marking the break done. So let's do that. I want a beautiful
success sound that's a little bit from the success sound of a task marked done just for
break. And uh so going into the break state, the sound can be more of a um something
that's relaxing, something that kind of uh you know, a a sound that signals the user to
decompress to like a think of a meditation app that's going into a meditative state, you
know? Like a an ambient s- um pulse sound, an ambient gong or in a in a sense, right? That
was a a mouthful of a prompt. Let's see how well it does for that. Okay, so let's see
what's going on over here. Let's allow all edits. So let's head back to the focus view and
see if it's done anything. Ooh. It's did it. It did it. Nice. Pretty accurate. Um some
awkward issues over here like there's not supposed to be a done button on the right here,
but I'm glad that it's, you know, it's gone along and it's just implemented a lot of the
stuff that I have in the design. So from here it's not going to be hard to kind of work
off of it. So super exciting. Okay, let's continue building towards this final version.
All right, so now that we have the break time sound, let's go ahead and test that out.
That sound is perfect for break time. It's exactly what I was hoping I did a bad job
describing it, but Claude interpreted it in the most perfect way. I What did I say
earlier? I think I said some something like ambient gong, relaxing, signals to the person
that they're in a state of relaxation. >> [music] >> Really, really pumped. All right, so
the focus view has completed its last task and it's done a good job of bringing the design
closer to the final the actual Figma file, which I'm really happy with. But I'm going to
pause on that because, you know, we've done enough work here. Um we've done most of the
heavy lifting in the live timer. The live timer pretty much has all the states good to go.
We have the done states. We have the the break states, the break editing states, um which
well I have to fine-tune to add an exit to this cuz I can't actually exit this on the open
you hit enter essentially, so that's fine. And then we have now the reverse state of the
break sound, which is nice as well. So like when you exit the break or mark it done, you
have that sound. Uh let's just >> [music] >> hear that properly. So a bit weird. I want to
adjust this just a tad, but it's almost there. Um then we have the notes. We have s-
pause, the editing of the time, adding more time to your EST, the play sound, the adding
of subtasks, and the next. Perfect. So that's pretty much all the states good to go in the
live timer. Probably have to finesse a little bit more there before it's, you know, ready
to be shipped to our uh development team, but it's all there, you know? Like it's not far
off and I'll probably continue to finesse this and I'll probably do a separate video where
I'll exclusively focus on the focus view um in another session. But I hope you enjoyed
this live prototyping session. Stay tuned because I'm constantly doing this and my
intention is to continuously share my process in this sort of style of video. Um if
there's anything that you want to see specifically, maybe a more focused session on a
specific problem, um let me know in the comments, you know, I'm happy to walk you through
the the setup process of your Claude Code Terminals. Uh you know, perhaps you want to s-
start with the sort of an entry-level approach with the Claude desktop app and that's a
great way to get started. That's how I got started. Um but open to hearing what kind type
of content you'd like to see from me because um this is where it's at for me. This is what
I'm going to be focusing on, largely what I could imagine in 2026. I'm essentially all in
on Claude Code at this point. Other than that, I'll see you in a future video and of
course never stop building.
