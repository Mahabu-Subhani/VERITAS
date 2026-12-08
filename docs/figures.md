# VERITAS - figure gallery

All 16 figures in [`outputs/`](../outputs/), grouped by the notebook part that saves them. Descriptions are taken from
the saving cell and the markdown cell above it in [`VERITAS_Sentinel.ipynb`](../VERITAS_Sentinel.ipynb).

## Part 2 - data audit

### insight_client_fraud.png
![insight_client_fraud](../outputs/insight_client_fraud.png)

Left: the 7-day mean fraud rate over the training and validation days, with the start of the validation (unseen) month
marked. Middle: the fraud rate of a client's next payment - 87.1% after a fraud vs 0.5% after a legitimate payment.
Right: among clients with 2+ payments and any fraud, the share that is fraud on every payment (61%) vs mixed. This is
the reason the model relies on client profiles and fingerprints.

## Part 3 - decision-time features and drift

### drift_check.png
![drift_check](../outputs/drift_check.png)

Adversarial validation: a model is trained to tell the training months from the validation month using the features
alone (AUC 0.5 would mean the months look identical). Bars show each feature's share of that drift signal; the top
features (frequency encodings and start-date anchors) are the ones to watch after launch, and the reason everything is
evaluated out-of-time.

## Part 4 - model

### model_quality.png
![model_quality](../outputs/model_quality.png)

Out-of-time ROC curve (AUC 0.910), precision-recall curve (PR-AUC 0.591, flag threshold 0.36 marked), and the share of
fraud money caught by the top-k payments acted on, ranked by fraud score vs by expected loss (p x amount). The vertical
line marks about 300 actions per 20,000 payments, roughly the intervention capacity; ranking by expected loss catches
more fraud money at every k.

### calibration_flag.png
![calibration_flag](../outputs/calibration_flag.png)

Left: reliability plot (15 equal-size bins, log scales) - points on the diagonal mean a score of 0.3 really is a 30% fraud
chance. Middle: confusion matrix of the shipped threshold on the latest month, in hindsight (recall 47%, precision 72%).
Right: recall against the share of payments flagged, with the shipped flag and the out-of-time flag (threshold set a
month earlier) marked.

### drivers_shap.png
![drivers_shap](../outputs/drivers_shap.png)

Left: the top 20 drivers by mean |TreeSHAP| (log-odds) on 1,500 random validation payments, coloured by feature family.
Right: each family's share of total SHAP; client fingerprints are the largest family, ahead of raw fields. The full
table is [`outputs/feature_importance.csv`](../outputs/feature_importance.csv).

## Part 4b - statistical rigour

### bootstrap_ci.png
![bootstrap_ci](../outputs/bootstrap_ci.png)

Distributions of ROC-AUC, PR-AUC and flag F1 over client-cluster bootstrap draws (whole clients resampled), with the
point estimate as a red line and the 95% interval in each title: ROC-AUC [0.895, 0.924], PR-AUC [0.550, 0.636],
F1 [0.525, 0.608].

### calibration_science.png
![calibration_science](../outputs/calibration_science.png)

Left: reliability on the unseen month for the candidate calibrators (Platt - shipped, beta calibration, isotonic, and
out-of-time Platt). Right: Murphy decomposition of the Brier score for each - the red reliability term (miscalibration,
lower is better) against the green resolution term (discrimination). The method was chosen on the training hold-out
before looking at the unseen month.

### prevalence_tracking.png
![prevalence_tracking](../outputs/prevalence_tracking.png)

Weekly fraud rate of the unseen month estimated from unlabelled scores - PCC (mean score), ACC (adjusted count) and EM
(Saerens prior shift) - against the true rate, which is known only after chargebacks. It shows how well the fraud level
can be tracked before labels arrive.

### conformal_recall.png
![conformal_recall](../outputs/conformal_recall.png)

Conformal fraud-recall targets (x) against the recall actually delivered a month later (y). The dotted diagonal is the
target, guaranteed only for exchangeable data; points below it show the shortfall caused by drift (the 90% target
delivers 88.3%).

## Part 5 - business simulation

### simulation_base.png
![simulation_base](../outputs/simulation_base.png)

Total expected cost per policy in each of the two validation batches (lower is better), from
[`outputs/simulation_results.csv`](../outputs/simulation_results.csv). Policy B is the cheapest feasible policy in both
batches; rows marked * are hindsight references, not feasible policies.

### policy_action_map.png
![policy_action_map](../outputs/policy_action_map.png)

Every payment of validation batch 1 by amount (x, log) and decision-time fraud probability (y, log), coloured by Policy
B's action (approve 9,705, verify 247, review 48); circles mark actual frauds. Policy B acts where probability x amount is
high, not on probability alone, so small high-score payments are approved and large mid-score ones are verified.

### switch_signal.png
![switch_signal](../outputs/switch_signal.png)

On the training hold-out with the review cap of 60: average cost per 10k payments when verification actually prevents
less (x, falling to the right), for keeping the base policy vs re-pricing for the measured rate. The gap stays small,
which is why a fall in verification effectiveness is treated as an incident with the provider rather than a pricing
switch.

## Part 5b - decision science

### lp_duality.png
![lp_duality](../outputs/lp_duality.png)

Price of a review slot (left) and a verification slot (right) over the payments of each batch: Policy B's online price
(solid) against the hindsight-optimal LP dual price (dashed). The online prices move around the LP prices, which is the
check that the pacing rule behaves like the exact optimum.

### cost_at_risk.png
![cost_at_risk](../outputs/cost_at_risk.png)

Same decisions, random outcomes: distributions of the two-batch total cost when fraud outcomes are drawn from the
decision-time probabilities, for no action, Policy A and Policy B; dashed lines are the realised costs. Legend gives
each policy's 95% CVaR (Policy B 74,259, Policy A 96,547, no action 128,219).

### value_of_auc.png
![value_of_auc](../outputs/value_of_auc.png)

Policy B's two-batch cost as the scores are degraded with noise on the logit (ROC-AUC falling to the right), with
prices re-tuned on equally noisy hold-out scores. The slope is what model quality is worth: about 1,545 credits per
+0.01 ROC-AUC per 20,000 payments.

### sprt_switch.png
![sprt_switch](../outputs/sprt_switch.png)

The basic Wald SPRT on the verification challenge-failure rate (alpha = beta = 5%). Left: probability that the test
says "switch" for each true verification effectiveness. Right: median and 90th-percentile days to a decision (median
about 4 days at 30%). Note: this is not the headline figure - the headline 8.2 days is the score-conditioned, baselined
SPRT at alpha 0.01 from the same notebook part (see [`docs/results.md`](results.md)).
