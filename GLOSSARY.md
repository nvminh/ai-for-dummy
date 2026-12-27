# Glossary

Every term the course defines, in alphabetical order, with a one-sentence plain-English definition and the lesson that introduces it. Terms are added here as lessons are published.

| Term | Plain definition | Introduced in |
|---|---|---|
| artificial intelligence (AI) | a broad name for computer programs that do things that normally need human intelligence, such as recognizing an image, translating text, or writing a reply. | [Lesson 00](lessons/00-hello-ai/README.md) |
| chain-of-thought | asking a chat AI to work through a problem step by step before giving its final answer. | [Lesson 01](lessons/01-chat-ai/README.md) |
| chat AI (AI assistant) | a chat interface to a large language model that replies to your messages in a conversation. | [Lesson 01](lessons/01-chat-ai/README.md) |
| context window | how much text (measured in tokens) a chat AI can consider at once: your prompt, the conversation so far, and its reply all count toward it. | [Lesson 01](lessons/01-chat-ai/README.md) |
| data (training text) | the examples an AI learns from; in Lesson 00, the short story our predictor reads. | [Lesson 00](lessons/00-hello-ai/README.md) |
| few-shot examples | giving a chat AI a few examples of the input and the output you want so it copies the pattern. | [Lesson 01](lessons/01-chat-ai/README.md) |
| greedy choice | always picking the single most likely option; in Lesson 00, always picking the word that followed most often. | [Lesson 00](lessons/00-hello-ai/README.md) |
| hallucination | when a chat AI states something false confidently because it predicted plausible-sounding text rather than checking facts. | [Lesson 01](lessons/01-chat-ai/README.md) |
| instruction tuning | extra training that teaches a model to follow instructions and chat helpfully. | [Lesson 01](lessons/01-chat-ai/README.md) |
| language model | a model that predicts the next word (or piece of a word) of a piece of text. | [Lesson 00](lessons/00-hello-ai/README.md) |
| LLM (large language model) | a very large language model that has learned from huge amounts of text, like the AI chat assistants you may have used. | [Lesson 00](lessons/00-hello-ai/README.md) |
| machine learning | a way of building AI where the computer learns patterns from examples instead of being given every rule by hand. | [Lesson 00](lessons/00-hello-ai/README.md) |
| model | what an AI has learned from its examples; you give it something (like a starting word) and it gives back a guess. | [Lesson 00](lessons/00-hello-ai/README.md) |
| next-word prediction | the task of guessing which word comes next after the words you already have. | [Lesson 00](lessons/00-hello-ai/README.md) |
| parameters (weights) | the numbers inside a real model that get adjusted during learning; our toy stores counts instead of parameters. | [Lesson 00](lessons/00-hello-ai/README.md) |
| pattern | something that repeats in a regular way in the examples, such as which word often follows another word. | [Lesson 00](lessons/00-hello-ai/README.md) |
| prediction | a guess about what comes next, made from the patterns a model has learned. | [Lesson 00](lessons/00-hello-ai/README.md) |
| probability | how likely something is, written as a number from 0 (impossible) to 1 (certain) or as a percentage; in Lesson 00 it is estimated simply by counting. | [Lesson 00](lessons/00-hello-ai/README.md) |
| prompt | the message or instructions you give a chat AI to get its response. | [Lesson 01](lessons/01-chat-ai/README.md) |
| prompt engineering | the skill of writing and refining prompts to get the answer you want. | [Lesson 01](lessons/01-chat-ai/README.md) |
| random seed | a starting number that makes a random-looking choice repeatable: the same seed always produces the same sequence of choices. | [Lesson 00](lessons/00-hello-ai/README.md) |
| temperature | a setting that controls how random a model's next-token choices are: low is predictable, high is creative and varied. | [Lesson 01](lessons/01-chat-ai/README.md) |
| token | a small chunk of text (a whole word, part of a word, or a punctuation mark) that a real language model reads and predicts; Lesson 00's toy handles whole words, while real models use tokens. | [Lesson 00](lessons/00-hello-ai/README.md) |
