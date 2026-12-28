# Week 8. PRD: ReelRocket, a Reel coach for small businesses

## 1. Executive summary

| | |
|---|---|
| Problem | Owners of small shops know Reels bring customers but lack the time and confidence to make them |
| Solution | One product photo and one spoken sentence become an edited Reel in the owner's language, checked and approved by the owner |
| Impact | From one Reel a fortnight to two a week, at about 10 minutes each (assumed; the pilot measures it) |
| Investment | 4 people for 3 months to a pilot with 50 shops |

**Value, as an estimate.** A freelancer at Rs 500 a Reel would cost Rs 4,000 a month for two a week. ReelRocket at Rs 299 saves about Rs 3,700. Both prices are assumptions to check in the interviews.

## 2. Problem statement

- **Today:** a boutique owner takes a photo, means to make a Reel at night, and posts the photo.
- **Pains:** does not know what to say; editing apps assume editing skill; a nephew helps when he is free.
- **Root cause:** the tools start from a blank timeline. She has a product, not a video idea.
- **Cost of doing nothing:** the shop depends on people who walk past.

## 3. Personas (assumed)

| | Priya, 29, boutique, Jaipur | Salim, 42, bakery, Hyderabad |
|---|---|---|
| Comfort with tech | Posts daily stories, has dropped two editing apps | Uses WhatsApp for orders, his son runs Instagram |
| Pain | Every Reel looks different | Cannot type quickly in English |
| Goal | A look people recognise | Orders before Ramzan and New Year |
| Will trust it if | She can change any word | It never posts without asking him |

## 4. Goals and measures

| Level | Measure | Pilot aim |
|---|---|---|
| L0 | Shops that publish at least one Reel a week | 25 of 50 in week 6 |
| L1 | Minutes from photo to approved Reel, median | Under 10 |
| L1 | Scripts used with small edits or none | 60% |
| L2 | Views in 48 hours against the shop's own last ten posts | Higher for half of the shops |
| Guardrail | Reels with a wrong price or claim | 0 |
| Guardrail | Shops that leave in the first month | Under 30% |

## 5. Features

### A. Script from a photo and a sentence

- **Objective:** remove the blank page.
- **Story:** As Priya, I want three script ideas from a photo and one spoken line, so that I can choose instead of invent.
- **Must do:** Hindi, English and Telugu; three different angles; 15 to 30 seconds; use only facts she gave.
- **Notes:** front end records voice and shows editable cards; back end transcribes, then calls the language model for JSON; analytics logs which angle is chosen.
- **Acceptance:** Given a photo and "new cotton kurtis, 899", when she taps Write, then three scripts appear within 15 seconds, and none has a price, fabric or offer she did not mention.

### B. Automatic edit

- **Objective:** a finished Reel with no timeline.
- **Story:** As Salim, I want my photos and voice joined into a video, so that I do not need my son.
- **Must do:** 9:16 video, captions, the shop's colours and logo, rights-cleared music.
- **Notes:** FFmpeg on the server; a queue, because rendering takes time.
- **Acceptance:** Given 3 photos and a 20-second voice note, when he taps Make, then a captioned preview is ready within 2 minutes, and changing one line updates only that line.

### C. Schedule and publish

- **Objective:** post at a good time without remembering to.
- **Story:** As Priya, I want to approve now and post at 7:30 pm, so that I can close the shop.
- **Must do:** show price and caption for a last check; publish only after approval.
- **Notes:** Instagram's API needs a professional account and allows 50 API posts per account in 24 hours ([Meta](https://developers.facebook.com/documentation/instagram-platform/content-publishing)).
- **Acceptance:** Given an approved Reel, when the time comes, then it is posted once, and she gets the link, or a plain reason if it failed.

### Priority (RICE)

| Feature | Reach (of 50) | Impact | Confidence | Effort, person-weeks | Score |
|---|---|---|---|---|---|
| A. Script | 50 | 2 | 80% | 4 | **20** |
| B. Edit | 50 | 3 | 60% | 10 | 9 |
| C. Publish | 40 | 1 | 80% | 5 | 6.4 |

A goes first and can be tested alone: give shops scripts for two weeks and see whether they film them.

## 6. Priya's journey

| Step | Feels | Design answer |
|---|---|---|
| Adds the product | Unsure | One photo is enough to begin |
| Sees three scripts | Curious | Short cards, in her words |
| Edits a line | In control | Tap the sentence, not a timeline |
| Watches the preview | **Surprised, then proud** | Her logo and colours are there |
| Approves | Slightly nervous | Price and caption shown once more |
| Next day | Pleased or flat | One plain sentence: "Seen by 340 people, 90 more than usual" |

## 7. Wireframes

![Wireframes](08-reelrocket-wireframes.svg)

## 8. User flow

```mermaid
flowchart LR
  A[Add photo] --> B[Say one sentence] --> C[Three scripts]
  C -->|None fits| B
  C --> D[Edit words] --> E[Preview]
  E -->|Change| D
  E --> F{Instagram connected?}
  F -->|No| G[Save to phone]
  F -->|Yes| H[Pick a time, check price] --> I[Published] --> J[Result in one sentence]
```

## 9. Technical requirements

| Part | Needs |
|---|---|
| App | Android first, works on 3 GB of memory and slow data; uploads resume after a break |
| Services | Speech to text for three languages, language model, FFmpeg, job queue, storage |
| Model input | Photo tags, transcript, shop profile, language |
| Model output | JSON: angle, 3 to 6 lines, caption, hashtags. A check rejects any number not present in the input |
| Other companies | Instagram API; a music library with commercial rights, since a trending song is usually not cleared for a business |
| Privacy | Photos deleted after 90 days unless saved; no faces used to train anything |

## 10. Analytics

| Event | Fires when | Properties |
|---|---|---|
| signup_done | Shop profile saved | language, category |
| product_added | First photo uploaded | photo_count, voice_used |
| scripts_shown | Three scripts load | seconds, language |
| script_chosen | One is tapped | angle, position |
| line_edited | A line is changed | line_no, chars_changed |
| preview_ready | Video finished | seconds |
| reel_approved | Final check passed | minutes_total |
| reel_published | Instagram confirms | hour, delay |

| AARRR | Measure |
|---|---|
| Acquisition | Sign-ups per shop association visited |
| Activation | First Reel approved within 24 hours |
| Retention | Reel in week 4 |
| Referral | Sign-ups from the optional "made with" tag |
| Revenue | Trial to paid |

**A/B test after launch:** three scripts against one, measured by approved Reels per shop. Choice may help, or it may tire people at the end of a long day.

## 11. PR-FAQ

**Jaipur, 2027. A Reel before the shop closes.** ReelRocket today opened to small shops in Jaipur and Hyderabad. An owner takes a photo, says one sentence, and approves a finished Reel in her own language. "I used to wait for my cousin," says a boutique owner in the pilot. *(An imagined quote, as the format asks.)*

- **Why build this?** Shop owners have the product and the story, but not the evening it takes to edit.
- **How does it work?** Photo and voice in, three scripts, an automatic edit, and nothing is posted without approval.
- **What is next?** More languages, then festival calendars.
- **How will success be measured?** Shops still publishing weekly after six weeks.
- **Free or paid?** Four Reels a month free, then Rs 299 a month.
- **How is it different from Canva or InShot?** Those give you tools and templates to edit with. This starts from the product and does the first draft.
