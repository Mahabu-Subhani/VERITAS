## Report 1 - highest-risk payments
_Model: out-of-time demo model (trained on days 1-121 only, history up to day 121; these payments are unseen by it)._

**Engine:** Gemini `gemini-2.5-flash` - output recorded live on 2026-11-22 16:03 UTC for this exact evidence, replayed because no GEMINI_API_KEY is set (add the key to call Gemini live)  
**Batch summary:** All three payments exhibit very high fraud scores and flags, indicating high risk. Payments 3415461 and 3452731 are approved by policy due to negative net values for other actions, and will be logged for monitoring. Payment 3468450 is recommended for verification by policy due to a positive net value. The analyst should prioritize transaction 3468450 for immediate action.

---
### Payment 3415461 - HIGH risk - recommend **approve**
Model score **0.998** (flag 1), policy action **approve** (highest net value wins: approve 0.00, verify -1.57, review -52.20 -> approve). This payment has a very high fraud score and flag, driven by multiple masked count and engineered features, despite the policy recommending approval due to low expected savings.
**Observations (evidence)**
- A very high fraud score of 0.9978 and a fraud flag of 1 indicate a high risk level. _[model_output.fraud_score, model_output.fraud_flag]_
- The payment amount is low at 35.412, placing it in the 19.5th percentile. _[payment.amount, payment.amount_percentile]_
- The transaction occurred in the early morning at hour 5.0. _[payment.hour_of_day]_
- Both the purchaser and recipient emails are from gmail.com. _[payment.purchaser_email, payment.recipient_email]_
- The device used is mobile with a mobile safari generic browser. _[payment.device_type, payment.browser]_
- Significant risk drivers include high values for masked count features C1 (116.0) and C12 (83.0), and engineered Vesta features V258 (15.0), V187 (3.0), and V257 (5.0). _[risk_drivers_up]_
**Assumptions**
- The high values for masked count features C1 and C12 suggest unusual activity patterns associated with this transaction, which is plausible given the high fraud score.
- The early morning transaction time (hour 5.0) could indicate activity outside typical user behavior, which is plausible given the high fraud score.
**Missing information**
- device information is missing, which limits the ability to assess the specific device characteristics contributing to risk.
**Rationale:** The policy recommends approval as it yields the highest net value (0.00) compared to verification (-1.57) and review (-52.20). The expected saving if reviewed (27.8) is below the shadow price for review (80.0), and expected saving if verified (18.43) is below the shadow price for verify (20.0).  
**Next steps:** The policy approves this payment because its expected saving is below the price of a scarce slot (small exposure: 35.412), and the payment is logged for post-hoc monitoring because fraud_flag is a monitoring signal. This does not add a manual review.
_Grounding audit passed: 10/10 numbers traced to the evidence, 10/10 citations valid._
---
### Payment 3452731 - HIGH risk - recommend **approve**
Model score **0.998** (flag 1), policy action **approve** (highest net value wins: approve 0.00, verify -4.67, review -57.27 -> approve). This payment exhibits a very high fraud score and flag, driven by multiple masked count and engineered features, but the policy recommends approval due to negative net values for other actions.
**Observations (evidence)**
- A very high fraud score of 0.9983 and a fraud flag of 1 indicate significant risk. _[model_output.fraud_score, model_output.fraud_flag]_
- The payment amount is low at 29.757, placing it in the 14.0th percentile. _[payment.amount, payment.amount_percentile]_
- The transaction occurred in the evening at hour 19.0. _[payment.hour_of_day]_
- Both the purchaser and recipient emails are from gmail.com. _[payment.purchaser_email, payment.recipient_email]_
- The device used is a desktop with Chrome 65.0 browser. _[payment.device_type, payment.browser]_
- Key risk drivers include masked count features C1 (32.0), C12 (28.0), C11 (28.0), C13 (1.0), and engineered Vesta feature V258 (3.0). _[risk_drivers_up]_
**Assumptions**
- The elevated values for masked count features C1, C12, C11, and C13 suggest unusual transaction patterns, which is plausible given the high fraud score.
**Missing information**
- device information is missing, which limits the ability to assess specific device characteristics.
**Rationale:** The policy recommends approval as it yields the highest net value (0.00) compared to verification (-4.67) and review (-57.27). The expected saving if reviewed (22.73) is below the shadow price for review (80.0), and expected saving if verified (15.33) is below the shadow price for verify (20.0).  
**Next steps:** The policy approves this payment because its expected saving is below the price of a scarce slot (small exposure: 29.757), and the payment is logged for post-hoc monitoring because fraud_flag is a monitoring signal. This does not add a manual review.
_Grounding audit passed: 11/11 numbers traced to the evidence, 10/10 citations valid._
---
### Payment 3468450 - HIGH risk - recommend **verify**
Model score **0.998** (flag 1), policy action **verify** (highest net value wins: approve 0.00, verify 32.07, review 2.84 -> verify). This payment has a very high fraud score and flag, driven by masked count and engineered features, leading the policy to recommend verification due to a positive net value.
**Observations (evidence)**
- A very high fraud score of 0.9978 and a fraud flag of 1 indicate significant risk. _[model_output.fraud_score, model_output.fraud_flag]_
- The payment amount is moderate at 96.708, placing it in the 58.0th percentile. _[payment.amount, payment.amount_percentile]_
- The transaction occurred in the evening at hour 20.0. _[payment.hour_of_day]_
- Both the purchaser and recipient emails are from gmail.com. _[payment.purchaser_email, payment.recipient_email]_
- The device used is a desktop with Chrome 65.0 browser. _[payment.device_type, payment.browser]_
- Significant risk drivers include masked count feature C1 (15.0) and engineered Vesta features V258 (5.0), V44 (6.0), V187 (5.0), and V257 (5.0). _[risk_drivers_up]_
**Assumptions**
- The elevated values for masked count feature C1 and engineered Vesta features suggest unusual transaction patterns, which is plausible given the high fraud score.
**Missing information**
- device information is missing, which limits the ability to assess specific device characteristics.
**Rationale:** The policy recommends verification as it yields the highest net value (32.07) compared to approval (0.00) and review (2.84). The expected saving if verified (52.07) exceeds the shadow price for verify (20.0).  
**Next steps:** Send the verification challenge to the client and act on its result.
_Grounding audit passed: 11/11 numbers traced to the evidence, 10/10 citations valid._

