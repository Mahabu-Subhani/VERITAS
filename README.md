# VERITAS / Project Sentinel - AsterPay fraud detection

![VERITAS 2026 - 3rd Runner-Up](https://img.shields.io/badge/VERITAS%202026-3rd%20Runner--Up%20%F0%9F%8F%86-FFD700?style=for-the-badge) [![License: All rights reserved](https://img.shields.io/badge/License-All%20Rights%20Reserved-B22222?style=for-the-badge)](LICENSE)

> [!IMPORTANT]
> ### 🏆 3rd Runner-Up in VERITAS 2026
> **Team Jiggers finished 3rd Runner-Up in VERITAS 2026, the AI and Analytics Case Competition organised by the Analytics Club,
> IIM Calcutta, and is among the competition's prize winners.**
>
> The notebook, saved model and outputs here are our final submission, exactly as judged:
> * **Detect** - a time-ordered LightGBM ensemble with client fingerprints: out-of-time ROC-AUC **0.910**
>   (95% CI 0.895-0.924), every feature computed from earlier payments only.
> * **Decide** - Policy B prices every review and verification slot: expected cost **-44%** vs no action
>   (96,857 -> 54,594 credits), 14,694 credits below risk bands, **99.2%** of the exact LP bound, all caps held.
> * **Investigate** - an evidence-first Gemini agent whose every report is audited: 7/7 reports grounded,
>   123/123 numbers traced, 149/149 citations valid.

[![tests](https://github.com/Mahabu-Subhani/VERITAS/actions/workflows/tests.yml/badge.svg)](https://github.com/Mahabu-Subhani/VERITAS/actions/workflows/tests.yml)

## Presentation and live notebook
* **Deck:** [presentation/VERITAS_Jiggers_3slide_v3.pptx](presentation/VERITAS_Jiggers_3slide_v3.pptx) - slide-by-slide guide in [presentation/README.md](presentation/README.md)
* **Run in Colab (view-only link):** https://colab.research.google.com/drive/1FcoYAInRDjTcG6G_uNbjp8hvZc6cgY4D
* Team Jiggers - VERITAS, IIM Calcutta

## Files
| File | Purpose |
|---|---|
| `VERITAS_Sentinel.ipynb` | the notebook (all code is inside it) |
| `veritas_artifacts.zip` | saved model: 3 LightGBM boosters, encoder, input schema, calibration + policy metadata (`model_meta.json`), reference stats, label-free history of past payments |
| `sample_input_10.csv` | ten unlabelled payments for testing |
| `requirements.txt` | dependency versions used |
| `outputs/` | simulation tables, figures, business recommendation, agent reports |
| `presentation/` | final 3-slide deck and its slide-by-slide guide |
| `scripts/` | `score_csv.py`: command-line scorer that runs the notebook's own library cells |
| `tests/` | pytest regression and contract tests for the scorer (run in CI) |
| `docs/` | results summary with sources, and a gallery of every figure in `outputs/` |

## Scoring new transactions (no retraining, no Gemini)
1. Open the notebook in Colab, upload `veritas_artifacts.zip` and your CSV (Files panel).
2. Run **Cell 0.1**, **Cell 0.2**, then the four **Part 1** library cells.
3. Run:
```python
frame = pd.read_csv("your_file.csv")          # joined, unlabelled records
scores = predict_transactions(frame)           # TransactionID, fraud_score (0-1), fraud_flag (0/1)
```
`fraud_flag = 1` when `fraud_score >= 0.3586` (maximises F1 on out-of-time validation scores).
Change `FLAG_RECALL_TARGET` in Cell 0.2 and re-run to move the flag (trade-off table: `outputs/recall_tradeoff.csv`).
Scoring is time-ordered and prefix-invariant: a payment's score uses the shipped history and earlier payments in the same call
only (score a day's file in one call). Scores on the supplied training / validation rows are in-sample for the shipped model.
`recommend_actions(frame)` adds the Policy B action (approve / verify / review) per payment.

## Score from the command line
The same scoring can be run without Jupyter. Install the requirements (Python 3.12 is what CI uses):
```bash
pip install -r requirements.txt
python scripts/score_csv.py sample_input_10.csv                  # prints TransactionID, fraud_score, fraud_flag
python scripts/score_csv.py sample_input_10.csv -o scores.csv    # writes a CSV instead
python scripts/score_csv.py sample_input_10.csv --actions        # adds the Policy B action and expected savings
```
Example output (first rows of `sample_input_10.csv`; identical to the notebook's Part 7 output):
```
 TransactionID  fraud_score  fraud_flag
       3410808     0.000502           0
       3412156     0.000272           0
       3415461     0.999665           1
```
With `--actions`, Policy B says `verify` for 3432333 and 3468450 and `approve` for the other eight payments.
The script does not contain a copy of the model code: it reads the four **VERITAS library** cells from
`VERITAS_Sentinel.ipynb` and executes them, so it always runs the submitted `predict_transactions()` and
`recommend_actions()`. On first use it extracts `veritas_artifacts.zip` into `veritas_artifacts/` (git-ignored);
`--artifacts DIR` points it at another copy. Loading takes about 20 seconds.

## Tests
```bash
pip install -r requirements-dev.txt
pytest -q
```
`tests/test_scoring.py` pins the shipped model's ten scores on `sample_input_10.csv` (tolerance 1e-6) and checks the
output contract: rows in input order, scores in [0, 1], `fraud_flag = fraud_score >= flag_threshold` from
`model_meta.json`, identical scores when rows are shuffled, prefix invariance (the first payments score the same alone as
in a larger file), no effect from a stray `isFraud` column, empty input, and valid Policy B actions.
The tests run on every push and pull request: [.github/workflows/tests.yml](.github/workflows/tests.yml).

## More documentation
* [docs/results.md](docs/results.md) - model quality, business-simulation costs per policy and batch, statistical checks, each with its source
* [docs/figures.md](docs/figures.md) - every figure in `outputs/` with what it shows and how to read it
* [presentation/README.md](presentation/README.md) - slide-by-slide guide to the deck
* [CONTRIBUTORS.md](CONTRIBUTORS.md) - who did which part

## Optional agent
Add Colab secret `GEMINI_API_KEY` (Notebook access on), run Part 8: `analyse_batch(frame)` for 1-10 payments.
Models tried: `gemini-2.5-flash` -> `gemini-3.5-flash` -> newest flash (API `v1beta`); `GEMINI_MODEL_ID` pins one (e.g. `gemini-4-neon`, run with high thinking).
Every report is audited against its evidence (numbers traced, citations checked). Without a key the demo shows
the Gemini output recorded live for the same evidence (`veritas_artifacts/agent_replay.json`, labelled as such),
else a deterministic report. Only this step uses the network; no label, key or file path is sent.

## Full reproduction
Upload `train_transactions.csv` and `validation_transactions.csv`, then *Runtime > Run all* (measured ~37 min on a 12-core PC; expect ~60-90 min on a free 2-core Colab CPU, where LightGBM runs ~1.8x slower;
set `DEEP_ANALYSIS = False` in Cell 0.2 to skip Parts 4b, 4c and 5b, or `QUICK_RETRAIN = True` for a minutes-long code check).

## Rules compliance
* `isFraud` is used only to train, calibrate and score the replay; it is dropped from inference inputs and never sent to Gemini.
* All history features are causal (earlier payments only); the shipped history file has no label column.
* TransactionID is used only to order ties, join and match outputs. No external data or pre-trained fraud models.

## Disclosure of tools and assistance
Libraries: pandas, numpy, scipy (HiGHS LP solver, statistics), scikit-learn, LightGBM, pyarrow, matplotlib, google-genai (agent only).
Methods from the literature, implemented here: DeLong AUC variance (Sun & Xu 2014), beta calibration (Kull et al. 2017),
Saerens-Latinne-Decaestecker EM prior-shift estimation (2002), adjusted classify-and-count (Forman 2008), Mondrian /
weighted conformal prediction (Vovk; Tibshirani et al. 2019), Murphy Brier decomposition, Spiegelhalter test, Wald SPRT, PSI.
Reused ideas: frequency encodings of card / address / email / device / client keys were adapted from an earlier
HistGradientBoosting version of our own pipeline and re-implemented here.
Development assistance: code drafted with an AI coding assistant (Anthropic Claude) and reviewed by the team.
Model ids, prompts and agent outputs are shown in Part 8.

## License
**All rights reserved - proprietary.** Copyright (c) 2026 Mahabu Subhani Mohammed and Shivansh Gupta (Team Jiggers).
This repository is published for viewing only. No part of it - code, notebook, models, methods, documents or slides - may be
copied, modified, reused, redistributed, used to train AI systems, or submitted elsewhere, in any form, without the written
permission of the copyright holders. See [LICENSE](LICENSE) for the full terms.
