# AI risk assessment: TriageIQ against the NIST AI RMF 1.0

| | |
|---|---|
| System | TriageIQ v2.3 ([inventory entry](ai-system-inventory-triageiq.md)) |
| Framework | NIST AI Risk Management Framework 1.0 (NIST AI 100-1, January 2023) |
| Scoring | Thames Mutual 5×5 method ([Project 2](../02-risk-register/risk-methodology.md)). Current residual scores |
| Assessed by | GRC Analyst, with the Head of Data & Analytics and the Model Risk Manager |
| Date | December 2026 |

## 1. Function-level summary

| Function | What good looks like | Current state | Rating |
|---|---|---|---|
| **GOVERN** | Policies, accountability, roles for human oversight, AI inventory, third-party AI policy | Forum and approval process exist. Inventory exists (GOVERN 1.6). AI Acceptable Use Policy is overdue for review (OFI-03). Roles for human oversight of routes not defined in procedures (GOVERN 3.2) | Partial |
| **MAP** | Intended purpose and context documented, impacts on individuals and groups identified | Purpose and prohibited uses documented (MAP 1.1). Impacts on customer groups not assessed; DPIA out of date (MAP 5.1) | Partial |
| **MEASURE** | Validity, reliability, fairness, explainability, privacy and security measured and tracked | Accuracy and drift measured (KRI-12). **No fairness testing** (MEASURE 2.11). Explanations computed but not used (MEASURE 2.9). Data science subscription not in SIEM (MEASURE 2.7, NC-04) | **Weak** |
| **MANAGE** | Risks prioritised and treated, post-deployment monitoring, ability to disengage | Fallback to manual routing exists and was tested in 2025 (MANAGE 2.4). Post-deployment monitoring covers drift but not outcomes (MANAGE 4.1) | Partial |

## 2. Risk register (AI-specific)

The NIST AI RMF characteristics of trustworthy AI are used as risk
categories.

| Ref | Risk (cause – event – consequence) | Trustworthiness characteristic | L | I | Score | Key existing controls | Treatment |
|---|---|---|---|---|---|---|---|
| AIR-01 | Because postcode district risk band can act as a proxy for ethnicity and fairness is not tested, the model refers some groups to Counter-Fraud more often, resulting in slower settlement, unfair outcomes under the Consumer Duty and possible indirect discrimination | Fair, with harmful bias managed | 3 | 4 | **12** | Human investigator decides on fraud. Protected characteristics excluded as features | Quarterly fairness testing of referral rates by proxy group (using ONS area-level data); test removing or coarsening postcode band; set a disparity threshold that triggers review |
| AIR-02 | Because claims patterns have shifted since 2024 (for example electric vehicle repair costs, weather events), model accuracy degrades, resulting in mis-routed claims and handling delays | Valid and reliable | 3 | 3 | 9 | Monthly drift monitoring. Annual retraining | Add outcome-based monitoring (re-routing rate, time to settle by route). Trigger retraining on drift threshold |
| AIR-03 | Because handlers see only the route and rarely override fraud referrals (1.1%), human review becomes a rubber stamp, resulting in automation bias and loss of meaningful oversight | Accountable and transparent | 3 | 3 | 9 | Override function. Investigator review | Show top reasons to handlers. Sample-check referrals that are closed as "no fraud". Training on automation bias |
| AIR-04 | Because route explanations are not recorded in a form staff can use, complaint handlers cannot explain why a claim was delayed, resulting in upheld complaints and Financial Ombudsman Service findings | Explainable and interpretable | 3 | 3 | 9 | SHAP values stored | Plain-English reason codes in ClaimsHub. Complaint-handling guidance |
| AIR-05 | Because Fast-track pays glass claims without review, organised fraud that learns the threshold receives payments, resulting in financial loss | Secure and resilient | 3 | 2 | 6 | £350 cap. Fraud score gate. Post-payment sampling | Monitor fast-track claim clustering. Vary sampling rate |
| AIR-06 | Because the data science subscription that hosts training data and the endpoint is not monitored by the SIEM (NC-04), data poisoning or model tampering goes undetected, resulting in manipulated outcomes or a breach of special category data | Secure and resilient | 2 | 4 | 8 | Private endpoint. Role-based access. Defender for Cloud | Onboard to Sentinel (in progress). Training data integrity checks. Model registry with signed versions |
| AIR-07 | Because the DPIA was not updated for v2.0 to v2.3 and training data retention is not defined, processing of special category data may exceed what was assessed, resulting in a UK GDPR compliance gap | Privacy-enhanced | 3 | 3 | 9 | Pseudonymised training data. Original DPIA | Update the DPIA. Define training data retention. DPO view on automated decision-making |
| AIR-08 | Because partners and regulators increasingly ask about AI use, inconsistent or overstated answers create misrepresentation and partner trust risk | Accountable and transparent | 2 | 3 | 6 | Approved answer [AL-38](../06-third-party-and-customer-assurance/answer-library.csv) | Keep AL-38 aligned with this inventory entry, reviewed every 6 months |

**Overall:** highest residual risk is **AIR-01 at 12 (High)**. This is
higher than the score for R-12 in the cyber risk register (9), because no
fairness evidence exists to support a lower likelihood. **Recommendation:
re-score R-12 to 12 at the February 2027 review**, which requires an
Executive Risk Committee-approved treatment plan.

## 3. Priority actions

| # | Action | NIST AI RMF reference | Owner | Due |
|---|---|---|---|---|
| 1 | Fairness testing framework and first quarterly results | MEASURE 2.11 | Head of Data & Analytics | Mar 2027 |
| 2 | Update the DPIA and confirm the automated decision-making position | MEASURE 2.10, MAP 5.1 | DPO | Mar 2027 |
| 3 | Reason codes visible to handlers and complaints team | MEASURE 2.9 | Head of Claims | Jun 2027 |
| 4 | Outcome-based post-deployment monitoring dashboard | MANAGE 4.1 | Head of Data & Analytics | Jun 2027 |
| 5 | Documented human oversight roles and override expectations | GOVERN 3.2 | Head of Claims | Mar 2027 |
| 6 | Data science subscription onboarded to Sentinel | MEASURE 2.7 | Security Operations Lead | Apr 2027 (NC-04) |

Subcategory references are given to show where each gap sits in the
framework. They should be checked against the current NIST AI RMF Playbook
before reuse.
