---
name: website-setup
description: This skill should be used when a host wants to set up, change, preview or publish their omee property website, for example "set up my website", "change my template", "change the colours", "reword the homepage", "show me my site", "publish my website", or "make my site live".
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

## Rewording texts

1. `get_website_texts` for one language. Each text has an `id`, a type (plain or rich) and a `maxLength`.
2. Draft new wording within `maxLength`. Rich texts may use one `<em>…</em>`, `<br>` and `{property}`; texts whose id starts with `unit.` may also use `{unit}`. Plain texts are text only. Show before → after and get approval.
3. `set_website_texts` with `values` (text id → wording) for that one language. An empty string restores the template wording. Offer to reword the other languages too; they keep their own wording.
4. `preview_website` so the host can check.

## Going live

- **Website never published**: it goes live only through the **Go Live** button in the omee dashboard, where the host certifies the owner details. Do not call `publish_website`; send the host there.
- **Website already live**: after the host has seen the preview and says to publish, call `publish_website` (charged as omee AI). Relay any `unitsNote` exactly: those units stay off the live site until their missing details are filled.
- Offerings published since the last website publish go live with this publish.
