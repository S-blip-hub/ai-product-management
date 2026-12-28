# Week 6. SaveEase: the first Rs 12,000

**Brief:** solve one money problem for a first-time earner, from discovery to usability plan.

## Vision and mission

- **Vision:** nobody's first job leaves them one bad week away from borrowing.
- **Mission:** set a little aside each time money arrives, and show what is safe to spend.

## Problem

> When I get paid, I want to keep some of it, but I struggle because I cannot tell what is already spoken for, leading to nothing left by the last week.

The National Centre for Financial Education's 2019 survey found 27% of Indian adults financially literate, a figure still in use ([Pune News, 2025](https://www.punekarnews.in/only-27-financially-literate-in-india-despite-digital-boom-vp-research-report/)). An app that begins with "asset allocation" has already lost most first-time earners.

## Jobs to be done

1. **Functional:** when money comes in, put some out of my sight before I spend it.
2. **Emotional:** when I buy something small, let me enjoy it without wondering whether rent is safe.

## Research plan

| | |
|---|---|
| Who | 5 delivery riders paid weekly, 5 people in their first salaried year |
| How | 30 minutes each, looking together at last month's bank messages. Behaviour, not opinions |
| To learn | When does money run out? What has already been tried? Would they let an app move money by itself? |

## Personas (assumed until the interviews)

| | Imran, 21, delivery rider, Hyderabad | Kavya, 23, first job, Bengaluru |
|---|---|---|
| Paid | Weekly, Rs 3,500 to 7,000 | Monthly, Rs 32,000 |
| Goal | A phone that does not hang | A rent deposit of her own |
| Behaviour | Keeps cash apart in a tin | Three UPI apps, checks none |
| Frustration | A fixed monthly plan fails in the first slow week | "I earn more than my father did, so where does it go?" |

Imran shapes the design. If it works with uneven income, it works for Kavya too.

## User flow and wireframes

![Wireframes](06-saveease-wireframes.svg)

## Stories, criteria and effort

| Story | Acceptance | Points |
|---|---|---|
| As a rider, I want a share set aside each time I am paid, so that a slow week asks for less | Given 8% is on, when Rs 1,200 arrives, then Rs 96 moves to the goal and I am told once | 8: needs a payment partner and careful failure handling |
| As a first-time earner, I want one number for what I can spend today, so that I need not do sums | Given rent of Rs 6,000 on the 5th, when I open the app on the 1st, then the number already leaves it out | 5: simple sum, but bills must be found |
| As a saver, I want my money back at once, so that I trust the app with it | Given Rs 4,200 saved, when I take out Rs 800, then I see the new goal date before I confirm | 3: one screen, same payment partner |

## MVP

No app. For four weeks, 20 people get a daily message with their safe-to-spend number, worked out by hand from what they forward, and move the money themselves into a second account. If they stop reading the message, an app will not save the idea.

**Continue if** 12 of 20 still act on it in week four.

## Roadmap

| Now | Next | Later |
|---|---|---|
| Message trial with 20 people | Automatic share through UPI AutoPay with a licensed partner | A second goal, then a small emergency pot |

## Usability plan

Five people, a clickable prototype, three tasks: set a goal, explain the number on the home screen, take money out. Success is 4 of 5 without help, and everyone able to say in their own words what "safe today" means. The second part matters more: a number people misread is worse than none.

## Where AI helps, and where it must not

- **Helps:** spotting rent and bills in bank messages, and saying things in Telugu or Kannada.
- **Must not:** decide how much to save, suggest investments or offer credit.
