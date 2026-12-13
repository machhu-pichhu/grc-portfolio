# Cyber GRC Portfolio

Practical governance, risk and compliance (GRC) work by Tanjim Azad Chowdhury,
MSc Cyber Security (University of Hertfordshire). Each project shows a task
a junior GRC analyst does day to day, applied to a realistic case study.

> **Case study:** Thames Mutual Insurance Ltd is a fictional FCA/PRA-regulated
> UK home and motor insurer (320 staff, ~450,000 customer records). All
> company details and findings are invented for learning purposes.
> The shared [company profile](case-study/company-profile.md) defines its
> systems, suppliers, roles and assurance cycle, and every project uses it.

*All company, partner and supplier names and details in this repository are fictional.*

## Projects

| # | Project | What it shows | Status |
|---|---------|---------------|--------|
| 1 | NIST CSF 2.0 gap assessment and board report | Maturity scoring with evidence, 12-month roadmap | Coming soon |
| 2 | [Cyber risk register (15 risks)](02-risk-register/) | Risk statements, 5×5 scoring, treatment plans, owners, KRIs | Complete |
| 3 | [ISO 27001 Statement of Applicability, nonconformity log and internal audit](03-iso27001-soa-audit/) | Certification support and continual improvement | Complete |
| 4 | Access Control and Acceptable Use policies | Policy writing with document control and exceptions | Coming soon |
| 5 | [SOC 2 / PCI DSS / ISO 27001 evidence map](05-evidence-map/) | Mapping one piece of evidence to three frameworks, audit calendar | Complete |
| 6 | [Supplier security assessment and customer questionnaire answer library](06-third-party-and-customer-assurance/) | Third-party risk and customer assurance, including safe AI-assisted drafting | Complete |
| 7 | Security awareness plan and GRC metrics dashboard | Human risk, KPIs/KRIs, reporting | Coming soon |
| 8 | Business impact analysis and incident tabletop exercise | Continuity, incident response, ICO reporting | Coming soon |
| 9 | Post-quantum cryptography readiness brief | Based on my MSc dissertation cost model | Coming soon |
| 10 | [AI governance mini-assessment](10-ai-governance/) | ISO/IEC 42001, NIST AI RMF, EU AI Act | Complete |

## How the projects connect

- Internal audit findings ([Project 3](03-iso27001-soa-audit/)) update the
  risk scores in the [risk register](02-risk-register/) and trigger the
  supplier assessment in [Project 6](06-third-party-and-customer-assurance/).
- One set of evidence IDs ([Project 5](05-evidence-map/)) is used in the
  SoA, the SOC 2 and PCI DSS map, and the customer answer library.
- The AI assessment ([Project 10](10-ai-governance/)) feeds back into
  risk R-12 and into what Thames Mutual tells partners about its use of AI.

## Frameworks and standards used

ISO/IEC 27001:2022 · NIST CSF 2.0 · NIST SP 800-30 · Cyber Essentials ·
UK GDPR · SOC 2 · PCI DSS v4.0.1 · ISO 22301 · DORA / UK operational
resilience · ISO/IEC 42001 · NIST AI RMF ·
EU AI Act

## Related work

- **PQCost** (MSc dissertation): a post-quantum cryptography migration cost
  model for UK organisations — https://github.com/machhu-pichhu/PQCOST

## Licence

Documents are licensed under CC BY 4.0 and code under the MIT licence. See
[LICENSE](LICENSE).

## Contact

LinkedIn: https://www.linkedin.com/in/tanjim-azad/
