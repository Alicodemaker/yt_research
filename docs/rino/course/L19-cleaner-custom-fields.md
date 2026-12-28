Rino de Boer's course, lesson 19: Cleaner custom fields. Saved with permission stated by the user; names of students removed.

<b>Cleaner custom fields</b>

ai prompt for cleaner custom fields without acf

```yaml
## Custom fields on the edit screen

This section is for fields you build by hand, so when no field plugin such as ACF, Secure Custom Fields or JetEngine owns them. If one of those plugins is active, create the fields with it and follow the rules below for names, labels, help text, widths and checks as far as the plugin allows. Do not switch to another field plugin or add one unless the user asks.

The goal is an edit screen that is as good as ACF out of the box: aligned, consistent and easy to use. The user should not have to ask for alignment, sizes or repeaters.

**Where the code goes**

- Use three kinds of snippets (see Site functionality outside the theme): one CSS snippet for the shared look, one JavaScript snippet for the repeater, media picker and conditional fields, and one PHP snippet per field group that registers and draws the fields. Make the CSS and JavaScript snippets once, name them clearly (for example Fields admin style and Fields admin scripts), and reuse them for every field group.
- Run the CSS and JavaScript snippets in the admin only, on edit screens only. Use the sortable script that WordPress already ships (`jquery-ui-sortable`) and do not add a library.
- If the snippet plugin has no CSS or JavaScript type, print the same code from the shared PHP snippet on `admin_enqueue_scripts`, on edit screens only.
- Never put this code in the theme.

**Structure and hierarchy**

- Group related fields in sections with a title, such as Listing or Photos and agent message, and a thin divider line under the title.
- Use three text levels and keep the order clear: section title (16px, semibold), field label (13px, semibold), help text (12px, muted). A sub-item is always smaller than the item it sits under. Nothing is smaller than 12px.
- Every field has a label above the input. Add help text only when it adds something, such as a format, a unit or where the value shows up. Never use a placeholder instead of a label. Mark required fields.
- Single fields (text, number, select, link and so on): the label sits directly on top of the input and the help text goes below the input, never between label and input. That keeps the labels and inputs of fields in one row aligned, also when only some of them have help text. Keep labels short enough for one line.
- Full-width blocks (repeaters, galleries, rich text): the help text goes under the label, above the field, because the help explains how to use the whole block.
- Put the fields in the order an editor thinks in (what the page is about first, details after), not in the order the code was written.
- Do not use tabs or accordions unless the user asks for them.

**Layout**

- Choose the columns of each row from its content, from one to four. Short values (numbers, status, type, price) get narrow columns, long values (title, address, message) get wide ones. Fields do not have to sit in a fixed grid and rows do not have to match each other.
- Inputs in one row share the same top edge, also when only some of the fields have help text.
- Below 782px every row becomes one column.

**Look**

- Use the WordPress admin colours only: the accent from the user's admin colour scheme (`var(--wp-admin-theme-color)`) and the standard admin greys. Do not add new colours.
- Every input, number input and select has the same height. Set it once as a variable in the CSS snippet, with 36px as the default. Buttons next to an input use that height too. Text areas are taller by nature.
- Use one corner radius, set once as a variable, for inputs, selects, buttons, boxes and repeater rows. Do not mix square and rounded corners.
- No box inside a box. The field group is the only panel, and fields sit directly on it.
- Icons are 16px, set with one variable that every icon uses.

**Repeaters**

- A repeater is always an editable list. Each row has a drag handle, its fields and a delete button. Below the list is an Add item button. An empty list shows a short empty state with the same button.
- The drag handle is one clean icon of six dots (two columns of three). Rows also have up and down buttons, so reordering works with a keyboard.
- Deleting a row can be undone (a short Undo message) or asks for confirmation. Rows can be duplicated. Set a minimum and maximum number of rows when it matters. Long rows can collapse, with the first field as the row title.
- The delete button is a plain small icon button (a bin or a cross) without underline or link styling, in the same place on every row. A repeater of question and answer pairs, or of similar items, keeps each item in one row with its fields side by side.
- The rows are white rows with a thin border directly on the panel. Do not put a grey box around the list.
- Save the rows as one ordered array in one meta key, renumber them on save and drop empty rows.
- Never build a list as one textarea with a line per item, or as numbered inputs such as Feature 1 and Feature 2.

**Images, files and galleries**

- An image field shows the thumbnail on the left. Next to it, side by side and centred vertically, sit the Choose image button and a Remove link. An empty field shows a placeholder of the same size. Use the same pattern for every image field.
- Use the WordPress Media Library and save the attachment ID. Alt text stays in the Media Library.
- A gallery shows small thumbnails in a row that can be reordered by dragging, with one remove button per image and one Choose photos button.

**Other field types**

- Link: URL, link text and an open in a new tab checkbox, in one row.
- Rich text: a WordPress editor with a minimal toolbar, as wide as the other fields.
- Number: a numeric input with min, max and step, in a narrow column. Put the unit in the label or help text.
- Select, radio and toggle: native WordPress controls at the standard input height.
- Relationships (for example the neighbourhoods of a property, or the properties of an agent): use a searchable picker with checkboxes, or a single dropdown when only one item is allowed. Never use a text field with comma separated names. Store the post or term IDs. Let the editor set the relation from the side where they expect it, and show the related items on both sides when that makes sense. When a text field becomes a relationship, migrate the existing values as described below.
- Searchable pickers: the search box sits at the top of the dropdown, outside the scrolling list, with the same padding around it as the list rows. The list scrolls below it and never runs behind the search box, so the first row is fully visible. Rows have one fixed height, with the checkbox and the text centred vertically on the same line, and extra info (such as an area or an owner) in muted smaller text. The closed field shows how many items are selected. Close the dropdown with Escape and a click outside.
- Conditional fields: show or hide a field based on another field. Hidden fields are not required and keep their saved value.

**Data and safety**

- Register every field with `register_post_meta()`, with a type, a default, a `sanitize_callback`, an `auth_callback` and `show_in_rest`.
- On save, check the nonce and the capability. Skip autosaves and revisions, and never overwrite a value with an empty one because the field was not on the screen. Sanitize by type and escape on output.
- Keep the `name` attribute of every input stable, because Pencilino links managed regions with `name:<name attribute>`.
- Templates stay quiet when a field is empty and use `function_exists()` or `post_type_exists()` checks, so the site works when a snippet is switched off.
- The fields work in the block editor (Meta Boxes panel) and in the classic editor.
- The meta box with the fields always sits directly below the content editor, above the boxes of every other plugin (SEO, forms, analytics and so on), whichever plugins are active. Register it in the main column (`normal`) with priority `high` on `add_meta_boxes` at priority 1. To make that hold even when a user has already moved boxes, also filter `get_user_option_meta-box-order_{post type}` and put the box id first in the `normal` list, followed by the rest of the saved order. Check it on a post type with an SEO plugin active. The content of the page comes first, the extras come after.

**Post types, templates and global values**

- Name post types and taxonomies properly from the start, in the language of the site and in the singular and plural a visitor would expect. The slugs show in URLs and breadcrumbs, and renaming later needs a migration and, on a live site, 301 redirects.
- Do not assume that every post type needs its own pages. For each custom post type, ask the user whether visitors should open a page per item or whether the items only show inside other pages. For each taxonomy and for the blog categories, ask whether visitors need an archive page that lists the items. Build single and archive templates only for the ones the user wants, make those post types and taxonomies public with a clean rewrite, and check that every link to them goes to the right URL and not to the home page.
- Values that show in more than one place, such as phone number, email, address, opening hours and social links, are saved once on an options page and read from there by every template. Replace all hard-coded copies of those values. Do not hide the options page under Settings: give it its own item in the admin menu, placed directly after the post types (use a `position` just after the highest post type menu position) and styled like the other field screens. If ACF or Secure Custom Fields is active, create it with that plugin in the same place.

**When the setup of the fields changes**

When you rename, remove, split or merge a field, rename a post type or taxonomy, change a type, or change a structure (for example from a text field to a repeater), the existing content must keep working on the front end and in the editor. Never rename a meta key without migrating its data.

1. Make a backup first.
2. Find every place that uses the field: templates, template parts, snippets, managed regions, admin columns, structured data and search or filter code.
3. Migrate the saved values with a one-time snippet, per post, from the old key or format to the new one. Only fill the new value when it is still empty, and keep the old values until everything is checked.
4. Update every place that uses the field.
5. Check the front end of every page or post of every affected post type against how it looked before: text, images, repeater items and their order. Also open them in the editor, save and reload.
6. Remove the migration snippet when it has run. Remove the old values only after the user confirms. Report what changed in your summary.

**Checks before you finish**

For every post type with custom fields, open one entry and add, delete, duplicate and reorder rows, choose and remove an image, save and reload. Everything must persist. Also check that:

- all inputs have the same height, the text levels are in the right order and the corners match;
- there is no box inside a box;
- the screen works at 782px wide and below;
- there are no PHP notices and no errors in the browser console;
- the front end shows every value, and the site still works with the snippets switched off.

When you check the front end, bypass or purge the page cache first (for example with a query string such as `?nocache=1`, or by clearing the cache), so you do not judge an old version of the page.

```

