# Lesson 09 — Embeddings: meaning as numbers

An **embedding** is a list of numbers (a **vector**) that stands for the meaning of a word — words used in similar contexts end up close together. In this lesson you'll build word embeddings from a short story by counting which words appear near each other (**co-occurrence**) and shrinking the table with **SVD** (singular value decomposition), then measure closeness with **cosine similarity** (how alike two vectors are). You'll also meet the other neural-network families — **RNN/LSTM** (networks with a memory for sequences), autoencoders (compress and reconstruct), **GANs** (a generator–discriminator contest), and **diffusion** (denoising step by step) — in plain words.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/09-embeddings/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/09-embeddings/exercises.ipynb)

> **The one idea:** an embedding turns a word into a vector of numbers so that words with similar meanings are close together.

## What you'll do

- Build a **co-occurrence** table from a short story: which words appear near which words.
- Shrink the table to 5 numbers per word with **SVD** — that is your embedding.
- Measure how close two words are with **cosine similarity** and look up the nearest neighbors of `cat`, `ocean`, and `king`.
- Meet the other neural-network families: **RNN/LSTM**, autoencoders, **GANs**, and **diffusion**.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — numpy is already preinstalled in Colab.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/09-embeddings/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 09 uses only numpy and a bundled story, so it is also compatible with the no-account JupyterLite browser environment (numpy is available in Pyodide). A hosted JupyterLite site is planned for a later change.

## You should see

After running every cell, the notebook prints:

```text
Words in the story: 272 | Different words (vocabulary): 81
Co-occurrence table shape: (81, 81)
Embedding shape: (81, 5)
cat   -> up (0.999), kitten (0.996), mat (0.994), chases (0.989), beside (0.986)
ocean -> waves (0.989), river (0.983), down (0.982), roll (0.982), deep (0.980)
king  -> belong (0.994), queen (0.994), crown (0.993), past (0.992), in (0.990)
similarity(cat, kitten) = 0.996
similarity(cat, ocean) = 0.868
similarity(ocean, river) = 0.983
similarity(king, queen) = 0.994
Looking for words similar to 'cat' using 5 dimensions:
  up       0.999
  kitten   0.996
  mat      0.994
  chases   0.989
  beside   0.986
✅ Success! Your embeddings put similar words together.
```

- `cat`'s nearest neighbors include **kitten** and **mat**; `ocean`'s include **waves** and **river**; `king`'s include **queen** and **crown**.
- `similarity(cat, kitten) = 0.996` but `similarity(cat, ocean) = 0.868`.
- (A few function words like `up` slip into the neighbor lists — they appear in the same contexts too!)
- The Tweak cell prints its own result until you change `DIMENSIONS` or `WORD`.

## What just happened

You turned a 272-word story into **embeddings**: one vector of 5 numbers per word. Words that appeared near each other in the story ended up pointing in similar directions. `cat` and `kitten` have a cosine similarity of 0.996 — almost the same arrow — while `cat` and `ocean` are only 0.868 apart.

Nobody told the program what a cat is. It only counted **co-occurrences** and compressed the table with SVD. That is the whole trick behind embeddings — and real systems learn the same kind of vectors as parameters inside neural networks.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as neural network, model, parameters (weights), probability, and pattern) keep the meanings they had there.

- **embedding** — a list of numbers (a vector) that represents the meaning of a word or item, so that similar items have similar vectors.
- **vector** — an ordered list of numbers; an arrow in space with one number per dimension.
- **cosine similarity** — a measure of how similar two vectors are: the cosine of the angle between them, from 1 (same direction) to −1 (opposite).
- **dimension** — one number's slot in a vector; an embedding with 5 dimensions is a list of 5 numbers.
- **dimensionality reduction (SVD)** — shrinking a big table of numbers to a few important dimensions while keeping its main patterns (SVD is the standard method).
- **co-occurrence** — two words appearing near each other in the text; counting it is how our embeddings learn who belongs with whom.
- **recurrent neural network (RNN)** — a neural network that keeps a memory of previous inputs, which makes it good for sequences like text.
- **long short-term memory (LSTM)** — a kind of RNN with gates that decide what to remember and what to forget.
- **autoencoder** — a network that compresses its input to a small code and reconstructs it, learning useful features along the way.
- **generative adversarial network (GAN)** — two networks trained against each other: a generator makes fakes and a discriminator tries to spot them.
- **diffusion** — a generative method that learns to create data by removing noise step by step (used by many image generators).

## Theory in plain words

### Meaning as numbers

An **embedding** is a **vector** — an ordered list of numbers — that stands for the meaning of a word. The magic is that we choose the numbers so that words used in similar contexts get similar vectors. "You shall know a word by the company it keeps": words that appear next to similar words end up close together in the embedding space.

### How did we build the vectors?

1. **Count co-occurrence:** for every word, count which words appear within a few words of it (we used a window of 3). That gives a big table: 81 words × 81 words.
2. **Shrink it with SVD:** most of that table is noise or repetition. **SVD** (singular value decomposition) — a **dimensionality reduction** method — finds the few directions that capture most of the pattern and keeps only those. Here we kept **5 dimensions**: each word becomes a list of 5 numbers.

Think of it as summarizing an 81-column spreadsheet into 5 columns that keep the main themes (pets, water, royalty, baking) apart.

### How do we measure similarity? Cosine similarity

Picture each word's vector as an arrow starting at zero. **Cosine similarity** measures the angle between two arrows: if they point the same way it is close to **1**, if they are unrelated it is near **0**, opposite directions give **−1**. The arithmetic is simple: multiply the two vectors number by number, add up, and divide by their lengths — how much the two vectors point the same way.

Check the Run output: `cat` and `kitten` share 0.996 (almost the same arrow), `cat` and `ocean` only 0.868, and `ocean` and `river` 0.983.

### How do real systems get embeddings?

Counting co-occurrence is a classic method, but real systems learn embeddings **as parameters** inside neural networks — trained with gradient descent (Lesson 06) on the task of predicting nearby words (or the next token). Words that get used in similar ways get pushed to similar vectors. Real embedding vectors have hundreds or thousands of dimensions and are trained on huge amounts of text. (The token embeddings inside the LLMs of Part 3 are exactly this idea at massive scale.)

### The other neural-network families, in plain words

- **Recurrent neural network (RNN):** reads a sequence one item at a time and keeps a running memory of what it has seen — good for text and time series. **LSTM** is an RNN with gates that decide what to remember and what to forget.
- **Autoencoder:** learns to compress its input into a small code and then reconstruct it; the code ends up a useful compact representation.
- **Generative adversarial network (GAN):** two networks compete — a *generator* makes fakes and a *discriminator* tries to spot them; they get better together until the fakes look real.
- **Diffusion:** adds noise to an image step by step, then learns to remove it step by step; to generate, it starts from pure noise and denoises. Many modern image generators use diffusion.

### Real vs Toy

| | This toy (Lesson 09) | Real embeddings |
|---|---|---|
| Text | one 272-word story | billions of words |
| Vocabulary | 81 words | tens of thousands to millions of tokens |
| Vector size | 5 numbers | hundreds to thousands of numbers |
| Method | counting + SVD | learned by gradient descent inside neural networks |
| Used for | showing the idea | search, recommendations, translation, LLM tokens |

Same idea, different scale: turn meaning into vectors so that similar things are close together.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: change the number of dimensions, look up other words, and find the odd one out. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

That completes Part 2 — you now know how neural networks learn and the main families of deep learning. Next, Part 3 puts a real language model to work from code.
