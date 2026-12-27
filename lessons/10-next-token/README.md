# Lesson 10 — How an LLM predicts the next token

Inside a real language model, text becomes **tokens**, tokens become vectors, and **self-attention** (each token looking at the others and weighing their relevance) lets the model **sample** (pick) the next one. In this lesson you'll see text being turned into tokens — and watch what a real LLM does when you change its **temperature**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/10-next-token/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/10-next-token/exercises.ipynb)

> **The one idea:** an LLM turns text into tokens, understands them through attention layers, and samples the next token one step at a time.

## What you'll do

- Turn a sentence into **tokens** — known pieces stay whole, unknown words are cut into smaller pieces — and into token numbers.
- Walk through the real pipeline: tokens → **token embeddings** (vectors learned for each token) → **positional encoding** (where each token sits in the sequence) → **self-attention** layers in a **transformer** (the network built from attention) → next-token probabilities → **sampling** (picking the next token).
- Compare the same prompt at two temperatures using the free API key (or follow the key-free path).
- Meet **pre-training** (the first huge training stage on text) and **alignment** (RLHF/DPO — extra training that makes a model follow instructions and be helpful), and see how all of it grows out of Lesson 00's toy predictor.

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

Then open `lessons/10-next-token/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 10 calls a live LLM API with your free key, so it runs in Google Colab or local Python — not in JupyterLite.

## You should see

Without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
Text: The cat sat on the mat. Unbelievable!
Tokens: 11 ['the', 'cat', 'sat', 'on', 'the', 'mat', '.', 'un', 'believ', 'able', '!']
Token ids: [8, 4, 7, 6, 8, 5, 1, 9, 3, 2, 0]
No API key set yet — skipping the live temperature comparison.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
No API key set yet — skipping this API call.
✅ Success! You can see how text becomes tokens.
```

With a key set, the setup cell prints `Free API key found: True` and you also see two replies to the same prompt (`temperature 0.0 -> ...` and `temperature 1.0 -> ...`) plus a reply in the Tweak cell. Without a key, those API lines are replaced by the friendly message shown above.

## What just happened

You turned text into **tokens**: `Unbelievable!` became `un`, `believ`, `able`, `!` — a rare word cut into known pieces, and punctuation counted as tokens. Each token maps to an ID, which maps to a learned vector, which goes through **self-attention** layers where every token weighs every other token. The model then produces scores for the next token and **samples** one.

With a key, you saw two replies to the exact same prompt at different temperatures: low temperature stays close to the most likely tokens, high temperature explores. That is the whole "predict the next token" loop of Lesson 00 — with tokens, attention, and billions of parameters.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as token, language model, context window, instruction tuning, parameters (weights), and probability) keep the meanings they had there.

- **tokenization** — splitting text into tokens (known words or word pieces) before a model reads it.
- **token embedding** — the vector of numbers a model learns for each token; tokens used in similar ways get similar vectors.
- **positional encoding** — information added to each token's vector so the model knows where in the sequence the token sits.
- **self-attention** — the mechanism where each token looks at the other tokens in the context and weighs how relevant each one is to it.
- **transformer** — the neural-network architecture built from self-attention layers that powers modern language models.
- **pre-training** — the first training stage of a language model: predicting the next token over huge amounts of text.
- **sampling** — choosing the next token from the model's probability scores; temperature, top-k, and top-p control how adventurous the choice is.
- **alignment (RLHF/DPO)** — extra training after pre-training that teaches a model to follow instructions and be helpful: RLHF uses human feedback as a reward, while DPO learns from pairs of preferred and rejected answers.

## Theory in plain words

### From Lesson 00's toy to a real LLM

Lesson 00 predicted the next **word** using a table of counts from one short story. A real LLM predicts the next **token** using billions of **parameters** learned from trillions of tokens of text. Here is the real pipeline, step by step.

### Step 1 — Text becomes tokens (tokenization)

A real model does not read letters or whole words. It reads **tokens**: common words stay whole, rare or long words are cut into pieces, and punctuation marks are tokens too. "Unbelievable!" might become `un`, `believ`, `able`, `!` — four tokens. Each token in a model's vocabulary has an ID number, so the model actually receives a list of numbers.

### Step 2 — Tokens become vectors (token embeddings)

Every token ID is looked up in an embedding table: a list of numbers (a **token embedding**) that the model has learned for that token. Tokens used in similar ways get similar vectors (this is Lesson 09's idea, now learned inside the network). Because attention alone sees a *bag* of tokens, a **positional encoding** is added: a bit of information that tells each token where it sits in the sequence.

### Step 3 — Attention: tokens look at each other (self-attention)

The heart of a **transformer** is **self-attention**. Each token asks a question of all the others: *which tokens should I pay attention to right now?* In the original design each token produces three vectors — a query (what am I looking for?), a key (what do I offer to others?), and a value (my content). The query of one token is compared with the keys of all the others; the scores say how relevant each token is, and the model mixes the values according to those scores. A stack of these layers lets every token gather context from the whole sentence.

### Step 4 — Scores become probabilities, then we sample

After the attention layers, the model produces one score for every token in its vocabulary — billions of scores narrowed to the vocab size — and **softmax** turns them into probabilities. How the next token is chosen from those probabilities is called **sampling**:

- **greedy** — always take the most likely token (predictable);
- **temperature** — flatten or sharpen the probabilities before picking: low = predictable, high = creative;
- **top-k / top-p** — only consider the k most likely tokens, or the smallest set whose probabilities add up to p.

Then the chosen token is added to the text, and the whole pipeline runs again for the next token.

### Pre-training and alignment

**Pre-training** is the huge first stage: predict the next token over a very large amount of text, adjusting billions of parameters with gradient descent (Lesson 06). That teaches grammar, facts, reasoning — and also how to imitate anything in the data. **Instruction tuning** (Lesson 01) and **alignment** — RLHF, where human raters reward good answers, or DPO, which learns from preferred/rejected answer pairs — shape the model into a helpful assistant.

### Real vs Toy

| | Lesson 00 toy | A real transformer LLM |
|---|---|---|
| Unit | whole words | **tokens** (words or word pieces) |
| Memory | looks 1 word back | the whole conversation within its **context window** |
| How it learned | a table of counts from 103 words | **pre-training** on huge text, then **alignment** |
| Choosing the next token | always most likely, or fixed-seed random | **sampling**: temperature, top-k, top-p |
| Size | 44 rows of counts | billions of parameters |

Same core loop — *look at the text, predict the next piece, repeat* — at an enormous scale.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: tokenize your own sentence, compare temperatures, and count tokens for two texts. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
