# Lesson 13 — RAG: chat with your own documents

A model only knows what it learned during pre-training — and when it does not know, it may still sound confident. **Retrieval-augmented generation (RAG)** finds the most relevant pieces of your own documents, puts them in the prompt, and asks the model to answer from them with **citations** (naming the note that supports each claim). In this lesson you'll build a mini RAG pipeline over a small set of notes: **chunk** them, embed them, **retrieve** the best matches, and (with the free key) get a **grounded** answer.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/13-rag/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/13-rag/exercises.ipynb)

> **The one idea:** RAG retrieves the most relevant chunks of your documents and gives them to the model as context, so the answer is grounded in those documents.

## What you'll do

- **Chunk** a small set of bundled notes (one chunk per paragraph).
- Turn every chunk into a vector (bag-of-words counts — no key needed) and compare vectors with cosine similarity.
- **Retrieve** the top chunks for a question and see which note matches.
- With the free API key: get a **grounded** answer (based on the notes) with **citations** (naming the note used), and compare retrieval with API **embeddings**.

**This lesson calls a free LLM API** (Google AI Studio / Gemini). You need a free key: see **Free API key** in the repository README, or run the notebook's setup cell — it prints friendly instructions when the key is missing. No API key is needed to follow the key-free parts.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — the helper uses only the Python standard library, and numpy is preinstalled.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/13-rag/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 13's retrieval works without a key, but its grounded-answer cell calls the live API, so run it in Google Colab or local Python — not in JupyterLite.

## You should see

Without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
Loaded 6 note chunks.
Question: When does the garden open on weekends?
Best matching note: chunk 1
No API key set yet — here is the note that best matches instead of a generated answer:
The garden is open every day from 8 am to sunset. On weekends the gates open at 9 am. In winter the garden closes at 5 pm.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
No API key set yet — skipping the embedding-based retrieval comparison.
Top 2 chunks for: When does the garden open on weekends?
  chunk 1 (score 0.653): The garden is open every day from 8 am to sunset. On weekend...
  chunk 6 (score 0.533): The garden coordinator is Maria Lopez. Email the coordinator...
✅ Success! Your retriever finds the right notes.
```

With a key set, the setup line reads `Free API key found: True`, and you also see the grounded answer (with `[1]`-style citations) and an embedding-based top chunk in place of the skip messages.

## What just happened

You built a **RAG** pipeline: **chunking** the notes, turning each chunk into a vector, and using **cosine similarity** for **vector search**. For "When does the garden open on weekends?" the **retrieval** step found chunk 1 (the opening-hours note). With a key, those chunks go into the prompt and the model answers from them with **citations** — that is **grounding**: the answer is based on sources you provided.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as embedding, cosine similarity, context window, and hallucination) keep the meanings they had there.

- **retrieval-augmented generation (RAG)** — finding the most relevant pieces of your documents and putting them in the prompt so the model answers from them.
- **chunking** — splitting documents into small pieces (chunks) that can be indexed and retrieved one at a time.
- **vector search** — finding the chunks whose vectors are most similar to the question's vector.
- **retrieval** — the step that picks the best-matching chunks for a question.
- **grounding** — basing a model's answer on sources you provide (the retrieved notes) instead of only what it remembers.
- **citation** — naming the source (here, a numbered note) that supports part of an answer.

## Theory in plain words

### Why give the model your documents?

A model only knows what was in its pre-training data (up to its **knowledge cutoff**), and it cannot see your private notes. Worse, when it does not know something it may still write something plausible — a **hallucination** (Lesson 01). **Retrieval-augmented generation (RAG)** fixes this: for every question, find the most relevant pieces of *your* documents, put them in the prompt, and ask the model to answer from them — with **citations**.

### The RAG pipeline, step by step

1. **Chunking:** split the documents into small pieces (**chunks**). Here, one chunk per paragraph.
2. **Embed the chunks:** turn each chunk into a vector. Our toy uses a simple bag-of-words vector (how often each word appears); real systems use learned **embeddings** (Lesson 09), which is why the notebook also compares API embeddings when a key is set.
3. **Embed the question** the same way.
4. **Vector search:** compare the question vector with every chunk vector using **cosine similarity** and keep the top k.
5. **Retrieval:** the best-matching chunks are the evidence.
6. **Grounded answer:** put those chunks in the prompt and ask the model to answer only from them, citing each note like `[1]`. That is **grounding**.

### Why does it work — and what are its limits?

The retrieved chunks sit inside the **context window**, so the model's next-token prediction is conditioned on the real text instead of on whatever it half-remembers. The answer is grounded and can be checked.

But RAG is only as good as the retrieval:
- If the right chunk is not retrieved, the model cannot use it.
- If the question cannot be answered by the notes, retrieval still returns *something* — the model should say "I don't know", not invent.
- Too many chunks fill the context window and bury the useful one.
- The model can still misread the context.

### Real vs Toy

| | This toy (Lesson 13) | Real RAG systems |
|---|---|---|
| Vectors | bag-of-words counts (key-free) | learned embeddings (API or local model) |
| Storage | a Python list of 6 vectors | a vector database with millions of chunks |
| Retrieval | cosine similarity, top 2 | hybrid search (keywords + vectors + ranking) |
| Grounding | prompt + numbered citations | prompt + citations + checks |

The steps are the same at every scale: chunk → embed → compare → retrieve → ground → cite.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: change top-k, ask a question the notes cannot answer, and add a new note to the corpus. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