## Report 2 - missing information
_Model: out-of-time demo model (trained on days 1-121 only, history up to day 121; these payments are unseen by it)._

**Engine:** Gemini `gemini-2.5-flash` - output recorded live on 2026-11-22 16:04 UTC for this exact evidence, replayed because no GEMINI_API_KEY is set (add the key to call Gemini live)  
**Batch summary:** Two payments were reviewed. Transaction 3432333 is recommended for verification due to its high fraud score and positive net value for intervention, while transaction 3430989 is approved despite a high fraud flag because its expected saving is below the cost of intervention. Analysts should prioritize transaction 3432333.

---
### Payment 3430989 - HIGH risk - recommend **approve**
Model score **0.700** (flag 1), policy action **approve** (highest net value wins: approve 0.00, verify -14.97, review -73.45 -> approve). The payment has a high fraud score percentile driven by several masked count features, despite a low transaction amount and a debit card, and is approved by policy due to low net value for intervention.
**Observations (evidence)**
- The fraud score is 0.7003, placing it in the 98.5th percentile of recent payments, and the fraud flag is active. _[fraud_score, score_percentile_vs_recent_payments, fraud_flag]_
- The policy recommends approval, as it has the highest net value of 0.00 compared to verification (-14.97) and review (-73.45). _[policy_recommendation.action, net_value_if_approved, net_value_if_verified, net_value_if_reviewed]_
- The payment amount is 17.214, which is in the 4th percentile of all payments. _[amount, amount_percentile]_
- The purchaser and recipient emails both use the 'gmail.com' domain. _[purchaser_email, recipient_email]_
- The client profile is linked, and this is the first payment seen from this device for the client, with one payment in the last 24 hours and one distinct email used. _[profile_linked, first_time_this_device_for_client, payments_last_24h, distinct_emails_for_client]_
- Several masked count features (C1, C12, C8, C11, C4) have high values (136.0, 83.0, 109.0, 83.0, 24.0 respectively) and positively impact the fraud risk. _[C1, C12, C8, C11, C4, impact_log_odds]_
- A masked elapsed-time feature (ca_fp_mean_D4), the debit card type (card6), a masked count feature (C14), the transaction amount (TransactionAmt), and an engineered Vesta feature (uid_fp_mean_V312) negatively impact the fraud risk. _[ca_fp_mean_D4, card6, C14, TransactionAmt, uid_fp_mean_V312, impact_log_odds]_
**Assumptions**
**Missing information**
- entire identity / device record (limits understanding of device and identity context)
- device information (limits understanding of device specifics)
- device type (limits understanding of device category)
- browser (id_31) (limits understanding of browser used)
**Rationale:** The policy recommends approval because it yields the highest net value (0.00) compared to verification (-14.97) and review (-73.45). Although the fraud score is high (98.5th percentile) and the fraud flag is active, the expected saving from intervention is lower than the capacity cost.  
**Next steps:** The payment is approved by policy, but since fraud_flag is 1, it is logged for post-hoc monitoring due to its small exposure of 17.214. No immediate manual action is required.
_Grounding audit passed: 12/12 numbers traced to the evidence, 27/27 citations valid._
---
### Payment 3432333 - HIGH risk - recommend **verify**
Model score **0.813** (flag 1), policy action **verify** (highest net value wins: approve 0.00, verify 7.48, review -36.97 -> verify). This payment has a very high fraud score and is flagged for verification, driven by several masked count features and the use of a credit card, with limited client history available.
**Observations (evidence)**
- The fraud score is 0.8127, placing it in the 99.0th percentile of recent payments, and the fraud flag is active. _[fraud_score, score_percentile_vs_recent_payments, fraud_flag]_
- The policy recommends verification, as it has the highest net value of 7.48 compared to approval (0.00) and review (-36.97). _[policy_recommendation.action, net_value_if_approved, net_value_if_verified, net_value_if_reviewed]_
- The payment amount is 64.554, which is in the 48.5th percentile. _[amount, amount_percentile]_
- The payment was made using a Visa credit card. _[card_network, card_type]_
- The device used is a mobile device, specifically a Lenovo PB2-670Y, and the browser is Chrome 61.0 for Android. _[device_type, device_info, browser]_
- The client profile is not linked, and there is no information on earlier payments, hours since previous payment, amount vs client average, payments in the last 24 hours, first time device for client, or distinct emails for client. _[profile_linked, earlier_payments_seen, hours_since_previous_payment, amount_vs_client_average, payments_last_24h, first_time_this_device_for_client, distinct_emails_for_client]_
- Several masked count features (C1, C13, C11, C8) have values (9.0, 1.0, 9.0, 7.0 respectively) and positively impact the fraud risk, as does the credit card type (card6). _[C1, C13, card6, C11, C8, impact_log_odds]_
- A masked elapsed-time feature (D12), a masked identity/device signal (id_05), the frequency of the card (card1_freq), and a distance feature (dist2) negatively impact the fraud risk. _[D12, id_05, card1_freq, dist2, impact_log_odds]_
**Assumptions**
**Missing information**
- purchaser email domain (limits understanding of purchaser identity)
- recipient email domain (limits understanding of recipient identity)
**Rationale:** The policy recommends verification because it yields the highest net value (7.48) compared to approval (0.00) and review (-36.97). The high fraud score (0.8127) and active fraud flag support the need for intervention.  
**Next steps:** Send the verification challenge to the client and act on its result.
_Grounding audit passed: 13/13 numbers traced to the evidence, 32/32 citations valid._

