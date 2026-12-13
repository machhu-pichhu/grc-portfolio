# Project 5 – SOC 2 / ISO 27001 / PCI DSS v4.0.1 evidence map

> Fictional case study: [Thames Mutual Insurance Ltd](../case-study/company-profile.md).
> All company details are invented.

## Scenario

Thames Mutual goes through three external assurance cycles every year:

| Assurance | Scope | Auditor window |
|---|---|---|
| ISO/IEC 27001:2022 | Whole ISMS | Recertification audit, 8–12 Feb 2027 |
| SOC 2 Type II (Security, Availability, Confidentiality) | Partner Platform | Period 1 Apr 2026 – 31 Mar 2027. Final fieldwork April 2027 |
| PCI DSS v4.0.1 Report on Compliance | Cardholder data environment | QSA on site, September 2027 |

Before this project, each audit had its own evidence request list, and the
same control owners were asked for the same screenshots three times a year.
I built a single evidence map so that each artefact is **collected once,
to the strictest frequency, and reused** across all three frameworks.
The same evidence IDs are used as references in the Statement of
Applicability ([Project 3](../03-iso27001-soa-audit/soa.csv)) and in the
customer answer library ([Project 6](../06-third-party-and-customer-assurance/)).

## What I produced

| File | Contents |
|---|---|
| [evidence-map.csv](evidence-map.csv) | 26 evidence artefacts, each mapped to SOC 2 Trust Services Criteria, ISO/IEC 27001:2022 clauses and Annex A controls, and PCI DSS v4.0.1 requirements, with owner, source system, refresh frequency, collection method, sampling notes and due dates |
| [soc2-criteria-coverage.csv](soc2-criteria-coverage.csv) | Reverse check: every Common Criteria, Availability and Confidentiality criterion with the evidence that supports it, and gaps flagged |
| [audit-calendar.csv](audit-calendar.csv) | 2027 calendar of audit windows, evidence due dates and recurring control activities, with owners |
| [audit-calendar.png](audit-calendar.png) | Timeline view of the calendar |
| [scripts/generate_calendar.py](scripts/generate_calendar.py) | Generates the timeline |

![2027 assurance calendar](audit-calendar.png)

## Method

1. **Started from the controls, not the frameworks.** I listed the evidence
   that Thames Mutual's controls actually produce (system exports, tickets,
   reports, minutes) and grouped it into 26 artefacts.
2. **Mapped each artefact** to the specific SOC 2 criteria (2017 Trust
   Services Criteria, revised points of focus 2022), ISO/IEC 27001:2022
   requirements and PCI DSS v4.0.1 requirements it supports. I only used
   requirement IDs I could trace to the standard. Where a framework has no
   direct requirement, the map says so instead of forcing a match (for
   example EV-24 backup testing has no direct PCI DSS requirement).
3. **Set the frequency to the strictest framework.** For example, PCI DSS
   7.2.4 requires access reviews at least every six months, but SOC 2 testing
   and Thames Mutual's own standard expect them quarterly, so EV-09 is
   quarterly.
4. **Checked coverage in reverse.** Every SOC 2 criterion in scope was traced
   back to evidence ([soc2-criteria-coverage.csv](soc2-criteria-coverage.csv)).
5. **Built the calendar** around the three auditor windows so that evidence
   is ready before each fieldwork period, not gathered during it.

## Worked example: one artefact, three frameworks

**EV-09 Quarterly user access review records** (owner: IT Service Manager)

| Framework | Requirement | What the auditor tests |
|---|---|---|
| SOC 2 | CC6.2, CC6.3 | A sample of quarters and systems: was the review done, by the right reviewer, and were removals actioned? |
| ISO/IEC 27001:2022 | A.5.18 Access rights, A.8.2 Privileged access rights | Is the review carried out as the Access Control Policy describes, and are records kept? |
| PCI DSS v4.0.1 | 7.2.4 (user accounts reviewed at least every six months), 7.2.5.1 (application and system accounts reviewed periodically) | Every review in the assessment period for in-scope systems, including system accounts |

One review, exported once from Entra ID Governance, now answers all three.
It is also the evidence behind customer questionnaire answer
[AL-12](../06-third-party-and-customer-assurance/answer-library.csv).

## Key findings

- **26 artefacts cover 56 Annex A controls and 59 PCI DSS v4.0.1
  requirements**, and 22 of the 26 artefacts serve all three frameworks.
- **One real gap:** SOC 2 **CC3.3 (fraud risk)**. The fraud risk assessment
  exists in Operational Risk but was not part of the evidence set. It needs
  adding before April fieldwork.
- **Two criteria are covered outside the map:** CC2.3 (external
  communication, which is the customer assurance process in Project 6) and
  CC6.4 (physical access, carved out to Microsoft Azure as a subservice
  organisation and covered by reviewing Microsoft's own SOC 2 report under
  EV-25).
- **PCI DSS Requirement 3 is light by design:** Thames Mutual stores PSP
  tokens, never PAN. The evidence is a quarterly data discovery scan proving
  that this is still true (EV-05).
- **Timing risk:** the ISO recertification audit (February) falls just
  before the end of the SOC 2 period (31 March). Corrective actions from the
  internal audit ([Project 3](../03-iso27001-soa-audit/nonconformity-log.csv))
  that touch SOC 2 controls, such as access reviews (NC-02) and logging (NC-04),
  must be fixed and operating early enough to give the SOC 2 auditor clean
  samples. Otherwise they become SOC 2 exceptions as well.
- **18 of 26 artefacts can be collected automatically or semi-automatically**
  from system exports. Those are the first candidates for a GRC tool with
  integrations.

## What I'd do next

- Add EV-27 (external commitments and system description) and EV-28 (fraud
  risk assessment) to close the CC2.3 and CC3.3 points.
- Load the map into a GRC platform so that evidence requests go to owners
  automatically on their due dates, with reminders.
- Agree with the SOC 2 auditor and the QSA which artefacts they will accept
  as shared evidence, to reduce duplicate sampling.
- Extend the map to **ISO/IEC 42001** for the AI claims-triage model
  ([Project 10](../10-ai-governance/)) and to the **NIST CSF 2.0** gap
  assessment (Project 1).

## Accuracy note

Requirement IDs were mapped to the 2017 Trust Services Criteria (with revised
points of focus, 2022), ISO/IEC 27001:2022 and PCI DSS v4.0.1. Criterion
summaries are paraphrased, not quoted. A real mapping would be confirmed
with the service auditor and QSA, who decide what evidence they accept.
