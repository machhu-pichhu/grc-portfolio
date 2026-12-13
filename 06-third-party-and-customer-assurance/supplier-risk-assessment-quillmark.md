# Supplier security risk assessment: Quillmark Ltd

| | |
|---|---|
| Organisation | Thames Mutual Insurance Ltd (fictional) |
| Supplier | Quillmark Ltd (fictional): claims document intake and OCR SaaS |
| Assessment reference | TPA-2026-031 (retrospective, raised from internal audit NC-01) |
| Business owner | Head of Claims |
| Supplier relationship owner | Head of Procurement & Supplier Management |
| Assessor | GRC Analyst. Reviewed by the Information Security & GRC Manager |
| Assessment date | 11 December 2026 |
| Inputs | [Questionnaire and responses](supplier-questionnaire-quillmark.csv), ISO 27001 certificate, SOC 2 Type I report, pen test executive summary, DPA draft, call with the supplier's Head of Security (8 December 2026) |
| Linked risk | [R-03 Tier 1 supplier compromise](../02-risk-register/risk-register.csv) |

---

## 1. Summary and decision

> **Decision: APPROVE WITH CONDITIONS.** Quillmark may be used for live
> claims documents only once the four **pre-go-live conditions** below are
> met and verified. The pilot data flow stays suspended until then.

Quillmark has a mature security programme for its size (ISO 27001 certified,
good access control, sensible development practice). The two serious
problems are about **data use**, not technical security: by default it uses
customer documents to improve its models, and it sends about 8% of documents
(handwritten ones) to a US AI provider. Both conflict with Thames Mutual's
obligations for special category and criminal offence data, and with
commitments we make to our own partners (answer library
[AL-17 and AL-38](answer-library.csv)). Quillmark has agreed in writing to
fix both for our tenant.

| | Before conditions | After conditions |
|---|---|---|
| Inherent risk tier | **Tier 1** | Tier 1 (does not change) |
| Residual risk rating | **High** | **Medium** (within appetite with monitoring) |

---

## 2. Service and data profile

| Item | Detail |
|---|---|
| Service | Customers and repairers upload claim documents (photos, invoices, police reports, medical notes). Quillmark extracts the data fields and returns them to ClaimsHub through an API |
| Volume | About 40,000 claims a year, roughly 160,000 documents |
| Data | Personal data of claimants and third parties. **Special category data** (injury and medical information) and **criminal offence data** (police reports, motoring convictions) |
| Important business service | Supports IBS-2 *Report a claim*. Manual intake remains possible as a fallback, at lower capacity |
| Hosting | AWS eu-west-2 (London). Handwriting fallback: Lumen Inference Inc. (USA) |
| Access type | Holds and processes our data. No access to Thames Mutual networks |
| Contract value | About £85,000 a year. Not a material outsourcing under PRA SS2/21, but treated as important for claims operations |

## 3. Tiering

