# Lesson 18 — Capstone: build and share

This is the capstone: wire together what you learned into one small app — **chat with your own notes**. Your notes are chunked and searched, the best matching chunks go into the prompt, the model answers with **citations** (and says "I don't know" when the notes do not contain the answer), and a simple **user interface** (the part people see and use) wraps it all.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/18-capstone/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/18-capstone/exercises.ipynb)

> **The one idea:** an application combines prompting, retrieval, citations, and verification — and a prototype differs from production.

## What you'll do

- Load notes (the bundled sample notes, or paste your own) and **chunk** them.
- Build the key-free retriever: bag-of-words vectors + cosine similarity.
- With the free API key: get **grounded answers with citations** — or see the best-matching note without a key.
- Wrap it in a Gradio **user interface** (one documented install line in Colab) and optionally share a temporary link.
- Learn **application** (a program people can use for a task), **UI** (the part people see and use), **prototype** (a first working version), **deployment** (putting it where people can use it), and the **responsible AI checklist** — and compare a prototype with production.

**This lesson calls a free LLM API** (Google AI Studio / Gemini). You need a free key: see **Free API key** in the repository README, or run the notebook's setup cell — it prints friendly instructions when the key is missing. No API key is needed to follow the key-free parts.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed for the retrieval and API parts. For the optional UI: the notebook's UI cell prints a single bootstrap line — `%pip install -q gradio` — to install Gradio in Colab, then run the cell again.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt gradio   # only for the optional UI
jupyter lab
```

Then open `lessons/18-capstone/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 18's grounded answers need the LLM API and the UI needs Gradio, so it runs in Google Colab or local Python — not in JupyterLite.

### The UI (optional)

Gradio draws a text box and an answer box around `answer_question`. In Colab run `%pip install -q gradio` once (a single documented bootstrap line), then run the UI cell again. Locally: `pip install gradio`. Without Gradio, the cell prints those instructions and the rest of the notebook still works — and the UI cell never blocks the notebook (it uses `prevent_thread_lock=True`); a public share link is optional (`SHARE = True`, temporary).

## You should see

Without Gradio and without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
Indexed 5 note chunks.
Question: When does the chess club meet?
Retrieved chunks: [3, 5]
No API key set yet — showing the best matching note instead:
The autumn program starts on September 15. Yoga classes are on Tuesday and Thursday evenings at 6 pm. The chess club meets on Saturday mornings at 10 am. The children's art class is on Wednesday afternoons at 4 pm.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
Gradio is not installed yet — that's fine: the app logic above still works.
To open the UI: in Colab run  %pip install -q gradio  then run this cell again;
locally run  pip install gradio  then run this cell again.
Top 2 chunks for: When does the chess club meet?
  chunk 3 (score 0.367): The autumn program starts on September 15. Yoga classes are ...
  chunk 5 (score 0.245): The small library has a book swap on the first Friday of eve...
✅ Success! Your capstone app is running.
```

With a key set, the setup line reads `Free API key found: True` and a grounded `Answer:` with `[1]`-style citations appears; with Gradio installed, the UI runs in place of the install instructions.

## What just happened

You built **chat with your own notes**: notes → chunks → local retrieval (bag-of-words + cosine similarity) → best chunks in the prompt → grounded answer with **citations**. The app answers "When does the chess club meet?" from **chunk 3** (the autumn program), and it is told to say "I don't know" when the notes cannot answer. Gradio wraps the whole thing in a **user interface** — a **prototype** (a first working version) you could show to someone today.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as retrieval-augmented generation (RAG), citation, grounding, chunking, and verification) keep the meanings they had there.

- **application** — a program people can use to do a task; here, a small app that answers questions from your notes.
- **user interface (UI)** — the part of a program people see and interact with (buttons, text boxes, windows).
- **prototype** — a first working version of an application, made to prove the idea before building the full product.
- **deployment** — putting an application somewhere people (or you) can actually use it, with the resources and setup it needs.
- **responsible AI checklist** — a short list of questions to ask before sharing an AI app: does it cite its sources? can it say "I don't know"? does it avoid collecting personal data? has someone tested it? is its cost known?

## Theory in plain words

### How the pieces fit together

Your capstone app is built from the lessons you have finished:

1. **Prompting** (Lessons 01, 11): a clear task, the notes as context, and a format ("cite the notes like [1]").
2. **Retrieval / RAG** (Lesson 13): chunk the notes, vector search with cosine similarity, put the best chunks in the prompt.
3. **Citations and grounding** (Lessons 13, 16): the answer must name the note it used, and say "I do not know" when the notes do not contain the answer.
4. **Verification** (Lesson 16): keep a few test questions and check the answers again after any change.
5. **Guardrails and responsible AI** (Lesson 17): no personal data in the notes you share, a limit on what goes into the prompt, and a checklist before sharing.
6. **A user interface** (this lesson): Gradio wraps `answer_question` in a text box and a button, in about ten lines.

### Prototype versus production

What you built is a **prototype**: small, runs inside a notebook, good enough to prove the idea. Turning it into a product means **deployment** and much more:

- **security** — who can use it, and how are they identified?
- **evaluation (evals)** — a fixed test set run on every change, not just one demo question.
- **monitoring** — logging what happens, watching for failures and abuse.
- **cost control** — the token cost of Lesson 17, tracked and budgeted.
- **privacy and governance** — what data is stored, for how long, and who may see it.
- **maintenance** — models, prompts, and dependencies change; someone has to keep it working.

### The responsible AI checklist

Before you share any AI app, ask:

- Does it cite its sources, and can it say "I do not know"?
- Have I tested it with a few questions whose answers I know?
- Does it avoid collecting or exposing personal data?
- Do I know what it costs to run, and who pays?
- Is it clear to users that they are talking to an AI, and what it can and cannot do?

### Real vs Toy

| | This capstone (Lesson 18) | A production system |
|---|---|---|
| Size | 5 chunks, ~60 lines | thousands of documents and services |
| UI | Gradio in a notebook | a real website or app with accounts |
| Testing | a few demo questions | automated evals on every change |
| Sharing | a notebook or a temporary link | deployment with security, monitoring, budgets |

### You finished the course!

From `Lesson 00`'s counting machine to a grounded, cited, guarded app: you have built every layer yourself, in small examples. The ideas — tokens, predictions, attention, retrieval, grounding, verification — are the same ones behind the biggest systems.



## Now try

Open [`exercises.ipynb`](exercises.ipynb) for the **capstone checklist** (tick every item), and peek at [`solutions.ipynb`](solutions.ipynb) for a complete reference version of the app if you get stuck.
