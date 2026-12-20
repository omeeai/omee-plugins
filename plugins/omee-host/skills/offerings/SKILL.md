---
name: offerings
description: This skill should be used when a host wants to add or manage what their property offers beyond rooms, such as a restaurant, bar, spa, gym, pool, kids club, an experience like a cooking class, tasting or tour, or venue hire / buyouts for weddings and events, or wants a promotion or pop-up on their website. Triggers include "add our restaurant", "list the spa", "we run a cooking class", "we do wedding buyouts", "publish the gym page", "create a promotion", "add a pop-up", "change the banner", "end the Christmas offer".
---

# Offerings and promotions

An offering is a facility, dining venue, experience or venue-hire option at the property, with its own page on the website. It is NOT a unit (units are what guests book to stay in) and NOT a service (an extra attached to a stay).

| kind | subtypes | use for |
|---|---|---|
| `FACILITY` | GYM, SPA, POOL, SPORTS, KIDS_CLUB, OTHER | on-property facilities |
| `DINING` | RESTAURANT, BAR, CAFE, OTHER | food and drink venues |
| `EXPERIENCE` | CLASS, TASTING, TOUR, OUTDOOR, WELLNESS, OTHER | something guests take part in on set weekdays or on request: cooking class, wine tasting, guided tour, picnic |
| `VENUE_HIRE` | BUYOUT (whole property), PARTIAL | weddings, retreats, events; list the included units in `unitIds` |

## Ground rules

- Every tool needs `propertyId`: find it with `list_properties`, and ask if the host has several and has not said which.
- Put in only what the host said. Leave out hours, prices, capacities, cuisines and access rules they did not give.
- Tell the host what each charged step cost (the `billed` field). If a result says the organisation has too few credits, say so and stop: the host manages their plan in their omee account.

## Create an offering

1. `list_offerings` first, to avoid duplicates.
2. `create_offering` with `kind`, `subtype`, `title` (the venue's own name), and the host's own `summary` / `description` unchanged with their `language`. For FACILITY/DINING set `amenity` to the matching property feature.
3. `details`, only the fields the host stated:
   - FACILITY: `access` (GUESTS_ONLY | PUBLIC | BY_APPOINTMENT), `isIncluded`, `price`, `currency`, `openingHours`
   - DINING: `servesCuisine`, `mealTypes` (BREAKFAST | BRUNCH | LUNCH | DINNER | DRINKS), `openingHours`, `acceptsReservations`, `reservationPhone`, `reservationUrl`, `menuUrl`, `openToNonGuests`, `priceRange`
   - EXPERIENCE: `location` (ON_PROPERTY | OFF_PROPERTY), `days` [MONDAY…SUNDAY], `startTimes` ["11:00"], `onRequest`, `durationMinutes`, `minGuests`, `maxGuests`, `isIncluded`, `prices` [{`audience`: PERSON | ADULT | CHILD | GROUP, `amount`, `groupSize` for GROUP}], `currency`, `advanceBookingHours`, `bookingUrl`, `openToNonGuests`. What is included (lunch, wine) goes in the description, not in `details`. Without `bookingUrl` its page shows an enquiry form.
   - VENUE_HIRE: `eventTypes` (WEDDING | RETREAT | CORPORATE | PRIVATE_PARTY | PHOTO_SHOOT | OTHER), `capacitySeated`, `capacityStanding`, `exclusiveUse`, `minNights`, `priceFrom`, `currency`
   - `openingHours` = `[{days:[MONDAY…SUNDAY], opens:"08:00", closes:"11:00"}]`; `season` = `{from:"05-01", to:"10-31"}`
4. The result lists `missingToPublish`: ask the host for those next, then save them with `update_offering` (it merges `details`).
5. Call `draft_offering_copy` (omee AI, charged) only when the host asks for the text to be written, rewritten (`adjust`) or translated (`translateFromEnglish`), never when they gave their own text. Show the draft for approval.
6. `attach_offering_photos` with `match` words (e.g. `["pool"]`) or `mediaIds`. Tell the host which photos were added; the website preview opens by itself. If none match, they upload photos in the offering editor.
7. Add Q&As whose answers are host facts with `update_offering` → `addFaqs`. Prefer questions from `list_predefined_faqs` with `scope` set to the offering's kind (DINING, FACILITY, VENUE_HIRE, EXPERIENCE); a custom question only when none fits.

## Publish

1. `get_offering_readiness`; fill anything missing with `update_offering`.
2. Call `publish_offering` only when the host explicitly asks. It appears on the live site after the next website publish: offer that step (website-setup skill).

## Promotions (website pop-ups)

Create one only when the host asks. `create_promotion`:
- With `offeringId` (from `list_offerings`) the button opens that offering's page and uses its photo. Without it, the button opens `ctaUrl`, else the booking page.
- Limits: `title` ≤ 70 characters, `headline` ≤ 100, `description` ≤ 200; `ctaLabel` e.g. "Book a table".
- `pageScope`: `landing` (home only, default) or `all`. `displayFrequency`: every-visit (default), once-per-session, once-per-day, once-per-week, once.
- `startDate` / `endDate` and the `offer` block (`discountPercent`, `bookFrom`, `bookUntil`, `stayFrom`, `stayUntil`) only exactly as the host stated them: the offer is published to search engines as a deal.
- Show the texts to the host before creating.

## Change, end or remove a promotion

1. `list_promotions`: each pop-up or banner with its dates, page scope and whether it is active.
2. `update_promotion` with `promotionId`, only as the host asks: new texts within the limits above (show them first), `startDate` / `endDate`, `pageScope`; `end: true` ends it now; `delete: true` removes it (confirm first).
