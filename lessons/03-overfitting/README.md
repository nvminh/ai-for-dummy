# Lesson 03 — Overfitting: passing the test, failing real life

**Overfitting** is when a model learns its training examples too well — including their noise — and does worse on examples it has never seen. In this lesson you'll grow a decision tree deeper and deeper, watch it reach 100% accuracy on the examples it learned from, and see its accuracy on unseen flowers go *down*.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/03-overfitting/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/03-overfitting/exercises.ipynb)

> **The one idea:** good training accuracy is not the goal — a model is useful only if it generalizes, and complexity is the dial that tips it from underfitting to overfitting.

## What you'll do

- Grow **decision trees** of increasing **model complexity** (how complicated a rule the tree is allowed to learn) on the same iris dataset from Lesson 02.
- Compare **training error** (how often the model is wrong on the examples it learned from) with **test error** (how often it is wrong on unseen examples).
- Find the depth where the tree fits its training examples perfectly — and test accuracy falls instead of rising.
- Learn the names: overfitting, underfitting, model complexity, training error, test error, generalization, and regularization.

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

Then open `lessons/03-overfitting/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 03 uses only numpy and scikit-learn's bundled iris data, so it is also compatible with the no-account JupyterLite browser environment (numpy and scikit-learn are available in Pyodide). A hosted JupyterLite site is planned for a later change.

## You should see

After running every cell, the notebook prints:

```text
Training examples: 105 | Test examples: 45
max_depth  train acc   test acc
        1      0.667      0.667
        2      0.971      0.889
        3      0.981      0.978
        5      1.000      0.933
       10      1.000      0.933
     None      1.000      0.933
max_depth: 3
train accuracy: 0.981
test accuracy:  0.978
✅ Success! You can see overfitting at work.
```

(The Tweak cell prints its own result until you change `MAX_DEPTH`.)

Read the table: at depth 1 the tree is too simple; by depth 5 it has memorized the training flowers (train acc 1.000) while test accuracy is lower than at depth 3.

## What just happened

At `max_depth=3` the tree got 97.8% of unseen flowers right. Let it grow to depth 5 and it learned every training flower perfectly (100%) — but on unseen flowers it got *worse* (93.3%). The extra depth let it carve out tiny boxes for individual training flowers, so it started memorizing instead of learning the pattern.

A tree at depth 1 has the opposite problem: too simple to fit even the training flowers (**underfitting**). The sweet spot is the complexity that **generalizes** best — meaning it does best on new, unseen examples — which is why we always judge a model on examples it has never seen.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from Lessons 00 and 02 (such as model, accuracy, decision tree, training set, and test set) keep the meanings they had there.

- **overfitting** — when a model learns its training examples too well (including their noise) and does worse on new examples.
- **underfitting** — when a model is too simple to capture the pattern even in its training examples, so it does poorly on both training and test data.
- **model complexity** — how flexible a model is: how complicated a rule it can represent (for example, the depth of a decision tree or k in k-nearest neighbors).
- **training error** — how often a model is wrong on the examples it learned from.
- **test error** — how often a model is wrong on examples it has never seen.
- **generalization** — a model's ability to do well on new, unseen examples rather than only on the ones it learned from.
- **regularization** — techniques that make a model simpler or penalize complexity so it does not memorize the training examples.

## Theory in plain words

### Memorizing versus learning the pattern

When a model is fitted to the training set, it can pass that set in two different ways. It can learn the general pattern (petals below about 2.45 cm belong to setosa), or it can memorize each training flower exactly ("this particular flower is versicolor"). Memorizing gives a perfect **training error** of 0 — the **test error** is the honest score. **Overfitting** is what happens when the model starts memorizing: the training error keeps dropping while the test error stops improving (and may get worse).

**Underfitting** is the opposite failure. The depth-1 tree in our table is allowed only one yes/no question; it gets 33% of training and test flowers wrong because one question cannot capture the pattern.

### The complexity dial

**Model complexity** is the dial between the two failures:

`underfitting (too simple)  ←  just right  →  overfitting (too complex)`

The same dial exists in every model family: for a decision tree it is the depth (more depth = more complex); for k-nearest neighbors it is k in reverse (smaller k = more complex — k=1 memorizes every training flower); for linear models it is how many features are used and how large the numbers the model multiplies them by become. The table in the Run step is a picture of that dial.

### Why does memorizing hurt on new examples?

A very deep tree can carve the feature space into tiny boxes, one around each training flower. A new flower that lands in a box built for one noisy example inherits that example's answer. The model has learned the noise in the data, not the pattern — so its rules get strange exactly where it matters: on flowers it has never seen.

### What does regularization do?

**Regularization** (regular = making something simpler) adds a penalty for complexity. In plain words, it tells the model: "you may only use a simpler rule, and you must not lean too hard on any single detail." Examples: limiting the tree's depth, requiring a larger k in k-NN, or adding a penalty that keeps the model's numbers small in linear models.

### Real vs Toy

Our iris dataset is tiny (105 training flowers), so overfitting shows up dramatically. Real machine-learning practice adds:

- a **validation set** (a third slice of the data used to tune the model while keeping the test set untouched) or **cross-validation** (repeating that with different slices),
- more data (more examples make memorizing harder and generalizing easier),
- regularization and **early stopping** (stopping training when the validation score stops improving),
- and the rule that the test set is used once, at the end, as an honest estimate.

Our toy has 105 rows; real datasets can have millions. The vocabulary — training error, test error, overfitting, regularization — is exactly the same.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: find the best depth, make a tree underfit on purpose, and inspect how big a memorizing tree grows. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
