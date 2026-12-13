# Project 6 – Supplier security assessment and customer questionnaire answer library

> Fictional case study: [Thames Mutual Insurance Ltd](../case-study/company-profile.md).
> All company, supplier and partner details are invented.

Assurance runs in two directions. Thames Mutual **asks** its suppliers to
prove they are secure, and its own partners (banks, building societies and
brokers) **ask Thames Mutual** the same questions. This project covers both
sides and shows how they depend on each other.

## Scenario

- **Inbound risk (suppliers):** the ISMS internal audit
  ([Project 3](../03-iso27001-soa-audit/), major nonconformity NC-01) found
  that Quillmark Ltd, a claims document OCR service, had been piloted with
  live special category data without any security assessment. I carried out
  the retrospective assessment.
- **Outbound assurance (customers and partners):** partners on the Partner
  Platform, including a bank and a building society, send long due
  diligence questionnaires every year. Answers were being rewritten from
  scratch each time, took a median of 13 working days, and sometimes
  contradicted each other. I built an approved answer library, a playbook
  for handling requests (including the safe use of AI drafting) and a small
  drafting prototype.

## What I produced

**(a) Supplier security assessment**

| File | Contents |
|---|---|
| [supplier-questionnaire-quillmark.csv](supplier-questionnaire-quillmark.csv) | 25 questions sent to the supplier, why each is asked, the supplier's responses and evidence, my rating and finding references |
| [supplier-risk-assessment-quillmark.md](supplier-risk-assessment-quillmark.md) | Tiering, 10 findings with severity, required remediation (pre- and post-go-live), residual risk, **approve-with-conditions** decision and sign-off |

**(b) Approved answer library**

| File | Contents |
|---|---|
| [answer-library.csv](answer-library.csv) | 42 approved answers across 28 topic areas. Each has the standard question, keywords, approved answer, short answer, evidence reference (linked to the [evidence map](../05-evidence-map/evidence-map.csv)), what can be shared and under what conditions, owner, approver, review dates and **"do not commit to"** notes |

**(c) Playbook, worked example and drafting prototype**

| File | Contents |
|---|---|
| [customer-assurance-playbook.md](customer-assurance-playbook.md) | Intake → triage and review plan → drafting → SME review → commitment and legal check → QA and sign-off → submission → library update. Includes RACI, turnaround targets, metrics, library governance and a full section on **using AI to draft answers safely** |
| [worked-example-harbourside-bank.md](worked-example-harbourside-bank.md) | A 148-question bank due diligence questionnaire handled end to end, with reviewer decisions on 16 sample questions |
| [tools/draft_answers.py](tools/draft_answers.py) | Prototype that matches incoming questions to the library, copies approved answers verbatim, routes weak matches to SMEs, and flags commitments and prompt injection. Standard library only, no dependencies |
| [tools/incoming-questionnaire-sample.csv](tools/incoming-questionnaire-sample.csv) → [tools/draft-output-sample.csv](tools/draft-output-sample.csv) | Sample input and the output it produced |

## Method

**Supplier assessment**

- **Tiered first, assessed second.** Inherent risk (data sensitivity,
  volume, criticality, access) sets the tier and depth of review before the
  supplier's controls are considered. Quillmark is Tier 1 because it holds
  special category and criminal offence data.
- Questions cover the usual areas (certifications, access, encryption,
  vulnerability management, incident notification, resilience) plus areas
  added for an AI-based service: **model training on customer data** and
  **AI sub-processors**.
- Each finding is graded by residual risk to Thames Mutual, and each
  remediation is classed as pre-go-live, contractual or post-go-live, so the
  decision is a usable "yes, if" rather than a list of concerns.

**Answer library**

- Written from the **controls that operate now**, using the evidence IDs
  from [Project 5](../05-evidence-map/), so every answer can be backed by
  evidence the auditors have already seen.
- Each answer states **what can be shared** (public, NDA, view-only, not
  shareable), so evidence decisions are not made under deadline pressure.
- The **"do not commit to"** notes record the near-misses: claims that are
  close to true but not yet true, such as "all admins use FIDO2" or "data
  never leaves the UK", plus commitments that only General Counsel can make.
- Answers are cross-checked against the internal audit findings so that the
  library never claims more than the controls deliver.

## Key findings

- **Quillmark: approve with conditions.** The serious issues were about
  **data use, not technical security**: customer documents used for model
  training by default (F1) and handwritten documents sent to a US AI
  provider (F2). Both are fixed by configuration and contract before
  go-live. Residual risk falls from High to Medium.
- **Supplier decisions can break customer commitments.** If Quillmark had
  gone live unchanged, two approved answers to partners (AL-17 data location
  and AL-38 AI use) would have become untrue. Supplier assessments now check
  against the answer library.
- **The library cut turnaround in the pilot** from a median of 13 working
  days to 7, and on-time submission from 61% to 89% (fictional figures,
  [playbook section 4](customer-assurance-playbook.md#4-metrics)).
- **AI drafting is useful but needs guardrails.** In the worked example, the
  checks caught a 12-hour "suspected incident" notification request posing
  as a question, a plausible but wrong match ("branches"), and hidden
  prompt-injection text that changed which answer was retrieved.

## Running the prototype

```bash
cd 06-third-party-and-customer-assurance
python tools/draft_answers.py tools/incoming-questionnaire-sample.csv tools/draft-output-sample.csv
```

The sample output was produced before AL-42 (post-quantum roadmap) was added
to the library, which is why HB-9.2 shows "no approved answer". Run it again
and HB-9.2 now matches AL-42. This is the library learning loop in the
playbook (stage 7).

The prototype uses simple TF-IDF matching. It is meant to show the
**guardrails** (verbatim reuse, match bands, SME routing, commitment flags,
injection scan, mandatory human review), not to compete with a production
retrieval system. The same controls apply when the drafting step is a
language model.

## What I'd do next

- Publish a **trust centre** page with the public parts of the library
  (certificates, policy summaries) and NDA-gated access to reports, so that
  fewer questionnaires are needed at all.
- Map the library to common standard questionnaires (for example SIG and
  CAIQ) so a whole questionnaire can be pre-filled.
- Add a **commitments register** report per partner, so that the
  obligations given in questionnaires can be checked at contract renewal.
- Evaluate the drafting step against a labelled set of past questions
  (precision of strong matches, rate of wrong candidate matches) before
  relying on it further.
- Re-assess Quillmark when its SOC 2 Type II report arrives (June 2027).
