Rino de Boer's course, ideas page. Saved with permission stated by the user; names of students removed.

ideas

make it faster and easier?

Do you think we could combine the seven skills I counted in the challenge into one or two and cut down on the number of prompts? I imagine a simpler workflow built around four main stages of creating a website.

1. <b>Client brief.</b> Understand the client’s needs, expectations, and goals.
2. <b>HTML prototype.</b> Present an initial version of the site so the client can review and approve the design, site structure, pages, copy, and images together.
3. <b>Development and WordPress setup.</b> Turn the HTML prototype into a WordPress theme, then configure the admin area, dynamic fields, SEO, forms, and security.
4. <b>Testing and launch.</b> Test the site from a visitor’s perspective and go through the checklist before it goes live.

Each stage would bring together the instructions, the essential prompts, and a checklist. The idea is to approach every project in a consistent way, take out some of the guesswork, and deliver polished websites faster while keeping track of the details.

some questions to ask clients

Regarding your project, the most important thing is to get information about your client, like: what would they want the website to achieve in the ideal situation? Where this consultant shines in his industry? So where is he different? What does his sales process look like? Do people prefer to send him a message? Does he call? Does he want people to book a call? Fill out a form to qualify leads. What do his competitors look like? What does he like and dislike about them? This is the information that can help you to avoid a generic output.

importance of understand the output of chatgpt

It's important that you focus on making sure that you understand why the output from ChatGPT is a good approach. If you end up in a video call with your client and the client is asking you why you made certain changes, and the only thing you can say is "because ChatGPT said that" then you are burning your own boats.

It's a process between you and ChatGPT. That's why I say in the challenge that you should treat AI as an assistant and not as a replacement. But that comes down to making a decision so that you keep control over the project. It's okay if you use AI to analyze a bunch of PDFs, but you need to have that discussion with ChatGPT, and you need to make sure that you understand it.

You can do that by asking the clients questions after you had that conversation with ChatGPT. Clients will actually appreciate that if you ask them something like, "Hey, do I understand this correctly? Is this the problem? Do you think that this solution that I'm proposing is a great way to solve it?" Because then they really know you are invested, and then they are okay with you using AI.

The question is not really "should you skip certain steps." The question is, "which steps do you need in order to maintain the quality that is required for a project like this?" I hope this helps.

if your client want to access to the MCP server

I think the chance is quite small that a client will ask for an MCP connection because most clients do not understand what an MCP is. But what can happen is that they do want to use AI to do some stuff on the website, like adding content.

Instead of giving them access to the Novamira MCP (which is way too powerful), I just hook them up to the normal WordPress MCP connector so that at least they can then use ChatGPT or Claude to generate some posts. This has been really useful for my clients. And it's also safe for me because I know that they cannot really mess something up because they don't have access to the powerful stuff.

Regarding the prices that really depends on the project and your experience in designing, building and (most importantly) selling. These days the websites that I sell vary between 5,000 and 15,000. But that's after many years of practicing. A few years ago I was still charging 2,000 to 5,000 euros. And it also, of course, really depends on the country that you're in because the economy is different everywhere around the world. Pricing is a very difficult topic so I might make some content about it later.

migrating wp sites

I also often use the built-in tools from Hostinger but if you are working with different hosts then I like to use Migrate Guru. It's a free plugin you install on both of the websites and then it guides you through the process. It just runs the whole thing via their cloud. It's free, it's amazing, and it works very well.

use application password if getting connection lost error

use application password if getting connection lost error

some css/html effects like the ray light effect may not work on all browsers (fx safari)

some stuff like the ray light effect may not work on all browsers (fx safari)

other security wp plugins

patchstack and better shield

the default admin user on a new wp install

Whenever the default "admin" is set up by auto-installers, I add a new username with admin rights. After it is working, I delete the "admin" user.

seo in wp tips

Nice episodes, some good SEO up-selling points in part 1 i can give to clients in the future. and not chaotic in part 2 at all haha.

I use Slim SEO as it sits in the background, is barely noticeable and isn't aggressive at all. especially when a client wants full backend access, they get really hung up on the scores. Although i do see the positives of having a visual representation of actual improvements or missing elements, but i'll probably ask ai to check all of these once live, and then ask it to show the improvements i've made in a pdf that i can send to the client as proof of improvements along with my invoice!

If you don't use facebook or x like me then you can use whatsapp to test the social media title, desc and image by sending the link to myself or the client once i've double checked.

resizing images

