Rino de Boer's course, ideas page. Saved with permission stated by the user. Students' comments are summarised in our own words; answers and tips that read as Rino's are kept as written (the page doesn't always say who wrote what).

ideas

make it faster and easier?

A student suggests merging the seven skills into one or two, with fewer prompts, around four stages: client brief, HTML prototype (approved by the client), development and WordPress setup, and testing and launch. Each stage would have its own instructions, main prompts and checklist.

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

Students mention Patchstack and Better Shield as other options.

the default admin user on a new wp install

A student adds a new user with admin rights on a fresh install, checks that it works, and then deletes the default "admin" user.

seo in wp tips

A student prefers Slim SEO because it stays in the background, and clients with full access don't fixate on scores. The student has AI check the SEO once the site is live and make a PDF of the improvements to send with the invoice. To test the share title, description and image without Facebook or X, the student sends the link on WhatsApp, to themselves or the client.

resizing images

- Q (summary): a student asks whether large photos should be resized before uploading, or uploaded at full size and left to WordPress and the compression plugin.
- A: yeah that's a good question. For big images I think the default compression back to 2560 that Wordpress is doing is fine, but Pencilino already has instructions built in that it will look at how big the image is being used on the website and then resize it to 2x that size (so that even on retina screens it's still sharp). So that's why I'm not sure if we need a resizing option inside of Compressino as well. You just need to make sure that before you publish it, you use the cleanup prompt so that Pencilino checks those image sizes

comment abt the handover skill

A student finds the skill clear and practical, because documentation tends to drift from the code. The student suggests a "User Guide" page for the client as well: AI makes it much better, but it has to be kept from getting too wordy.

proposal to edit a section in handover skill

- A student suggests replacing section 6 with one table each for post types, taxonomies, custom fields, repeaters and option pages. Each table has the name, the slug or key, what it belongs to and where it is shown. Write "None" if a type doesn't exist.
- A student asks for a section for their own notes, because after a year they forget what they did.

1 long scroll page vs breakout pages

A student went back from one long page to a main page with the key information, separate pages for the top 2-3 services and an about/contact page, because it should help SEO, and asks what Rino thinks.

Rino's answer:

 yes, this is also true. It is good to have dedicated pages for SEO, but in this phase, I am mainly focusing on the user experience. An SEO optimization comes later. At that point, you can decide to add more pages, but starting with many pages does require users to click more, which increases decision-making, so that's why I start out in this clean way.

proposal abt css framework skill

A student asks whether the skill could propose only colour and font combinations that meet the WCAG 2.0 AA standard.

Rino's answer:

Thanks so much for the positive words, and yes, you're totally right. I think the CSS frameworks code should do a little bit of a better job with that.

Thanks for the input. I'll see what I can do to update it. And before we publish it, there's still going to be the launch checklist (week 4), which will also check the accessibility one last time so that the time gap between the first prototype and the final version of the site is also covered.

Novamira Pro's memory ability

Novamira Pro's memory helps the AI remember things about your site. But it only loads once Claude is connected, so it doesn't stop Claude from reaching for the browser first. For that, add one line to your Claude project instructions, like "for WordPress changes always use the Novamira MCP, never log in via the browser". Then it should happen less.

wp default link structure and novamira

A student's tip: a fresh WordPress install often uses the "Plain" link structure. The Novamira connector address then looks like `/index.php?rest_route=/mcp/novamira-oauth`, which doesn't always work, instead of `/wp-json/mcp/novamira-oauth`. Fix: Settings → Permalinks → choose "Post name" or "Custom Structure" → Save Changes, then continue the setup.

novamira update

A student notes that after a recent update, permissions also have to be changed under AI Activities in WordPress.

ai questions while building

A student was asked by Claude which optional skills to use: the CSS framework, or Novamira's custom theme build.

The answer:

Claude can ask different questions based on how you set up your system, so we may see different questions. The CSS framework is already in the HTML files, so you don't have to use that one again. Novamira's custom theme build, you shouldn't use because Pencilino takes over that role.
