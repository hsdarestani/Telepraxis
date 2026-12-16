# Verification and acceptance
Every feature ID in [01](01-feature-parity.md) must map to a requirement, implementation PR, test ID, environment, evidence link and sign-off owner. Start all statuses planned. Separate synthetic capability from integrated capability and operational acceptance.

## Gate definitions
- Planned: documented only.
- Implemented-synthetic: working implementation with synthetic fixtures and positive/negative automated acceptance.
- Integration-verified: approved vendor test environment with evidence of real exchanges, signed statuses and reconciliation; no mocked provider.
- Operationally-approved: legal/clinical/security/practice approval, production configuration and controlled smoke evidence for exact capability.
- Blocked: missing access, contract, medical decision, certification or evidence; explicit reason and owner.
- Full parity: all confirmed competitor functions and project requirements validated on relevant devices/roles, partner offerings authorized, operational capacity and support demonstrated. Unverified competitor behavior remains a discovery gap.

## Required scenario suite
| Test | Scope and assertion |
|---|---|
| T01 | Register, verify, recover; revoked session denied |
| T02 | Tenant and cross-patient isolation incl object IDs, downloads, search, staff/support |
| T03 | GKV known/unknown workflow, missing eGK, mismatched data, manual review; no fake verified state |
| T04 | Guardian consent, dependent record isolation and age/authority policy |
| T05 | Questionnaire versions, resume, attachments quarantine, emergency redirection |
| T06 | Queue fairness, last slot race, duplicate acceptance, cancellation, doctor unavailability, timezone/DST |
| T07 | Video vendor expiring join token, wrong-room denial, camera/mic failure, disconnect/reconnect, no unauthorized recording |
| T08 | Clinician review, reject/approve request, in-person escalation and complete encounter |
| T09 | PVS duplicate patient, identifier mapping, ACK/error, timeout, retry, conflict, unavailable interface |
| T10 | E-Rezept/eAU handoff, pending, clinician-signed status, correction/revocation, denied issuance; no automatic fake signature |
| T11 | Document release to exact patient, version and revocation, short-lived URL, download audit |
| T12 | GKV accepted billing export, rejected codes, practice reconciliation; no double billing |
| T13 | PKV/self-pay invoice, payment webhook replay, refund, dispute, settlement reconciliation |
| T14 | Contract eligibility and expiry, enrollment, partner scope, pharmacy/lab failure and follow-up |
| T15 | Doctor onboarding, expired credentials, role revocation, reassignment, practice isolation |
| T16 | Support minimal access, privacy rights/retention exceptions, audit immutability |
| T17 | Load/latency, queue updates, outage response, recovery drill, restore integrity |
| T18 | Mobile iOS/Android, responsive web, accessibility, German language, error states, notifications without PHI |
| T19 | SAST/DAST, dependency/SBOM, secrets, upload abuse, auth/rate limits, independent pentest and remediation |
| T20 | Production misconfiguration: refuse synthetic adapters, no live data in test, disabled unapproved services |
| T21 | Clinical review of treatment catalogue, medical claims, intake and escalation; no diagnosis by platform |
| T22 | 24/7 rota and partner operational simulations, support and incident response |

## Release sign-off
Engineering verifies builds and exact commit; QA records device/version, expected/actual and artifacts. Integration owner confirms vendor approvals and real test evidence. Medical lead signs clinical workflow and intended use; DPO/legal approve data processing and contracts; security signs threat model/pen test/recovery; practice approves billing and PVS; sponsor approves staffed operation and scope. No real patient data before approvals. Controlled launch with authorized scope, kill switches, monitoring and incident ownership. Any change to clinical logic, vendor certification or partner terms triggers revalidation.

## Suggested traceability template
Feature ID | Evidence source | Owner | Status | PR | Test IDs | Environment | External approval ref | Last review | Blocker | Next action.
Private evidence reference IDs only in public repository; no records or secrets.
