# Campus Connect: product requirements

Shrey Singh | December 2026 | Version 1.0

## 1. Executive summary

**What it is.** An app where a student signs in with the college account, answers three questions and is placed in a study group of four that can really meet.

**The problem.** A first-year student's academic life is spread over a timetable PDF, section WhatsApp groups, club pages and notice boards. Study groups form among people who already know each other. Those who arrive knowing nobody study alone, and often need a group the most.

**Why a group is worth it.** A review of 39 studies found that small-group learning helps undergraduates in science and engineering achieve more, feel better about learning and stay on their courses ([Springer, Stanne and Donovan, 1999](https://doi.org/10.3102/00346543069001021)).

**The goal.** In one semester at one college, 20% of first-year students attend three or more sessions with a group the app formed. If groups do not keep meeting, nothing else in this document matters.

## 2. Who it is for

**Anjali, 18, first year, Mechanical Engineering.** From a small town, two states away. The names and details are assumed from the brief and my own years on a residential campus; I have not run interviews for this document.

| | |
|---|---|
| **Wants** | To pass Mathematics I well, and to know a few people outside her corridor |
| **Uses** | WhatsApp all day, Instagram at night, email only when told to |
| **Writes like** | Short messages, Hindi and English mixed. Will not post "anyone want to study?" to 90 people |
| **Pains** | Eleven groups, all muted. She sees a tutorial solution three days late. Groups she hears of are already full |
| **Fear** | Being the slowest person in the room |

**Also: Kabir, 20, third year.** Knows the course and likes explaining, but nobody asks him. He is why the app asks what people enjoy doing in a group.

**What I would check first, with eight first-years:** How did your last study group start? When did it stop meeting? What did you do the last time you were stuck?

## 3. The smallest version worth building

| In | Why |
|---|---|
| Sign in with the college account, courses filled in | No typing, and only real students get in |
| Three questions: goal, role in a group, free hours | The least the matcher needs |
| **The matcher: one group of four per course** | The idea being tested |
| A reason for each match | "All free Tuesday 6 to 8, same goal" makes it easy to say yes |
| A plan for the first session | Nobody has to be the leader |
| Leave or change group, without giving a reason | Safety, and an honest signal |

**Left out on purpose:** a feed, club pages, marketplace, chat (groups may use WhatsApp), grades and rankings. The full vision joins social and academic life in one place. It is worth building only if groups form and last.

## 4. User stories

| # | Story | Accepted when |
|---|---|---|
| 1 | As Anjali, I want my courses filled in when I sign in, so that I can start in a minute | Given a valid college account, when she signs in, then this term's courses and sections appear and can be corrected |
| 2 | As Anjali, I want to say how I like to study, so that I am not put with people who want something else | Given three questions, when she answers, then it takes under 60 seconds and each can be changed later |
| 3 | As Anjali, I want a group that is free when I am, so that we really meet | Given 40 or more students waiting in a course, when groups are formed at 8 pm, then every group has at least one two-hour slot in common |
| 4 | As Anjali, I want to know why I was matched, so that I dare to turn up | Given a match, when she opens it, then she sees the shared time, the shared goal and each person's first name |
| 5 | As Kabir, I want to be placed where someone wants an explanation, so that my time is useful | Given he chose "explain", when groups form, then he is not put with three others who chose the same |
| 6 | As Anjali, I want to leave without a scene, so that a bad match costs nothing | Given she taps Leave, when she confirms, then the others see only that a place is open, and she can be matched again next evening |
| 7 | As a warden or professor, I want to see how many groups meet, so that I can judge the pilot | Given the weekly report, when it is opened, then it shows counts by course and no names |

## 5. User flow

![Flow](flow.svg)

![Wireframes](wireframes.svg)

## 6. Technical requirements

### The matcher

| Input | From | Needed? |
|---|---|---|
| Course and section | College system, or typed by the student | Yes |
| Free hours | Timetable, corrected by the student | Yes |
| Goal: pass, do well, top grade | Question 1 | Yes |
| Role: solve, explain, quiet | Question 2 | Yes |
| Side of campus | Hostel | Optional |
| Gender preference for the group | The student, privately | Optional, always honoured |

| Output | Example |
|---|---|
| A group of four | Course, members, shared slot |
| A reason | "All free Tuesday 6 to 8 pm. Same goal: do well" |
| Not matched yet, and why | "Few people are free on your evenings. Add one more?" |

**How it decides.** Two hard rules: same course, and one two-hour slot everyone has free. Then it scores close goals, a mix of explainers and solvers, and a short walk. It starts with the students who are hardest to place and swaps members while that improves both groups.

**Does it work?** I wrote it (`matcher.py`, about 70 lines) and tried it on 20 invented courses of 120 students, against groups formed at random:

| | Can meet | Close goals | Has an explainer |
|---|---|---|---|
| At random | 9% | 59% | 79% |
| Matcher | **100%** | **98%** | **95%** |

Invented students are tidier than real ones, so this shows that the method works, not that groups will last. Learning from which groups keep meeting comes later, once there are a few hundred of them.

**What the matcher must not use:** marks, caste category, religion, home state or fees. Goals are what a student says, never what a record suggests.

### Everything else

| Need | Requirement |
|---|---|
| Speed | Any screen in 2 seconds on 4G; groups for 5,000 students formed in under 5 minutes |
| Sign-in | College single sign-on, through SAML or Google Workspace |
| Other services | Calendar file for sessions; WhatsApp link for the group; campus map |
| Privacy | First name and course until all have joined; phone numbers never shown; data deleted a term after leaving |
| Safety | Meeting places are public rooms; report button; a person answers within a day |
| Languages | English and Hindi |

## 7. Measures of success

**The one that matters: groups that meet three or more times.** Aim: half of all groups formed.

| AARRR | Measure | Aim for the pilot |
|---|---|---|
| Acquisition | First-years who sign in during orientation week | 60% |
| Activation | Join a first group within 3 days | 70% of those |
| Retention | Attend three sessions | 50% of members |
| Referral | Ask to be matched in a second course | 25% |
| Revenue | The college renews for a second term | Yes or no |

The first three multiply to 21%, which is where the 20% goal in section 1 comes from.

| Guardrail | Stop and fix if |
|---|---|
| Left in the first week | Above 20% |
| Reports about behaviour | Any that is not answered within a day |
| Students waiting more than 3 days for a group | Above 10% |

**Attendance** is one tap, "I'm coming", and one afterwards, "Did you meet?". No location tracking.

## Plan

| Weeks | What | Go on if |
|---|---|---|
| 1 to 3 | Form 20 groups by hand from a form, one course | 10 of 20 meet twice |
| 4 to 9 | Build the version above | Eight students can join a group without help |
| 10 to 16 | Pilot in three first-year courses | Half of the groups meet three times |

## Open questions

1. Will the college share course lists, or must students type them?
2. Is four the right size? With four, two absences leave a pair.
3. Should seniors be members or occasional helpers?
