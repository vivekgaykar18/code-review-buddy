# Code Review Buddy

A small machine learning tool that looks at a beginner Python snippet, names the most likely type of issue, and explains it in plain language.

It does not fix the code or point to an exact line. The goal is to help a beginner understand what kind of problem they have and what to try next.

<!-- Add after deploying: **Live demo:** https://your-app-name.streamlit.app -->
<!-- Add screenshots: ![Review page](screenshots/review.png) -->

## What it does

Given a Python snippet, it predicts one of six categories:

| Category | Meaning |
|---|---|
| syntax | Python cannot run the code yet |
| naming | Cryptic names or non-Python naming style |
| logic | A step probably does the wrong thing |
| efficiency | Repeats a big step inside a loop |
| readability | Deep nesting, long lines, or many unexplained numbers |
| clean | No common beginner issue stood out |

For each prediction it shows a short explanation, three things to try next, Python's own error message for syntax errors, and the other categories the model considered.

## How it works

1. **Dataset:** `dataset.py` builds 288 labeled snippets (48 per category) grouped into families of similar snippets (12 families per category).
2. **Features:** `features.py` turns each snippet into numbers using Python's `ast` module (parses or not, nesting depth, identifier length, camelCase ratio, magic numbers, and more) plus TF-IDF token features.
3. **Models:** logistic regression on text features, structural features, or both.
4. **Evaluation:** a grouped holdout keeps every family on one side of the split, so the test set is not a copy of the training set. 25% of families are held out inside each category. Grouped cross-validation is run on the training part.
5. **Interface:** a command-line tool (`cli.py`) and a Streamlit web page (`app.py`).

## Results

Macro F1 on held-out families:

| Model | All 6 categories | Without syntax |
|---|---|---|
| Majority guess | 0.048 | 0.057 |
| Hand-written rules | 0.544 | 0.452 |
| Text (TF-IDF) | 0.422 | 0.387 |
| Structure (AST features) | 0.653 | 0.583 |
| Combined | 0.599 | 0.519 |

Train-only grouped cross-validation (Combined): macro F1 0.700 ± 0.097.

Notes:

- Structural features carry more signal than token text in this dataset.
- Combined scored lower than Structure on this split. The deployed app uses the Combined model.
- The test set is small, so differences of a few points should not be over-read. The cross-validation spread shows how much scores move.
- "Without syntax" is reported separately because a syntax error can be detected directly by trying to parse the code.

Charts are written to `reports/` when you train (`model_comparison.png`, `confusion_matrix.png`, `per_class_f1.png`, `class_balance.png`).

## Run it

Requires Python 3.10 or newer.

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e .
python -m pip install streamlit
python -m review_buddy.train
```

Review a file:

```
python -m review_buddy examples\naming_camel.py
python -m review_buddy --code "def f(x) return x"
```

Start the web page:

```
python -m streamlit run app.py
```

Run the tests:

```
python -m unittest discover -s tests
```

On macOS or Linux, activate with `source .venv/bin/activate` and use `/` in paths.

## Limitations

- **Synthetic data.** The training snippets are made up, so scores may not carry over to real student code. A set of real, hand-labeled snippets is the main next step.
- **One label per file.** Real code often has several issues at once, but the tool picks one category.
- **No line-level feedback.** It names a category, not the exact line.
- **Weak signals for logic and efficiency.** These categories depend on patterns like mutable default arguments or string building in a loop, so subtle bugs (such as off-by-one errors) are likely to be missed.
- **Scores are not calibrated probabilities.** The percentage shown is the model score, not a confidence guarantee.
- **Not a grader.** Use it as a learning aid, not to judge anyone's work.
- The saved model file depends on the scikit-learn version used to train it. Retrain if you see a loading error.

## Project layout

```
src/review_buddy/   package code (dataset, features, models, CLI)
tests/              unit tests
examples/           sample files for the demo
app.py              Streamlit web page
reports/            charts and metrics written by training
```

## Possible next steps

- Test on 50 to 100 real beginner snippets and report the generalization gap
- Multi-label output
- Line-level hints
- Feedback from a small group of student users
