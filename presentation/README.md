# VERITAS - Team Jiggers presentation

Deck: [VERITAS_Jiggers_3slide_v3.pptx](VERITAS_Jiggers_3slide_v3.pptx) (3 slides: 1 DETECT, 2 DECIDE, 3 INVESTIGATE).

All numbers below are copied from the slides. Each slide's own "Source:" line is quoted at the end of its section.

## Slide 1 - A time-ordered LightGBM ensemble with client fingerprints ranks next-month fraud at ROC-AUC 0.910

Subtitle: measured once on the 20,000 later-period validation payments; every feature uses only earlier payments, so later rows never change a score.

* **Pipeline (panel 1):** six time-safe steps from a raw payment to a decision, with one code path for scoring, replay and agent: input hygiene (isFraud dropped on entry), causal features, client fingerprints (133 label-free aggregates per client, keyed on card1 + region + start day), LightGBM x 3 seeds (615 features, Platt-calibrated fraud_score, flag at 0.359), Policy B action, Gemini agent.
* **Fraud sticks to clients (panel 2):** the next payment of the same client is fraud 87.1% of the time after a fraud vs 0.53% after a legitimate one (165x repeat rate). Column chart of those two rates. Client fingerprints carry 42.9% of attribution.
* **Out-of-time quality (panel 3):** ROC-AUC 0.910 [0.895, 0.924], PR-AUC 0.591 [0.550, 0.636], flag precision 64% and recall 49%, 2.5% of payments flagged. The flag threshold is set on earlier months and applied unchanged a month later; 90% recall would flag 32.5% of payments (`FLAG_RECALL_TARGET`).
* **ROC-AUC by segment (bar chart):** returning clients (8,100) 0.945, all payments (20,000) 0.910, no client key (2,199) 0.912, product W (82% of volume) 0.879, first payment (9,701) 0.835.
* **Example output (panel 4):** a table of `predict_transactions(frame)` plus the Policy B action for the ten rows of `sample_input_10.csv`, e.g. 3468450 (amount 96.71, score 0.9978, flag 1, verify) and 3410808 (67.95, 0.0004, flag 0, approve). Flagged payments of 36 credits or less save less than a slot costs, so Policy B approves them and they are logged for monitoring.
* **Which model the example scores come from:** the scores on this slide (e.g. 3469517 = 0.7764) come from the out-of-time demo model, trained on days 1-121 - the same model the agent showcase on slide 3 uses (notebook Part 8). The shipped model in `veritas_artifacts.zip` was refit on all labelled data and gives different scores for the same rows (e.g. 3469517 = 0.199365, flag 0); those are the scores `predict_transactions` returns from the saved artifacts.
* **Four limitations (panel 5):** product W is hardest (82% of volume, AUC 0.879); first payments have no history (AUC 0.835) and ranking decays within a month (weekly AUC 0.884-0.932); the fraud level drifts (4.25% to 3.26%, train-period scores over-state risk, Spiegelhalter p 0.001), handled by weekly recalibration; masked C/D/M/V/id fields have unknown meanings, so reports cite them at family level only.
* **Source:** "VERITAS_Sentinel.ipynb executed outputs (results.json, feature_importance.csv). Intervals: 95% bootstrap resampling whole clients (1,000 draws). AUC = area under ROC curve; PR-AUC = precision-recall AUC."

## Slide 2 - Pricing each slot (Policy B) cuts expected cost 44% vs no action and 21% vs risk bands, within every limit

Subtitle: replay of the 20,000 validation payments as two time-ordered batches of 10,000; isFraud used only to score. Both policies use only decision-time information.

