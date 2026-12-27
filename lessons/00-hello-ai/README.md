# Lesson 00 — Hello, AI

**AI (artificial intelligence)** is the broad name for computer programs that do things that normally need human intelligence. In this lesson you'll build a tiny **model** — what an AI has learned from examples — in the form of a **language model**: a program that guesses the next word from **patterns** it has seen (a pattern is something that repeats in a regular way in examples). All you need is plain Python.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/00-hello-ai/lesson.ipynb)
[![Open in Colab — Exercises](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/00-hello-ai/exercises.ipynb)

> **The one idea:** an AI learns patterns from examples and uses them to guess what comes next — and a language model is a next-word predictor at massive scale.

## What you'll do

- Run a tiny language model that learned from one short story — no installs, no accounts, no keys, no GPU.
- Watch it guess the next word in two ways: always taking the most likely word, then with a pinch of randomness.
- Tweak the starting word and see how the output changes.
- Learn the name for everything you just did, how it works, and what real systems do differently.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above (or open `lesson.ipynb` from wherever this repo is hosted).
2. In Colab, choose **Runtime → Run all**. That's it — no installs, no config.
3. Read the text cells as you go; they explain what each code cell just did.

> While this repository is not yet published to GitHub, the Colab badge will not resolve. Until then, download `lesson.ipynb` and open it in Colab via **File → Upload notebook**.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/00-hello-ai/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

A hosted JupyterLite site is planned for a later change. Lesson 00 is already compatible: it uses only the Python standard library and needs no network, keys, or accounts.

## You should see

After running every cell, the notebook prints:

```text
The story has 103 words.
Words the AI knows: 44
Always most likely: the robot likes the robot likes the robot likes the robot likes the robot likes the robot likes the robot
A little adventurous: the robot wakes up in a light the robot wakes up in a quiet town the shop the robot looks
✅ Success! Your tiny language model works.
```

(The Tweak cell prints the two sentences a second time until you change its starting word.)

The first sentence is repetitive — it is stuck in a loop. That is exactly what we want you to notice. The second one wanders a little more, like real text.

## What just happened

You built a tiny **language model**. It read one short story, wrote down which word followed which, and then guessed its way forward — one word at a time.

No advanced math, no special hardware: just counting and choosing. Yet the core loop is the same one behind every modern chat AI: **learn patterns from examples, then guess what comes next.**

The "always pick the most likely word" version got stuck repeating `the robot likes the robot likes…`. Adding a little randomness broke the loop and let the sentence wander. Below you'll learn the name for all of this, how it works, and what real language models do differently.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md).

- **artificial intelligence (AI)** — a broad name for computer programs that do things that normally need human intelligence, such as recognizing an image, translating text, or writing a reply.
- **machine learning** — a way of building AI where the computer learns patterns from examples instead of being given every rule by hand.
- **model** — what an AI has learned from its examples; you give it something (like a starting word) and it gives back a guess.
- **data (training text)** — the examples an AI learns from; in this lesson, the short story our predictor reads.
- **pattern** — something that repeats in a regular way in the examples, such as which word often follows another word.
- **prediction** — a guess about what comes next, made from the patterns a model has learned.
- **probability** — how likely something is, written as a number from 0 (impossible) to 1 (certain) or as a percentage; here it is estimated simply by counting.
- **language model** — a model that predicts the next word (or piece of a word) of a piece of text.
- **next-word prediction** — the task of guessing which word comes next after the words you already have.
- **token** — a small chunk of text (a whole word, part of a word, or a punctuation mark) that a real language model reads and predicts; this toy handles whole words, while real models use tokens.
- **random seed** — a starting number that makes a random-looking choice repeatable: the same seed always produces the same sequence of choices.
- **greedy choice** — always picking the single most likely option; in this lesson, always picking the word that followed most often.
- **LLM (large language model)** — a very large language model that has learned from huge amounts of text, like the AI chat assistants you may have used.
- **parameters (weights)** — the numbers inside a real model that get adjusted during learning; our toy stores counts instead of parameters.

## Theory in plain words

### How does it guess the next word?

When the AI sees a word, it looks at every time that word appeared in the story and notes which word came right after it. Then it turns those counts into a **probability** — how likely something is, from 0 (impossible) to 1 (certain), or as a percentage.

Here is the counting for the word `the` in our story:

- `the` appears **19** times.
- After `the`, the word `robot` came **6** times, `light` **3** times, `shop` **3** times, and so on.
- So our AI estimates:
  - chance that `robot` comes next after `the` = 6 ÷ 19 ≈ 0.32 (about 32%);
  - chance that `light` comes next = 3 ÷ 19 ≈ 0.16 (about 16%);
  - chance that `page` comes next = 1 ÷ 19 ≈ 0.05 (about 5%).
- `robot` is the most likely next word after `the`, so the greedy version picks it.

In plain words: **the chance that a word comes next is the number of times it followed, divided by the number of times the previous word appeared.** That division is the whole "learning" step. No magic — just counting.

### Why does the most-likely version get stuck in a loop?

Always taking the single most likely word is called a **greedy choice**. In our story:

- after `the`, the most likely word is `robot` (6 of 19);
- after `robot`, seven different verbs each appear once — a tie — and our code breaks ties alphabetically, so it picks `likes`;
- after `likes`, the only word that ever followed is `the`.

So the path is `the → robot → likes → the → robot → likes → …` forever. A loop is what happens when the most likely choice always leads back to where you started.

### Why does a little randomness help?

Instead of always taking the most likely word, the adventurous version picks at random from the words that actually followed — all 6 times `the` was followed by `robot`, all 3 times it was followed by `light`, and so on. More common followers come up more often, so the choice still leans sensible, but a less obvious word can win. That lets the sentence leave the loop and sound more varied.

The **random seed** (42 in our code) makes these random-looking picks repeatable: the same seed always produces the same sentence, every time you run it.

### Why does more text help?

In our 103-word story, `robot` is followed by seven different verbs, one time each. So the AI has almost no idea which verb is more likely — each one gets 1 ÷ 7 ≈ 0.14 (about 14%). Feed it a library instead of a paragraph and those counts become reliable: common patterns are confirmed thousands of times, and there are examples for almost every word. More examples → better counts → better guesses.

### Real vs Toy

| | This toy (Lesson 00) | A real LLM |
|---|---|---|
| Unit of text | whole words | **tokens** (words or pieces of words) |
| Memory | looks 1 word back | looks back thousands of tokens (this is called the *context window*) |
| What it learned | a table of counts | billions of **parameters (weights)**, adjusted during learning |
| Learning examples | one 103-word story | huge amounts of text: books, websites, code |
| Output | words taken from the story | anything, generated one token at a time |

The direction is the same at every scale: **learn how text tends to continue, then predict what comes next.** Real models just learn smoother, more general patterns from vastly more text.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges (feed it your own text, change how adventurous it is, break it on purpose). Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

## Try it with a real AI (optional)

Real LLMs do the same next-token guess at massive scale — this lesson's idea, grown up. Optional: open any chat AI you already use, give it the first few words of a sentence, and see how it continues. You will call a real LLM from code yourself in Part 3, with a free key. Nothing in this lesson requires an API key or an account.
