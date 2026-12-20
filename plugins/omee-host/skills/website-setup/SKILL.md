---
name: website-setup
description: This skill should be used when a host wants to set up, change, preview or publish their omee property website, for example "set up my website", "change my template", "change the colours", "reword the homepage", "change my Google title", "add German to my site", "add alt text to my photos", "which nearby places does my site show", "show me my site", "publish my website", or "make my site live".
---

# Set up, edit and publish a property website

Websites are generated from omee's templates with their structured data built in. Never hand-write HTML or structured data; work only through the `omee-host` tools.

## Ground rules

- Every tool needs a `propertyId`. Call `list_properties` to find it; if the host has several properties and has not said which, ask.
- Tell the host what each charged step cost (the `billed` field). If a result says the organisation has too few credits, say so and stop: the host manages their plan in their omee account.
- Wording only goes into website texts. Facts (beachfront, heated pool, distances, services, response times) belong in the property data: change them with `update_property` / `update_unit` instead.

## First-time setup

1. `get_property_info` to check units, address and whether a website exists.
2. A property created with `setup_property`, `create_property_from_facts` or `create_property_from_import` already has a draft website. Do not call `setup_website` again unless the host wants a different template, theme, pages or languages.
3. Otherwise, choose the template and theme yourself unless the host asks for options: `list_templates`, `list_themes`, pick what fits the property type and setting, and say why in one line.
4. `setup_website` with `propertyId`, `templateId`, `theme` (by name), optional `subdomain`, `selectedPages` and `selectedLanguages` (en, el, de, fr, es, it). Page keys: `index` (home, never `home`), `contact`, `gallery`, `faq`, `unit`, `cancellation-policy`, `privacy-policy`, `terms-conditions`.
5. The result carries `previewUrl` and the preview opens in the chat by itself. Do not call `preview_website` again; give the host the `previewUrl` as a link too, for apps that cannot show the preview.

## Photos

1. `create_photo_upload` and give the host the `uploadUrl`. Wait until they say they are done.
2. `list_photos` with the `uploadSessionId`. When its result says `next`, call `preview_website` straight away so the host sees the photos on their website.
3. `attach_photos`, `arrange_photos`, `attach_offering_photos` and `import_website_photos` rebuild the draft and open the preview by themselves: do not call `preview_website` after them.
4. Alt text and titles (they feed the website's image structured data and help search and screen readers): when the host gives their own, save it with `set_photo_details` (`altText` and `title` as `{lang: text}`, `tags`). Otherwise offer `describe_photo` (`mediaId`, `languages`; charged by omee AI), show the suggestion, and save it with `set_photo_details` only after the host confirms. `list_photos` gives the `mediaId`s.

## Rewording texts

1. `get_website_texts` for one language. Each text has an `id`, a type (plain or rich) and a `maxLength`.
2. Draft new wording within `maxLength`. Rich texts may use one `<em>…</em>`, `<br>` and `{property}`; texts whose id starts with `unit.` may also use `{unit}`. Plain texts are text only. Show before → after and get approval.
3. `set_website_texts` with `values` (text id → wording) for that one language. An empty string restores the template wording. Offer to reword the other languages too; they keep their own wording.
4. `preview_website` so the host can check.

## Search-result texts

The title and description search engines show for each page.

1. `get_seo_texts` for one language. Each page has a `pageKey`, omee's generated title and description, the host's own text (null = the generated text is used) and the page's main heading.
2. Draft new texts only when the host asks: title at most 60 characters, naming the property and consistent with the page heading; description at most 155 characters, plain sentences. Use only facts the property data holds; a fact the host wants mentioned that is not in the data goes into the property first (`update_property` / `update_unit`). Show before → after.
3. `set_seo_texts` with `language` and `pages` (`pageKey` → `{title, description}`). An empty string returns that field to omee's generated text; a field left out is unchanged. Offer the other languages too; each keeps its own text.
4. Search engines see the change after the next publish.

## More languages

1. `translate_texts` with `languages` (en, el, de, it, fr, es), optional `unit` (omit for the property) and `length` (SHORT, MEDIUM, LONG). It writes each description natively from the saved facts and returns drafts; it is charged per language by omee AI.
2. Show the drafts. Save the approved ones with `update_property` / `update_unit` (`generalDescription`: `{lang: text}`).
3. If the website does not show that language yet, `setup_website` with the new `selectedLanguages`, then reword its texts in that language (see Rewording texts and Search-result texts).

## Nearby places

Points of interest (beaches, sights, airports) shown in the website's location section and its structured data.

1. `list_nearby_places`: each place with its category, distance and whether the website shows it.
2. `set_nearby_places` with `show` / `hide` (place ids) and `rename` (`[{id, name}]`), only as the host decides.
3. New places are added by the host in the property editor (Nearby places step); they cannot be added here.

## Going live

- **Website never published**: it goes live only through the **Go Live** button in the omee dashboard, where the host certifies the owner details. Do not call `publish_website`; send the host there.
- Run `get_go_live_checklist` before publishing and report anything `blocking`.
- **Website already live**: after the host has seen the preview and says to publish, call `publish_website` (charged by omee AI). Relay any `unitsNote` exactly: those units stay off the live site until their missing details are filled.
- Offerings and guides published since the last website publish, and changed search-result texts, go live with this publish.
