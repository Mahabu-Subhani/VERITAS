# VERITAS - results summary

Every figure below is copied from a file in this repository; the source is given next to it. Where
[`outputs/results.json`](../outputs/results.json) and the headline table in the first cell of
[`VERITAS_Sentinel.ipynb`](../VERITAS_Sentinel.ipynb) disagree, the notebook's headline table is used (see the SPRT note
at the end). Costs are in credits (1 unit of TransactionAmt = 1 credit).

Evaluation setup (notebook headline table): trained on days 1-121, tested on the unseen days 121-152 (20,000 validation
payments, fraud rate 3.3%).

## Model quality (out-of-time)

| Measure | Value | 95% interval | Source |
|---|---|---|---|
| ROC-AUC | 0.9098 | [0.895, 0.924] | `results.json` (`oot_auc`, `auc_ci`); notebook headline table |
| PR-AUC | 0.5911 | [0.550, 0.636] | `results.json` (`oot_ap`, `ap_ci`) |
| Flag precision | 0.64 | - | `results.json` (`flag_precision`) |
| Flag recall | 0.49 | - | `results.json` (`flag_recall`) |
| Flag F1 | 0.56 | [0.525, 0.608] | `results.json` (`flag_f1`, `f1_ci`) |
| Share of payments flagged | 2.5% | - | `results.json` (`flag_rate`) |
| Shipped flag threshold | 0.359 (0.3586 in `README.md` and `model_meta.json`) | - | `results.json` (`flag_threshold`) |

* The out-of-time flag figures use a threshold set on the training months and applied unchanged a month later
  (notebook Part 4). The shipped threshold 0.359 is the max-F1 threshold on the latest labelled month; there, in
  hindsight, it gives precision 0.72, recall 0.47, F1 0.57 (`results.json`: `ship_precision`, `ship_recall`, `ship_f1`) -
  not an out-of-time result.
* Intervals: client-cluster bootstrap, 1,000 resamples (notebook headline table, Part 4b).
* Other operating points: [`outputs/recall_tradeoff.csv`](../outputs/recall_tradeoff.csv).

## Business simulation

Replay of the 20,000 validation payments as two time-ordered batches of 10,000 (notebook Part 5). All rows from
[`outputs/simulation_results.csv`](../outputs/simulation_results.csv); totals are sums over the two batches of the same file.

### Base scenario - total expected cost

| Policy | Batch 1 | Batch 2 | Total (both batches) |
|---|---|---|---|
| No model: approve all | 53,080.02 | 43,777.09 | 96,857.11 |
| Policy A: risk bands | 35,956.81 | 33,330.84 | 69,287.65 |
| Policy B: expected value + shadow prices | 28,149.11 | 26,444.45 | 54,593.56 |
| Diagnostic A+: amount-blind, paced like B | 35,417.30 | 31,658.56 | 67,075.86 |
| Ref: hindsight-best schedule on same scores* | 28,088.69 | 26,530.49 | 54,619.18 |
| Ref: perfect-information oracle* | 13,194.16 | 11,380.62 | 24,574.78 |

\* reference bounds that use hindsight, not feasible policies.

Check against the notebook headline table: Policy B **54,594**, Policy A **69,288**, no action **96,857** - the totals
above round to these values.

### Base scenario - reviews, verifications and operating credits per batch

| Policy | Batch | Reviews | Verifications | Operating credits |
|---|---|---|---|---|
| No model: approve all | 1 | 0 | 0 | 0 |
| No model: approve all | 2 | 0 | 0 | 0 |
| Policy A: risk bands | 1 | 42 | 245 | 413 |
| Policy A: risk bands | 2 | 14 | 219 | 275 |
| Policy B: expected value + shadow prices | 1 | 48 | 247 | 439 |
| Policy B: expected value + shadow prices | 2 | 57 | 221 | 449 |
| Diagnostic A+: amount-blind, paced like B | 1 | 48 | 241 | 433 |
| Diagnostic A+: amount-blind, paced like B | 2 | 48 | 243 | 435 |
| Ref: hindsight-best schedule on same scores* | 1 | 50 | 250 | 450 |
| Ref: hindsight-best schedule on same scores* | 2 | 56 | 226 | 450 |
| Ref: perfect-information oracle* | 1 | 70 | 170 | 450 |
| Ref: perfect-information oracle* | 2 | 72 | 162 | 450 |