## Report 3 - low-risk payments
_Model: out-of-time demo model (trained on days 1-121 only, history up to day 121; these payments are unseen by it)._

**Engine:** Gemini `gemini-2.5-flash` - output recorded live on 2026-11-22 16:04 UTC for this exact evidence, replayed because no GEMINI_API_KEY is set (add the key to call Gemini live)  
**Batch summary:** Both payments, 3410808 and 3412156, exhibit very low fraud scores and are recommended for approval by the policy. Payment 3412156 has missing purchaser email information, but this does not alter the low-risk assessment or policy recommendation.

---
### Payment 3410808 - LOW risk - recommend **approve**
Model score **0.000** (flag 0), policy action **approve** (highest net value wins: approve 0.00, verify -22.99, review -84.98 -> approve). This payment has a very low fraud score and is approved by policy.
**Observations (evidence)**
- The fraud score is 0.0004, which is at the 0.5 percentile of recent payments and significantly below the base fraud rate of 0.0355. _[model_output.fraud_score, model_output.score_percentile_vs_recent_payments, model_output.base_fraud_rate]_
- The payment amount is 67.95, which is at the 49th percentile, for product W using a Visa debit card. _[payment.amount, payment.amount_percentile, payment.product, payment.card_network, payment.card_type]_
- The purchaser email domain is hotmail.com. _[payment.purchaser_email]_
- The client profile is linked, with 2 earlier payments seen, and the current payment occurred 127.8 hours after the previous one. _[client_history.profile_linked, client_history.earlier_payments_seen, client_history.hours_since_previous_payment]_
- The current amount is 1.6198 times the client's average amount, with 1 payment in the last 24 hours, no new device for the client, and 1 distinct email used by the client. _[client_history.amount_vs_client_average, client_history.payments_last_24h, client_history.first_time_this_device_for_client, client_history.distinct_emails_for_client]_
- Risk drivers increasing the score include a card + billing region fingerprint average of dist1 (608.5, impact 0.11), a dist1 value of 0.0 (impact 0.1), an amount z-score within client history of 1.2207 (impact 0.098), a card + billing region fingerprint average of id_06 of 0.0 (impact 0.068), and an encoded payment-card attribute (card2) of 535.0 (impact 0.054). _[risk_drivers_up.ca_fp_mean_dist1, risk_drivers_up.dist1, risk_drivers_up.uid_amt_z, risk_drivers_up.ca_fp_mean_id_06, risk_drivers_up.card2]_
- Risk drivers decreasing the score include a masked count feature C13 of 14.0 (impact -0.338), a card2 frequency of 29.0 (impact -0.22), a card + billing region fingerprint average of V283 of 0.36 (impact -0.193), a client profile fingerprint average of amt_cents of 0.95 (impact -0.177), and a client profile fingerprint spread of hour of 11.3725 (impact -0.165). _[risk_drivers_down.C13, risk_drivers_down.card2_freq, risk_drivers_down.ca_fp_mean_V283, risk_drivers_down.uid_fp_mean_amt_cents, risk_drivers_down.uid_fp_std_hour]_
- The policy recommends 'approve' because it has the highest net value (0.00) compared to 'verify' (-22.99) and 'review' (-84.98). _[policy_recommendation.action, policy_recommendation.net_value_if_approved, policy_recommendation.net_value_if_verified, policy_recommendation.net_value_if_reviewed]_
**Assumptions**
- The dist1 value of 0.0, which contributes to increased risk, suggests a specific type of distance, but its exact implication is an inference without further definition.
- The uid_amt_z value of 1.2207 indicates the payment amount is somewhat higher than the client's average, which is a minor risk factor.
**Missing information**
**Rationale:** The model's fraud score is very low (0.0004), and the policy's net value calculation clearly favors 'approve' (0.00) over 'verify' (-22.99) and 'review' (-84.98). The risk drivers pushing the score up are minor compared to those pushing it down.  
**Next steps:** No action required; payment is logged for routine monitoring.
_Grounding audit passed: 33/33 numbers traced to the evidence, 30/30 citations valid._
---
### Payment 3412156 - LOW risk - recommend **approve**
Model score **0.000** (flag 0), policy action **approve** (highest net value wins: approve 0.00, verify -22.99, review -84.99 -> approve). This payment also has a very low fraud score and is approved by policy, despite missing purchaser email information.
**Observations (evidence)**
- The fraud score is 0.0004, which is at the 0.5 percentile of recent payments and significantly below the base fraud rate of 0.0355. _[model_output.fraud_score, model_output.score_percentile_vs_recent_payments, model_output.base_fraud_rate]_
- The payment amount is 30.95, which is at the 15th percentile, for product W using a Visa debit card. _[payment.amount, payment.amount_percentile, payment.product, payment.card_network, payment.card_type]_
- The purchaser email domain is null. _[payment.purchaser_email]_
- The client profile is linked, with 1 earlier payment seen, and the current payment occurred 598.9 hours after the previous one. _[client_history.profile_linked, client_history.earlier_payments_seen, client_history.hours_since_previous_payment]_
- The current amount is 1.1927 times the client's average amount, with 1 payment in the last 24 hours, no new device for the client, and 1 distinct email used by the client. _[client_history.amount_vs_client_average, client_history.payments_last_24h, client_history.first_time_this_device_for_client, client_history.distinct_emails_for_client]_
- Risk drivers increasing the score include a client profile fingerprint average of C2 of 5.0 (impact 0.131), an engineered Vesta feature V82 of 0.0 (impact 0.081), a masked count feature C11 of 4.0 (impact 0.074), a masked count feature C2 of 5.0 (impact 0.066), and a card + billing region fingerprint average of id_06 of 0.0 (impact 0.064). _[risk_drivers_up.uid_fp_mean_C2, risk_drivers_up.V82, risk_drivers_up.C11, risk_drivers_up.C2, risk_drivers_up.ca_fp_mean_id_06]_
- Risk drivers decreasing the score include a masked count feature C13 of 38.0 (impact -0.405), a client profile fingerprint average of C13 of 36.5 (impact -0.231), a card2 frequency of 177.0 (impact -0.18), a card + billing region fingerprint average of V283 of 0.2619 (impact -0.148), and a client profile fingerprint average of dist1 of 6.0 (impact -0.147). _[risk_drivers_down.C13, risk_drivers_down.uid_fp_mean_C13, risk_drivers_down.card2_freq, risk_drivers_down.ca_fp_mean_V283, risk_drivers_down.uid_fp_mean_dist1]_
- The policy recommends 'approve' because it has the highest net value (0.00) compared to 'verify' (-22.99) and 'review' (-84.99). _[policy_recommendation.action, policy_recommendation.net_value_if_approved, policy_recommendation.net_value_if_verified, policy_recommendation.net_value_if_reviewed]_
**Assumptions**
- The absence of a purchaser email domain is a significant piece of missing information, but the policy's recommendation of approval suggests its impact on the overall risk assessment was not sufficient to change the action.
**Missing information**
- purchaser email domain and its impact on identity verification.
**Rationale:** The model's fraud score is very low (0.0004), and the policy's net value calculation clearly favors 'approve' (0.00) over 'verify' (-22.99) and 'review' (-84.99). While the purchaser email domain is missing, the overall risk indicators do not suggest a need to override the policy.  
**Next steps:** No action required; payment is logged for routine monitoring.
_Grounding audit passed: 33/33 numbers traced to the evidence, 30/30 citations valid._