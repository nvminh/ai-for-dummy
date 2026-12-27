# Lesson 11 — Prompting patterns (zero-shot, few-shot, chain-of-thought)

The prompting moves from Lesson 01 have names — **zero-shot** prompting (instructions only, no examples), **few-shot** prompting (a few examples first), **chain-of-thought** prompting (think step by step), and **system instructions** (role prompts: a rule that sets the model's role for the conversation). In this lesson you'll build all of them in code, compare them on the same task, and wrap them in a reusable **prompt template**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/11-prompting-patterns/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/11-prompting-patterns/exercises.ipynb)

> **The one idea:** the prompting patterns from Lesson 01 are named, repeatable ways to steer next-token prediction — and a program can build and send them.

## What you'll do

- Build **zero-shot**, **few-shot**, and **chain-of-thought** prompts for the same movie review.
- Send all four patterns (including a **system instruction**) to the free LLM API and compare the replies.
- Wrap a prompt in a reusable **prompt template** function.
- Understand why each pattern works — and where its limits are.

**This lesson calls a free LLM API** (Google AI Studio / Gemini). You need a free key: see **Free API key** in the repository README, or run the notebook's setup cell — it prints friendly instructions when the key is missing. No API key is needed to follow the key-free parts.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — the helper uses only the Python standard library.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/11-prompting-patterns/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 11 calls a live LLM API with your free key, so it runs in Google Colab or local Python — not in JupyterLite.

## You should see

Without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
--- zero-shot prompt ---
Is this review positive or negative? Answer with one word.

Review: The film dragged in the middle, but the ending was wonderful.
Answer:
--- few-shot prompt ---
Classify each review as positive or negative. Answer with one word.

Review: I loved every minute of it.
Answer: positive

Review: What a waste of two hours.
Answer: negative

Review: The film dragged in the middle, but the ending was wonderful.
Answer:
--- chain-of-thought prompt ---
Is this review positive or negative? Think step by step before answering, then give your final answer.

Review: The film dragged in the middle, but the ending was wonderful.
Template works: True
No API key set yet — skipping the live comparison of the four patterns.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
No API key set yet — skipping this API call.
✅ Success! You built all the prompting patterns.
```

With a key set, the setup line reads `Free API key found: True`, and the four patterns print their live replies in place of the skip message.

## What just happened

You built the same task as four prompts and gave them their names: **zero-shot** (instructions only), **few-shot** (two examples first), **chain-of-thought** (think step by step), and a **system instruction** (a role for the model). All of them work for the same reason: the prompt is part of the context the model continues from — examples become a pattern to copy, steps give it more tokens to work through, and a role sets the style.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as prompt, prompt engineering, few-shot examples, chain-of-thought, chat AI, and temperature) keep the meanings they had there.

- **zero-shot prompting** — asking a model to do a task with instructions only and no examples.
- **few-shot prompting** — giving a model a few examples of the task (with the answers you expect) before asking it to do the task.
- **chain-of-thought prompting** — asking a model to work through a problem step by step before giving its final answer.
- **system instruction (role prompt)** — an instruction that sets the model's role or rules for the whole conversation (for example: "You are a strict film critic").
- **prompt template** — a reusable piece of prompt text with slots you fill in, so the same wording is used for every input.

## Theory in plain words

### The patterns, named

In Lesson 01 you prompted a chat AI in a browser. Here are the same moves with their names:

| Pattern | What you do | Example from this lesson |
|---|---|---|
| **Zero-shot prompting** | Ask with instructions only — no examples | "Is this review positive or negative? Answer with one word." |
| **Few-shot prompting** | Show a few examples of input → output first | Two reviews with "Answer: positive" / "Answer: negative" before the new one |
| **Chain-of-thought prompting** | Ask for step-by-step reasoning before the answer | "Think step by step before answering, then give your final answer" |
| **System instruction (role prompt)** | Set the model's role or rules for the whole conversation | "You are a strict film critic…" |

A **prompt template** is a small function that fills a slot with each new input, so every prompt uses exactly the same wording: `make_prompt("Great fun!")`.

### Why do the patterns work?

Everything from Lesson 10 applies: the prompt is part of the context the model reads before predicting the next token.

- **Examples** (few-shot) are patterns to continue — the model copies the shape of your input → output pairs. More consistent when the task is hard to describe in words.
- **Step-by-step** gives the model more tokens to work through before it commits to an answer: each intermediate token becomes context for the next one.
- **A system instruction** steers the style and rules of the reply from the very first token.
- **Zero-shot** is fastest and often already works — try it first.

### The limits

Patterns steer the model; they do not make it perfect. It can imitate a mistake in your examples, a step-by-step answer can still reach a wrong conclusion, and a role prompt changes the style, not the facts. That is why verification (Lesson 16) matters — and why RAG (Lesson 13) exists for facts.

### Real vs Toy

In Lesson 01 you sent prompts by hand in a chat box. Here you build them in code: prompts become strings you can test, reuse, and compare. Real products do the same at scale — prompt templates live in code, versioned and tested like any other program. The patterns are the same ones from Lesson 01; now they are named and repeatable.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: write your own few-shot prompt, compare chain-of-thought on a reasoning question, and build a prompt-template function. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
