## 1. Dependencies and shared setup

- [x] 1.1 Add `numpy`, `scikit-learn`, and `matplotlib` to `requirements.txt`, and make `requirements-dev.txt` include `-r requirements.txt` plus the validation tools; verify fresh-venv installs succeed for both files and the dev environment can import numpy and scikit-learn

## 2. Lesson 02 — A machine that learns from examples

- [x] 2.1 Write `lessons/02-first-classifier/README.md` and `lesson.ipynb` (k-NN on bundled iris data, fixed seed, train/test split, Run → See → Tweak → Name It → Understand, 17+ term cards, Theory in plain words with the classical model-family tour, Real vs Toy, "You should see" output); verify README contract sections in order, no jargon before its definition, and no dataset download
- [x] 2.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb` (runs clean); verify solutions execute top-to-bottom with no errors
- [x] 2.3 Add the success-check cell asserting the deterministic prediction and accuracy and printing the marker; verify two headless runs give identical output and README "You should see" matches the verified run

## 3. Lesson 03 — Overfitting

- [x] 3.1 Write `lessons/03-overfitting/README.md` and `lesson.ipynb` (complexity sweep with training vs test accuracy, fixed seed, five-step flow, term cards for overfitting/underfitting/complexity/training error/test error/generalization/regularization, theory, Real vs Toy, expected output); verify sections, define-before-use, and no download
- [x] 3.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the deterministic success-check cell; verify solutions run clean, two headless runs are identical, and README matches the verified run

## 4. Lesson 04 — Why accuracy lies

- [x] 4.1 Write `lessons/04-evaluation/README.md` and `lesson.ipynb` (generated imbalanced dataset, majority baseline ~95% accuracy with zero minority recall, confusion matrix/precision/recall/F1, fixed seed, five-step flow, term cards, theory, Real vs Toy); verify sections, define-before-use, and deterministic outputs
- [x] 4.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the deterministic success-check cell; verify solutions run clean, two headless runs are identical, and README matches the verified run

## 5. Glossary, course map, spec check

- [x] 5.1 Add every Lesson 02–04 term card to `GLOSSARY.md` alphabetically with definitions matching the cards and links to the lessons; verify the table stays alphabetical and every term card has a row
- [x] 5.2 Update root `README.md` to mark Lessons 02–04 **published** with links (keep Start here → Lesson 00); verify links resolve and the Part 1 coverage list matches the lessons
- [x] 5.3 Verify the `course-structure` delta matches what is implemented (bundled libraries, bundled/generated data, no keys/GPU, PyTorch and Lesson 08 download rules) and run `openspec validate add-part-1-classical-ml --strict`; verify it passes

## 6. Validation, review, publish

- [x] 6.1 Run `python scripts/validate.py` in the dev environment and confirm all Lesson 02–04 notebooks execute headlessly and pass the README/glossary structure checks; verify no network calls (`fetch_*` absent) and printed outputs match the READMEs
- [x] 6.2 Do a define-before-use review of Lessons 02–04 READMEs and notebooks; verify term cards, theory, Real vs Toy, and "You should see" match between README and notebooks
- [x] 6.3 Commit the lessons, glossary, README, requirements and change artifacts and push to `origin main`; verify the Lesson 02–04 Colab badge URLs return 200 and the GitHub READMEs render
