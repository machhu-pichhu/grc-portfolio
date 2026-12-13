# Case study: Thames Mutual Insurance Ltd

> **All details on this page are fictional.** Thames Mutual Insurance Ltd, its
> partners, suppliers and systems are invented for a learning portfolio. Any
> resemblance to a real organisation is unintended. Real-world technology
> platforms (for example Microsoft Azure and Microsoft 365) are named only to
> make the technical scenario realistic.

Every project in this repository uses the company described below. Where a
project refers to a system, supplier, role or document code, it is defined here.

**Profile as at:** 30 November 2026

---

## 1. Company at a glance

| Item | Detail |
|---|---|
| Legal entity | Thames Mutual Insurance Ltd (private limited company, England and Wales) |
| Business | Personal lines general insurance: home (buildings and contents) and private motor |
| Regulation | Dual-regulated: authorised by the PRA, regulated by the FCA and the PRA. Registered with the ICO as a data controller |
| Head office | Reading, Berkshire (approx. 210 staff) |
| Claims centre | Basingstoke, Hampshire (approx. 110 staff, including the contact centre) |
| Staff | 320 employees plus around 25 contractors |
| Gross written premium | Approx. £260m a year |
| Active policies | Approx. 310,000 (190,000 motor, 120,000 home) |
| Customer records | Approx. 450,000 people (policyholders, named drivers, claimants and lapsed customers still inside the retention period) |
| Distribution | Direct web and contact centre (45%), price comparison websites (35%), affinity partners and brokers via the Partner Platform (20%) |
| Card payments | Approx. 1.1 million card transactions a year (annual premiums, deposits, mid-term adjustments) |

### Products and channels

- **Direct:** quote-and-buy website and customer self-service portal; contact
  centre for sales, servicing and first notification of loss (FNOL).
- **Price comparison websites:** quotes served through an API from the rating
  engine.
- **Partner Platform:** a set of APIs and a white-labelled web front end that
  lets affinity partners and brokers quote, bind and service Thames Mutual
  policies under their own brand. Partners include:
  - **Harbourside Bank plc** (fictional): offers Thames Mutual home insurance
    to its mortgage customers.
  - **Wey Valley Building Society** (fictional): affinity home insurance.
  - About 40 independent brokers.

Because partners rely on the Partner Platform, they send **security due
diligence questionnaires** before signing and every year after that. The bank
partners also asked for an independent assurance report, which is why Thames
Mutual has a **SOC 2 Type II** report over the Partner Platform (see Section 6).

---

## 2. Regulatory and legal context

| Requirement | Why it applies |
|---|---|
| UK GDPR and Data Protection Act 2018 | Processes personal data of ~450,000 people, including special category data (health and injury details in claims) and criminal offence data (motoring convictions, police reports) |
| Data (Use and Access) Act 2025 | Amends UK GDPR, including the rules on automated decision-making. Relevant to the AI claims-triage model |
| PRA Fundamental Rules and FCA Principles for Businesses | Core prudential and conduct requirements |
| FCA Consumer Duty (PRIN 2A) | Fair customer outcomes. Relevant to pricing, claims handling and AI use |
| UK operational resilience (PRA SS1/21, FCA PS21/3) | Important business services, impact tolerances, mapping and scenario testing |
| PRA SS2/21 Outsourcing and third-party risk management | Material outsourcing of claims and cloud services |
| Senior Managers and Certification Regime (SM&CR) | Named accountability for risk (SMF4), operations (SMF24) and compliance (SMF16) |
| PCI DSS v4.0.1 | Merchant accepting card payments. Assessed annually by an external QSA (Report on Compliance agreed with its acquirer) |
| Equality Act 2010 | Protected characteristics in pricing and claims decisions |
| Cyber Essentials Plus | Required by several partner contracts. Renewed annually |

The EU Digital Operational Resilience Act (DORA) does **not** apply directly,
because Thames Mutual has no EU entities and sells only in the UK. It is
tracked as good practice because some partners use its terminology.

---

## 3. Organisation and governance (roles only)

No individuals are named. Documents in this repository refer to the role titles below.

