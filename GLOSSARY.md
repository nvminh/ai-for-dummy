# Glossary

Every term the course defines, in alphabetical order, with a one-sentence plain-English definition and the lesson that introduces it. Terms are added here as lessons are published.

| Term | Plain definition | Introduced in |
|---|---|---|
| accuracy | the fraction of a model's predictions that are correct. | [Lesson 02](lessons/02-first-classifier/README.md) |
| algorithm | a step-by-step procedure; here, the learning method that turns examples into a model. | [Lesson 02](lessons/02-first-classifier/README.md) |
| artificial intelligence (AI) | a broad name for computer programs that do things that normally need human intelligence, such as recognizing an image, translating text, or writing a reply. | [Lesson 00](lessons/00-hello-ai/README.md) |
| chain-of-thought | asking a chat AI to work through a problem step by step before giving its final answer. | [Lesson 01](lessons/01-chat-ai/README.md) |
| chat AI (AI assistant) | a chat interface to a large language model that replies to your messages in a conversation. | [Lesson 01](lessons/01-chat-ai/README.md) |
| class imbalance | when one class far outnumbers another in the data, so a lazy majority guess can score high accuracy. | [Lesson 04](lessons/04-evaluation/README.md) |
| classification threshold | the probability cutoff above which a model's score is turned into a positive prediction. | [Lesson 04](lessons/04-evaluation/README.md) |
| classifier | a model that predicts which category (class) an example belongs to. | [Lesson 02](lessons/02-first-classifier/README.md) |
| confusion matrix | a table counting a model's correct and mistaken predictions for each class: true and false positives and negatives. | [Lesson 04](lessons/04-evaluation/README.md) |
| context window | how much text (measured in tokens) a chat AI can consider at once: your prompt, the conversation so far, and its reply all count toward it. | [Lesson 01](lessons/01-chat-ai/README.md) |
| data (training text) | the examples an AI learns from; in Lesson 00, the short story our predictor reads. | [Lesson 00](lessons/00-hello-ai/README.md) |
| dataset | the collection of examples (features plus labels) that a model learns from or is tested on. | [Lesson 02](lessons/02-first-classifier/README.md) |
| decision tree | a model that asks a series of yes/no questions about the features to reach an answer. | [Lesson 02](lessons/02-first-classifier/README.md) |
| deep learning | machine learning that uses layered neural networks to learn patterns; you will build one in Part 2. | [Lesson 02](lessons/02-first-classifier/README.md) |
| F1 score | a single number that balances precision and recall (their harmonic mean). | [Lesson 04](lessons/04-evaluation/README.md) |
| false negatives | positive examples that the model wrongly left as negative. | [Lesson 04](lessons/04-evaluation/README.md) |
| false positives | negative examples that the model wrongly flagged as positive. | [Lesson 04](lessons/04-evaluation/README.md) |
| features | the measurable inputs that describe each example (for an iris flower: sepal length, sepal width, petal length, petal width). | [Lesson 02](lessons/02-first-classifier/README.md) |
| few-shot examples | giving a chat AI a few examples of the input and the output you want so it copies the pattern. | [Lesson 01](lessons/01-chat-ai/README.md) |
| generalization | a model's ability to do well on new, unseen examples rather than only on the ones it learned from. | [Lesson 03](lessons/03-overfitting/README.md) |
| greedy choice | always picking the single most likely option; in Lesson 00, always picking the word that followed most often. | [Lesson 00](lessons/00-hello-ai/README.md) |
| hallucination | when a chat AI states something false confidently because it predicted plausible-sounding text rather than checking facts. | [Lesson 01](lessons/01-chat-ai/README.md) |
| instruction tuning | extra training that teaches a model to follow instructions and chat helpfully. | [Lesson 01](lessons/01-chat-ai/README.md) |
| k-means clustering | an unsupervised method that groups examples into k clusters by closeness to cluster centers. | [Lesson 02](lessons/02-first-classifier/README.md) |
| k-nearest neighbors (k-NN) | a classifier that finds the k training examples most similar to a new example and lets them vote on the answer. | [Lesson 02](lessons/02-first-classifier/README.md) |
| labels | the correct answers in a supervised dataset (for an iris flower: its species). | [Lesson 02](lessons/02-first-classifier/README.md) |
| language model | a model that predicts the next word (or piece of a word) of a piece of text. | [Lesson 00](lessons/00-hello-ai/README.md) |
| linear regression | predicting a number by fitting the best straight line through the data. | [Lesson 02](lessons/02-first-classifier/README.md) |
| LLM (large language model) | a very large language model that has learned from huge amounts of text, like the AI chat assistants you may have used. | [Lesson 00](lessons/00-hello-ai/README.md) |
| logistic regression | predicting one of two classes by turning a score into a probability with an S-shaped curve. | [Lesson 02](lessons/02-first-classifier/README.md) |
| machine learning | a way of building AI where the computer learns patterns from examples instead of being given every rule by hand. | [Lesson 00](lessons/00-hello-ai/README.md) |
| majority class | the class that most examples in the dataset belong to. | [Lesson 04](lessons/04-evaluation/README.md) |
| model | what an AI has learned from its examples; you give it something (like a starting word) and it gives back a guess. | [Lesson 00](lessons/00-hello-ai/README.md) |
| model complexity | how flexible a model is: how complicated a rule it can represent (for example, the depth of a decision tree or k in k-nearest neighbors). | [Lesson 03](lessons/03-overfitting/README.md) |
| naive Bayes | a classifier that uses probability to pick the most likely class, assuming the features are independent. | [Lesson 02](lessons/02-first-classifier/README.md) |
| next-word prediction | the task of guessing which word comes next after the words you already have. | [Lesson 00](lessons/00-hello-ai/README.md) |
| overfitting | when a model learns its training examples too well (including their noise) and does worse on new examples. | [Lesson 03](lessons/03-overfitting/README.md) |
| parameters (weights) | the numbers inside a real model that get adjusted during learning; our toy stores counts instead of parameters. | [Lesson 00](lessons/00-hello-ai/README.md) |
| pattern | something that repeats in a regular way in the examples, such as which word often follows another word. | [Lesson 00](lessons/00-hello-ai/README.md) |
| positive class | the class a model is trying to detect (for example, a rare disease or fraud); the other class is the negative class. | [Lesson 04](lessons/04-evaluation/README.md) |
| precision | of all the examples a model flagged as positive, the fraction that truly are positive. | [Lesson 04](lessons/04-evaluation/README.md) |
| prediction | a guess about what comes next, made from the patterns a model has learned. | [Lesson 00](lessons/00-hello-ai/README.md) |
| probability | how likely something is, written as a number from 0 (impossible) to 1 (certain) or as a percentage; in Lesson 00 it is estimated simply by counting. | [Lesson 00](lessons/00-hello-ai/README.md) |
| prompt | the message or instructions you give a chat AI to get its response. | [Lesson 01](lessons/01-chat-ai/README.md) |
| prompt engineering | the skill of writing and refining prompts to get the answer you want. | [Lesson 01](lessons/01-chat-ai/README.md) |
| random forest | a collection of decision trees, each grown on a random part of the data, whose votes are combined. | [Lesson 02](lessons/02-first-classifier/README.md) |
| random seed | a starting number that makes a random-looking choice repeatable: the same seed always produces the same sequence of choices. | [Lesson 00](lessons/00-hello-ai/README.md) |
| recall | of all the examples that truly are positive, the fraction the model found. | [Lesson 04](lessons/04-evaluation/README.md) |
| regularization | techniques that make a model simpler or penalize complexity so it does not memorize the training examples. | [Lesson 03](lessons/03-overfitting/README.md) |
| reinforcement learning | learning by trial and error, where good actions earn rewards and bad actions are penalized. | [Lesson 02](lessons/02-first-classifier/README.md) |
| supervised learning | learning a rule from examples that include the right answer (labels), so the model can predict the answer for new examples. | [Lesson 02](lessons/02-first-classifier/README.md) |
| support vector machine (SVM) | a classifier that finds the boundary with the widest gap between the classes. | [Lesson 02](lessons/02-first-classifier/README.md) |
| temperature | a setting that controls how random a model's next-token choices are: low is predictable, high is creative and varied. | [Lesson 01](lessons/01-chat-ai/README.md) |
| test error | how often a model is wrong on examples it has never seen. | [Lesson 03](lessons/03-overfitting/README.md) |
| test set | the part of the dataset kept aside to check the model on examples it has never seen. | [Lesson 02](lessons/02-first-classifier/README.md) |
| token | a small chunk of text (a whole word, part of a word, or a punctuation mark) that a real language model reads and predicts; Lesson 00's toy handles whole words, while real models use tokens. | [Lesson 00](lessons/00-hello-ai/README.md) |
| train/test split | the act of dividing a dataset into a training set and a test set. | [Lesson 02](lessons/02-first-classifier/README.md) |
| training error | how often a model is wrong on the examples it learned from. | [Lesson 03](lessons/03-overfitting/README.md) |
| training set | the part of the dataset the model learns from. | [Lesson 02](lessons/02-first-classifier/README.md) |
| true negatives | negative examples that the model correctly left as negative. | [Lesson 04](lessons/04-evaluation/README.md) |
| true positives | positive examples that the model correctly flagged as positive. | [Lesson 04](lessons/04-evaluation/README.md) |
| underfitting | when a model is too simple to capture the pattern even in its training examples, so it does poorly on both training and test data. | [Lesson 03](lessons/03-overfitting/README.md) |
| unsupervised learning | finding structure or groups in examples that have no labels. | [Lesson 02](lessons/02-first-classifier/README.md) |