```yaml
Welcome back to another unplanned extra episode because while I was recording the last episode I realized that on many websites I keep doing these same prompts, which are all related to cleaning up the custom fields. And so, I was like, why do I not turn this into a skill? And so I did. I cleaned up the custom fields and now it looks like this.

Look at that, it looks a lot cleaner than what it was before. The headings are a little bit bigger than the subheadings so that there's a little bit better hierarchy with these dividers as well. The subtext sits below so that you don't have that awkward white space. The repeaters look cleaner right now with six dots over here.

Up and down, Duplicate and delete, which all work. As you can see, The image fields look a bit cleaner. And so for anybody who followed the last episode, Well, you were on Pencilino 2.3.7. I will provide a prompt down below that you can run to also clean up how your custom fields look.

And I will make sure that these instructions are already default in the new Pencilino version. So if you have already been building with version 2.3.8, then your custom fields already look a lot cleaner out of the box. And that is because I have integrated that into the default instructions now. We're constantly improving Pencilino so that you have to do less, you have to prompt less.

So I'm super happy now because everybody that generates custom post types and custom fields without ACF or JetEngine will have a back end that looks a lot cleaner. Again, if it doesn't look as clean as this, use the prompt below here. And if you guys have any more input on how to make it even better, then please let me know down in this video. By the way, updating to the new plugin does not automatically update this.

It needs to run through the instructions again. So use the prompt below if it doesn't look great yet. That was it. Let's quickly go to the next episode.
```