```
Board of Directors
├── Board Risk Committee (BRC)
├── Audit Committee
└── Chief Executive Officer
    ├── Chief Financial Officer
    │   └── Head of Procurement & Supplier Management
    ├── Chief Operating Officer (SMF24)
    │   ├── Chief Information Officer (CIO)
    │   │   ├── Head of Information Security (ISMS Owner)
    │   │   │   ├── Information Security & GRC Manager
    │   │   │   │   └── GRC Analyst
    │   │   │   ├── Security Operations Lead (manages the MSSP)
    │   │   │   └── Security Architect
    │   │   ├── Head of IT Infrastructure & Cloud
    │   │   ├── Head of Engineering (Digital and Partner Platform)
    │   │   ├── IT Service Manager
    │   │   └── Head of Data & Analytics
    │   ├── Head of Claims
    │   ├── Head of Customer Operations (contact centre)
    │   └── Facilities Manager
    ├── Chief Risk Officer (SMF4)
    │   ├── Head of Operational Risk
    │   ├── Model Risk Manager
    │   └── Data Protection Officer (DPO)
    ├── Compliance Director (SMF16)
    ├── General Counsel & Company Secretary
    ├── Head of People
    ├── Head of Partnerships
    └── Head of Internal Audit (reports to the Audit Committee chair)
```

**Three lines model**

- **First line:** business and IT owners of systems and processes.
- **Second line:** Chief Risk Officer's function (operational risk, model risk,
  DPO) and Compliance. The Head of Information Security has a dotted reporting
  line to the CRO for cyber risk oversight.
- **Third line:** Internal Audit (co-sourced with an external firm for
  specialist IT audit work).

**Governance forums**

| Forum | Chair | Frequency | Cyber/AI role |
|---|---|---|---|
| Board Risk Committee | Independent non-executive director | Quarterly | Approves cyber risk appetite. Receives risks outside appetite |
| Executive Risk Committee (ERC) | Chief Risk Officer | Monthly | Reviews the enterprise and cyber risk registers |
| Information Security Steering Group (ISSG) | CIO | Monthly | ISMS management review inputs, risk treatment, policy approval |
| AI & Model Governance Forum | Chief Risk Officer | Bi-monthly | Approves models and AI use cases. Owns the AI inventory |
| Change Advisory Board (CAB) | IT Service Manager | Weekly | Change approval |

### Cyber risk appetite (approved by the Board Risk Committee, March 2026)

> Thames Mutual has a **low appetite** for cyber and information security risk
> that could cause harm to customers, breach an impact tolerance, or lead to
> regulatory enforcement. Residual risks scoring **15 or above** on the 5×5
> matrix are outside appetite and must be escalated to the Board Risk Committee
> with a funded treatment plan. Risks scoring **10–14** need a treatment plan
> approved by the Executive Risk Committee. Risks scoring **9 or below** may
> be accepted by the risk owner.

---

## 4. Important business services and impact tolerances

| ID | Important business service | Impact tolerance (maximum tolerable disruption) |
|---|---|---|
| IBS-1 | Buy or renew a policy (direct, PCW and Partner Platform) | 48 hours |
| IBS-2 | Report a claim (FNOL by phone and online) | 24 hours |
| IBS-3 | Receive a claim settlement payment | 72 hours, or 24 hours for vulnerable customers needing emergency accommodation payments |
| IBS-4 | Make or change a payment (premium collection) | 72 hours |

---

## 5. Technology estate

**Approach:** cloud first. There is no company-owned data centre. Office comms
rooms in Reading and Basingstoke hold only network, telephony fallback and
print equipment.

