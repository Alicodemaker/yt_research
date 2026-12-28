Rino de Boer's course, lesson 29: Keeping your site secure (part 2). Saved with permission stated by the user; names of students removed.

<b>Keeping your site secure (part 2)</b>

```yaml
All right, welcome back to part two of the security episode. In the first part of this episode, I explained a few things about security. Now we're actually going to install it on our website and then run the security skill that I have prepared. So let's first install the security plugin in our website.

So go to your Larkline website and let me give a good example here. Let's first go to updates. I already see notices over here Okay, this is what I by the way mean with Rank Math a little bit annoying that they put these kind of stuff in your face with this really annoying options. It's like yeah, I want to buy.

No, maybe later, so then this pop-up will come back, or I already purchased. I think they're gonna stop talking to me if I click on this one. I do not like this kind of stuff and plugins do that. Anyways, let me give the good example of going to the updates page and then making sure that I update to the new WordPress 7.2, which just came out.

And look on the left over here, they actually updated the icons. Here, look at that, two modern icons now inside of WordPress. If you remember from my plugin that I shared in a previous episode, I actually had this option already in Admin Nino. So now in the newest version, I actually deleted this option because WordPress by default now already ships with modern icons, but I kept the functionality in here that allows you to change the icons if you want so you can still clean it up.

Funny how that happens. Anyways, now everything is up to date. So we're going to go to plugins and we're going to look for Fluent Off, and I'm going to install it. And here you will see that inside of the setup it will actually already ask you a few questions and set up some security features for us.

It's going to be really easy. So here we're going to answer the question, is this the address you are visiting from? It shows my IP address here. So you should check whether you're actually using your IP address.

Maybe some of you are connecting from a different server. So in order to find your IP address, you just go to Google and you type in what is my IP address. You click on this website and then here you can see your IP address. You can copy that link and then just search for it here with comment F and then if it shows up over here you know it's the same code.

Or you can just remember the number. Anyways, this is my API address, so I'm going to continue and here we can set up the two-factor authentication. So an extra layer to login, the default is that they will email you a code. So whenever somebody logs in, they will get a code to their email.

That looks like this. You can also set up an authenticator app. One of these applications where every 10 seconds a new code is generated. They even have pass keys for fingerprints and stuff like that.

So that's definitely the safest option and each person can set it up on their profile page. So you can also turn multiple of them on if you want. So it's really cool that this is FluentAuth and as you can see the plugin also is really beautiful, really simple. For now I'm just going to set up the email code.

So this we'll send an email to the admin email. So before we turn this on and we're being locked out of our website that can happen, I'm first going to open the users in a new tab. And I'm going to check what the users are on this website. And as you can see right here, the main admin is my, actually my old email, [e-mail address].

So that's the email it's gonna send that code to. And then here is also important that you decide who needs a code to log in. So for example, on the Living With Prompts website, I have this setup to only be administrator because otherwise every one of you will also have to get a code to get into the website. But you on my website on this fluent community on this course platform, you are I think a subscriber officially on WordPress.

So you don't have a lot of rights on my website because you're just a subscriber of a product or a consumer. I cannot find the words but you get what I mean. The point is you can decide here what user role are required to log in with this two-step authentication. So for now I'm just going to keep it on admin by the way that custom user role that we made for agents is also showing up here.

Remember the real estate agent role that we made for our custom login experience. Anyways, I'm gonna set this up. Then this is what I talked about. How many times can people try to log in before they are blocked?

So, the recommended option is five tries in 30 minutes. If they fail six times, they'll be blocked. If you know your client often forgets their password, you put it on relaxed. If you don't trust anyone and you know you always type in your password because you use a password manager, you put it on strict.

I'm going to put it on strict. Why not? And it even says it over here, you can add your own address to the allow list later so you can never shut you out on your own site. That's nice, but I wouldn't do that because there is a chance that somebody could get access to your password.

Just use a password manager, that's the best way to do it. Anyways, choose one of these options. Then here is that option that I talked about before. Block the XMLRPC, hide the user names and verify email addresses on signup.

It all shows it inside of this onboarding process. Super easy, but it says over here if you use Jetpack, one of the plugins from automatic, then you have to leave this XML feature on. So I'm going to continue. This one I find really annoying.

You can turn it on, but There is a feature that sends you an email every time somebody logs in. You can also set that on user roles. I do not like that at all because it's literally one message per sign-in as you can see, really annoying. So you can turn it off.

Then you can let it send you a summary once per month, for example. That's honestly fine. Send them to the admin. All right, let's review.

Does this look right? Yes, that looks right. So we're applying the settings. So now we have done all of these things.

I am very happy. We don't need to stay updated. You can just go to the dashboard and Yeah, you can see some stuff in here. For example, if somebody has logged in, you can actually see that over here, which is pretty nice.

So you can see when your clients have logged into the website and has done stuff you can go through these settings. There are some more recommendations and it looks like that my username is not good. Let's go to users. A username is admin.

That is something that I should have set up a little bit smarter when I was creating the website on Hostinger. When we actually started in week three, I should have just used my own name or something not as simple as admin, but that's not something that I can change afterwards. If you go to edit, this is not something you can change anymore. I messed up.

But do not worry because I have my security skill. So let's download the security skill is just a markdown fail. So all you have to do again is just go to your favorite AI tool, go to your settings, go to plugins, skills and add a new skill. Wait, where is the plus icon?

That's so weird. You saw that? I was coming from settings in Claude, going to plugins and from here I cannot even add a skill. So I clicked over here, browse plugins, then I went to the full screen and then here.

I can upload a plugin. You know what? This is annoying. Let's try it in a simpler way.

I'm just going to drag this markdown file straight in the chat and I'm just going to ask it... Can you please add this skill to Claude? That should be a lot easier. It's just a little bit annoying that the companies are constantly updating their UIs.

And there you go. It actually just does it. It gives me a card. I'm gonna approve it.

I'm gonna save it. And now it's added. Okay, that was a lot easier. Another example on how we can do things more conversationally.

We don't always need the UI. Okay, let's now check it. So I'm quickly going to ask it, do you still have access to the Larkline website via MCP? Okay, great.

Can you now load in that security skill and run it through the Larkline website? But I'm just going to ask it like this. I just talked about the security skill with Claude, so it should definitely. Understand this and it asks me some questions.

Why is that? Well, I programmed it that way because it cannot look inside of your hosting, right? It can look inside of your WordPress website, but it cannot look inside of your hosting. So I programmed it to ask you, do you have automated backups outside of your server hosting backups count?

The answer is yes, hosting backups are automatic. For me with Hostinger. Who logs into this site and what should each person be able to do? Does the client need administrator or is editor enough?

The client does not need administrator role editor is enough. I think I already set it up like that No, there are only the agent user role. Visitors cannot create accounts. No, I do not use that.

No, this website does not need comments. So I'm just quickly answering some of these questions. And for your understanding, the security skill doesn't only adjust the process, these types of questions. You can see the full markdown fell over here.

It's actually going to check quite a bit more things. Which are important. So you can of course read the markdown fell if you are interested in it and as always, you can adjust the skills that I give you. You're not married to any of these solutions, it accepts multiple security plugins, but if you always work with word fans, for example, you can just adjust the skill to actually check if you have set up certain things inside of Wordfence.

Just make it your own. And it says, Larkline is in a decent shape. The most important thing first, the main administrator is called admin. Yeah, it says it's a medium risk.

Yeah, it says that it is connected via that username and that it can plan a careful swap. For this test website though, I'm not going to do it, but this is a good learning lesson that the next time you create a website, that first moment where you see username, password, don't be lazy with just using the admin username. Then it says spam protection is missing on the forms. That is a bit weird because I am pretty sure that that is not correct because it's probably looking over here if you go to Miss Selenia's over here then you can see that a honey pot is actually enabled.

Here it says three good things. Comments are still open by default. That's a good one. This website doesn't need any comments, so it's better if we create a small snippet to turn off all of the comments.

The dashboard VAL editor is still on. So that is the appearance theme VAL editor over here and the AI doesn't really use this feature, it uses the MCP so it's good to turn that off and then lastly, it says force unused themes are installed. Oh, I completely forgot that. So it's great that it's checking that now.

So if we go to themes, yeah, you can see that the basic themes from WordPress are still here. Yes, please create a snippet to turn that off. Yes, also, please turn that off. Delete these inactive themes.

So I'm just responding to it now. And you can already see here, it says, Honeypot is a decent first layer and it's fine for now. Bots that fill in hidden fields get caught but smarter ones don't yeah, okay, so for ultimate spam protection It is better to set up one of these four services Turnstil is from Cloudflare. This one is good.

Recapture is from Google. It's also good. And Hcapture is also easy to use, but it does sometimes annoy the visitors with some kind of puzzle they have to fill out. So it turns still from cloudflay as a little bit nicer, it's more like in the background.

And the RECAPTCHA from Google is also nice, but it adds a little widget to your form or in the bottom of your website. You've probably seen it. It's like this little thing, it's like in the corner somewhere of the website and CleanTalk is from what I remember a paid service but I haven't checked this one in a long time, so I cannot say. Then let's go back to Claude.

And Claude said that the WordPress comments feature is off now, the file editor is off, so that should also not be available anymore. Over here, that is great. It reviewed all of the snippets for security and it did find that Priya's role can edit other people's posts. So that's definitely something that I want to limit because I thought that that would be limited.

Can we update it that the agent role can only edit the posts that are related to them. But I had in mind that the agent can only edit the properties that are connected to them, so Priya should only be able to edit these four apartments or properties. And now Claude says that's already how it works. I was wrong earlier.

Oh my god, this is so annoying. Sometimes this happens. So yeah, here you can see sometimes you need to ask it a few times. Are you sure?

Is this correct? Anyways, now our website is a lot more secure. We have installed the security plugin. Put those features on so our front door is connected and we run the security check to check everything.

So make sure to do that for yourself as well. A technical step but of course very important. I will see you in the next episode.
```
