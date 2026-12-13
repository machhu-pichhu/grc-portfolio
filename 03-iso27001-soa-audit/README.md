# Project 3 – ISO/IEC 27001:2022 Statement of Applicability, control testing and internal audit

> Fictional case study: [Thames Mutual Insurance Ltd](../case-study/company-profile.md).
> All company details, test results and findings are invented.

## Scenario

Thames Mutual has held ISO/IEC 27001:2022 certification since February 2024.
The **recertification audit is in February 2027**. Before it, the ISMS team
needed to:

1. refresh the Statement of Applicability (SoA) so that it matches the
   current risk register and evidence,
2. run the annual internal audit (clause 9.2), including testing a
   risk-based sample of controls, and
3. log nonconformities and agree corrective actions (clause 10.2) in time to
   show the certification body that they are being handled.

## What I produced

| File | Contents |
|---|---|
| [soa.csv](soa.csv) | Full SoA: all **93 Annex A controls** with applicability, reason for inclusion, implementation status and summary, evidence references, control owner and linked risks |
| [control-testing-worksheet.csv](control-testing-worksheet.csv) | 10 sampled controls tested for design and operating effectiveness: procedure, population, sample, exceptions, conclusion |
| [nonconformity-log.csv](nonconformity-log.csv) | 1 major, 7 minor and 5 OFIs with objective evidence, root cause, correction, corrective action, owner, due date and linked risk |
| [internal-audit-report.md](internal-audit-report.md) | Audit summary: scope, independence, method and sampling, clause-by-clause conformity, findings, root-cause themes and follow-up |

## Method

**Statement of Applicability**

- Every control is listed with the **reason for inclusion**, using the
  codes R (risk treatment), L (legal or regulatory), C (contractual, for
  example PCI DSS or partner contracts) and B (business requirement or good
  practice). Clause 6.1.3 d) requires the SoA to justify inclusions as well
  as exclusions.
- **No controls are excluded.** For a cloud-first insurer it is tempting to
  exclude some physical controls. I tested the obvious candidate,
  A.7.12 Cabling security, and kept it because the offices still use
  on-premises cabling for the network and contact centre fallback telephony.
  Physical controls for production hosting are inherited from Microsoft
  Azure, and that is recorded in the implementation summary.
- Evidence references use the ISMS document codes and the evidence IDs from
  the [evidence map](../05-evidence-map/evidence-map.csv), so one set of
  references serves the SoA, SOC 2 and PCI DSS.
- Linked risks are reconciled with the
  [risk register](../02-risk-register/risk-register.csv): every Annex A control
  that a risk relies on shows that risk in the SoA.

**Control testing**

- 10 controls were chosen by risk: each is linked to a residual risk rated
  High or Very High.
- **Test of design:** does the control, as described, address the risk if it
  works?
- **Test of operating effectiveness:** did it work throughout the period?
  Tested by inspection, re-performance or data analysis, with sample sizes
  based on control frequency (the sampling guide is in the
  [audit report](internal-audit-report.md#4-method)).

**Nonconformities**

- Each finding is written as requirement, evidence and gap, with a root
  cause, an immediate correction and a corrective action to stop it
  happening again. Grading definitions are in the audit report.

## Key findings

- **Implementation status:** 80 of 93 controls implemented, 13 partially
  implemented. All 13 partial controls are linked to a nonconformity, OFI or
  planned risk treatment.
- **Control testing:** 3 of 10 controls effective, 2 partially effective,
  5 not effective.
- **One major nonconformity (NC-01):** a Tier 1 claims document supplier was
  piloted with live special category data and no security assessment. The
  root cause was that the procedure did not cover pilots and free trials.
  This finding led directly to the retrospective supplier assessment in
  [Project 6](../06-third-party-and-customer-assurance/) and raised risk R-03
  to outside appetite.
- **Root-cause theme:** most minor findings are manual controls without
  automatic escalation. The corrective actions focus on automation
  (HR-driven deprovisioning, SLA escalation, ITSM workflow) rather than
  reminders.
- **Cross-framework impact:** NC-02 (access reviews) and NC-04 (logging)
  also affect SOC 2 criteria CC6.2, CC6.3 and CC7.2. The fixes must be
  operating before the SOC 2 period ends on 31 March 2027.

## What I'd do next

- Verify NC-01 closure evidence before the recertification audit and
  prepare a short briefing for the certification body explaining the root
  cause and fix.
- Re-test CT-01, CT-07 and CT-09 in Q1 2027 to show that corrective actions
  work.
- Build the 2027–2029 audit programme so that all 93 controls are tested at
  least once in the three-year cycle, with High-risk controls every year.
- Add ISO/IEC 27001:2022 Amendment 1 (2024) climate change considerations
  to the clause 4.1 and 4.2 context review.

## Accuracy note

Annex A control numbers and titles follow ISO/IEC 27001:2022 Table A.1
(5.1–5.37, 6.1–6.8, 7.1–7.14, 8.1–8.34), keeping the standard's own spelling.
They should be checked against a licensed copy of the standard before reuse.