| System | Description | Hosting | Data held | Criticality |
|---|---|---|---|---|
| **Microsoft 365 E5** | Email, Teams, SharePoint, OneDrive. Entra ID (identity), Intune (devices), Defender for Endpoint, Purview (DLP, labelling) | Microsoft cloud, UK data boundary | All classifications | Tier 1 |
| **Azure landing zone** | Production in UK South, disaster recovery in UK West. Hub-and-spoke networking, Azure Firewall, Front Door with WAF, Key Vault, Defender for Cloud | Azure | All | Tier 1 |
| **PolicyCore** | Policy administration, rating and billing. Package licensed from Halden Software Ltd, hosted in Thames Mutual's Azure tenancy | Azure UK South | Customer PII, policy, payment tokens | Tier 1 (IBS-1, IBS-4) |
| **ClaimsHub** | Claims management SaaS from Brightwater Claims Systems Ltd | Supplier SaaS, UK hosted | Claims data incl. special category and criminal offence data | Tier 1 (IBS-2, IBS-3) |
| **Customer Portal** | In-house quote-and-buy and self-service web app (.NET on Azure App Service, Azure SQL) | Azure UK South | Customer PII. Card data entered only in the PSP's hosted payment fields | Tier 1 |
| **Partner Platform** | In-house APIs (Azure API Management, AKS) and white-label front end for partners | Azure UK South | Customer PII for partner-originated policies | Tier 1 (SOC 2 system) |
| **TriageIQ** | In-house machine learning model that triages new claims (see Project 10) | Azure Machine Learning, UK South | Claims features, pseudonymised training data | Tier 2 |
| **Data platform** | Azure Synapse Analytics data warehouse and reporting | Azure UK South | Pseudonymised and identifiable customer data | Tier 2 |
| **Dynamics 365 CRM** | Complaints and customer contact history | Microsoft cloud | Customer PII | Tier 2 |
| **Contact centre (CCaaS)** | Northlight Contact Cloud Ltd platform with DTMF payment masking | Supplier SaaS | Call recordings (PAN is never captured) | Tier 1 (IBS-2) |
| **PeopleFirst HR** | HR and payroll SaaS (fictional) | Supplier SaaS | Employee PII | Tier 2 |
| **Motor Legacy** | Legacy policy system for a run-off book, Windows Server 2012 R2 on Azure IaaS (Extended Security Updates ended October 2026) | Azure UK South | 38,000 historical motor records | Tier 3 (decommission planned) |

**End-user computing:** about 360 Windows 11 laptops managed by Intune.
Contact centre agents use virtual desktops (Azure Virtual Desktop). BYOD is
allowed only for Outlook and Teams mobile apps, under Intune app protection.

**Payments and PCI DSS scope:** card data is captured only in **Sterling Gate
Payments Ltd** hosted payment fields (iframe) on the Customer Portal, and by
DTMF masking in the Northlight contact centre platform. Thames Mutual stores
PSP tokens only, never PAN. The in-scope estate is the payment pages of the
Customer Portal, the CCaaS integration, the payments reconciliation service in
PolicyCore, and the administrative jump hosts that manage them.

---

## 6. Assurance and certifications

| Assurance | Scope | Status and cycle |
|---|---|---|
| ISO/IEC 27001:2022 | ISMS covering the design, sale, administration and claims handling of home and motor insurance, and the Partner Platform, from Reading and Basingstoke and the Azure environment | Certified February 2024 by a UKAS-accredited certification body. Surveillance audits February 2025 and February 2026. **Recertification audit due February 2027** |
| SOC 2 Type II | Partner Platform. Trust Services Criteria: Security, Availability, Confidentiality | First Type II period 1 Apr 2025 – 31 Mar 2026. **Current period 1 Apr 2026 – 31 Mar 2027.** Service auditor: Ashcombe & Pryce LLP (fictional licensed CPA firm) |
| PCI DSS v4.0.1 | Cardholder data environment as defined in Section 5 | Report on Compliance by an external QSA firm, Holloway Assurance LLP (fictional). Annual on-site assessment in **September** |
| Cyber Essentials Plus | Whole organisation | Renewed annually in **June** |
| ISO/IEC 42001 | Not certified | Gap assessment completed in 2026 (Project 10) |
| Penetration testing | External, internal, Customer Portal, Partner Platform | Annual, by Tamarisk Assurance Ltd (fictional CREST-accredited provider), plus retests |

---

## 7. Key suppliers (all fictional)

| Supplier | Service | Data access | Tier |
|---|---|---|---|
| Microsoft | Azure and Microsoft 365 (hyperscaler) | All | 1 |
| Halden Software Ltd | PolicyCore software licence and third-line support | Remote support access to production (just-in-time) | 1 |
| Brightwater Claims Systems Ltd | ClaimsHub SaaS | Claims data incl. special category | 1 |
| Northlight Contact Cloud Ltd | CCaaS with DTMF masking (PCI DSS validated service provider) | Call recordings | 1 |
| Sterling Gate Payments Ltd | Payment service provider, tokenisation | Cardholder data (on its own platform) | 1 |
| Ironbridge Security Services Ltd | MSSP: 24/7 managed detection and response on Microsoft Sentinel | Security logs, privileged read access | 1 |
| Quillmark Ltd | Claims document intake and OCR SaaS (piloted 2026, assessed in Project 6) | Claims documents incl. special category and criminal offence data | 1 (proposed) |
| Penrose Digital Ltd | Outsourced development partner for the Partner Platform | Source code, non-production environments | 2 |
| Roadsense Telematics Ltd | Telematics data for young-driver policies | Driving behaviour data | 2 |
| Calder Print & Mail Ltd | Print and post of policy documents | Customer names, addresses, policy documents | 2 |
| Archway Records Management Ltd | Off-site paper archive and certified shredding | Historical paper files | 3 |
| Tamarisk Assurance Ltd | Penetration testing | Time-limited test access | 2 |

