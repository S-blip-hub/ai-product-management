# Week 10. FitStart: keep people past day three

**Given:** 10,000 installs a month, 30% open the app after day 3, 4% pay. Team of three: designer, backend developer, app developer.

## 1. Where the funnel leaks

| Stage | Number | Reading |
|---|---|---|
| Acquisition | 10,000 a month | Healthy |
| **Retention** | 3,000 after day 3 | **Weak:** 7,000 people leave within three days |
| **Revenue** | 400 paying | **Weak in total, but not per active user:** 400 of the 3,000 who stay is 13% |

The second line changes the plan. Those who stay already pay at a fair rate, so the quickest way to more subscriptions is more people who stay. If retention rose from 30% to 40% and the same share paid, there would be about 530 subscribers instead of 400, with no change to the premium plan.

One idea for each weak stage:

- **Retention:** a three-day starter plan of ten-minute workouts, chosen on day one.
- **Revenue:** offer premium at the moment the starter plan ends, not at sign-up.

## 2. Growth and core roadmaps

| Feature | Roadmap | Why |
|---|---|---|
| Three-day starter plan | Growth | Quick to build from existing workouts; result in a week |
| Reminder at a time the person picks | Growth | One screen; easy to test against none |
| Premium offer on finishing day 3 | Growth | Moves an existing screen |
| Plans that adapt to how hard a workout felt | Core | Needs data and months of work; the reason to stay for a year |
| Sync with watches and health apps | Core | Expected by serious users; no quick lift |

## 3. One growth loop: finish, show, invite

A person finishes the three-day plan and gets a card with their own numbers, such as "3 workouts, 31 minutes". They share it, a friend opens the link and starts the same three days, and both see each other's progress for that plan only. It ends in three days, so it stays a small promise and not a rivalry. The loop works if the invited friend finishes too, so that is what I would measure.

## 4. RICE

Impact: high 3, medium 2, low 1. Confidence: high 80%, medium 50%.

| Feature | Reach a month | Impact | Confidence | Effort, days | Score |
|---|---|---|---|---|---|
| Starter plan | 10,000 | 3 | 50% | 10 | 1,500 |
| **Reminder at a chosen time** | 6,000 | 2 | 80% | 5 | **1,920** |

**The reminder goes first.** It scores higher because it takes half the time and similar features are well understood. Reach is lower because some people refuse notifications. The starter plan follows at once, and gives the reminder something worth opening.

## 5. Two-week plan

| | Designer | Backend | App |
|---|---|---|---|
| Days 1 to 2 | Reminder screen and wording | Store chosen time and time zone | Set up the A/B split |
| Days 3 to 5 | Starter plan: day 1 to 3 screens | Send reminders | Reminder screen, permission asked after the first workout |
| Days 6 to 8 | Finish card | Starter plan content and progress | **Release reminder to 50% of new users**; build plan screens |
| Days 9 to 10 | Watch five people use it, fix wording | First read of the numbers | Release starter plan to a test group |

**Decision on day 10:** keep the reminder if day-3 opens are at least 3 points higher than without it. With about 170 new users a day in each half, three days cannot show a difference that small, so the real answer comes after about four weeks. On day 10 I would only look for harm, such as more people deleting the app.
