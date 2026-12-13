# ISO/IEC 42001:2023 gap summary

| | |
|---|---|
| Organisation | Thames Mutual Insurance Ltd (fictional) |
| Scope assessed | AI management system (AIMS) as it would apply to TriageIQ and the enterprise AI assistant, as an extension of the existing ISO/IEC 27001 ISMS |
| Purpose | Readiness view only. Thames Mutual has **not** decided to seek certification |
| Date | December 2026 |

**Rating key:** **Met**: requirement in place with evidence. **Partial**:
something exists but has gaps. **Not met**: nothing in place.

ISO/IEC 42001 uses the same harmonised structure (clauses 4–10) as ISO/IEC
27001, so much of the ISMS can be reused: document control, internal audit,
management review and corrective action.

## 1. Clauses 4–10

| Clause | Requirement (summary) | Status | Gap and evidence |
|---|---|---|---|
| 4 Context of the organisation | Issues, interested parties, scope of the AIMS, Thames Mutual's role(s) in relation to AI (for example developer, provider, user) | **Partial** | Roles are clear for TriageIQ (developer and user), but there is no AIMS scope statement. Interested parties (customers, partners, FCA, ICO) are listed for the ISMS but not for AI-specific concerns |
| 5 Leadership | Commitment, AI policy, roles and responsibilities | **Partial** | AI & Model Governance Forum gives leadership oversight. The AI Acceptable Use Policy covers staff use of AI tools but is **not an AI policy** for developing and running AI systems, and is overdue for review (OFI-03) |
| 6 Planning | Actions to address risks and opportunities, including **AI risk assessment**, **AI risk treatment** and **AI system impact assessment**. AI objectives. Planning of changes | **Not met** (partly started) | The [NIST AI RMF assessment](ai-risk-assessment-nist-ai-rmf.md) is a first AI risk assessment, but there is no repeatable AI risk methodology, no **AI system impact assessment** process (the DPIA covers privacy only), and no measurable AI objectives |
| 7 Support | Resources, competence, awareness, communication, documented information | **Partial** | Data science team competent in modelling. No AI training for claims handlers on automation bias. No external communication approach beyond answer AL-38 |
| 8 Operation | Operational planning and control. Performing AI risk assessments, treatment and impact assessments at planned intervals and on change | **Partial** | Model validation at each release works well. Versions 2.0 to 2.3 went live without updating the DPIA or assessing impact |
| 9 Performance evaluation | Monitoring and measurement, internal audit, management review | **Partial** | Drift monitored (KRI-12). No fairness or outcome metrics. AI not yet in internal audit programme or management review inputs |
| 10 Improvement | Continual improvement, nonconformity and corrective action | **Met** (reusable) | ISMS corrective action process ([nonconformity log](../03-iso27001-soa-audit/nonconformity-log.csv)) can be extended to AI |

## 2. Selected Annex A controls

Annex A of ISO/IEC 42001 lists reference controls (A.2 to A.10). A selection
relevant to TriageIQ:

| Control | Title | Status | Gap |
|---|---|---|---|
| A.2.2 | AI policy | Not met | Write an AI policy covering development, deployment and use. Keep the acceptable use policy for staff |
| A.3.2 | AI roles and responsibilities | Partial | Developer, validator and approver roles defined. Human oversight roles in claims are not |
| A.3.3 | Reporting of concerns | Partial | Whistleblowing route exists but does not mention AI concerns |
| A.5.2 | AI system impact assessment process | Not met | No process. Proposed: extend the DPIA template with fairness, customer outcome and societal questions |
| A.5.4 | Assessing AI system impact on individuals or groups of individuals | Not met | No assessment of impact on customer groups (see AIR-01) |
| A.6.2.4 | AI system verification and validation | Met | Independent validation by the Model Risk Manager before each release |
| A.6.2.6 | AI system operation and monitoring | Partial | Drift monitored. Outcomes and fairness not monitored |
| A.6.2.8 | AI system recording of event logs | Partial | Scores and SHAP values logged in Azure ML. Not sent to the SIEM (NC-04) |
| A.7.4 | Quality of data for AI systems | Partial | Data quality checks at training time. No documented quality criteria |
| A.7.5 | Data provenance | Partial | Training data sources known but lineage not recorded per model version |
| A.9.4 | Intended use of the AI system | Met | Intended and prohibited uses documented in the [inventory entry](ai-system-inventory-triageiq.md) |
| A.10.3 | Suppliers | Partial | Supplier questionnaire did not ask AI questions until the [Quillmark assessment](../06-third-party-and-customer-assurance/supplier-risk-assessment-quillmark.md) added them |

## 3. Summary

| | Count |
|---|---|
| Clauses Met / Partial / Not met | 1 / 5 / 1 (clause 6 is the weakest) |
| Selected Annex A controls Met / Partial / Not met | 2 / 7 / 3 |

**Biggest gaps:** no AI system impact assessment process (clause 6.1.4 and
A.5), no AI policy (A.2.2), and no fairness or outcome monitoring (clause
9.1 and A.6.2.6).

**Recommended route:** do not pursue certification yet. Build the three
missing pieces as extensions of the ISMS within the next 6 months (most of
the clause 7, 9 and 10 machinery can be reused), then reassess. This also
covers most of the NIST AI RMF priority actions.

> Clause and control titles are summarised from ISO/IEC 42001:2023 and
> should be checked against a licensed copy of the standard before reuse.