`within_limits` is `True` for every row of `simulation_results.csv` (base and stress).

Other base-scenario totals from the same file: Policy B intervened on 299 legitimate payments by verification and 48 by
review (347 in all) vs 193 and 0 for Policy A; friction 646 vs 386; residual fraud loss 53,059.56 vs 68,213.65.

### Stress scenario - review cap 60, verification prevents only 30%

| Policy | Batch 1 | Batch 2 | Total | Reviews (b1 / b2) | Verifications (b1 / b2) |
|---|---|---|---|---|---|
| No model: approve all | 53,080.02 | 43,777.09 | 96,857.11 | 0 / 0 | 0 / 0 |
| Policy A re-tuned for stress | 40,524.44 | 36,188.34 | 76,712.78 | 60 / 37 | 210 / 196 |
| Policy B adjusted (re-priced for stress) | 32,329.39 | 29,522.56 | 61,851.95 | 55 / 60 | 201 / 191 |
| Policy B unchanged (base prices + beliefs) | 32,175.66 | 29,386.29 | 61,561.95 | 48 / 57 | 247 / 221 |
| Ref: hindsight-best schedule on same scores* | 31,589.19 | 29,016.31 | 60,605.50 | 60 / 60 | 210 / 210 |
| Ref: perfect-information oracle* | 18,053.39 | 16,004.12 | 34,057.51 | 60 / 60 | 210 / 210 |

The notebook headline table reports the stress result as re-priced 61,852 vs unchanged 61,562; the recommendation
([`outputs/business_recommendation.md`](../outputs/business_recommendation.md)) is to launch Policy B unchanged and
re-price only on the switch signal.

## Statistical checks

| Check | Result | Source |
|---|---|---|
| Share of the exact LP bound on expected saving captured by Policy B (online, no look-ahead) | 99.2% | `results.json` (`lp_share`); notebook Part 5b |
| LP dual prices vs Policy B's online prices | review ~65.9 vs 68.1, verification ~17.2 vs 17.7 credits | `results.json` (`lp_price_*`, `b_price_*`) |
| Policy B minus Policy A, realised cost | -14,694 credits, 95% client-cluster bootstrap CI [-21,474, -8,877]; B cheaper in 100.0% of simulated months | `results.json` (`b_minus_a`, `b_minus_a_ci`, `p_b_beats_a`) |
| Split of B's advantage over A | 12,482 from using the amount, 2,212 from pacing / using the budget | `business_recommendation.md` |
| Fraud rate estimated with no labels | mean score 3.59%, EM prior-shift 2.72%, vs true 3.26% | `results.json` (`prev_pcc`, `prev_em`, `prev_true`); notebook Part 4b |
| Conformal 90% fraud-recall target applied a month later | delivers 88.3% (exact only if months were exchangeable) | `results.json` (`conformal_90`); notebook headline table |
| SPRT switch signal (Wald, baselined, alpha 0.01) | detects a fall of verification to 30% in a median 8.2 days (detection 87%); false alarms 7% even with 1.18x over-stated scores | notebook headline table; `results.json` (`sprt_days_final`, `sprt_det`, `sprt_fa`, `sprt_alpha`) |
| Value of model quality (approximate sensitivity, uniform logit noise) | +0.01 ROC-AUC ~ 1,545 credits per 20,000 payments | `results.json` (`credits_per_auc_point`); notebook Part 5b |
| 95% CVaR of cost | Policy B 74,259, Policy A 96,547 | `results.json` (`cvar_B`, `cvar_A`) |

**SPRT note.** `results.json` also contains `"sprt_days": "4.1"`. That is the basic SPRT from an earlier step
(5% / 5% errors, no baseline; also the version plotted in [`outputs/sprt_switch.png`](../outputs/sprt_switch.png)). The
headline 8.2 days is the score-conditioned, baselined SPRT at alpha 0.01 from the same notebook part, and is the figure
used here and on the deck.
