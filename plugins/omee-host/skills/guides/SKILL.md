---
name: guides
description: This skill should be used when a host wants answer pages (guides) on their omee website so search engines and AI assistants can answer guests' questions with their property, for example "write a guide", "what guides can I add", "add a page about staying near the beach", "where to stay for a wedding page", "help us show up in AI answers", or "publish the guide".
---

# Guides: answer pages for search and AI answers

A guide is a page on the property's website that answers one question guests ask, such as "hotels near Balos beach" or "where to stay for a wedding in Kissamos". omee suggests guides from the property's own facts and nearby places, and writes them from those facts only.

## Ground rules

- Every tool needs `propertyId`: find it with `list_properties`, and ask if the host has several and has not said which.
- A guide states only facts the property data holds and facts the host gives for it. Never add distances, views, prices or claims about other places.
- Tell the host what each charged step cost (the `billed` field). If a result says the organisation has too few credits, say so and stop: the host manages their plan in their omee account.

## Choose a guide

1. `list_guides`: the property's guides with their status, and omee's suggestions, each with a `ruleCode`, the question it answers, a `priority` and the `evidence` (facts) it would be built from.
2. Show the host the few highest-priority suggestions as the questions they answer, with the facts behind each, and let them choose. Skip suggestions that duplicate a guide that already exists.
3. Only a suggestion can be drafted. If the host wants a guide that is not suggested, the facts it needs are usually missing: add them first (amenities with `set_features`; nearby places in the property editor), then call `list_guides` again.

## Draft

1. `draft_guide` with the `ruleCode`, `language` (default en) and `format`: `ANSWER` for one direct question (default), `COMPARISON` for "which is better", `LIST` for "things to do / places near". Pass anything the host said for this guide, in their words, as `hostFacts`. Charged by omee AI.
2. It saves a **draft** guide and returns its question and answer summary. Show them to the host.

## Publish

1. `publish_guide` with the `guideId` only when the host asks. `unpublish: true` takes a guide down.
2. A published guide goes live with the next website publish: offer that step (website-setup skill). A website that has never been live goes live through the **Go Live** button in the omee dashboard.
