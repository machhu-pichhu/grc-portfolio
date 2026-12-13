# Project 2 – Cyber risk register (15 risks)

> Fictional case study: [Thames Mutual Insurance Ltd](../case-study/company-profile.md).
> All company details, scores and findings are invented.

## Scenario

Thames Mutual's cyber risk register is reviewed every quarter by the
Information Security Steering Group and reported to the Executive Risk
Committee. As the GRC Analyst, I ran the November 2026 review. That meant
rewriting vague risks as proper risk statements, rescoring them against the
approved methodology, bringing in the findings from the ISMS internal audit
([Project 3](../03-iso27001-soa-audit/)), and setting up key risk indicators
(KRIs) so the committee can see when a risk is moving.

## What I produced

| File | Contents |
|---|---|
| [risk-register.csv](risk-register.csv) | 15 risks with cause–event–consequence statements, owners, inherent, current residual and target scores, treatment decisions, planned actions with due dates, ISO 27001:2022 Annex A mapping and linked KRIs |
| [risk-methodology.md](risk-methodology.md) | Scoring method aligned to NIST SP 800-30 Rev. 1: likelihood and impact scales, rating bands, risk appetite and treatment options |
| [kri-dashboard.csv](kri-dashboard.csv) | 12 key risk indicators with definitions, data sources, red/amber/green thresholds and current values |
| [risk-heatmap.png](risk-heatmap.png) | Inherent vs current residual 5×5 heatmap |
| [scripts/generate_heatmap.py](scripts/generate_heatmap.py) | Builds the heatmap straight from the CSV, so the picture always matches the register |

![Risk heatmap](risk-heatmap.png)

## Method

1. **Identify:** I started from the asset and service inventory in the
   [company profile](../case-study/company-profile.md) (Tier 1 systems and
   important business services) and threat intelligence relevant to UK
   insurers: ransomware, payment diversion fraud, supplier compromise, insider
   sale of accident data, and cloud misconfiguration.
2. **Analyse:** each risk is a single *cause – event – consequence*
   statement, scored for likelihood and impact on 5-point scales that map to
   NIST SP 800-30 qualitative levels. Impact takes the highest of five
   dimensions (financial, customer/data, operational, regulatory,
   reputational) and is tied to the important business service impact
   tolerances.
3. **Evaluate:** current residual scores are compared with the Board's
   appetite (15+ outside appetite, 10–14 needs an approved plan).
4. **Treat:** each risk has a decision (treat, tolerate, transfer or
   terminate), named actions with an action owner and due date, a target
   score, and the ISO 27001:2022 Annex A controls that address it. Every
   control listed is marked applicable in the
   [Statement of Applicability](../03-iso27001-soa-audit/soa.csv).
5. **Monitor:** 12 KRIs with thresholds give early warning. Each KRI links
   back to one or more risks.

## Key findings

- **Two risks are outside appetite** and need escalation to the Board Risk
  Committee:
  - **R-01 Ransomware** (residual 15): push-based MFA on some admin accounts
    (KRI-03 at 72% phishing-resistant coverage) and a PolicyCore recovery time
    of 31 hours against a 24-hour objective.
  - **R-03 Tier 1 supplier compromise** (residual 15): the internal audit found
    that a claims document supplier was piloted with live claims data before
    any security assessment (major nonconformity NC-01). The retrospective
    assessment is in [Project 6](../06-third-party-and-customer-assurance/).
- **Eight risks are High (10–14)** and need treatment plans approved by the
  Executive Risk Committee. Most come down to three recurring themes:
  **identity** (R-02, R-07), **visibility** (R-08 logging gaps, R-04 cloud
  posture) and **recovery** (R-09).
- **Seven of the 12 KRIs are red or worsening.** The most useful early
  warnings are KRI-02 (internet-facing vulnerabilities past SLA) and KRI-07
  (log source coverage, 88%).
- **R-12 (AI claims triage fairness)** is currently Medium but has the weakest
  monitoring. It is the subject of [Project 10](../10-ai-governance/).
- **R-15 (quantum "harvest now, decrypt later")** is low-likelihood but the
  claims data it covers is kept for a long time. Treatment starts with a
  cryptographic inventory, building on my MSc research
  ([PQCost](https://github.com/machhu-pichhu/PQCOST)).
- If all planned actions are delivered by September 2027, **every risk falls
  to 9 or below** (within appetite).

## Design choices worth noting

- **Residual scores only count controls that have been shown to work.**
  Where the internal audit found that a control was not operating (access
  reviews, restore tests, log ingestion), I did not reduce the score for it.
- **Owners are senior role holders** (for example Head of Claims for payment
  fraud), not the security team. The security team supports, but the
  business owns the risk.
- **Tolerate is a real decision:** R-10 (payment page skimming) is within
  appetite because of the PCI DSS v4.0.1 controls 6.4.3 and 11.6.1. Accepting
  it is recorded with a review date instead of creating more actions.

## What I'd do next

- Add **quantified ranges** (for example FAIR-style annual loss estimates)
  for the two Very High risks, to support the Board's funding decision.
- Bring the register into a **GRC tool** so that actions, KRIs and audit
  findings update automatically, rather than being reconciled by hand.
- Run a **bow-tie analysis** for R-01 to show which preventive and recovery
  controls carry the most weight.
- Connect the register to the planned **NIST CSF 2.0 gap assessment**
  (Project 1) so that roadmap items are prioritised by risk reduction.
