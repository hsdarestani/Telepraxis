# German/EU compliance and clinical safety gates
Planning checklist, not legal advice or certification. Validate current laws, local professional rules and business model with German healthcare counsel, DPO and medical lead before any real patient data. References [09](09-evidence.md). All gates OPEN.

| Gate | Topic | Required artifact and evidence | Accountable role |
|---|---|---|---|
| C01 | GDPR Arts 5,6,9 | Purpose and lawful basis per activity, health-data condition, necessity and minimization | DPO/legal |
| C02 | GDPR Arts 13–22 | Notices, access/correction/erasure/portability process, retention exceptions and automated-decision assessment | DPO |
| C03 | GDPR Arts 26,28,30 | Controller/processor/joint-controller analysis, contracts, processing register, subprocessor list | legal/DPO |
| C04 | GDPR Arts 25,32 | Threat model, role matrix, encryption, key management, secure development, security evidence | security |
| C05 | GDPR Arts 35–36 | DPIA and residual-risk review; supervisory consultation where required | DPO |
| C06 | GDPR Arts 33–34 | Incident response including applicable 72-hour authority notification and patient notices | DPO/security |
| C07 | BGB §§630a–630h, especially 630e/f | Informed consent, authoritative contemporaneous record; traceable corrections; generally 10-year medical record retention subject to other rules | medical/legal |
| C08 | Professional rules and remote care | Applicable chamber law, exclusive remote care individual medical justification, physician qualifications | medical/legal |
| C09 | SGB V §365 / BMV-Ä Anlage 31b | Current certified video service, certification scope and KV notification as applicable | practice |
| C10 | Insurance verification / Anlage 4b | Applicable known/unknown patient evidence rules and manual fallback; physician confirmation | practice |
| C11 | E-Rezept and eAU | Approved PVS/TI workflow, physician signature, lawful issuance restrictions and statuses; no automatic issuance | practice/medical |
| C12 | GKV and PKV settlement | EBM/KV eligibility, GOÄ, lawful platform fee, claims validation and tax review | finance/legal |
| C13 | SGB V §140a | Selective-contract services only under executed applicable agreements | partnerships |
| C14 | Pharmacy / lab | Current rules including §129(5h) where relevant, patient choice, contracts, clinical handoff | legal/medical |
| C15 | MDR / MPDG | Document intended purpose per module; assess clinical assessment, AI or decision support and classification; conformity pathway before use where required | regulatory |
| C16 | EU AI Act | Assess applicable obligations, provider/deployer roles and timelines for AI components | regulatory |
| C17 | §393 SGB V cloud | Determine applicability to each entity and provider; required location, security and C5 attestation scope; verify legal current text | legal/security |
| C18 | §390 SGB V KBV IT security | Practice requirements mapped to systems and interfaces; evidence and responsibilities | practice/security |
| C19 | Medical confidentiality §203 StGB | Confidentiality duties, authorized service personnel, disclosure limits and agreements | legal |
| C20 | Consumer/accessibility/app stores | Impressum, terms, pricing, withdrawal/cancellation where applicable, BFSG assessment, accessibility and privacy declarations | product/legal |
| C21 | Clinical governance | Named medical lead, approved forms, emergency escalations, incident/complaint review, clinical acceptance | medical |
| C22 | Live launch authorization | Signed acceptance from medical, privacy, security, legal, practice and operations owners for exact enabled scope | sponsor |

## Technical controls
MFA for privileged and clinician users; least privilege, tenant and care-relationship checks; audited break-glass if approved; TLS and KMS-managed encryption at rest; scoped secrets, no shared eHBA credentials. Immutable event trail with actor, purpose, resource ID, timestamp and outcome; avoid raw sensitive payloads in logs. No advertising pixels or tracking SDKs on medical flows. Generic push notifications, secure portal retrieval. Malware scan and quarantine files. Review backups, recovery tests, data residency and vendor remote access. Document retention per data category, automatic expiry where permissible, legal holds and export controls. Restrict admin views, audit bulk access, prevent cross-tenant search and object-ID enumeration.

## Clinical boundaries
Physician decides appropriateness, diagnoses, treatment and issuance. Request ≠ entitlement. For AU validate known/unknown patient and other applicable requirements; current KBV guidance includes a three-day initial certificate maximum for unknown patients in video and no follow-up certificate in that case; do not hardcode without policy versioning and clinical validation. No diagnosis or prescriptions by AI. A medical recommendation/triage component may be a medical device depending on intended purpose; do not assume exemption because software is telemedicine. Use only independently approved clinical decision modules after classification and required conformity. No audio-only substitute for certified video by default.

## Public repo and environments
No production data, secrets, private contracts, live TI tokens or identifiable records in repo, issue trackers, CI logs or external AI tools. Synthetic IDs and clearly fake documents only. Separate environment accounts, keys, databases and storage. Synthetic adapters and real connectors mutually exclusive in clinical production. Real-data access requires approved release gate, not merely a feature flag. Security assessment includes independent penetration test, recovery drill, incident drill, DPO and clinical review.
