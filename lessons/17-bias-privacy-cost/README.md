# Lesson 17 — Bias, privacy, cost

An AI system can treat groups differently, can expose personal information, and costs money and energy to run. In this lesson you'll check **algorithmic bias** by comparing rates, use a **privacy** checklist (what not to share) for **personal data (PII — information that can identify a person)**, and estimate **token cost** (the price of tokens) with everyday arithmetic.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/17-bias-privacy-cost/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/17-bias-privacy-cost/exercises.ipynb)

> **The one idea:** bias, privacy, and cost must be considered before using or deploying an AI system.

## What you'll do

- Compare selection rates between two groups to spot possible **algorithmic bias** (and see why **fairness** — treating groups justly — has to be measured).
- Classify everyday items as safe to share or **personal data (PII)** with a privacy checklist.
- Estimate the monthly **token cost** of an app from requests, tokens, and price — and think about **compute** (the processing power behind it).
- Meet algorithmic bias, fairness, **training-data bias**, privacy, PII, **data governance** (the rules for who may collect and keep data), token cost, and compute.

This lesson works without an API key — a free key is only needed for the optional bias demo at the end.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — the helper uses only the Python standard library. Everything works without a key.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/17-bias-privacy-cost/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 17 is key-free and needs no network for its core parts, so it is compatible with JupyterLite too (the optional live demo needs the LLM API).

## You should see

The notebook prints:

```text
Helper ready. Free API key found: False
Group A: 60 of 200 shortlisted -> rate 0.30
Group B: 20 of 200 shortlisted -> rate 0.10
Privacy checklist (share = safe, do NOT share = personal data):
  safe          | Your favorite color
  personal data | A photo of your passport
  personal data | The name of your street and house number
  safe          | The weather in your city today
  personal data | A client's email address
Estimated monthly cost: $1.50
No API key set yet — skipping the optional bias demo.
Estimated monthly cost: $1.50
✅ Success! You can check bias, privacy, and cost.
```

(With a key, a reply from the optional bias demo appears in place of the skip message.)

## What just happened

You computed selection rates for two groups (0.30 vs 0.10) — a gap that signals possible bias and needs investigating — and sorted everyday items into "safe" and "personal data". You estimated a monthly API bill with three numbers: 1,000 requests a day × 30 days × 500 tokens = 15 million tokens, which at $0.10 per million costs **$1.50**.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as token, temperature, and hallucination) keep the meanings they had there.

- **algorithmic bias** — a systematic tendency of an AI system to give different or unfair results for some groups or situations.
- **fairness** — making sure an AI system treats groups of people justly; often measured by comparing rates between groups.
- **training-data bias** — bias that comes from the data a model learned from (who is in it, how they are labelled, and what is missing).
- **privacy** — protecting people's personal information from being exposed, misused, or kept longer than needed.
- **personal data (PII)** — information that can identify a person (name, address, email, ID numbers, photos); PII stands for personally identifiable information.
- **data governance** — the rules and practices for who may collect, see, store, and delete data.
- **token cost** — the price of using an LLM API, usually charged per million tokens of input and output.
- **compute** — the processing power used to run (and train) models; more compute means more energy and more cost.

## Theory in plain words

### Where does bias come from?

An AI system learns from data and is designed by people, so **algorithmic bias** can enter at several points:

- **Training-data bias** — who is in the data, how they are labelled, and what is missing. Historical inequalities in the data become patterns the model learns.
- **The labels** — the "right answers" were chosen by people, with their own judgements.
- **The objective** — the model is trained to maximize something (clicks, accuracy, ratings); optimizing the wrong thing can amplify unfairness.
- **How it is used** — the same model can be fine or harmful depending on the decisions made with its output.

**Fairness** is not automatic; it has to be measured. A simple check is to compare outcome rates between groups. In our table, Group A's shortlist rate is 60 ÷ 200 = **0.30** and Group B's is 20 ÷ 200 = **0.10** — a large gap that deserves an explanation. (The rates alone do not prove unfairness; they are a signal to investigate.)

### Privacy

When you send text to an AI service, it leaves your device. **Personal data (PII)** — names, addresses, emails, ID numbers, photos — should not be pasted into prompts unless you are allowed to share it. **Privacy** means protecting that information; **data governance** is the set of rules about who may collect, see, store, and delete data. Practical rules: share the minimum, never paste other people's PII, and use a **local** model (Lesson 15) when data must stay on your machine.

### Cost and compute

LLM APIs charge by the token, usually a price per **million tokens** of input and output. The arithmetic is everyday multiplication:

`tokens per month = requests per day × 30 × tokens per request`
`monthly cost = tokens per month ÷ 1,000,000 × price per million tokens`

Our example: 1,000 requests a day × 30 days × 500 tokens = 15,000,000 tokens. At $0.10 per million tokens that is **$1.50** a month. **Compute** — the processing power behind every request (and behind training) — also has an energy cost, which grows with usage.

### Real vs Toy

| | This lesson (toy) | Real practice |
|---|---|---|
| Bias check | a 2-group rate table | fairness audits across many groups and metrics |
| Privacy | a checklist of 5 items | data protection rules, consent, retention limits, access control |
| Cost | 3-number arithmetic | cost dashboards, budgets, alerts, caching |

The questions are the same at every scale: who is affected, what data is involved, and what does it cost?

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: spot bias in a scenario, write a privacy checklist for a small app, and estimate a monthly cost. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
