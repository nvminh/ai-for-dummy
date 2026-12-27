# Lesson 01 — Using a chat AI well

**A chat AI (AI assistant)** is a chat interface to a large language model — like the AI assistants you may already have used in a browser. In this lesson you'll learn to write a **prompt** (the message or instructions you give a chat AI) that gets a much better answer — without writing a single line of code.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/01-chat-ai/lesson.ipynb)
[![Open in Colab — Exercises](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/01-chat-ai/exercises.ipynb)

> **The one idea:** a chat AI keeps predicting the next token, so the words in your prompt steer it — a clear task, context, and format get clearer answers.

## What you'll do

- Open any free chat AI in your browser — no code, no installs, no API key.
- Send a vague prompt, then rewrite it with a clear task, context, and format — and compare the two replies.
- Learn the three prompting moves that make answers better: examples, step-by-step reasoning, and iterating.
- Learn what a chat AI is really doing while it answers — and why it can sound right and still be wrong.

## Run it

You need a browser and any free chat AI. No code, no installs, no API key, no paid account.

**Free chat AIs you can use** — pick whichever you can open. Free tiers may ask you to sign in with a free account and have daily limits:

- [ChatGPT](https://chatgpt.com)
- [Google Gemini](https://gemini.google.com)
- [Microsoft Copilot](https://copilot.microsoft.com)
- [Claude](https://claude.ai)
- [DuckDuckGo AI Chat](https://duck.ai)

The lesson works with **any** chat AI: just type each prompt into the chat box and send it. The steps do not depend on one provider's buttons.

1. Keep this page (or the companion notebook) open in one browser tab and your chat AI in another.
2. Start a **new chat** for each prompt so the replies are easy to compare.
3. Follow the Run → See → Tweak → Name It steps below — the companion notebook has the same prompts.

### The companion notebook (optional)

`lesson.ipynb` is a read-only worksheet with no code — you do the practice in your chat AI tab. To open it online, click the **Open in Colab** badge above. To read it locally, from the repository root run `pip install -r requirements.txt` and `jupyter lab`, then open `lessons/01-chat-ai/lesson.ipynb`.

## You should see

Chat AI replies vary from day to day and provider to provider, so there is no single "correct" reply. After both prompts, check these boxes against your own two replies:

- [ ] **Reply 1 is generic** — it talks about space in general, with no clear audience and no particular format.
- [ ] **Reply 2 is made for a 10-year-old** — simpler words and shorter explanations than Reply 1.
- [ ] **Reply 2 follows the format** — exactly three bullet points, each under about 40 words.
- [ ] **Reply 2 names three planets** — the specific thing you asked for.
- [ ] **The two replies feel clearly different** — that difference came from your prompt, not from the AI.

These five checks are the lesson's success check: the same checklist is the final cell of `lesson.ipynb`.

## What just happened

You sent two prompts to the same chat AI. The first gave it almost nothing to aim at, so it produced a general answer. The second told it exactly what you wanted — a **task** (explain three planets), **context and audience** (to a 10-year-old), and a **format** (three bullet points, each under 40 words) — so its answer landed much closer.

Nothing about the AI changed between the two messages. You changed the prompt. That skill is called **prompt engineering**: writing and refining prompts to get the answer you want.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from Lesson 00 (such as token, language model, and prediction) keep the meanings they had there.

- **chat AI (AI assistant)** — a chat interface to a large language model that replies to your messages in a conversation.
- **prompt** — the message or instructions you give a chat AI to get its response.
- **prompt engineering** — the skill of writing and refining prompts to get the answer you want.
- **context window** — how much text (measured in tokens) a chat AI can consider at once: your prompt, the conversation so far, and its reply all count toward it.
- **few-shot examples** — giving a chat AI a few examples of the input and the output you want so it copies the pattern.
- **chain-of-thought** — asking a chat AI to work through a problem step by step before giving its final answer.
- **instruction tuning** — extra training that teaches a model to follow instructions and chat helpfully.
- **temperature** — a setting that controls how random a model's next-token choices are: low is predictable, high is creative and varied.
- **hallucination** — when a chat AI states something false confidently because it predicted plausible-sounding text rather than checking facts.

## Theory in plain words

### What is a chat AI doing while it answers?

A chat AI is the next-word predictor from Lesson 00, grown up. Instead of counting words in one short story, it predicts **tokens** one at a time using patterns learned from huge amounts of text. It produces one token, adds it to the conversation, and predicts the next token — over and over, until it stops.

Before each prediction, it re-reads the conversation so far: your prompt, every earlier reply, and whatever it has already written of the current reply. All of that must fit inside its **context window** — the working memory of the conversation. A real chat AI's context window holds thousands to hundreds of thousands of tokens; the Lesson 00 toy looked back only one word.

### Why does the prompt matter so much?

Because your prompt is part of what the model reads before predicting. It is the pattern the model continues.

- A vague prompt (`Tell me about space.`) leaves thousands of reasonable continuations open, so the model picks a common, generic one.
- A specific prompt (`Explain three planets to a 10-year-old in three bullet points, each under 40 words.`) narrows the possibilities sharply: the words "10-year-old", "three bullet points", and "under 40 words" all shape which continuation becomes likely.

A prompt with a clear **task**, **context** (who it is for, what they already know), and **format** (length, shape, style) gives the model fewer wrong turns to take.

### Why do examples help? (few-shot examples)

If you show the model two or three examples of the input and the output you want, those examples become part of the context it continues from. The model copies the pattern — the tone, the length, the shape of the answer. Showing the model examples like this is called using **few-shot examples**: show the pattern you want, and the answer follows the pattern.

### Why does "think step by step" help? (chain-of-thought)

Each token the model produces becomes part of what it reads for the next token. If it answers immediately, the final answer comes straight out of the prompt with almost no other work. If you ask for **chain-of-thought** — working through the problem step by step first — every intermediate step is new text in the context that the final answer can build on. The model is doing the same next-token prediction, but it has spent more tokens on the problem before committing to an answer.

### Why does some randomness help — and what is temperature?

When predicting a token, the model ranks the likely next tokens. **Temperature** is a setting that decides how adventurous the pick is: a low temperature sticks close to the most likely token (predictable, repetitive), while a higher temperature gives less likely tokens a chance (more varied, more creative). Most chat interfaces keep this setting out of sight — you do not need to find a slider to benefit from knowing that it exists.

### Why iterate?

Every message you send becomes part of the context. When a reply is close but not right, you add one more instruction — "shorter", "give me an example", "avoid jargon" — and the next reply is predicted from the new context. Iterating is steering the next-token prediction a few times in a row until the answer fits.

### Why can a chat AI sound right and still be wrong?

The model is trained to produce plausible text, not to check facts. A confident, fluent sentence can be the most likely-sounding next token even when it is false. That is **hallucination**: false content delivered with confidence because it sounded right. You will learn to spot and verify it in Lesson 16; for now the rule is simple: when an answer matters, check it against a source you trust.

### Real vs Toy

| | Lesson 00 toy | A real chat AI |
|---|---|---|
| How it learned | counts from one 103-word story | billions of **parameters (weights)** learned from huge amounts of text, then **instruction tuning** (extra training that teaches a model to follow instructions and chat helpfully) |
| Unit of text | whole words | **tokens** (words or pieces of words) |
| Memory | looks 1 word back | re-reads the conversation within its **context window** (thousands to hundreds of thousands of tokens) |
| Choosing the next token | always most likely, or fixed-seed random | **temperature** controls how adventurous the choices are |
| When it stops | after 20 words | when it predicts a special end-of-message token or reaches a limit |
| Between chats | — | no memory: a new chat starts fresh; only the current conversation is in the context window |

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for four short challenges: rewrite a vague prompt, add few-shot examples, ask for step-by-step reasoning, and catch a hallucination. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

## Try it from code later (optional)

Everything in this lesson works through the chat box. In Part 3 (starting at Lesson 10) you will call a real LLM from Python with a free API key and send prompts like these yourself. Nothing in Lesson 01 requires an API key.
