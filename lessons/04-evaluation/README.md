# Lesson 04 — Why accuracy lies

**Accuracy** — the fraction of predictions that are correct — sounds like the one number that matters. On an **imbalanced** dataset, where one class is far rarer than the other, a lazy rule that always predicts the majority class can score 95% accuracy and still be useless. In this lesson you'll learn the **confusion matrix**, **precision**, **recall**, and **F1**, and when to use each.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/04-evaluation/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/04-evaluation/exercises.ipynb)

> **The one idea:** when the classes are imbalanced, accuracy alone can make a useless model look great — precision, recall, and F1 show what it actually gets right.

## What you'll do

- Build a toy dataset of 1,000 examples where only 5% belong to the **positive class** (the class we want to catch).
- See a lazy rule — always predict the **majority class** — score 95% accuracy while catching none of the positive examples.
- Evaluate a logistic regression model with a **confusion matrix** (a table of right and wrong answers), **precision** (of those flagged, how many were right), **recall** (of all true positives, how many were found), and **F1** (one number balancing the two).
- Move the **classification threshold** and watch precision trade off against recall.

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

Then open `lessons/04-evaluation/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 04 uses only numpy and scikit-learn's bundled library code and generates its dataset inside the notebook, so it is also compatible with the no-account JupyterLite browser environment (numpy and scikit-learn are available in Pyodide). A hosted JupyterLite site is planned for a later change.

## You should see

After running every cell, the notebook prints:

```text
Training examples: 700 | Test examples: 300
Positive class in the test set: 15 of 300 examples
Always predict the majority class:
  accuracy: 0.95
  recall:   0.0
Logistic regression at threshold 0.5
  accuracy : 0.9567
  precision: 0.6667
  recall   : 0.2667
  F1       : 0.381
  confusion matrix: true positives 4 | true negatives 283 | false positives 2 | false negatives 11
THRESHOLD=0.5: accuracy=0.9567 precision=0.6667 recall=0.2667 f1=0.3810
✅ Success! You can see why accuracy lies.
```

Look at the gap: the lazy rule scores 95% accuracy and never finds a single positive example (recall 0.0). The logistic regression model has almost the same accuracy — but it actually catches 4 of the 15 positive examples.

## What just happened

The dataset is imbalanced: 285 of the 300 test examples are negative and only 15 are positive. A rule that always says "negative" is right 95% of the time — **accuracy** says it is excellent, but it never finds the thing we care about.

The logistic regression model is evaluated with better tools. Its **confusion matrix** shows 4 true positives (positives caught), 283 true negatives (negatives correctly left alone), 2 false positives (false alarms), and 11 false negatives (missed positives). From that table, **precision** is 4 ÷ (4 + 2) = 0.6667, **recall** is 4 ÷ (4 + 11) = 0.2667, and **F1** (which balances them) is 0.381. The accuracy was almost the same as the lazy rule — but now we can see the model actually does something.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as model, prediction, probability, logistic regression, and accuracy) keep the meanings they had there.

- **accuracy** — the fraction of a model's predictions that are correct (defined in Lesson 02).
- **class imbalance** — when one class far outnumbers another in the data, so a lazy majority guess can score high accuracy.
- **majority class** — the class that most examples in the dataset belong to.
- **positive class** — the class a model is trying to detect (for example, a rare disease or fraud); the other class is the negative class.
- **precision** — of all the examples a model flagged as positive, the fraction that truly are positive.
- **recall** — of all the examples that truly are positive, the fraction the model found.
- **F1 score** — a single number that balances precision and recall (their harmonic mean).
- **confusion matrix** — a table counting a model's correct and mistaken predictions for each class: true and false positives and negatives.
- **true positives** — positive examples that the model correctly flagged as positive.
- **true negatives** — negative examples that the model correctly left as negative.
- **false positives** — negative examples that the model wrongly flagged as positive.
- **false negatives** — positive examples that the model wrongly left as negative.
- **classification threshold** — the probability cutoff above which a model's score is turned into a positive prediction.

## Theory in plain words

### What is accuracy missing?

Our test set has 285 negative examples and only 15 positive ones. A lazy rule that always answers "negative" is right 285 times out of 300: **accuracy** = 285 ÷ 300 = 0.95. That sounds excellent — but the rule never found a single positive example. When one class is rare (**class imbalance**), accuracy alone can make a useless model look great.

The **confusion matrix** tells the whole story. It puts the true answers in rows and the predictions in columns, so you can count four kinds of outcomes:

| | Predicted positive | Predicted negative |
|---|---|---|
| **Actually positive** | true positives = **4** | false negatives = **11** |
| **Actually negative** | false positives = **2** | true negatives = **283** |

True positives and true negatives are the correct calls. False positives are false alarms; false negatives are missed positives.

### Precision and recall

Two questions matter more than "how many were right overall":

- **Precision** — when the model says positive, how often is it right? 4 ÷ (4 + 2) = 4 ÷ 6 ≈ 0.67 (about 67%).
- **Recall** — of all the actually positive examples, how many did the model catch? 4 ÷ (4 + 11) = 4 ÷ 15 ≈ 0.27 (about 27%).

The **F1 score** combines them into one number with a kind of average (the harmonic mean) that leans toward the smaller value, so a model cannot score well by being good at only one: F1 = 2 × (0.6667 × 0.2667) ÷ (0.6667 + 0.2667) ≈ 0.381.

### The threshold trade-off

The model outputs a probability between 0 and 1 for each example. The **classification threshold** turns that number into a yes/no decision: by default, 0.5 or higher means "positive". Lowering the threshold (try 0.2 in the Tweak step) makes the model flag more examples: recall rises to 0.667 while precision falls to 0.500 (more false alarms). Raising it makes the model flag only when it is very sure: at 0.9 precision rises to 1.0 while recall falls to 0.067. Lower threshold → more catches, more false alarms; higher threshold → fewer false alarms, more misses.

### Choosing the right metric

- A **spam filter** must not throw away real email — a false positive is expensive, so favor **precision**.
- A **disease screening test** must not miss a sick patient — a false negative is expensive, so favor **recall** (extra false alarms get checked with more tests).
- When both kinds of mistakes cost about the same, **F1** is a reasonable single number.

### Real vs Toy

Our toy dataset is 300 synthetic two-feature points with 5% positives. Real imbalanced problems look the same, just with different numbers: fraud detection may have 0.1% positives, a rare disease even fewer. The arithmetic — confusion matrix, precision, recall, F1, thresholds — is exactly the same. Real practice adds more data, more metrics, and choosing thresholds from the real cost of each mistake.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: compute precision and recall by hand, move the threshold, and choose the right metric for a situation. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
