---
name: property-health-check
description: This skill should be used when a host asks what is missing or wrong with their omee listing or website, for example "check my property", "what's missing", "is my site ready to go live", "audit my listing", "why isn't my unit on the website", or "health check".
---

# Property health check (read-only)

Review a property and report what blocks it from going live or being found by search and AI assistants. Call only read tools here: no write or publish tool unless the host then asks for a fix.

## Identify the property

Call `list_properties` to find the property's ID. If the host has several and has not said which, ask.

Call `list_organisations` (free) when the account may have several organisations; it also shows remaining credits.

## Steps

1. `get_property_info` with the `propertyId`: details, units, website status.
2. `get_unit` for every unit. Use its `qualityTodo` list (essential items first) as the source of unit gaps.
3. `list_offerings`, then `get_offering_readiness` for each offering still in draft.
4. `get_go_live_checklist` (what blocks going live) and `get_seo_report` (what the structured data and search snippets are built from; each issue names the tool that fixes it).
5. If a website exists: `get_website_texts` and `get_seo_texts` for the main language.
6. `list_nearby_places`, `list_guides` and `list_promotions`.

## What to check

- **Property**: street address; property type; check-in / check-out times; description and headline in each website language.
- **Units**: everything in each unit's `qualityTodo`. A unit missing essential details is left off the live site.
- **Offerings**: drafts ready to publish; drafts with missing fields.
- **Website**: exists or not; live or draft only; languages.
- **Languages**: a description in every website language (missing ones: `translate_texts`).
- **Photos**: alt text missing, the same cover on several units (from `get_seo_report`).
- **Search-result texts**: pages still on the generated title and description are fine; flag host texts that name facts the property data does not hold.
- **Nearby places**: none shown on the website (`set_nearby_places`, or the host adds places in the property editor).
- **Guides**: suggestions not yet drafted, and drafts not yet published (guides skill).
- **Promotions**: pop-ups still active after their offer ended (`update_promotion`).

## Report

Group the findings under **Blocks going live**, **Weakens search / AI visibility** and **Ready**. For each gap give the exact fix and the tool that makes it (e.g. "Villa Ostria: no price → `update_unit`"). For missing photos, the fix is an upload link (`create_photo_upload`). End by offering the fixes and noting that each write costs omee credits. Never guess values for the gaps.