Thames Mutual tiers suppliers by inherent risk (before looking at the
supplier's own controls), using ISMS-PRO-05:

| Factor | Tier 1 if… | Quillmark |
|---|---|---|
| Data sensitivity | Restricted data (special category, criminal offence, cardholder or bulk customer data) | **Yes**: special category and criminal offence data |
| Data volume | Over 10,000 individuals a year | **Yes**: about 40,000 claims a year |
| Service criticality | Supports an important business service with no workaround within its impact tolerance | Partly: manual fallback exists |
| Access to our environment | Privileged or network access | No |

Any one Tier 1 factor makes the supplier **Tier 1**. Tier 1 needs a full
assessment, Head of Information Security and DPO sign-off, a DPIA, contract
security schedule, exit plan, and an annual review.

## 4. Findings

Severity reflects the residual risk to Thames Mutual if the finding is not
addressed.

| Ref | Finding | Severity | Questionnaire ref |
|---|---|---|---|
| **F1** | **Customer documents are used to train Quillmark's models by default.** Thames Mutual has no lawful basis to allow a processor to reuse special category data for its own purposes. It would also make Quillmark a controller for that processing and break the purpose limitation principle | **High** | SQ-08 |
| **F2** | **Restricted data sent to a US AI provider** for handwriting recognition (about 8% of documents). No transfer risk assessment or IDTA/UK Addendum in place for our data, and this conflicts with our commitments to partners about data location | **High** | SQ-06, SQ-07 |
| F3 | Default retention is 7 years. Thames Mutual needs source documents deleted from Quillmark 90 days after extraction, because ClaimsHub is the system of record | Medium | SQ-09 |
| F4 | Only a SOC 2 **Type I** report is available, so there is no independent evidence yet that controls operate over time | Medium | SQ-02 |
| F5 | Last penetration test was September 2025 (15 months ago), with one high finding (file upload validation) still open. File upload is the core of this service | Medium | SQ-16 |
| F6 | Incident notification of 72 hours from confirmation does not give Thames Mutual time to assess and notify the ICO within 72 hours of becoming aware | Medium | SQ-18 |
| F7 | SSO is only on the Enterprise tier and MFA is optional for local accounts. The pilot used local accounts with no MFA | Low | SQ-12 |
| F8 | Tenant audit logs are kept for only 90 days and are not sent to our SIEM, repeating the logging gap found in internal audit NC-04 | Low | SQ-14 |
| F9 | No exit assistance or data return terms. The pilot ran on click-through terms with no data processing agreement or security schedule | Low (contractual) | SQ-21, SQ-25 |
| F10 | Customer-managed encryption keys are not available | Observation | SQ-10 |

## 5. Required remediation and conditions

| Ref | Requirement | Type | Owner | Due |
|---|---|---|---|---|
| F1 | Training opt-out applied to the Thames Mutual tenant and confirmed in writing; contract clause prohibiting any use of our data to train or improve models, by Quillmark or its sub-processors | **Pre-go-live** | Quillmark / General Counsel | Before go-live |
| F2 | Handwriting fallback to the US provider **disabled** for our tenant (Quillmark confirmed this is a configuration setting). Handwritten documents to be routed to manual keying in ClaimsHub. If Quillmark later proposes a UK-hosted alternative, it needs a fresh review | **Pre-go-live** | Quillmark / DPO | Before go-live |
| F7 | Enterprise tier purchased. SAML SSO through Entra ID enforced for all Thames Mutual users, with local accounts disabled | **Pre-go-live** | IT Service Manager | Before go-live |
| F9 | Data processing agreement, security schedule (including F3, F6 and audit rights) and exit plan signed | **Pre-go-live** | Head of Procurement & Supplier Management | Before go-live |
| F3 | Workspace retention set to 90 days, with a quarterly deletion confirmation | Contract term | Quillmark | Go-live |
| F6 | Notify Thames Mutual within 24 hours of becoming aware of an incident affecting our data | Contract term | General Counsel | Contract signature |
| F5 | High finding fixed and evidenced. 2026/27 penetration test report summary provided | Post-go-live | Quillmark | 31 Mar 2027 |
| F4 | SOC 2 Type II report provided and reviewed | Post-go-live | GRC Analyst | 30 Jun 2027 |
| F8 | Audit log export through the API into Microsoft Sentinel | Post-go-live | Security Operations Lead | 90 days after go-live |
| F10 | Accept: AWS KMS with provider-managed keys is acceptable given ISO 27001 controls and the other conditions | Risk acceptance | Head of Claims | Accepted 11 Dec 2026 |

If a post-go-live condition is missed, the supplier is escalated to the
Executive Risk Committee and the relationship may be suspended.

## 6. Residual risk

| Scenario | Before conditions | After conditions |
|---|---|---|
| Unlawful reuse or transfer of special category data | Likely × Major = **High** | Unlikely × Major = Medium |
| Breach of Quillmark's platform exposing claim documents | Possible × Major = **High** | Unlikely × Major (90-day retention cuts exposure) = Medium |
| Loss of service affecting claims intake | Possible × Moderate = Medium | Possible × Minor (manual fallback, exit plan) = Medium |

## 7. Wider lessons (fed back to the ISMS)

1. **Pilots are where the risk hides.** The pilot used live data on
   click-through terms. ISMS-PRO-05 now covers pilots and free trials
   (corrective action for NC-01).
2. **AI suppliers need AI questions.** Our standard questionnaire did not ask
   about model training or AI sub-processors. SQ-08 and SQ-23 have now been
   added to the Tier 1 and Tier 2 question sets.
3. **Our own customer commitments constrain our supplier choices.** Our
   approved answers to partners (data location, no training on partner data)
   would have become untrue if Quillmark had gone live unchanged. Supplier
   assessments now check against the answer library's "do not commit to"
   notes.

## 8. Approval

| Role | Decision | Date |
|---|---|---|
| Head of Claims (business owner) | Approve with conditions. Accepts F10 | 11 Dec 2026 |
| Head of Information Security | Approve with conditions | 11 Dec 2026 |
| Data Protection Officer | Approve with conditions. DPIA DPIA-2026-019 updated | 11 Dec 2026 |
| Head of Procurement & Supplier Management | Contract to include conditions | 11 Dec 2026 |

**Next review:** on receipt of the SOC 2 Type II report (June 2027), and in
full by December 2027.