- Q: I'm curious if you resize images before uploading them (while making the site). Like with that huge Unsplash one, for example. Obviously the client won't do it, but would you have pre-resized it down to 1000px or something (depending on how big the image is meant to be on the website) and then let the website compress it further? Or would you have just uploaded it at its full size and be okay with the 2500px Wordpress does? I always resize it beforehand... but I would like to have permission to not do that, if possible
- A: yeah that's a good question. For big images I think the default compression back to 2560 that Wordpress is doing is fine, but Pencilino already has instructions built in that it will look at how big the image is being used on the website and then resize it to 2x that size (so that even on retina screens it's still sharp). So that's why I'm not sure if we need a resizing option inside of Compressino as well. You just need to make sure that before you publish it, you use the cleanup prompt so that Pencilino checks those image sizes

comment abt the handover skill

Super clear and very practical, @rino. My own documentation has a pesky habit of drifting, and I often struggle to make sense of what I actually did in the code, or what I wrote in the documentation years (or even months !) later.

I think it would be great to add a feature that generates a nice "User Guide" page for the client. That’s what I deliver to them, and the quality has improved significantly since I started letting AI handle it, though you do have to keep an eye on it to ensure it doesn't get too wordy.

proposal to edit a section in handover skill

- Maybe add a separate overview with post types, repeaters an option pages?
  Claude suggests:

  Proposal to replace section 6:

  <b>6. Dynamic fields</b>

  Give a separate overview (one table each) for:

  - Post types: name, slug, purpose, where shown.
  - Taxonomies: name, slug, linked post types, where shown.
  - Custom fields: name, key, what it belongs to, where shown.
  - Repeaters: name, key, where it is edited, sub-fields, where shown.
  - Option pages: name, where to find it in the admin, what it stores, option name, where used.Also include custom admin screens that store settings. If a type does not exist on the site, say "None".
- another proposal: I use the handover skill cuz I forget what I did a year or more earlier. Is it possible to add a section so I can add notes?

1 long scroll page vs breakout pages

This is interesting because I recently moved back from the long for page design (because we love our scroll) to having dedicated breakout pages. So now my main page has all the key information but then I have their top 2-3 services as break out service pages and I added back an about/contact page as I was lead to believe this helps more with SEO. What are your thoughts?

 yes, this is also true. It is good to have dedicated pages for SEO, but in this phase, I am mainly focusing on the user experience. An SEO optimization comes later. At that point, you can decide to add more pages, but starting with many pages does require users to click more, which increases decision-making, so that's why I start out in this clean way.

proposal abt css framework skill

I just checked again the Design and CSS Framework skill. Wouldn't it be nice, to put in a section there to only propose color and font combinations, that fit the WCAG 2.0 AA Standard? Or is it already in anywhere?

Thanks so much for the positive words, and yes, you're totally right. I think the CSS frameworks code should do a little bit of a better job with that.

Thanks for the input. I'll see what I can do to update it. And before we publish it, there's still going to be the launch checklist (week 4), which will also check the accessibility one last time so that the time gap between the first prototype and the final version of the site is also covered.

Novamira Pro's memory ability

Novamira Pro's memory helps the AI remember things about your site. But it only loads once Claude is connected, so it doesn't stop Claude from reaching for the browser first. For that, add one line to your Claude project instructions, like "for WordPress changes always use the Novamira MCP, never log in via the browser". Then it should happen less.

wp default link structure and novamira

<b>Quick tip for everyone setting up Novamira on a fresh WordPress installation!</b>

By default, WordPress often has its permalink structure set to "Plain". This means you'll get a connector URL that looks like this:

<code>/index.php?rest_route=/mcp/novamira-oauth</code>

Instead of the preferred URL:

<code>/wp-json/mcp/novamira-oauth</code>

The first URL format doesn't always work properly.

To avoid this issue:

1. Go to Settings → Permalinks in your WordPress dashboard.
2. Change the permalink structure to "Post name" or "Custom Structure".
3. Click "Save Changes".
4. Continue setting up your Novamira connection.

Hopefully, this saves someone some troubleshooting time!

novamira update

The recent update of NovaMira (maybe it's the Pro version) you have to go under the AI Activities in WordPress too if you want to change permissions.

ai questions while building

Claude asks me some informations that you have not talked about : "Some optional skills fit this job. Which ones should I use? lwpr-css-framework matches the CSS framework the prototype already uses (boxed-l, title-1, heading-on-light…). Novamira's custom-theme-build is a guide for coding a WordPress theme.”

but Claude can ask different questions based on how you set up your system, so we may see different questions. The CSS framework is already in the HTML files, so you don't have to use that one again. Novamira's custom theme build, you shouldn't use because Pencilino takes over that role.
