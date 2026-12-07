**Launch recommendation: Policy B** (expected value + shadow prices). On the unseen month it costs **54,594** credits vs
69,288 for amount-blind risk bands and 96,857 with no action (**44% cheaper than doing nothing**). Deciding online,
with no look-ahead, it captures **99.2% of the exact LP upper bound** on expected saving; its realised cost is within
0.0% of the hindsight schedule (realised cost also depends on which payments turn out to be fraud). Ranking by expected loss
(p x amount) rather than by score is what separates B from A: a diagnostic A+ that is paced like B but amount-blind costs
67,076, so of B's 14,694-credit advantage over A, 2,212 comes from pacing / using the budget and 12,482
from using the amount. High-certainty guard (never approve p >= 0.9): rejected: it raised the training hold-out cost by 2.3% (a small-amount near-certain fraud is cheaper to absorb than the verification slot it would take from a larger one).
**Customer friction (disclosed):** B intervenes on more legitimate customers than A (347 vs 193 reviews +
verifications over 20,000 payments, friction 646 vs 386 credits - already inside the total cost). It also
intercepts *fewer* frauds (226 vs 327) but larger ones, so residual fraud loss falls from 68,214 to 53,060:
the case scores money lost, not fraud counts.

**Peak period - feasible adjustment:** re-price verification at 30% and re-tune the shadow prices on the training hold-out
(same code, new beliefs; chosen before looking at the validation month). On the unseen month it costs **61,852** vs **61,562**
for the unchanged policy (costs 290 more, 0.5% - inside single-month
label noise); we report it as measured rather than swap in a rule picked on validation. **Launch decision for the peak:** keep the
base policy (it already respects the 60-review cap) and re-price only when the switch signal below fires. The peak itself costs
**6,968** credits (+13%) over the base month. Almost all of that comes from weaker verification: the review cap of 60 alone costs
nothing on the unseen month (Policy B used 48 and 57 of the 60 reviews in the two batches - close to the ceiling in
batch 2), and on the higher-fraud training hold-out the 60-review cap costs +0.0% with 48, 51
reviews per batch - the pacing rule throttles reviews instead of running out.
**What we sacrifice (launch policy = B unchanged):** we keep almost the same interventions (226 -> 226 frauds
intercepted, 468 -> 468 verifications, 105 -> 105 reviews) but every verified fraud now keeps 70% of its loss
instead of 45%: residual fraud loss rises from 53,060 to 60,028. We accept that loss rather than move budget, because the
re-priced alternative (392 verifications, 115 reviews, 212 frauds intercepted, residual 60,466) gives up
coverage of mid-size frauds and is not cheaper on the unseen month; the best any schedule could do on these scores is only
1.6% better than the launch policy.

**Switch signal (observable in real time) - two different triggers:**
* *Operational alert:* a fall of verification effectiveness to ~30% is an incident with the verification provider, not a pricing
  problem - at 30% re-pricing saves only 0.3% on the training hold-out. The leading indicator is the verification
  challenge-failure rate (chargebacks take 30-90 days and confirm later). A Wald sequential test on that rate, conditioned on each verified payment's own fraud probability (5% / 5% errors), raises the alert in a median of **4.1 days** if effectiveness has really fallen to 30%; conditioning keeps false alarms at 6% when a peak dilutes fraud among verified payments (naive fixed-share design: 97%). It detects sustained shifts, not one-day flash peaks, and needs the legitimate-abandonment rate tracked separately (a spike to 5% alone gives 3% false alarms). The test is baselined on the first 150 verifications after launch (~10 days) and run at alpha 0.01, chosen so that even with 1.18x over-stated scores false alarms stay at 7% (detection 87%, median 8.2 days after the baseline; without the baseline: 23%; Part 5b).
* *Capacity switch (policy action):* the forecast review capacity is fed into the pacing cap the same day. Re-tuning the prices as well paid 3.8% on the training hold-out at 30 reviews per 10k but -0.2% on the unseen month, so it stays a monitored option, not a rule.
* *Price switch:* **none** - re-pricing never saves 2% of cost on the training hold-out, even if verification fell to 10% effectiveness, so prices stay put.
  A reviewer-capacity forecast of 60 needs no switch either (the policy is already feasible under it).

**Uncertainty:** B minus A = -14,694 credits, 95% client-cluster bootstrap interval [-21,474, -8,877]; under the model's own beliefs B is cheaper than A in 100.0% of simulated months and has the lowest 95% CVaR (74,259).

**Refresh plan (two speeds, because chargebacks take 30-90 days):** *fast* - weekly re-calibration of the probability level
from outcomes that arrive at once (manual-review verdicts, verification challenge results) plus the label-free fraud-rate tracker;
*slow* - full retraining once chargebacks for a period have matured (60-90 days). Ranking decays inside a month (Part 4b weekly
table), which is why the level and the queue prices are refreshed fast and the trees slowly.

**Note on terms:** "total expected cost" follows the case definition (residual fraud loss + operating + friction, scored with the
actual labels). The hindsight schedule maximises *expected* saving on the scores, so a realised cost can land slightly either side of it.