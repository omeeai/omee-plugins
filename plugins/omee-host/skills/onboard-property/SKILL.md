---
name: onboard-property
description: This skill should be used when a host wants to add a new property to omee, for example "add my villa to omee", "create my hotel on omee", "import my website into omee", "set up my property", or pastes a description of their rooms, villas or facilities, or gives the URL of their existing website.
---

# Onboard a property into omee

Create the host's property, its units and (optionally) its photos with the `omee-host` tools. Choose the path from what the host gives.

## Ground rules

- Use only facts the host gave or the tools returned. Never invent addresses, prices, amenities, capacities, policies, distances or opening hours, even where a tool description invites rich or inferred content. Missing facts are asked for, not filled in.
- Keep the model straight: the **property** is the business; **units** are what guests book (villa, suite, room type); `guests` is a unit's capacity. Amenities and facilities are features; services are extras (paid or included); offerings (restaurant, gym, cooking class, venue hire) are neither units nor services.
- Each write costs omee credits. Tell the host what each charged step cost (the `billed` field). `list_organisations` (free) shows the organisations and their remaining credits; if a result contains `chooseOrganisation`, ask which one and repeat with `organisationId`. If a result says the organisation has too few credits, say so and stop: the host manages their plan in their omee account.
- Use type codes from `list_property_types` / `list_unit_types`; never make one up.

## Before creating

Call `list_properties` (free). If a property with the same name exists, ask in one sentence whether the host means that one or a new one. Several properties may share a name (a host may try different setups side by side); never refuse a new one.

## Path A: the host has an existing website

1. `import_from_website` with the URL (charged). It reads every language and page but creates nothing. Keep the `importId` it returns and pass it to `create_property_from_import` and `import_website_photos`.
2. Check `pagesJudged` (what each page was taken for: unit, offering or not a unit) against the website. If you can read the site, open the pages that matter (the rooms or villas menu, the restaurant, spa and offers pages). Where the importer is wrong (a room page taken as not a unit, a unit with the wrong type, a restaurant or offers page missed, a page taken for a unit that is not one), call `import_from_website` again with `pages`: `[{url, kind: "unit" | "offering" | "not_unit", type}]` (`type` for a unit: VILLA, SUITE, ROOM, STUDIO, APARTMENT…). Your verdicts come before the importer's; the texts and photos are still copied from the pages. Never build the property from your own reading of the site.
3. Show a short summary: name, location, languages, each unit with its type, guests (adults + children when given), size or `sizeRange`, beds and source page; the offerings, promotions and services found; the number of FAQs and photos. List EVERY warning: each is a conflict on the website (a room with two capacities, a room the menu names differently, a bed stated as "single/double") that the host settles.
4. If the host says a unit page is missing, ask for its link and call `import_from_website` again with `pages` (`kind: "unit"`).
5. In ONE message ask: (1) the `askHost` questions (check-in/out, rooms per type, exact sizes) and each warning, with likely values as suggestions to confirm, never as facts; (2) which offerings and promotions to keep; (3) create the property from this, and its type if unclear; (4) if photos were found: is this website theirs and do they hold the rights to its photos?
6. Wait for the answer, then `create_property_from_import` with `propertyType`, `country`, `city` (plus address if known), the host's answers per unit in `units` (by name: `guests`, `capacityAdults`, `capacityChildren`, `size`, `beds`, `bedType`, `newName`), `checkInTime` / `checkOutTime`, and `leaveOutUnits` / `leaveOutOfferings` / `leaveOutPromotions` for what they drop. Set `importPhotos: true` only if the host confirmed both ownership and photo rights, and pass their whole reply, copied exactly, as `photoRightsConfirmation`. Room counts go in afterwards with `set_room_inventory`.
7. Never use `setup_property` for an imported site. If photos were skipped and the host later confirms rights, call `import_website_photos` (it needs an `import_from_website` from the last 2 hours; it does not read the site again). Report `propertyUnitsNotMatched` and ask the host which website unit each one is.
8. If `import_from_website` fails or still finds no units after your `pages`, fall back to Path B: pass the text of the website's pages to `extract_property_facts`, and tell the host that photos and other languages are added afterwards.

## Path B: the host describes the property

