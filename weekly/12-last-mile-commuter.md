# Week 12. Last Mile: a feature for the metro rider

**Brief:** design one feature for a commuter app with the help of AI: a persona, requirements, HEART metrics, a workflow and mock-ups, and a note on how the prompts were built and checked.

I ran the prompts on Llama 3.1 8B with `run_prompts.py`. The unedited answers are in the fold-outs. The final version is mine.

## The problem

A 10 km drive in Bengaluru took 36 minutes and 9 seconds on average in 2025, and a commuter lost about 168 hours to rush-hour traffic in the year ([TomTom](https://www.tomtom.com/traffic-index/bengaluru-traffic)). The metro avoids that, but it stops at the station. If you do not know how you will cover the last two or three kilometres, or what it will cost, the car or the two-wheeler stays the safe choice.

**This is not an empty field.** Namma Yatri's [Namma Transit](https://yourstory.com/2025/07/namma-yatri-launches-namma-transit-public-commute-mobility-bengaluru) and [Tummoc](https://inc42.com/buzz/now-bengaluru-metro-bus-commuters-can-buy-tickets-via-namma-yatri-tummoc-apps) already plan the whole trip and book an auto. I would not build another planner. What is still missing for a daily rider is narrower: *right now, at this exit, will I find something, and what do people really pay?* The metro's own app is well placed to answer, because it knows which train you are on.

## Persona, a guess to be tested

**Rohan, 28, marketing executive in Electronic City.** Takes the Green Line to RV Road and changes to the Yellow Line. His office is 2.4 km from the station.

| Step | What he does | What he thinks | Feeling | Pain |
|---|---|---|---|---|
| On the train | Looks at his phone | "Will there be a shared auto today?" | Uneasy | Nothing tells him |
| At the exit | Looks left and right | "Which side is the stand?" | Rushed | Loses three minutes |
| Finds an auto | Asks the fare | "Yesterday it was less" | Annoyed | Price changes |
| At the office | Arrives, or is late | "I could have ridden my scooter" | Doubtful | Goes back to it on Friday |

**What would make him change:** knowing before the doors open.

## Requirements

| # | The feature must | How to test it |
|---|---|---|
| F1 | Show the last-stretch options three stops before the station | Ride with a test phone on ten trips |
| F2 | Give minutes and cost for each, and say when a cost is an estimate | Compare with what 30 riders paid |
| F3 | Say when each option was last seen at that exit | Stand at the exit and check for an hour |
| F4 | Always offer a second choice | No option may appear alone, except walking |
| F5 | Name the exit and the way to the stand | Five new riders find it without asking |
| F6 | Ask one question after the trip | Answered in under five seconds |

| # | Quality | How to test it |
|---|---|---|
| N1 | The list appears within 2 seconds on a 4G phone | Timed on a low-cost Android phone |
| N2 | Works in Kannada, Hindi and English | Read by a native speaker of each |
| N3 | Works with a screen reader and large text | TalkBack and VoiceOver |
| N4 | Without a connection it shows the usual options, marked "not live" | Aeroplane mode |
| N5 | The destination stays on the phone, and only the exit and the answer are sent | Read the network traffic |

**Left out on purpose:** booking and payment. Namma Yatri and others do that well. A button can open them.

## HEART

| | Signal | Measure |
|---|---|---|
| Happiness | "Was this right?" after the trip | Share who say yes |
| Engagement | Opens on the train | Opens per rider per working week |
| Adoption | First use | Share of weekly riders who tried it |
| Retention | Comes back | Share of week-one users still using it in week eight |
| **Task success** | Found what was promised | **Share who found the option within 5 minutes of leaving the gate** |

Task success is the one that matters. If it is below 80% (assumed), the feature should say less, not more.

## Workflow

```mermaid
flowchart LR
    A[Rider taps in] --> B[App knows the train<br/>and the usual destination]
    B --> C[Three stops before:<br/>options for this exit]
    C --> D{Picks one}
    D --> E[Exit, side and distance]
    E --> F{Found it in 5 min?}
    F -- yes --> G[One question]
    F -- no --> H[Second choice] --> G
    G --> C
```

![Mock-ups](12-last-mile-wireframes.svg)

## How I used AI, and what I had to fix

Three prompts, each fed by the last: a researcher writes the persona, a product manager writes the requirements, and a sceptical metro manager attacks them.

<details>
<summary>Prompt 1, persona: exact prompt and unedited answer</summary>

**Prompt**

```text
Act as an expert qualitative researcher who studies daily travel in Indian cities.

Context: I am designing one feature for an existing metro app in Bengaluru. The problem: people who take the metro do not know how they will cover the last two or three kilometres from the station to the office, or what it will cost.

Task: write one user persona.
Include: a name and a short background; how they travel now, step by step; three frustrations; how the journey makes them feel; what would make them change; and a journey map as a table with the columns Step, Action, Thought, Feeling, Pain.
Format: headings and bullet points, at most 350 words. Tone: factual.
Rule: this persona is a guess to be tested. Do not invent statistics or quote real people.
```

**Answer**

**User Persona: Rohan**

**Background:** Rohan is a 28-year-old marketing professional living in Bengaluru. He works in the IT sector and earns a decent income. He is married with a 2-year-old child and lives in a 2BHK apartment in the north of the city.

**Current Travel Habits:**

* Rohan wakes up at 6:30 AM and starts getting ready for work.
* He takes a 10-minute walk to the nearest bus stop and boards a bus (Route 234) to reach the city center.
* From there, he takes a 20-minute walk to the metro station (Namma Metro, Green Line) and boards the train to reach his office in the Electronic City area.
* After work, he takes the metro back to the city center and then boards another bus (Route 234) to reach home.
* The last 2-3 kilometers to his home are covered on foot.

**Frustrations:**

* Rohan is frustrated with the lack of information about the last-mile connectivity options from the metro station to his office.
* He is also frustrated with the uncertainty of the cost of the last-mile travel, which can range from ₹20 to ₹50.
* Rohan is frustrated with the time wasted in searching for a reliable and affordable last-mile option.

**Emotional Journey:**

* Rohan feels anxious and stressed when he is unsure about the last-mile connectivity options.
* He feels frustrated when he has to spend extra money on autorickshaws or taxis.
* Rohan feels relieved when he finds a reliable and affordable last-mile option.

**What Would Make Him Change:**

* If the metro app provided real-time information about last-mile connectivity options, including bus and auto-rickshaw routes and fares.
* If the app allowed him to plan his entire journey, including the last mile, and provided estimated travel times and costs.
* If the app offered a seamless payment option for last-mile travel, eliminating the need for cash transactions.

**Journey Map:**

| Step | Action | Thought | Feeling | Pain |
| --- | --- | --- | --- | --- |
| Wake up | Get ready for work | Need to get to office | Normal |
| Walk to bus stop | Board bus | Hope to reach city center | Normal |
| Walk to metro station | Board metro | Hope to reach Electronic City | Normal |
| Reach metro station | Search for last-mile option | Uncertainty about cost and time | Anxious |
| Find autorickshaw/taxi | Pay for last-mile travel | Frustration with extra cost | Frustrated |
| Reach home | Walk home | Relief at reaching home | Relieved |

</details>

<details>
<summary>Prompt 2, requirements and HEART: exact prompt and unedited answer</summary>

**Prompt**

```text
Act as a senior product manager writing for engineers.

Context: a new feature called Last Mile inside a Bengaluru metro app. While the rider is still on the train, it shows the ways to get from the arrival station to the destination, with time, cost and whether each can be found right now. The rider:
{commute_persona}

Task: write the requirements.
Example of a good functional requirement: "The rider can see shared autos, buses and walking for the last stretch, sorted by arrival time."
Example of a good non-functional requirement: "The list appears within 2 seconds on a 4G phone."

Format: 6 functional requirements, 5 non-functional requirements, then a table of HEART metrics (Happiness, Engagement, Adoption, Retention, Task success) with one signal and one metric each. One sentence per requirement. Each must be possible to test.
Tone: precise.
```

**Answer**

Here are the requirements for the Last Mile feature:

**Functional Requirements:**

1. The rider can see shared autos, buses, and walking for the last stretch, sorted by arrival time.
2. The app displays the estimated time and cost for each last-mile option, including walking.
3. The rider can filter last-mile options by mode of transport (e.g., only show buses or only show walking).
4. The app provides turn-by-turn directions for walking last-mile options.
5. The rider can see the real-time availability of last-mile options, including the number of available seats on buses or autos.
6. The app allows the rider to book a last-mile option directly from the app, with the option to pay via the app's payment gateway.

**Non-Functional Requirements:**

1. The list of last-mile options appears within 2 seconds on a 4G phone.
2. The app's last-mile feature is accessible on both Android and iOS devices.
3. The app's last-mile feature is available in both English and Kannada languages.
4. The app's last-mile feature is accessible to riders with visual impairments, using a screen reader.
5. The app's last-mile feature is available offline, with data syncing when the app is back online.

**HEART Metrics:**

| Metric | Signal | Target |
| --- | --- | --- |
| Happiness | Rider satisfaction with last-mile options (measured via surveys) | 80% of riders report being satisfied with last-mile options |
| Engagement | Number of riders using the last-mile feature per day | 20% of daily riders use the last-mile feature |
| Adoption | Number of riders who use the last-mile feature at least once a week | 50% of weekly riders use the last-mile feature |
| Retention | Number of riders who continue to use the app after using the last-mile feature | 90% of riders who use the last-mile feature continue to use the app |
| Task Success | Number of riders who successfully book a last-mile option using the app | 95% of riders successfully book a last-mile option using the app |

Note: These HEART metrics are just examples and may need to be adjusted based on the actual performance of the feature.

</details>

<details>
<summary>Prompt 3, the sceptic: exact prompt and unedited answer</summary>

**Prompt**

```text
Act as a sceptical metro operations manager.

Here are the requirements for a feature called Last Mile:
{commute_requirements}

Task: name the three requirements most likely to fail in real life in Bengaluru and say why, in one sentence each. Then name one thing that is missing.
Format: a numbered list. Tone: blunt but fair.
```

**Answer**

Here are the three requirements most likely to fail in real life in Bengaluru:

1. **Non-Functional Requirement 5: The app's last-mile feature is available offline, with data syncing when the app is back online.** This is unlikely to work smoothly due to the city's notorious internet connectivity issues and the complexity of syncing data in real-time.
2. **Functional Requirement 5: The app provides turn-by-turn directions for walking last-mile options.** This is likely to fail because Bengaluru's streets are notorious for their complexity and lack of clear signage, making it difficult to provide accurate turn-by-turn directions.
3. **Non-Functional Requirement 2: The app's last-mile feature is accessible on both Android and iOS devices.** This is unlikely to work smoothly due to the differences in operating systems and the need for separate development and testing for each platform.

And here's one thing that's missing:

4. **Integration with existing public transportation systems**: The requirements don't mention how the app will integrate with existing public transportation systems, such as the BMTC bus system, which is a critical component of Bengaluru's transportation infrastructure. Without this integration, the app's last-mile feature will likely be incomplete and less useful to riders.

</details>

| What it wrote | What was wrong | What I did |
|---|---|---|
| The Green Line reaches Electronic City | It is on the [Yellow Line](https://www.deccanherald.com/amp/story/india%2Fkarnataka%2Fbengaluru%2Fyellow-line-opens-metro-ridership-to-hit-30l-in-2030-3674782), open since August 2025 | Corrected the route |
| Fares "from Rs 20 to Rs 50" | I had asked it not to invent figures | Removed; F2 collects real ones |
| His problem is near the office, then his walk home | It mixed two journeys | Kept the office end only |
| Booking and payment in the app | Doubles the work and copies existing apps | Left out |
| Offline use, next to live availability | They contradict each other | N4 says what "offline" can honestly show |
| The sceptic said "requirement 5" is turn-by-turn directions | That was requirement 4 | Checked every reference myself |

**Reflection.** The sceptic was the most useful prompt, even with its numbering wrong: it made me ask what happens when the promise fails, and that became the second choice in F4. The model was weakest on facts about the city, where a confident wrong line looks like local knowledge. I would now give it the facts and ask only for the structure.

## Before building

Stand at one exit for two mornings and count shared autos every five minutes. If they come at random, no app can promise one, and the honest feature is the feeder bus timetable with a map of the stand.
