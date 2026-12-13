# AI system inventory entry: TriageIQ

| Field | Entry |
|---|---|
| Inventory ID | AI-003 |
| System name | TriageIQ (claims triage model) |
| Organisation | Thames Mutual Insurance Ltd (fictional) |
| Status | In production since 2024. Current version 2.3, deployed March 2026 |
| Business owner | Head of Claims |
| Model owner (developer) | Head of Data & Analytics |
| Independent validation | Model Risk Manager (second line) |
| Approval body | AI & Model Governance Forum (chaired by the Chief Risk Officer) |
| Risk tier (internal) | **Tier 2: material customer impact, human in the loop for adverse outcomes** |
| Linked risks | [R-12](../02-risk-register/risk-register.csv) (fairness), R-08 (logging gap for the data science subscription, NC-04) |
| Last reviewed | 11 December 2026 |

## Purpose and intended use

At first notification of loss, TriageIQ scores each new home and motor claim
and recommends one of four handling routes in ClaimsHub:

| Route | Share of claims (2026) | What happens next |
|---|---|---|
| **Fast-track** | 9% | Glass-only motor claims up to £350 with a low fraud score are paid **without manual review** |
| **Standard** | 63% | Claims handler |
| **Complex** | 21% | Senior handler (injury, large loss, liability dispute) |
| **Refer to Counter-Fraud** | 7% | Human fraud investigator reviews. The model never declines a claim |

**Out of scope / prohibited uses** (documented): declining claims, setting
settlement amounts, pricing or underwriting, and any decision about an
employee.

## Technical profile

| Item | Detail |
|---|---|
| Model type | Gradient-boosted decision trees (two models: complexity and fraud indicator) plus routing rules |
| Training data | About 210,000 closed claims, 2019–2024, pseudonymised. Labels: handling outcome and confirmed fraud |
| Key features | Claim type and cover, reporting delay, time since policy inception, prior claims, vehicle group, third-party involvement, injury reported (yes/no), **postcode district risk band**, document metadata |
| Excluded features | Name, sex, ethnicity, nationality, date of birth, and driver age band (removed in v2.0) |
| Hosting | Azure Machine Learning managed endpoint, UK South. Called by ClaimsHub through an API |
| Volume | About 62,000 claims scored a year |
| Explainability | Top five feature contributions (SHAP values) stored with each score, but **not shown to handlers** |
| Human oversight | Handlers can override any route except Fast-track after payment. Override rate 6.2%, and **1.1% for Refer to Counter-Fraud** |
| Monitoring | Monthly drift (population stability index, KRI-12: 0.08, green). Quarterly AUC. **No fairness monitoring** |
| Retraining | Annual. Last validation February 2026 |
| Suppliers | Microsoft Azure (platform). No third-party model or data |

## Data protection

| Item | Detail |
|---|---|
| Personal data | Claimant and third-party data. **Special category data** (injury indicator) and **criminal offence data** (motoring convictions in prior claims history) |
| Lawful basis | Performance of the insurance contract and legitimate interests. UK GDPR Article 9 and DPA 2018 Schedule 1 conditions, including the insurance condition, as recorded by the DPO |
| DPIA | DPIA-2024-007 approved for v1.0. **Not updated for v2.0 to v2.3** |
| Automated decisions | Fast-track payments are made without human review but are favourable to the customer. Adverse outcomes (delay through fraud referral) always involve a human decision. The DPO is to confirm the position under the UK GDPR automated decision-making rules as amended by the Data (Use and Access) Act 2025 |
| Customer information | Privacy notice says "we use automated tools to help process claims". No route-level explanation |

## Classification

| Framework | Classification | Detail |
|---|---|---|
| Internal model risk tiering | Tier 2 | |
| EU AI Act | Likely out of territorial scope. If in scope, not high-risk under Annex III | [eu-ai-act-classification-note.md](eu-ai-act-classification-note.md) |
