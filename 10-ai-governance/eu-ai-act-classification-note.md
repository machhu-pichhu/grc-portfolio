# EU AI Act classification note: TriageIQ

| | |
|---|---|
| Regulation | Regulation (EU) 2024/1689 (the EU AI Act) |
| System | TriageIQ claims triage model ([inventory entry](ai-system-inventory-triageiq.md)) |
| Prepared for | AI & Model Governance Forum |
| Date | December 2026 |
| Status | **GRC view for discussion, not legal advice.** To be confirmed by General Counsel |

## 1. Question

Does the EU AI Act apply to TriageIQ and, if it did, how would the system be
classified?

## 2. Territorial scope

- Thames Mutual is a UK company that sells only to UK residents and has no EU
  establishment.
- The Act can apply to providers and deployers outside the EU where the
  **output of the AI system is used in the EU** (Article 2(1)(c)).
- TriageIQ's outputs (claim routes) are used by Thames Mutual staff in the
  UK to handle UK policies.

**View:** the Act is **unlikely to apply** to TriageIQ today. Points for
General Counsel to confirm:

1. Claims arising in the EU (for example a UK-insured car damaged while
   driving in France) are still handled and decided in the UK. Confirm
   this does not count as output "used in the Union".
2. Whether any partner or service provider based in the EU uses TriageIQ
   outputs.
3. Re-check if Thames Mutual sells to EU residents, opens an EU branch, or
   licenses the model to others.

## 3. Classification if the Act did apply

| Test | Assessment | Result |
|---|---|---|
| Is it an "AI system" (Article 3(1))? | Machine-based, infers from inputs how to generate outputs (scores and recommendations) that influence decisions | **Yes** |
| Prohibited practice (Article 5)? | Not social scoring, manipulation, exploitation of vulnerabilities, biometric categorisation or any other listed practice | **No** |
| High-risk through Annex I (product safety)? | Not a safety component of a regulated product | **No** |
| High-risk through Annex III? | Annex III point 5 covers access to essential private and public services. For insurance it lists only **risk assessment and pricing for natural persons in life and health insurance**. TriageIQ is claims handling for **home and motor** insurance, so it is not listed. It is also not creditworthiness assessment or the evaluation of public benefits | **No** |
| Transparency obligations (Article 50)? | Does not interact directly with people as a chatbot, and does not generate synthetic content or perform emotion recognition | **No** |
| AI literacy (Article 4) | Applies to all providers and deployers within scope | Would apply |

**Classification if in scope: minimal risk.** The main obligation would be
AI literacy for staff who operate and oversee the system.

**What would change this:** using TriageIQ, or a similar model, for **life
or health insurance pricing or risk assessment**, or for credit decisions
such as premium finance affordability. Either would probably be high-risk
under Annex III and bring requirements for risk management, data
governance, technical documentation, logging, human oversight, accuracy and
robustness, and (for providers) conformity assessment.

## 4. Timing caveat

The Act entered into force on 1 August 2024 and applies in stages:
prohibitions and AI literacy from 2 February 2025, general-purpose AI model
obligations from 2 August 2025, and most other provisions, including
Annex III high-risk requirements, from 2 August 2026, with some later dates.
In November 2025 the European Commission proposed changes, through its
"Digital Omnibus" package, that would delay some high-risk obligations.
**The current position should be checked before relying on these dates.**

## 5. UK position (the rules that do apply)

The UK has no AI-specific statute. The UK approach relies on existing
regulators applying five cross-sector principles: safety, security and
robustness; transparency and explainability; fairness; accountability and
governance; and contestability and redress. For TriageIQ the relevant rules
are:

| Requirement | Relevance to TriageIQ |
|---|---|
| FCA Consumer Duty | Claims handling must deliver good outcomes. Fraud referrals that slow down settlement for some groups are a foreseeable harm (AIR-01) |
| UK GDPR and DPA 2018, as amended by the Data (Use and Access) Act 2025 | Lawful basis and special category conditions; automated decision-making safeguards; DPIA. The DPO is confirming the position for Fast-track and routing (AIR-07) |
| Equality Act 2010 | Indirect discrimination through proxy variables such as postcode (AIR-01) |
| PRA model risk management principles (SS1/23) | Written for banks, not insurers. Thames Mutual uses it voluntarily as good practice for model validation and governance |
| ICO guidance on AI and data protection | Fairness, explainability and DPIA expectations |

## 6. Recommendation

1. Record TriageIQ as **"EU AI Act: out of scope (to be confirmed by General
   Counsel); minimal risk if in scope"** in the AI inventory.
2. Re-assess on any change in use, market or the regulation itself, and at
   least once a year.
3. Do **not** treat "not high-risk" as "low risk". The UK obligations above
   already require most of what the Act would require for fairness,
   explainability and human oversight. The
   [NIST AI RMF](ai-risk-assessment-nist-ai-rmf.md) and
   [ISO/IEC 42001](iso42001-gap-summary.md) actions address them.
4. Keep the partner-facing answer ([AL-38](../06-third-party-and-customer-assurance/answer-library.csv))
   consistent with this note. It must not claim EU AI Act compliance.
