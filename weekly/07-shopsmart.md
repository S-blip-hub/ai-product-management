# Week 7. ShopSmart: fewer, better matches

**Brief:** solve discovery fatigue in a niche shop such as ethnic wear, from vision to test plan.

**Vision:** shopping for something special feels like asking a friend with good taste.
**Mission:** start from the occasion and a few pictures, and return a short list with reasons.

## Problem

> When I look for something to wear to a wedding, I want to find pieces to my taste quickly, but I struggle because filters ask for fabric and neck type, leading to an hour of scrolling and an empty cart.

In Baymard's tests, sites with mediocre product lists lost 67% to 90% of people looking for a specific kind of product, against 17% to 33% on sites with slightly better tools ([Baymard](https://www.baymard.com/ecommerce-product-lists)). In an earlier study, 20% of leading US sites had no filters for theme, such as style or season, although their products had obvious ones ([Smashing Magazine, 2015](https://www.smashingmagazine.com/2015/04/the-current-state-of-e-commerce-filtering)).

## Jobs to be done

1. When I have an event in two weeks, help me find an outfit I will not regret, in one sitting.
2. When I cannot decide, help me ask someone I trust without sending ten screenshots.

## Research plan

Watch 6 people shop on their own phones for a real event: 3 regular buyers of ethnic wear, 3 who buy once a year. Then call 2 sellers. **Assumptions to test:** people know the occasion before the garment; pictures beat words for taste; delivery date rules out more than price does.

## Personas (assumed)

| | Priya, 26 | Amit, 30 |
|---|---|---|
| Shops for | Herself, often, on her phone at night | A gift for his sister, twice a year |
| Goal | Something others will not be wearing | Not getting it wrong |
| Frustration | The same 200 products in every filter | Does not know what "anarkali" means |
| Budget | Rs 2,000 to 5,000, flexible for the right piece | Rs 2,500, fixed |

## Priya's journey today

| Step | Action | Thought | Mood | Pain |
|---|---|---|---|---|
| Start | Opens the app, taps Kurtas | "There must be something" | Up | 4,000 results |
| Filter | Colour: blue. Fabric: silk | "Not that blue" | Down | Words do not describe taste |
| Scroll | Forty screens | "I've seen this one" | Lower | Repeats |
| Save | 11 screenshots | "I'll ask Meera" | Flat | Prices and sizes are lost |
| Leave | Closes the app | "Tomorrow" | **Lowest** | Starts again from zero |

## Wireflow

Task: find a wedding-ready outfit within ten minutes.

![Wireframes](07-shopsmart-wireframes.svg)

## Stories, criteria, effort

| Story | Acceptance | Points |
|---|---|---|
| As a buyer, I want to start from the occasion and date, so that I see only what can arrive in time | Given an event in 12 days, when results load, then nothing that arrives later is shown | 5: delivery dates exist but not in search |
| As a buyer, I want to choose pictures I like, so that I need not know the words | Given I chose 2 of 6, when I continue, then I see at most 20 items, each with the reason it is there | 13: needs image similarity and a tagged catalogue; the least certain |
| As a buyer, I want to send my saved items to a friend, so that she can vote | Given 3 saved items, when she opens the link, then she can vote without an account | 3: one page |

## Priority: MoSCoW

| Must | Should | Could | Won't yet |
|---|---|---|---|
| Occasion and date first | Pictures for taste | A friend's vote | Virtual try-on |

Occasion and date goes first because it is cheap, needs no AI and removes the worst surprise: falling for something that arrives after the wedding.

## MVP

One "Wedding guest" page with 60 pieces chosen by a person, sorted into six looks and filtered by delivery date. Run it for two weeks beside the normal page. If a hand-picked page does not raise saves per visit, automatic picking will not either.

## Roadmap

| Now | Next | Later |
|---|---|---|
| Hand-picked wedding page | Picture choice, trained on what people saved from it | Friend's vote, then festivals and gifts |

## Usability plan

Six people, the task "find something for a cousin's wedding on the 12th, under Rs 4,000". Measure time to first save (aim: 3 minutes), finishing within 10 minutes (5 of 6), and "How sure are you about this choice?" from 1 to 7. Note every moment someone scrolls back up, since that is where the list has failed them.

## Where AI helps

Finding similar pictures and tagging colour, print and shine, which sellers seldom fill in. It should show its reason ("like the first photo you chose") so a wrong match can be corrected in one tap.
