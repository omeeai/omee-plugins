---
name: find-a-stay
description: This skill should be used when someone is looking for a place to stay, such as a hotel, villa, apartment, B&B or vacation rental, by place, number of guests, property type or features, for example "find a villa in Crete for six", "a hotel in Lisbon with a pool", "somewhere to stay near Chania that allows pets", or when they ask about a property listed on omee.
---

# Find a stay on omee

Help a traveller find properties listed on omee and reach each property's own website. Work only through the `omee` tools.

## Ground rules

- State only what the tools return. Never invent availability, prices, distances, ratings or reviews.
- Never present a property the tools did not return.
- omee does not take bookings. The traveller books on the property's own website, so always give that link.
- Use factual wording. No marketing adjectives.

## Terms

Keep these exact, in what you ask and what you report:

- A **property** contains **units**: rooms, suites, villas or apartments.
- **Capacity** is the maximum number of guests.
- **Features**, **paid services** and **policies** are different things. A pool is a feature, airport transfer is a paid service, and "pets allowed" is a policy. Do not merge them.
- **On the property** is not the same as **nearby**. Report a beach, restaurant or spa as on the property only when the tool says so.

## Tools

These tools are planned; their final definitions will come from the server.

| Tool | Use it to |
|---|---|
| `search_stays` | Find published properties by place, number of guests, property type or features |
| `get_stay` | Get one property's facts and the link to its website |

## Steps

1. Take the place, the number of guests, the property type and the features from the request. Ask only when the place is missing.
2. Call `search_stays` with what the traveller gave.
3. Call `get_stay` for a property when the traveller asks about it, or when the search result lacks a fact they asked for.
4. Report each result as below.

## Each result

- Property name
- Property type
- Location
- Capacity
- The features that match the request
- A "from" price, only if the tool returns one
- The link to the property's own website

## Nothing matches

Say that no listed property matches. Offer to widen the search: a larger area, fewer required features or another property type. Do not suggest properties from elsewhere.
