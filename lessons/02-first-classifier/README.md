# Lesson 02 — A machine that learns from examples

**Machine learning** is a way of building AI where the computer learns patterns from examples instead of being given every rule by hand. In this lesson you'll train your first **classifier** — a model that predicts which category an example belongs to — on measurements of iris flowers, and watch it get flowers it has never seen right.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/02-first-classifier/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/02-first-classifier/exercises.ipynb)

> **The one idea:** a classifier doesn't follow rules a human wrote — it learns the rule from labeled examples, then uses it to predict new examples.

## What you'll do

- Load a real **dataset** (a collection of examples) of 150 iris flowers, each with four **features** (measurements) and a **label** (its species).
- Split the examples into a **training set** (what the model learns from) and a **test set** (examples kept aside to check it).
- Train a **k-nearest-neighbors** classifier — the simplest way to predict from examples — and measure its **accuracy** (the fraction of predictions that are correct).
- Meet the other main classical machine-learning models in plain words.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — numpy, scikit-learn, and matplotlib are already preinstalled in Colab.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/02-first-classifier/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 02 uses only numpy and scikit-learn's bundled iris data, so it is also compatible with the no-account JupyterLite browser environment (numpy and scikit-learn are available in Pyodide). A hosted JupyterLite site is planned for a later change.

## You should see

After running every cell, the notebook prints:

```text
Dataset: 150 flowers, 4 measurements each
Feature names: ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
Classes: ['setosa', 'versicolor', 'virginica']
Training examples: 105 | Test examples: 45
A held-out flower: [7.3 2.9 6.3 1.8]
The model says: virginica (true answer: virginica)
Test accuracy: 0.9556 (43 of 45 correct)
K=3: test accuracy = 0.9556
✅ Success! Your first classifier works.
```

(The Tweak cell prints the accuracy a second time until you change `K`.)

## What just happened

The model was never told any rules about petals. It was shown 105 labeled flowers and, when asked about a new flower, it looked at the 3 most similar flowers it had seen and let them vote. Because the measurements of the three species barely overlap, that simple vote got 43 of the 45 unseen flowers right.

That is **supervised learning**: learning a rule from examples that include the right answer (the **labels**). The rule lives inside the **model** — and unlike a hand-written rule, nobody had to write it down.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from Lesson 00 (such as model, prediction, pattern, and probability) keep the meanings they had there.

- **supervised learning** — learning a rule from examples that include the right answer (labels), so the model can predict the answer for new examples.
- **unsupervised learning** — finding structure or groups in examples that have no labels.
- **reinforcement learning** — learning by trial and error, where good actions earn rewards and bad actions are penalized.
- **features** — the measurable inputs that describe each example (for an iris flower: sepal length, sepal width, petal length, petal width).
- **labels** — the correct answers in a supervised dataset (for an iris flower: its species).
- **dataset** — the collection of examples (features plus labels) that a model learns from or is tested on.
- **training set** — the part of the dataset the model learns from.
- **test set** — the part of the dataset kept aside to check the model on examples it has never seen.
- **train/test split** — the act of dividing a dataset into a training set and a test set.
- **classifier** — a model that predicts which category (class) an example belongs to.
- **algorithm** — a step-by-step procedure; here, the learning method that turns examples into a model.
- **accuracy** — the fraction of a model's predictions that are correct.
- **k-nearest neighbors (k-NN)** — a classifier that finds the k training examples most similar to a new example and lets them vote on the answer.
- **deep learning** — machine learning that uses layered neural networks to learn patterns; you will build one in Part 2.
- **linear regression** — predicting a number by fitting the best straight line through the data.
- **logistic regression** — predicting one of two classes by turning a score into a probability with an S-shaped curve.
- **decision tree** — a model that asks a series of yes/no questions about the features to reach an answer.
- **random forest** — a collection of decision trees, each grown on a random part of the data, whose votes are combined.
- **naive Bayes** — a classifier that uses probability to pick the most likely class, assuming the features are independent.
- **k-means clustering** — an unsupervised method that groups examples into k clusters by closeness to cluster centers.
- **support vector machine (SVM)** — a classifier that finds the boundary with the widest gap between the classes.

## Theory in plain words

### From AI to machine learning to deep learning

**Artificial intelligence (AI)** is the broad name for computer programs that do things that normally need human intelligence. **Machine learning** is one way to build AI: instead of a programmer writing every rule, the computer learns the rule from examples. **Deep learning** is machine learning with layered neural networks — you will build one in Part 2. This part of the course is about the classical, non-neural machine-learning models, which are still the right tool for many everyday problems.

### How does a classifier learn from examples?

Think of a table. Each row is one flower: four numbers in the **features** columns (sepal length, sepal width, petal length, petal width), and one answer in the **label** column (the species). Together the rows are the **dataset**.

We split the rows into two groups. The **training set** is what the model gets to learn from. The **test set** is locked away until the end, so we can check whether the model works on flowers it has never seen. That split is called the train/test split.

**Supervised learning** means learning from examples that have labels. It is one of three big settings in machine learning:

- **Supervised learning** — learn from examples with the right answers (labels). Our classifier is supervised.
- **Unsupervised learning** — find structure in examples that have no labels at all (for example, grouping similar flowers).
- **Reinforcement learning** — learn by trial and error: actions that lead to rewards get stronger, bad ones get weaker.

### The simplest learner: k-nearest neighbors

k-nearest neighbors (k-NN) keeps the whole training set as its memory. To predict a new flower it:

1. Measures how far the new flower is from every training flower (in feature space: a small distance means similar measurements).
2. Finds the k closest training flowers.
3. Lets those k flowers vote — the species with the most votes wins.

That is the entire algorithm. With k = 3, three neighbors vote. With k = 1, the single closest flower decides — and the model scores 100% on its own training set, because every training flower is its own closest neighbor. With a very large k, the vote gets so blurry that the model becomes too simple to be useful.

### The classical model families, in plain words

You don't need to use every model, but you should recognize them. Each one is a different way to learn a rule from examples:

- **Linear regression** — predict a number by fitting the best straight line through the data (like drawing a line through scattered points on a graph).
- **Logistic regression** — predict one of two classes by turning a score into a **probability** with an S-shaped curve; if the probability is over 0.5, pick that class.
- **Decision tree** — ask a series of yes/no questions about the features ("is petal length ≤ 2.45 cm?"); each answer leads to the next question until a leaf gives the prediction.
- **Random forest** — grow many decision trees, each on a different random sample of the data and features, and let them vote; usually steadier than one tree.
- **Naive Bayes** — use probability arithmetic to pick the most likely class, pretending the features are independent ("naive"); fast and surprisingly good for text.
- **k-means clustering** — an **unsupervised** method: pick k group centers, assign each example to its nearest center, move each center to the average of its examples, and repeat.
- **Support vector machine (SVM)** — find the boundary between classes that leaves the widest empty gap (the "street") on both sides.

### Real vs Toy

| | A hand-written rule (the "toy" idea) | A learned classifier |
|---|---|---|
| Where the rule comes from | a person writes it: "if petal length ≤ 2.45 cm → setosa" | learned from labeled examples |
| Effort to change it | rewrite the rule by hand | give new examples and train again |
| Does it know its own mistakes? | no | we measure **accuracy** on a test set |

Real machine-learning practice adds more: larger and messier datasets, checking that the data represents the real world, scaling the features, tuning the model, and always testing on examples the model never saw during training.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: try different numbers of neighbors, predict a made-up flower, and swap in a different model family. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

In Lesson 03 you'll see what happens when a model learns its training examples *too* well.
