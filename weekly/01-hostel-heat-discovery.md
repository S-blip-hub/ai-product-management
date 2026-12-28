# Week 1. Product opportunity: hostel rooms that stay hot all night

**Brief:** find a real problem, show it is real, choose a solution, draw a value proposition canvas and plan a test.

## Problem

Students on the top floor of old hostel blocks cannot sleep in April and May, because the roof slab stores the day's heat and gives it back at night.

## Evidence

- In the 2024 heatwave the weather station at Kalaikunda, near Kharagpur, recorded 47.2 °C on 30 April (India Meteorological Department).
- In a naturally ventilated room whose 55 days of sensor readings I analysed, the air was 2.5 to 3.3 °C warmer than outdoors between midnight and 06:00, although it was cooler than outdoors at midday ([air quality project](https://github.com/S-blip-hub/iaq-occupancy-dashboard)).
- My simulation of a top-floor room in that heatwave gives a peak of 43 °C and nights averaging 37.3 °C. The weather is real; the room is modelled ([CoolTwin](https://github.com/S-blip-hub/cooltwin)).

What I still lack is students' own words. That is the first item in the test plan.

## Ideas considered

| Idea | Removes the pain quickly? | Realistic for a hostel? | Verdict |
|---|---|---|---|
| Air conditioner in each room | Yes | No: wiring load, about Rs 1.27 lakh a room over ten years | Rejected |
| Reflective roof coating for every block | Partly | Cheap, but its effect differs from block to block | Part of the answer |
| A tool that measures a block and ranks low-cost fixes by cooling per rupee | Yes, once built | Yes: a warden can act on a ranked list | **Chosen** |

## Value proposition canvas

| Student and warden | The product |
|---|---|
| **Jobs:** sleep before class; spend a small repair budget well | **Does:** two weeks of sensor readings, then a ranked list of fixes with cost |
| **Pains:** hot nights; money spent on fixes that do little | **Relieves:** shows the expected drop in night temperature before any money is spent |
| **Gains:** a cooler night without an AC bill; proof for the next budget request | **Creates:** a before-and-after reading from the same sensors |

## Testing problem and solution fit

| What | With whom | Good enough |
|---|---|---|
| Ten-minute talk, no mention of a product: "How did you sleep last April? What did you do about it?" | 8 top-floor residents, 2 wardens | 6 of 8 describe heat without being asked |
| Show a one-page sample report | The same 2 wardens and the maintenance office | One of them asks to run it on their own block |
| Coat one roof, leave the next as it is | Two similar rooms for two weeks | Night temperature lower by at least 1 °C in the coated room |
