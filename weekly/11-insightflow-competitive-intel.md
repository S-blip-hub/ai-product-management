# Week 11. InsightFlow: competitor research with prompts

**Brief:** InsightFlow is a new AI market research tool. Use prompts to map its competitors and write a go-to-market summary, show the exact prompts and answers, and say what made the prompts work.

I ran every prompt on Llama 3.1 8B, an open-source model, with `run_prompts.py`. The answers below are unedited. InsightFlow and its competitors are imaginary, so nothing here describes a real company's product.

## 1. A weak prompt first

> Who are the competitors of an AI market research tool?

The answer was a list of fifteen names, from Google Trends to Tableau, each with nearly the same sentence: "uses AI to analyze ... and provide insights on market trends". It reads well and helps nobody. It does not know who the product is for, so it cannot tell a competitor from a tool that happens to have charts, and it gives no source for any claim.

<details>
<summary>Weak prompt: exact prompt and unedited answer</summary>

**Prompt**

```text
Who are the competitors of an AI market research tool?
```

**Answer**

There are several competitors in the AI market research tool space. Here are some of the key players:

1. **Google Trends**: While not exclusively an AI-powered tool, Google Trends uses machine learning algorithms to analyze search data and provide insights on market trends.
2. **Ahrefs**: Ahrefs is a popular SEO tool that uses AI to analyze backlinks, content, and other SEO metrics to help with market research.
3. **SEMrush**: SEMrush is another well-known SEO tool that uses AI to analyze website traffic, backlinks, and other metrics to help with market research.
4. **Hootsuite Insights**: Hootsuite Insights is a social media analytics tool that uses AI to analyze social media data and provide insights on market trends.
5. **Brandwatch**: Brandwatch is a social media monitoring tool that uses AI to analyze social media data and provide insights on market trends.
6. **Talkwalker**: Talkwalker is a social media analytics tool that uses AI to analyze social media data and provide insights on market trends.
7. **AnswerLab**: AnswerLab is a market research tool that uses AI to analyze customer feedback and provide insights on market trends.
8. **Clarabridge**: Clarabridge is a customer experience analytics tool that uses AI to analyze customer feedback and provide insights on market trends.
9. **Medallia**: Medallia is a customer experience analytics tool that uses AI to analyze customer feedback and provide insights on market trends.
10. **SAS Market Intelligence**: SAS Market Intelligence is a market research tool that uses AI to analyze customer data and provide insights on market trends.
11. **IBM Watson Customer Experience**: IBM Watson Customer Experience is a market research tool that uses AI to analyze customer data and provide insights on market trends.
12. **Microsoft Power BI**: Microsoft Power BI is a business analytics service that uses AI to analyze data and provide insights on market trends.
13. **Tableau**: Tableau is a data visualization tool that uses AI to analyze data and provide insights on market trends.
14. **Datorama**: Datorama is a marketing analytics tool that uses AI to analyze data and provide insights on market trends.
15. **Mixpanel**: Mixpanel is a product analytics tool that uses AI to analyze customer behavior and provide insights on market trends.

These are just a few examples of the many competitors in the AI market research tool space. The landscape is constantly evolving, and new players are emerging all the time.

</details>

## 2. Three prompts that build on each other

The course teaches six parts of a good prompt: task, context, example, persona, format and tone.

| Part | In the three prompts | What it changed |
|---|---|---|
| Persona | A product manager at a rival; one briefing a founder; a go-to-market lead | Answers from inside the job, not an encyclopedia |
| Context | What InsightFlow does and for whom, plus the previous answer | The model compared products for the same buyer |
| Task | One thing at a time: describe, compare, launch | No answer had to do three jobs |
| Example | One line showing how much detail I want | Features became things you can picture |
| Format | Five bullets; a table and a "Gap" line; two paragraphs | I could check it at a glance |
| Tone | Plain, no slogans, mark guesses with (assumed) | Two invented numbers were labelled as guesses |

<details>
<summary>Prompt 1, an imaginary rival: exact prompt and unedited answer</summary>

**Prompt**

```text
Act as a product manager at a company that competes with InsightFlow.

Context: InsightFlow is a new AI market research tool. It helps product managers at small software companies read market reports, customer reviews and competitor pages, and turns them into a short brief with a link behind every claim.

Task: describe your own product, which is imaginary. Give its name, its three main features, who buys it, and the one weakness you would worry about.

Example of the level of detail I want: "Feature: weekly alerts when a competitor changes its pricing page."

Format: five bullet points, at most 25 words each. Tone: plain, no advertising words.
```

**Answer**

Here are the details about our imaginary product:

* **Name:** MarketSavvy
* **Target audience:** Product managers at small to medium-sized software companies
* **Feature 1:** Automated competitor tracking: Monitor changes to competitor websites, including pricing, features, and marketing materials.
* **Feature 2:** Customizable market research dashboards: Create personalized views of market data, including customer reviews, social media, and news articles.
* **Feature 3:** AI-powered market trend analysis: Identify emerging trends and patterns in market data, with actionable insights and recommendations.

