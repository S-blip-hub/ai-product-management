# A/B test: where should the first gate go?

A mobile puzzle game stops players at a gate, where they wait or pay. The studio tested moving the first gate from level 30 to level 40. **My recommendation: keep it at level 30.** Moving it loses about 8 of every 1,000 new players by day 7.

The data is the public [Cookie Cats test](https://github.com/ryanschaub/Mobile-Games-A-B-Testing-with-Cookie-Cats): 90,189 real players, split at random between the two versions.

| Measure | Gate at 30 | Gate at 40 | Difference (95% interval) | p-value |
|---|---|---|---|---|
| **Back on day 7 (main measure)** | 19.0% | 18.2% | **-0.8 points** (-1.3 to -0.3) | **0.002** |
| Back on day 1 | 44.8% | 44.2% | -0.6 points (-1.2 to +0.1) | 0.07 |

- **It is unlikely to be luck.** The day 7 result still holds after correcting for testing two measures (p = 0.003). In 5,000 resamples, gate 30 kept more players in 99.9%.
- **The test was large enough.** Seeing a 1-point change with 80% power needs 23,685 players per version. Each had more than 44,000.
- **Day 1 alone would not settle it.** Its interval includes zero.

## One thing to check before acting

The split was 44,700 against 45,489 players. A fair 50:50 split would be that uneven less than 1% of the time (p = 0.009). It may mean some players were lost before being counted. I would ask the engineers how players were assigned before calling the test final.

## What I would do next

1. Check the assignment log.
2. Keep the gate at 30 meanwhile, since nothing here supports moving it.
3. Test the wait time at the gate next, with 7-day retention as the main measure and revenue per player as the guard. This data has no revenue in it.

## Run it

    pip install pandas scipy statsmodels
    python analyse.py

It downloads the data, prints every number above and saves them to [`result.json`](result.json).