---

## 8. ISMS document register (extract)

Projects cite these codes as evidence.

| Code | Document | Owner | Last approved |
|---|---|---|---|
| ISMS-POL-01 | Information Security Policy | Head of Information Security | Mar 2026 |
| ISMS-POL-02 | Acceptable Use Policy | Head of Information Security | Mar 2026 |
| ISMS-POL-03 | Access Control Policy | Head of Information Security | Mar 2026 |
| ISMS-POL-04 | Supplier Security Policy | Head of Procurement & Supplier Management | Jan 2026 |
| ISMS-POL-05 | Cryptography and Key Management Standard | Security Architect | Apr 2026 |
| ISMS-POL-06 | Secure Development Standard | Head of Engineering | Apr 2026 |
| ISMS-POL-07 | Information Classification and Handling Policy | Head of Information Security | Mar 2026 |
| ISMS-POL-08 | Incident Management Policy | Security Operations Lead | May 2026 |
| ISMS-POL-09 | Business Continuity and Operational Resilience Policy | Head of Operational Risk | Feb 2026 |
| ISMS-POL-10 | Physical and Environmental Security Policy | Facilities Manager | Jun 2026 |
| ISMS-POL-11 | Logging and Monitoring Standard | Security Operations Lead | May 2026 |
| ISMS-POL-12 | Vulnerability and Patch Management Standard | Head of IT Infrastructure & Cloud | Apr 2026 |
| ISMS-POL-13 | Backup and Recovery Standard | Head of IT Infrastructure & Cloud | Apr 2026 |
| ISMS-POL-14 | Remote and Hybrid Working Policy | Head of People | Mar 2026 |
| ISMS-POL-15 | Records Retention Schedule | Data Protection Officer | Feb 2026 |
| ISMS-POL-16 | AI Acceptable Use Policy | Head of Data & Analytics | Jul 2025 |
| ISMS-PRO-01 | Risk Assessment and Treatment Methodology | Information Security & GRC Manager | Mar 2026 |
| ISMS-PRO-02 | Joiner, Mover, Leaver Procedure | IT Service Manager | Mar 2026 |
| ISMS-PRO-03 | Change Management Procedure | IT Service Manager | Jan 2026 |
| ISMS-PRO-04 | Incident Response Plan and Playbooks | Security Operations Lead | May 2026 |
| ISMS-PRO-05 | Supplier Onboarding and Assurance Procedure | Head of Procurement & Supplier Management | Jan 2026 |
| ISMS-PRO-06 | Customer Assurance (Questionnaire) Procedure | Information Security & GRC Manager | Oct 2026 |
| ISMS-REC-01 | Statement of Applicability | Information Security & GRC Manager | Nov 2026 |
| ISMS-REC-02 | Cyber Risk Register | Information Security & GRC Manager | Nov 2026 |

Evidence artefacts are numbered **EV-01 to EV-25** and defined in
[Project 5](../05-evidence-map/evidence-map.csv). Cyber risks are numbered
**R-01 to R-15** and defined in [Project 2](../02-risk-register/risk-register.csv).

---

## 9. Key dates used across the portfolio

| Date | Event |
|---|---|
| Feb 2026 | ISO 27001 surveillance audit 2 (no major nonconformities) |
| 1 Apr 2026 | Start of current SOC 2 Type II period |
| Jun 2026 | Cyber Essentials Plus renewal |
| Sep 2026 | PCI DSS v4.0.1 ROC on-site assessment (compliant) |
| 20 Oct – 13 Nov 2026 | ISMS internal audit (Project 3) |
| 30 Nov 2026 | Cyber risk register quarterly review (Project 2) |
| Dec 2026 | Quillmark supplier assessment (Project 6). AI governance assessment (Project 10) |
| Jan 2027 | ISMS management review |
| Feb 2027 | ISO 27001 recertification audit |
| 31 Mar 2027 | End of SOC 2 Type II period |
