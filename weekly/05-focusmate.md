# Week 5. FocusMate: better screen habits

**Brief:** a tool that keeps people off distracting apps, tracks focus and rewards it. Deliver research, personas, flows, wireframes and a usability plan.

## Research

The brief asks for two or three interviews. I have not done them, so this section is the guide I would use, and the personas below are assumptions until it is run.

| Person | Setting | Questions |
|---|---|---|
| A school student preparing for boards | Studying at home | "Tell me about the last time you meant to study and did not. What was on the screen?" |
| A freelancer | Working alone | "Which app do you open without deciding to?" |
| A parent with a job from home | Interrupted | "Who must always be able to reach you?" |

I would listen for two things: whether people want to be blocked or only slowed down, and what they do in the minute after a session breaks.

## Personas

| | Maya, 15 | Arun, 29 | Nisha, 22 |
|---|---|---|---|
| Is | Preparing for finals | A freelance designer | A remote intern |
| Pain 1 | Notes and Instagram live on the same phone | No boss, so no start time | Messages break every task |
| Pain 2 | Her parents check, which makes it a fight | Feels he worked all day and cannot say on what | Fears looking absent if she goes quiet |
| Needs | Something she controls, not her parents | A visible start and end | A way to be reachable for one team only |

## Flows

**Task flow, a 30-minute session:** open the app > tap Start > choose what to work on > the session runs > done > break or one more.

**User flow, first use:**

```mermaid
flowchart LR
  A[Open for the first time] --> B{What are you doing?}
  B -->|Studying| C[Suggest blocking social and video]
  B -->|Working| D[Suggest blocking social, keep work chat]
  C --> E[Choose who can always reach you]
  D --> E
  E --> F[First session, 15 minutes]
  F --> G{Finished?}
  G -->|Yes| H[Streak starts, show progress]
  G -->|Stopped early| I[Keep the minutes, offer 10 next time]
  I --> F
  H --> J[Choose a daily goal]
```

The first session is 15 minutes, not 30, so that nearly everyone finishes one. Stopping early keeps the minutes already earned. Losing them would punish the people who most need the app.

**Wireflow**

![Wireframes](05-focusmate-wireframes.svg)

## Usability plan

Six people, two like each persona, on a clickable prototype.

| Task | Success | Also record |
|---|---|---|
| Start a 30-minute session and block Instagram | 5 of 6 without help, under 60 seconds | Wrong taps before Start |
| Let one person through during a session | 4 of 6 | Do they expect it before or during? |
| Find the hour you focus best | 5 of 6 | What they think the number means |

After the tasks: a single ease question, 1 to 7, and "What would make you turn this off?"

**After testing** I would first fix any task that two or more people fail, then anything they misunderstood without noticing. Requests for new features go on a list until the three tasks work.

## A risk to watch

Streaks can turn into pressure, above all for a 15-year-old. A missed day should pause the streak, not reset it, and there should be no leaderboard.