* **Two policies on the same scores (panel 1):** Policy A (risk bands) reviews if score >= 0.983 and verifies if >= 0.290, first come first served until a cap binds, amount-blind. Policy B (expected value + slot prices) acts where p x amount x prevention - cost - friction beats the slot price (review 80, verify 20 credits); the prices pace the budget.
* **Replay table (panel 2):** per policy and batch - approve / verify / review counts, operating credits, legitimate customers verified and reviewed, frauds stopped, residual loss, friction and total cost. Totals: Policy A 69,288, Policy B 54,594, no action 96,857. B intercepts fewer frauds (226 vs 327) but larger ones, so residual loss is 53,060 vs 68,214.
* **Total expected cost chart (panel 3):** no action 96,857; Policy A 69,288; Policy B 54,594; hindsight schedule* 54,619; perfect oracle* 24,575 (* = reference bounds that use hindsight, not feasible policies).
* **Why B wins:** B - A = -14,694 credits (CI -21,474 to -8,877): 12,482 from weighing the amount, 2,212 from pacing the budget. Online, B captures 99.2% of the exact LP bound on expected saving.
* **Trade-off disclosed:** B touches 347 vs 193 genuine customers; their friction (646 vs 386 credits) is already inside the total cost.
* **Peak stress test (panel 4, review cap 60, verification stops only 30%):** B unchanged 61,562; B re-priced (review 160) 61,852; A re-tuned for stress 76,713; hindsight schedule* 60,606. The adjustment costs +290 (+0.5%) vs unchanged; the peak itself adds +6,968 (+13%).
* **Recommendation (panel 5):** launch Policy B unchanged (48 and 57 of 60 reviews used at peak, so it stays feasible); accept the peak loss (residual 53,060 to 60,028, same 226 frauds stopped); escalate to the verification provider when an SPRT on the verification challenge-failure rate, tested against each payment's own score, flags a fall to 30% (median 8.2 days, 7% false alarms).
* **Source:** "simulation_results.csv, business_recommendation.md (notebook Part 5-5b). Cost in credits; 1 unit of TransactionAmt = 1 credit. * Reference bounds that use hindsight, not feasible policies. CI = 95% client-cluster bootstrap. SPRT = Wald sequential test."

## Slide 3 - analyse_batch turns model evidence into audited analyst reports, and Sentinel saves 42,263 credits per 20,000 payments

Subtitle: Gemini 2.5 Flash outputs (schema-constrained JSON) recorded live on 22 Nov for this exact evidence, replayed in the final run; abridged. Demo model trained on days 1-121, so the payments are unseen.

* **Agent flow (panel 1):** 1-10 unlabelled payments -> model + Policy B (score, percentile, flag, net value of each action) -> evidence packet (TreeSHAP drivers up / down, client history, missing fields) -> Gemini report (observations with citations, assumptions, missing info, action) -> grounding audit (numbers traced, IDs and citations checked; fails closed). Result: 7/7 reports grounded, 123/123 numbers traced, 149/149 citations valid.
* **Guardrails:** isFraud, keys and file paths never enter a prompt (asserted in code); masked fields get no invented meaning; observations must cite evidence fields, with assumptions listed separately; the agent defaults to the policy action and must justify any disagreement; without a key the recorded live output is replayed and labelled.
* **Report 1 - 3468450, high risk -> verify:** score 0.998, flag 1, amount 96.71, product C; net value verify +32.07, review +2.84, approve 0; audit passed 11/11 numbers, 10/10 citations.
* **Report 2 - 3432333, missing information -> verify:** score 0.813, flag 1, amount 64.55, product C; net value verify +7.48, approve 0, review -36.97; purchaser and recipient email domains missing and no linked client profile; audit passed 13/13 numbers, 32/32 citations.
* **Report 3 - 3410808, low risk -> approve:** score 0.0004, flag 0, amount 67.95, product W; net value approve 0, verify -22.99, review -84.98; audit passed 33/33 numbers, 30/30 citations.
* **Business impact (panel 5):** -44% cost vs no action (96,857 -> 54,594 credits; the 42,263 in the headline is this difference); 14,694 credits below risk bands (CI 8,877 to 21,474); 99.2% of the LP bound captured live with no look-ahead; +13% peak cost with no rule change (+6,968, all caps held).
* **Keeping it true after launch:** weekly recalibration from review and verification outcomes; full retrain once chargebacks mature (60-90 days). The analyst decides; the agent explains.
* **Source:** "outputs/agent_reports.md, agent_runs.json (recorded 2026-11-22 16:03-16:04 UTC), notebook Part 8 audit, simulation_results.csv. Net value = expected saving - operating cost - expected friction (credits). Live calls need Colab secret GEMINI_API_KEY."

## Where each slide comes from

| Slide | Notebook part(s) | `outputs/` files used |
|---|---|---|
| 1 DETECT | Parts 3-4 (features, model); also Part 2 (client repeat rate), Part 4b (bootstrap intervals) and Part 8 (the example scores, from the out-of-time demo model) | [`results.json`](../outputs/results.json), [`feature_importance.csv`](../outputs/feature_importance.csv) |
| 2 DECIDE | Parts 5-5b (business simulation, decision science) | [`simulation_results.csv`](../outputs/simulation_results.csv), [`business_recommendation.md`](../outputs/business_recommendation.md) |
| 3 INVESTIGATE | Part 8 (agent and grounding audit); impact figures from Part 5 | [`agent_reports.md`](../outputs/agent_reports.md), [`agent_runs.json`](../outputs/agent_runs.json), [`simulation_results.csv`](../outputs/simulation_results.csv) |

The slide 3 Source line also lists `simulation_results.csv` (for the impact panel), so it is included in the table.
