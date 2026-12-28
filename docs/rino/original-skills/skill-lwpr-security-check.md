---
name: "lwpr-security-check"
description: "Do a basic security check of a WordPress site before launch, after big changes or when taking over a site. Reports the most important fixes in plain language and never changes anything itself. Use when asked for a security check, a security audit or to secure a site. Not a pentest."
---

# Security check

Use this to do a basic security check of a WordPress site: before launch, after big changes, or when you take over a site. AI looks and reports. It never changes anything on its own. This is not a pentest and no guarantee that a site is safe, it checks the things that most often go wrong.

## Rules

- Look, don't touch. Report what you find and propose a fix. Never change security settings, users, files or plugins yourself. Only fix something after the user picks it, one fix at a time.
- No attack tests, no password guessing, and never ask for passwords. Recommend strong, unique passwords, but don't pretend you can check how strong they are.
- Never do these, they break the AI connection to the site: disable application passwords, use FluentAuth's "revoke every application password" button, make files read-only or change file permissions.
- Check what you can check yourself through the connection (users and roles, registration setting, plugins, settings, files). Only ask the user about things you can't see.
- Only call something a problem after you checked it properly. If you couldn't check something, say so instead of guessing.
- Fixes that need code go in the site's snippet plugin, never in the theme. Follow "Adding a code snippet" below, every time.
- Write the report in plain language. The user is not a security expert.

## Ask the user first

Some things you can't see from inside WordPress, and some depend on the project. Ask only these, in one short message before you start, and use the answers in the check and the report:

1. Do you have automatic backups, stored outside your server? Backups from your hosting company count.
2. Do you want two-step login for administrators? I recommend it. (Skip this if it is already on.)
3. Does this site need comments?

Don't ask about anything else you can read yourself: who has an account and which role they have, whether visitors can register, which plugins run. If an account has more rights than it seems to need (for example a client with Administrator), ask whether they need that.

## What to check

### Updates and software

- WordPress, plugins and themes up to date
- Inactive or unused plugins and themes (suggest deleting them, not just deactivating)
- Plugins without an update in over a year, or from unknown sources (pirated "nulled" plugins)
- A supported PHP version (Tools > Site Health)

### Users and logins

- No administrator with a guessable username like "admin", and no forgotten test users or old admins
- Every user has only the rights they need. Read the users and their roles yourself. If an account looks like it has more than it needs, report it and ask
- Login protection: is there a security plugin (for example FluentAuth) with limited login attempts, and two-step login for administrators if the user wants it?
- Usernames hidden from the public, and XML-RPC off
- If visitors can create an account (check the registration setting), email verification on signup

### Site settings

- HTTPS works on every page, and the SSL certificate is valid
- The theme and plugin file editor in the dashboard is off
- Debug mode is off, PHP errors are not shown to visitors, and files like debug.log can't be opened in a browser
- A security plugin scans for malware and changed files
- Spam protection on forms. Look at every kind the form plugin offers before you report anything missing: honeypot (often on by default), Turnstile, reCAPTCHA, hCaptcha. A honeypot counts as basic protection, so report it as fine. Only suggest Turnstile as an extra step for forms that bring in leads
- Comments off if the user doesn't need them. Offer to turn them off with one small snippet that removes comments everywhere (old posts, the admin menu and the comment form), because the Discussion setting only closes comments on new posts

### The theme and custom code

Check the theme, any custom plugins and every code snippet that was written for this site, with AI or without. Snippets live in a snippet plugin (for example Fluent Snippets, Code Snippets or WPCode), not in the theme, so look there too: find where the plugin keeps them (Fluent Snippets uses wp-content/fluent-snippet-storage), list all of them, and run the same checks on each one. Never tell the user there are no snippets until you have looked in the plugin's own storage:

- Every form, AJAX action and REST route checks a nonce and the user's permissions. REST routes that change data never use a permission check that lets everyone in
- All output is escaped (esc_html, esc_attr, esc_url) and all input is sanitized
- Database queries use $wpdb->prepare
- No API keys, passwords or other secrets in theme or plugin files
- File uploads only accept safe file types
- No eval(), no code loaded from other websites, no file that runs whatever a visitor sends

## Adding a code snippet

Some fixes need a small piece of code (turn off comments, turn off the file editor). Add it as a snippet in the site's snippet plugin, never in the theme's functions.php. Existing snippets belong to the user: never edit or delete them unless asked.

- Look first. Find out which snippet plugin is installed and how it creates a snippet. If the plugin has its own function, API or ability for it, use that.
- Never write a snippet file straight into the plugin's storage folder unless you copied the exact format from a snippet the plugin made itself (for example the opening PHP tag after the header). A file in the wrong format prints its code on every page and breaks the AI connection.
- Don't rebuild or refresh the plugin's snippet list by hand. Let the plugin do that.
- If you can't add it safely, give the user the code and tell them where to paste it.
- Add one snippet at a time, then check straight away: the AI connection still answers, the front page does not start with raw code, the snippet shows in the plugin's list, and the fix works (for example the constant is defined or comments are off).
- If something breaks, tell the user at once and how to remove the snippet (delete its file in the host's file manager).

## Recommended plugin

Don't recommend hiding the login URL. Login limits and two-step login already stop password guessing, and a hidden login page mostly means clients who can't find it. Only mention it if the user asks, or if the login page gets so many bot visits that it slows the site down.

One security plugin is enough, never run two at once. All four below are good. In their free versions they all have login limits, two-step login, a file or malware scan and a way to turn off XML-RPC:

- FluentAuth: light and simple. Also Turnstile spam protection, a security checklist (it can turn off the file editor) and an audit log. No option to hide the login URL.
- Wordfence: the strongest malware scanner and a firewall, but heavier. Also blocks known leaked passwords for administrators.
- Kadence Security (formerly Solid Security and iThemes Security): site scan for known vulnerabilities, password rules, and it can hide the login URL.
- AIOS: firewall rules, comment spam protection, an audit log, and it can hide the login URL and turn off the file editor.

Watch out for these settings, they can break the AI connection or the site:

- Wordfence turns off application passwords by default. If the AI connects with an application password, switch that setting off again.
- Skip the one-click "advanced" tools: changing file permissions, changing the database prefix, changing user ID 1 and blocking the REST API for visitors. Forms, plugins and the AI connection can rely on these.

## Report

- Recommend a few fixes, most important first. For each: what you found, why it matters in one sentence, and how to fix it (which plugin or setting).
- Then a short list of what looks good.
- Add one line with anything you could not check.
- End by asking which fix to do first. After the fixes, run the check again.
