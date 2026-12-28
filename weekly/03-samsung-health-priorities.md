# Week 3. What to fix first in Samsung Health

**Brief:** choose a product, find a specific problem, size it, prioritise with RICE, MoSCoW and Kano, and define an MVP.

I chose Samsung Health because 2,000 of its English reviews have been read and labelled by researchers, so the problem can be counted instead of guessed ([Mini-BAR dataset](https://github.com/Jl-wei/mini-bar), Wei et al., 2023, MIT licence).

## Problem and why it matters

**People who only want to count steps are asked for access to their contacts and phone calls before the app will open.**

> "What does managing my phone calls have to do with using this app?"

> "I really hate the fact that i cant use it without giving it access to my contacts."

In a labelled sample of 200 reviews that ask for a change, this was the largest theme, with 33. The next largest, the return of the weight management feature, had 17. It is also a problem at the front door: whoever refuses gets nothing. The dataset was published in 2023, so the current app may behave differently.

## Opportunity size, top-down

| Step | Number | Basis |
|---|---|---|
| Reviews read | 2,000 | Dataset |
| Ask for a change | 525 (26%) | Labels |
| Of those, about permissions | 33 of 200 (16.5%) | Labelled sample, English and French |
| **Reviews about permissions** | **About 4% of all** | 26% x 16.5% |
| New installs a month, for illustration | 10,00,000 | Assumption |
| Lost at the permission screen | 40,000 a month | If reviewers are typical, which they are not: they complain more. Treat it as an upper guess |

## Four ideas, scored with RICE

Reach is new users per month in thousands, impact 0.25 to 3, effort in story points.

| Idea | Reach | Impact | Confidence | Effort | Score |
|---|---|---|---|---|---|
| **A. Open the app without permissions; ask when a feature needs one** | 1000 | 2 | 80% | 8 | **200** |
| B. One line under each request saying why | 1000 | 0.5 | 80% | 3 | 133 |
| C. "Steps only" mode that uses just the motion sensor | 300 | 2 | 50% | 13 | 23 |
| D. A privacy page listing what each feature reads | 100 | 0.5 | 80% | 5 | 8 |

A comes first. B is cheap and makes A better, so they ship together. D scores low because few people open such pages.

## MoSCoW for the first release

| Must | Should | Could | Won't, for now |
|---|---|---|---|
| A: open without contacts or calls | B: a reason beside each request | D: privacy page | C: steps-only mode |

Leaving out C is the hard call, since it is what several reviewers describe. A gives most of the same relief without a second version of the app to maintain.

## Kano

| Feature | Type | Effect |
|---|---|---|
| A | **Basic** | Nobody praises an app for opening. They leave when it does not |
| B | **Performance** | The clearer the reason, the more people agree |
| C | **Delighter** | Unexpected, and something privacy-minded users would mention to others |

## MVP

- **Core value:** count my steps without knowing my friends.
- **Build:** move the contacts and phone requests out of the first screen and into the friends and call features. Nothing else changes.
- **Quick test:** release to 5% of new installs for two weeks.
- **What I want to learn:** do people who skip a permission at the start grant it later, when it makes sense to them?

## One metric that matters

**Share of new installs that record a first walk within 24 hours.** It rises only if people get past the door and get what they came for. Counting granted permissions would reward the behaviour that caused the complaint.
