# Cyber risk assessment methodology

| Document control | |
|---|---|
| Organisation | Thames Mutual Insurance Ltd (fictional) |
| Reference | Summary of ISMS-PRO-01 Risk Assessment and Treatment Methodology |
| Owner | Information Security & GRC Manager |
| Approved by | Information Security Steering Group |
| Version / date | 3.1, March 2026 |

## 1. Purpose and alignment

This methodology is used to identify, analyse, evaluate and treat information
security risks for the ISMS (ISO/IEC 27001:2022 clauses 6.1.2, 6.1.3, 8.2 and
8.3). The analysis approach follows **NIST SP 800-30 Rev. 1**, *Guide for
Conducting Risk Assessments*:

- Risks are built from a **threat source and threat event**, the
  **vulnerability or predisposing condition** it exploits, and the **adverse
  impact** that follows. In the register this becomes a single
  *cause – event – consequence* statement.
- Likelihood and impact are rated on five-level scales that map onto the
  NIST SP 800-30 qualitative values (Very Low, Low, Moderate, High, Very
  High), and risk is determined by combining the two, as in its likelihood,
  impact and risk determination tables (Appendices G to I).
- Thames Mutual uses a **semi-quantitative** version (1 to 5, score = L × I)
  so that results can be compared with the enterprise risk framework run by
  the Chief Risk Officer.

## 2. Writing a risk statement

Each risk is one sentence in the form:

> **Because** [cause: threat source plus vulnerability or condition],
> **[event]** happens, **resulting in** [consequence for customers, the
> business and regulators].

A good statement names a specific asset or service, is testable by a control,
and is written so an owner can act on it. "Cyber attack" is not a risk
statement; "Because admin accounts still use push MFA, a ransomware group
encrypts PolicyCore, resulting in loss of IBS-1 beyond tolerance" is.

## 3. Likelihood scale (12-month horizon)

| Score | Rating | NIST SP 800-30 equivalent | Guide |
|---|---|---|---|
| 1 | Rare | Very Low | Less than 5% chance in 12 months. No known occurrence in the sector |
| 2 | Unlikely | Low | 5–20%. Has happened in the sector but needs unusual capability or conditions |
| 3 | Possible | Moderate | 20–50%. Seen in UK financial services in the last two years. Controls partly effective |
| 4 | Likely | High | 50–80%. Common attack pattern. Known weakness or control gap at Thames Mutual |
| 5 | Almost certain | Very High | More than 80%, or already happening (for example daily phishing) |

Likelihood is rated for the **threat event leading to the adverse impact**,
not just for an attempt. Threat intelligence from the MSSP, the NCSC and the
sector (for example cross-market exercises and information-sharing groups)
is used as input.

## 4. Impact scale

Rate each dimension and use the **highest**.

| Score | Rating | Financial | Customers and data | Operational | Regulatory and legal | Reputation |
|---|---|---|---|---|---|---|
| 1 | Minimal | < £50k | Fewer than 100 records. No harm likely | Minor internal disruption | No reporting required | No external interest |
| 2 | Minor | £50k – £250k | 100 – 1,000 records, low sensitivity | An IBS degraded, well within tolerance | Internal breach log only | Local or social media, short-lived |
| 3 | Moderate | £250k – £1m | 1,000 – 10,000 records, or any special category data | An IBS disrupted for up to half its impact tolerance | Notifiable to the ICO, or reportable to the FCA/PRA | National trade press. Partner concern |
| 4 | Major | £1m – £5m | 10,000 – 100,000 records, or special category data at scale | An IBS disrupted close to its impact tolerance | Regulatory investigation likely | National media. A partner reviews the relationship |
| 5 | Severe | > £5m | More than 100,000 records | Impact tolerance breached | Enforcement action, fine or skilled person review (s166) | Sustained national coverage. Loss of partners |

## 5. Risk rating and appetite

| Score | Rating | Action required (Board-approved appetite) |
|---|---|---|
| 15 – 25 | **Very High** | Outside appetite. Escalate to the Board Risk Committee with a funded treatment plan. Monthly tracking at ERC |
| 10 – 14 | **High** | Treatment plan approved by the Executive Risk Committee. Reviewed monthly by the ISSG |
| 5 – 9 | **Medium** | Owner may accept or treat. Reviewed quarterly |
| 1 – 4 | **Low** | Accept and monitor. Reviewed annually |

## 6. Three scores per risk

| Score | Meaning |
|---|---|
| **Inherent** | The risk with no controls in place. Shows why the risk matters and which controls are key |
| **Current residual** | The risk with controls that exist **and have been shown to work** (for example in control testing or audit). Controls that are designed but not yet operating do not reduce the score |
| **Target residual** | The expected score once planned actions are complete. Must be within appetite |

## 7. Treatment options

| Option | Used when |
|---|---|
| **Treat** | Add or improve controls to reduce likelihood or impact |
| **Tolerate (accept)** | Residual is within appetite, or the cost of treatment outweighs the benefit. Must be signed by the risk owner, with a review date |
| **Transfer** | Share the financial impact, for example through cyber insurance or contract terms. Does not transfer accountability or regulatory responsibility |
| **Terminate** | Stop or remove the activity or asset that creates the risk |

Each treated risk is linked to ISO/IEC 27001:2022 Annex A controls. Any
control that treats a risk must be marked applicable in the Statement of
Applicability ([Project 3](../03-iso27001-soa-audit/soa.csv)).

## 8. Roles

| Role | Responsibility |
|---|---|
| Risk owner (senior manager) | Accountable for the risk, approves treatment and acceptance |
| Action owner | Delivers the planned control by the due date |
| GRC Analyst | Facilitates workshops, maintains the register, tracks actions and KRIs |
| Information Security & GRC Manager | Quality checks scoring for consistency across risks |
| Head of Operational Risk (second line) | Challenges scores and links cyber risks to the enterprise risk register |

## 9. Review cycle

- The full register is reviewed **quarterly** at the ISSG and reported to the
  Executive Risk Committee.
- A risk is reassessed straight away after a significant incident, audit
  finding, major change or new threat intelligence.
- KRIs are reported monthly. A KRI turning red triggers a review of its linked
  risks.