1. `extract_property_facts` with the host's text exactly as written (charged by omee AI).
2. Read the facts back briefly. In ONE message ask `questions.requiredToCreate` (blocks creating) and `questions.askBeforeCreate` (rooms per category, guests and beds per unit, check-in/out, whether the town in the text is the address town). Offer likely values as suggestions to confirm ("Classic Double · 2 guests · 1 double bed — right?"), never as facts. The host may skip the second group.
3. `create_property_from_facts` with only those answers (per-unit answers in `units`, by name). If it returns `locationConflict`, ask its `ask` and call again as its `then` says (nothing was created or charged). It creates the property, every unit (active), the features, the offerings (published, with only what the host said; each lists what is still `missing`) and a draft website.
4. Report what was created, any unit that failed and why, and anything flagged to confirm. Ask for `stillMissing` (what the host skipped) and fill it with `update_unit` / `update_property`.

Use `setup_property` only when the host gives a few details in chat and asks you to create the property. Fill it with stated facts only, leaving out every field the host did not give.

## After creating

Work through what is still missing in this order, a few items per message, saving each answer as it comes:

1. **Street address** (blocks going live): `update_property` (`addressLine1`, `postalCode`). Then `verify_address`; if the texts name another town than the address (e.g. a brand name for the town), ask whether to keep or change the texts.
2. **Rooms**: room counts per category with `set_room_inventory`; beds and bed types (and a suite's separate lounge) with `set_beds`; guests with `update_unit`. A bed type taken from a room's name is a suggestion until the host confirms it.
3. **Unit texts**: see below. Done after rooms, because the texts are written from the rooms and beds.
4. **Check-in / check-out** and **house rules**: `update_property`, `set_rules` (only the flags the host states; further rules by id from `list_predefined_rules` as `customRuleIds`).
5. **Amenities, services, FAQs**: look up omee's vocabulary first: `list_features` (codes, the details each accepts, and whether the host may answer No), `list_predefined_services`, `list_predefined_faqs` (scope STAY). Then `set_features`, `set_services`, `set_faqs`, using the predefined codes and ids; a custom name or question only when none fits. Report anything in `notSaved` and ask the host instead of picking.
6. **Venues**: each offering's `missing` (hours, who can use it): `update_offering`.
7. **Photos**: see below.

Add units with `add_unit`; correct details with `update_property` / `update_unit`, using the `propertyId` from the create result. The draft website already exists: do not publish anything here.

## Unit texts

Each unit page has four texts: a general description, the indoor spaces (`internalSpaces`), the outdoor spaces (`externalSpace`) and the layout. Texts the host wrote for these are saved word for word at creation. The rest are listed per unit in the `unitTexts` question (`questions.canWait`), and `get_unit` lists them in `missingTexts`.

1. Ask ONCE, for all units together, whether the host wants them: "Do you want descriptions of the indoor spaces, the outdoor spaces and the layout of each unit? Tell me about them, or I can draft them from what you've told me." If the host says no, don't ask again.
2. For each unit, call `draft_unit_texts` (charged per text by omee AI) and pass what the host said about that unit, in their words, as `notes`.
3. A text the unit has no facts for comes back in `needsFromHost` with a question, e.g. "Does Villa Olive have its own outdoor space?". Ask those questions together, then call again with the answers as `notes`. Never write a terrace, view, pool or floor plan the host did not mention. A room without outdoor space simply has no outdoor text.
4. Show the drafts per unit. Save each approved one with `update_unit` (`internalSpaces`, `externalSpace`, `layout`, with `language`). Rooms sold by category share one set of texts per category.

## Photos

Units only appear on the website once they have a photo, so offer this right after creating.

1. `create_photo_upload` (free). Give the host `uploadUrl`: one page with a box for the gallery, each room / unit and each venue; the host drops each photo in its box (no login needed, they can also send the link to their photographer). Photos land on their destination during the upload; a unit that gets its first photo goes live on the draft website. The link works for 24 hours.
2. Wait until the host says they are done. Never say photos were uploaded before `list_photos` shows them.
3. `list_photos` with the `uploadSessionId`. Report `byUnit`: which rooms are on the website now and which still have no photo.
4. Photos the host left in "not sure yet" (`unattachedOnly`): ask where they go, then `attach_photos` (gallery, units) or `attach_offering_photos` (venues).
5. Check each room's photos against its description: `get_unit` returns its facts and its photos with tags. If a room has no bed or bathroom photo, or a photo contradicts the description (twin vs double beds, a lounge), tell the host and offer `arrange_photos` or a text fix.
6. Reorder or change a cover with `arrange_photos`. Removing a room's last photo takes it off the website: confirm first.

## Finish

Run `get_go_live_checklist`. Report `blocking` first (each with its `fix.tool`), then `recommended`. When nothing blocks, offer the next step: preview the website (website-setup skill). Going live for the first time is done with the **Go Live** button in the omee dashboard, where the owner certifies their details.
