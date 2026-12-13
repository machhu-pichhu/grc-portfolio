# ISMS internal audit report – summary

| | |
|---|---|
| Organisation | Thames Mutual Insurance Ltd (fictional) |
| Audit reference | IA-2026-07 ISMS internal audit (ISO/IEC 27001:2022 clause 9.2) |
| Fieldwork | 20 October – 13 November 2026 |
| Report date | 27 November 2026 |
| Distribution | CIO, Head of Information Security, Chief Risk Officer, Head of Internal Audit, Audit Committee (summary), ISSG |
| Classification | Internal |

## 1. Objectives

1. Confirm that the ISMS conforms to ISO/IEC 27001:2022 clauses 4 to 10 and
   to Thames Mutual's own ISMS requirements.
2. Test whether a risk-based sample of Annex A controls is designed and
   operating effectively.
3. Confirm readiness for the **recertification audit in February 2027**.

## 2. Scope and criteria

- **Scope:** the certified ISMS scope (see the
  [company profile](../case-study/company-profile.md#6-assurance-and-certifications)):
  Reading head office, Basingstoke claims centre, the Azure environment and
  Tier 1 SaaS services.
- **Criteria:** ISO/IEC 27001:2022, the Statement of Applicability v3.0
  ([soa.csv](soa.csv)), ISMS policies ISMS-POL-01 to 16, and procedures
  ISMS-PRO-01 to 06.
- **Audit programme:** this is year 3 of the three-year programme. Clauses 4
  to 10 are audited every year. Annex A controls are sampled by risk: every
  control linked to a residual risk rated High or above in the
  [risk register](../02-risk-register/risk-register.csv) is tested at least
  once in the cycle.

## 3. Audit team and independence

| Role | Areas audited |
|---|---|
| Lead auditor: IT Audit Manager (co-sourced, reporting to the Head of Internal Audit) | Clauses 4–10, including risk assessment (6.1), the SoA and management review |
| Auditor: GRC Analyst (seconded) | Annex A people, physical and technological controls owned by IT, HR and Facilities |

To keep audits impartial (clause 9.2.2), the GRC Analyst did **not** audit
the risk assessment, the SoA or the risk register, because the GRC team
maintains them. Those areas were audited by the lead auditor.

## 4. Method

- 22 interviews with control owners and staff in Reading and Basingstoke.
- Review of policies, procedures, records and minutes.
- Technical inspection of configurations (Entra ID, Sentinel, Azure Backup).
- Testing of 10 Annex A controls for design and operating effectiveness
  ([control-testing-worksheet.csv](control-testing-worksheet.csv)), using
  this sampling guide:

| Control frequency | Typical population per year | Sample size |
|---|---|---|
| Annual | 1 | 1 |
| Quarterly | 4 | 2 |
| Monthly | 12 | 2–3 |
| Weekly | 52 | 5–10 |
| Daily | 365 | 20–40 |
| Many times a day / per event | Over 365 | 25–60 |

Where a population was small (for example 18 access reviews) or available as
a full data set (for example training completion), the whole population was
tested instead.

## 5. Overall conclusion

> **The ISMS is established and largely effective, but one major
> nonconformity must be closed before the February 2027 recertification
> audit.**

Leadership commitment is clear, the risk process is mature, and most
operational controls work as designed. The major nonconformity (NC-01) is a
failure of the supplier onboarding process. A certification body would be
likely to grade it the same way, because a Tier 1 supplier handled
special category data without any security assessment. Seven minor
nonconformities show controls that are designed well but not operated
consistently, mostly where the control relies on manual steps.

## 6. Clause conformity summary

| Clause | Result | Comment |
|---|---|---|
| 4 Context of the organisation | Conforms | Interested parties now include bank partners and the AI governance forum. Scope statement current |
| 5 Leadership | Conforms | ISSG meets monthly with CIO chairing. Policy approved March 2026. OFI-03 on AI policy review |
| 6 Planning | Minor NC | Risk method is sound. Overdue treatment actions were not re-approved (NC-08). Information security objectives are measurable |
| 7 Support | Minor NC | Training completion below target (NC-07). SoA evidence references outdated (OFI-05, closed) |
| 8 Operation | **Major NC** | Supplier process not applied (NC-01). Risk assessments performed at planned intervals |
| 9 Performance evaluation | Conforms | KRIs defined and reported. 2025–26 management review covered all required inputs |
| 10 Improvement | Conforms | 2025 nonconformities all closed and verified as effective |

## 7. Findings summary

| Grade | Count | References |
|---|---|---|
| Major nonconformity | 1 | NC-01 Supplier security process not applied |
| Minor nonconformity | 7 | NC-02 Access reviews and leavers · NC-03 Vulnerability SLA · NC-04 Logging coverage · NC-05 Restore and DR testing · NC-06 Emergency changes · NC-07 Training · NC-08 Overdue risk actions |
| Opportunity for improvement | 5 | OFI-01 Threat intelligence · OFI-02 Test data masking · OFI-03 AI governance · OFI-04 Clear desk · OFI-05 SoA references |

Full details, root causes and corrective actions are in the
[nonconformity log](nonconformity-log.csv). Every nonconformity is linked to
a risk in the [risk register](../02-risk-register/risk-register.csv), and
the risk scores were updated to reflect the findings.

**Grading used**

- **Major:** a requirement is not met at all, or a breakdown of a process
  that puts the ISMS's ability to achieve its intended results in doubt.
- **Minor:** a single or occasional failure to meet a requirement that does
  not undermine the ISMS as a whole.
- **OFI:** conforms, but could be more effective or efficient.

## 8. Good practice noted

- Incident response (CT-03) worked well in all five sampled incidents,
  including timely DPO decisions on ICO notification.
- Pre-employment screening (CT-04) is thorough and proportionate to role.
- Conditional access and MFA (CT-06) are well configured, with legacy
  authentication blocked across the tenant.
- The risk register links each risk to KRIs and Annex A controls, which made
  risk-based audit sampling straightforward.

## 9. Root cause themes

1. **Manual controls with no automatic follow-up** (NC-02, NC-03, NC-06,
   NC-07): each control is well designed, but depends on someone remembering.
   Automating the trigger or escalation fixes most of them.
2. **Gaps at the edges of the inventory** (NC-01, NC-04): new suppliers and
   new subscriptions were not caught by controls that work from a list.
   Reconciliation against the source of truth (procurement system, Azure
   management groups) is the fix.
3. **SaaS assurance** (NC-05): Thames Mutual assumed that suppliers test
   restores. Contracts need to require evidence.

## 10. Follow-up

- NC-01 corrective action and evidence to be verified by the lead auditor by
  **29 January 2027**, before the recertification audit.
- Minor nonconformities tracked monthly at the ISSG. Each needs a correction
  and root-cause action plan before the recertification audit, and must be
  closed within its due date.
- Results go to the **January 2027 management review** (clause 9.3).
- Because NC-02 and NC-04 affect SOC 2 controls, the fixes need to be in place
  well before the end of the SOC 2 period on 31 March 2027
  (see [Project 5](../05-evidence-map/)).