</details>

<details>
<summary>Prompt 2, the comparison: exact prompt and unedited answer</summary>

**Prompt**

```text
Act as a product manager who has to brief a founder in two minutes.

Context: InsightFlow is a new AI market research tool for product managers at small software companies. It reads reports, reviews and competitor pages and writes a short brief with a link behind every claim. Two imaginary competitors: the first is described here, the second is a general-purpose chat assistant with web search.

First competitor:
{intel_persona}

Task: compare the three.

Format: a markdown table with the columns Product, Key features, Pricing model, Unique selling point. Three rows, at most 20 words a cell. Then one line starting "Gap:" with the need that none of the three meets.
Rules: these are imaginary products, so do not name real companies and do not invent numbers of users.
```

**Answer**

**InsightFlow Briefing**

**Comparison of Market Research Tools**

| Product | Key Features | Pricing Model | Unique Selling Point |
| --- | --- | --- | --- |
| InsightFlow | AI-powered market research briefs | Subscription-based | Time-saving, actionable insights |
| MarketSavvy | Automated competitor tracking, customizable dashboards, AI-powered trend analysis | Not specified | Comprehensive market research platform |
| General-Purpose Chat Assistant | Web search, conversational interface | Free, with optional paid upgrades | General-purpose conversational AI |

**Gap:** None of the three products provides a seamless, AI-driven research experience specifically tailored to product managers at small software companies.

</details>

<details>
<summary>Prompt 3, the go-to-market summary: exact prompt and unedited answer</summary>

**Prompt**

```text
Act as a go-to-market lead who has launched software for small companies.

Context, a comparison of our product InsightFlow with two competitors:
{intel_table}

Task: write a go-to-market summary for InsightFlow built on the gap.
Format: exactly two paragraphs of 60 to 90 words. The first says who to sell to first and why. The second says how to reach them in the first 90 days and the one number to watch.
Tone: plain and specific. No slogans. Mark every figure you assume with (assumed).
```

**Answer**

**Go-to-Market Summary for InsightFlow**

We will initially target product managers at small software companies with (assumed) 10-50 employees, who are responsible for market research and product development. These companies are likely to be early adopters of AI-powered tools, and our product's time-saving and actionable insights will be particularly valuable to them. We will focus on industries such as SaaS, fintech, and healthcare, where market research is critical to product success.

In the first 90 days, we will reach our target audience through targeted LinkedIn ads, sponsored content, and email marketing campaigns. We will also leverage industry-specific online communities and forums to showcase InsightFlow's value proposition. One key metric to watch will be the number of free trials signed up within the first 30 days, which will indicate the product's appeal and potential for conversion. We aim to achieve (assumed) 200 free trials within the first 30 days, which will inform our go-to-market strategy and resource allocation.

</details>

## 3. What I had to correct

- **It dropped an instruction.** I asked the rival for its one weakness. The answer left that out without saying so.
- **"Not specified" is not a finding.** The pricing cell for the rival was empty, because the first answer never mentioned price. The gap came from my own chain of prompts.
- **The gap was not a gap.** It said none of the three offers research "tailored to product managers at small software companies". That is what InsightFlow is.
- **The plan measured the wrong month.** I asked for one number for 90 days. It offered free trials in the first 30, which counts curiosity and not use.

## 4. The version I would hand over

| Product | Key features | Pricing model | Why someone picks it |
|---|---|---|---|
| **InsightFlow** | Reads reports, reviews and competitor pages; writes a short brief | Per person, per month (assumed) | Every line has a link, so it can be checked |
| **MarketSavvy** (imaginary) | Watches competitor sites; dashboards; trends | By number of competitors watched (assumed) | It never stops looking |
| **General chat assistant** | Answers any question, searches the web | Free, with paid plans | It is already open |

**Gap:** none of them says what changed since the last brief, and whether it should change the roadmap.

**Go-to-market.** Start with product managers at software companies of 10 to 50 people (assumed) that release every two weeks. They have no research team, they answer for the roadmap alone, and they feel a competitor's move within days. Offer one thing: a Monday brief on three competitors, half a page long, that begins with what changed since last week. A general assistant can write a brief, but it does not remember last week's.

For the first 90 days, write the first brief by hand with 20 teams (assumed) found through product communities and referrals, and learn which lines they forward. Then let the tool write it. Spend nothing on advertising until teams stay. The number to watch is the share of teams that open the brief in week eight. If fewer than half do (assumed target), the brief is not worth a Monday, and more trials would only hide that.

## 5. Reflection

- **Context did the most work.** Persona and tone changed how the answer sounded. Saying who the buyer is changed what it said.
- **Chaining carries mistakes forward.** The missing price in answer 1 became "Not specified" in answer 2. I would now check each answer before it feeds the next.
- **Asking it to mark guesses is cheap and worth it.** The two figures it made up were easy to find.
- **It is good at the first draft and poor at the point.** The table saved time. The gap, which is the reason to do the exercise, had to be mine.
