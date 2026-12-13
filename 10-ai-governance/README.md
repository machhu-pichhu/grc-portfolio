# Project 10 – AI governance mini-assessment

> Fictional case study: [Thames Mutual Insurance Ltd](../case-study/company-profile.md).
> All company and system details are invented.

## Scenario

Thames Mutual uses an in-house machine learning model, **TriageIQ**, to
route every new home and motor claim: fast-track payment, standard handling,
complex handling, or referral to the counter-fraud team. The ISMS internal
audit raised an opportunity for improvement (OFI-03) to bring AI into the
governance framework, and the cyber risk register tracks fairness as
[R-12](../02-risk-register/risk-register.csv). The AI & Model Governance
Forum asked for a short, joined-up assessment covering three frameworks.

## What I produced

| File | Contents |
|---|---|
| [ai-system-inventory-triageiq.md](ai-system-inventory-triageiq.md) | Inventory entry: purpose, intended and prohibited uses, owners, model and data profile, human oversight, monitoring, data protection position |
| [ai-risk-assessment-nist-ai-rmf.md](ai-risk-assessment-nist-ai-rmf.md) | Function-level maturity view (Govern, Map, Measure, Manage), 8 AI risks scored using the company's 5×5 method against the NIST trustworthiness characteristics, and prioritised actions |
| [iso42001-gap-summary.md](iso42001-gap-summary.md) | Clause 4–10 gap view and 12 selected Annex A controls, with a recommended route |
| [eu-ai-act-classification-note.md](eu-ai-act-classification-note.md) | Territorial scope, risk classification, timing caveats and the UK rules that do apply |

## Method

- **Start with an inventory entry.** It is hard to govern a system you
  cannot describe. The entry records intended and prohibited uses,
  who owns what, and where humans are and are not in the loop.
- **NIST AI RMF for risk identification.** Its trustworthiness
  characteristics (valid and reliable, safe, secure and resilient,
  accountable and transparent, explainable and interpretable,
  privacy-enhanced, fair with harmful bias managed) were used as risk
  categories. Risks were scored with the same 5×5 method as the cyber risk
  register, so they can be compared directly.
- **ISO/IEC 42001 for the management system.** Because it shares its
  structure with ISO/IEC 27001, the gap view separates what can be reused
  from the ISMS from what is new for AI (impact assessment, AI policy,
  AI-specific controls).
- **EU AI Act for classification**, with clear caveats: Thames Mutual is a UK
  insurer, so the first question is whether the Act applies at all.

## Key findings

- **The biggest gap is fairness evidence, not model performance.** Accuracy
  and drift are monitored, but nobody tests whether fraud referrals fall
  more heavily on some groups, and postcode band is a plausible proxy.
  AIR-01 scores 12 (High), above R-12's current 9.
  **Recommendation: re-score R-12 at the February 2027 review.**
- **Human oversight exists on paper but may not work in practice.** Handlers
  override only 1.1% of fraud referrals and cannot see why a claim was
  referred, a classic setting for automation bias.
- **Governance changes have not kept up with model changes.** The DPIA was
  written for v1.0, and three releases later the model still runs under it.
- **EU AI Act:** likely out of territorial scope. Even if in scope, the
  system is not high-risk under Annex III, because the insurance entry
  covers only life and health pricing and risk assessment. UK rules
  (Consumer Duty, UK GDPR, Equality Act) already require most of the same
  safeguards.
- **ISO/IEC 42001:** not ready for certification. The three missing pieces
  are an AI policy, an AI system impact assessment process, and outcome and
  fairness monitoring. Most other requirements can reuse the ISMS.

## Links to other projects

- Risk R-12 and KRI-12: [Project 2](../02-risk-register/)
- OFI-03 and NC-04 (data science subscription not in the SIEM):
  [Project 3](../03-iso27001-soa-audit/)
- What Thames Mutual tells partners about AI (AL-38) and AI questions added
  to supplier assessments: [Project 6](../06-third-party-and-customer-assurance/)

## What I'd do next

- Run a first fairness test using area-level demographic data, and agree a
  disparity threshold with the Model Risk Manager and DPO.
- Draft the AI system impact assessment template as an extension of the
  DPIA, and pilot it on the next TriageIQ release.
- Inventory the other AI uses (enterprise AI assistant, Quillmark's OCR
  models once live) with the same template.
- Add AI controls to the [evidence map](../05-evidence-map/) so that AI
  governance evidence is collected alongside ISO 27001 and SOC 2 evidence.

## Accuracy note

References to the NIST AI RMF 1.0 subcategories, ISO/IEC 42001:2023 clauses
and Annex A controls, and EU AI Act articles are summarised, not quoted. They
should be checked against the source texts, and the EU AI Act timeline
against the latest position, before reuse. Nothing here is legal advice.
