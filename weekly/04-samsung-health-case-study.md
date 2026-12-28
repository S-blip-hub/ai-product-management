# Week 4. Product thinking case study: trust at the first screen

Continues [week 3](03-samsung-health-priorities.md) with the full product thinking template.

| | |
|---|---|
| **Product** | Samsung Health, an app that counts steps and tracks sleep, food and exercise |
| **Vision** (my wording) | Everyone understands their own health well enough to act on it |
| **Mission** (my wording) | Turn the phone or watch people already carry into a simple daily record |
| **Problem** | When I install a step counter, I want to start walking and see the count, but I struggle because the app asks for my contacts and phone first, leading to an uninstall |
| **Job to be done** | Help me see whether I moved enough today, without giving away more than that needs |

## Checking the problem

The reviews show that the complaint is common among people who write reviews. They do not show how many leave in silence.

1. **Data first:** of people who see the permission screen, how many never open the app again? Compare those who refused with those who agreed.
2. **Five short interviews** with people who uninstalled within a day. Ask for the story of that day, not an opinion on privacy.

## Personas

Built from patterns in the reviews; the names and details are invented.

| | Ritu, 45, teacher | Dev, 23, runner | Mrs Paul, 68 |
|---|---|---|---|
| Wants | 8,000 steps a day, as her doctor advised | Runs and heart rate in one place | Her daughter to stop worrying |
| Fears | "Why does it need my calls?" | Losing two years of data | Pressing the wrong thing |
| Leaves when | The first screen asks too much | A reading is wrong | A message is not in plain words |

## Ritu's journey today

| Step | Does | Thinks | Feels |
|---|---|---|---|
| Install | Taps the icon | "Doctor said to walk" | Willing |
| First screen | Sees a request for contacts | "What for?" | Suspicious |
| Refuses | The app closes | "Then I can't use it" | **Annoyed, the low point** |
| After | Reads reviews, tries another app | "This one just counts" | Relieved, and gone |

## Size and priority

Sizing and RICE scores are in week 3. In short: about 4% of reviews, and the fix scored highest because it touches every new user for modest effort.

## MVP

Open the app with no permission except motion, and ask for each of the others at the moment a feature needs it.

## Roadmap

| Now | Next | Later |
|---|---|---|
| Move contacts and phone requests out of the start | A reason in one line beside each request | Steps-only mode, if refusals stay high |
| Measure first walk within 24 hours | Let people see and withdraw permissions in one place | Ask people who refused what would change their mind |

## Where AI helps

Reading reviews at scale. A person cannot read 2,000 reviews a month, but a classifier can flag the ones that report a problem or ask for something, and a language model can name the theme. I tried the first step: a small text classifier (TF-IDF with logistic regression) trained on two other health apps found problem reports in Samsung Health reviews with an F1 score of 0.81, and requests with 0.76. The model should count and quote. Deciding what to build stays with the team.
