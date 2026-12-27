# Functional parity matrix
Original acceptance criteria dated 16 December 2026. See the [current maturity matrix](10-product-maturity.md) for implementation and outstanding work. Evidence IDs in [09](09-evidence.md). E = publicly evidenced competitor capability; R = required by project or operational design; V = precise competitor behavior to verify. External gates: PVS, VIDEO, PAYER, PAY, PARTNER, CLINICAL, PRIVACY. Every row must pass its acceptance criterion; mock success never counts as live parity.

| ID | Actor / capability | Basis | Dependency | Acceptance |
|---|---|---|---|---|
| P01 | Patient: web registration and mobile apps | E S1 | privacy | Register, verify contact, resume on iOS/Android; own branding |
| P02 | Login, recovery, session/device management | R | privacy | Expiring tokens, revoke devices, recovery verified |
| P03 | Patient profile and contact details | R | PVS | Edit and reconcile identifiers without duplicates |
| P04 | Identity and insurance evidence | E S1,S8 | PVS,payer | Evidence recorded; clinician confirms coverage route |
| P05 | GKV, PKV, self-pay selection | E S2 | payer,pay | Correct eligibility and price disclosure per route |
| P06 | Dependent/child accounts | E S3 | clinical | Guardian authorization verified, records isolated |
| P07 | Treatment catalog, search and information | E S1 | clinical | Browse supported indications; emergency warning |
| P08 | Request consultation, prescription, AU, referral | E S1 | clinical | Request is not a guarantee of document issuance |
| P09 | Versioned structured intake/anamnesis | E S1 | clinical | Required data and consent validated and resumed |
| P10 | Upload images and documents | R | privacy | Authorized scan/quarantine, safe retrieval |
| P11 | Scheduled consultation selection | E S1 | PVS | No double booking; timezone correct |
| P12 | On-demand availability / queue | E S1; R live ETA | clinical | Capacity-aware queue, ETA uncertainty, cancellation |
| P13 | Doctor matching and request acceptance | E S4 | clinical | Atomic assignment, requeue if declined or timeout |
| P14 | Reminder, join and technical precheck | R | VIDEO | Device checks, expiring room access, retry |
| P15 | Certified video consultation | E S4 | VIDEO | Real certified session end-to-end with verified doctor |
| P16 | Audio/chat communication | R/V | clinical,VIDEO | Secure messaging; audio-only care only if legally permitted |
| P17 | Appointment history, reschedule/cancel | E S1/R | PVS,pay | State sync and refund when applicable |
| P18 | Released clinical documents and history | E S1 | PVS | Only correct patient and released version accessible |
| P19 | GKV electronic prescription | E S1,S9 | PVS,TI | Signed and transmitted by clinician; verified status |
| P20 | Private prescription | E S5 | PVS,clinical | Valid approved route and clinician signature |
| P21 | AU/eAU | E S1,S10 | PVS,TI | Correct eligibility, dispatch and patient copy |
| P22 | Referral and follow-up | E S1 | PVS,clinical | Clinician-issued document or in-person handoff |
| P23 | Local pharmacy redemption | E S1,S5 | TI | Approved token/eGK route, patient choice |
| P24 | Mail-order pharmacy | E S1,S5 | PARTNER | Explicit selection, secure transfer, outcome reconciliation |
| P25 | Invoice and payment methods | E S2,S6 | PAY | Correct invoice, secure payment, reconciliation |
| P26 | Refund / canceled appointment | E S6 | PAY | Idempotent refund and visible status |
| P27 | Insurance partner benefits | E S2,S7 | PAYER | Eligibility, enrollment, effective dates, no false entitlements |
| P28 | Patient support and complaints | R | privacy | Ticket creation, tracked resolution, limited access |
| P29 | Privacy rights and preferences | R | privacy | Export, correction, erasure subject to retention |
| P30 | Accessibility, language, responsive UI | R | none | Keyboard, screen reader, readable forms; German primary |
| P31 | Specialty consultation | E S11 | clinical | Route to qualified eligible specialist; availability |
| D01 | Doctor onboarding, professional credentials | R | clinical | Verify Approbation, scope, practice and KV eligibility |
| D02 | Practice association and approval | E S4 | PVS,clinical | Practice grants access; revoke on departure |
| D03 | Doctor MFA and permission scopes | R | privacy | Strong MFA, scoped patient access |
| D04 | Calendar, availability and shifts | E S4/R | PVS | Publish availability without overlaps |
| D05 | Request review and acceptance | E S4 | clinical | View authorized intake, accept/decline and reason |
| D06 | Patient identity/insurance confirmation | E S8 | payer | New/known patient rules, manual evidence path |
| D07 | Encounter workspace and certified room | E S4 | VIDEO | Join correct encounter; fallback/escalation |
| D08 | Review intake, history and attachments | R | PVS | Only relevant records, audit access |
| D09 | Clinical notes, diagnoses, findings | E S4 | PVS | Authoritative medical record in PVS; corrections tracked |
| D10 | Prescription creation workflow | E S4,S9 | PVS,TI | Draft handoff, clinician approval, authoritative status |
| D11 | AU and referral workflow | E S1,S10 | PVS | Rules, medical judgment and release |
| D12 | Follow-up and in-person escalation | R S8 | clinical | Document disposition and next steps |
| D13 | Encounter completion and coding | E S4 | PVS,payer | Complete clinical record; reviewed EBM/GOÄ data |
| D14 | Billing file / export to practice | E S4 | PVS,payer | Validated format, accepted by practice, reconciliation |
| D15 | Earnings and fee transparency | E S4/R | payer | Reconciled settlement statement |
| D16 | Doctor workspace for own patients | E S12 | VIDEO | Invite eligible patient and isolate practice context |
| D17 | Unavailability, logout, access revocation | R | privacy | No stranded appointment; revoke active tokens |
| A01 | Multi-practice/MVZ tenant onboarding | E S4/R | clinical | Verified organization, role and consent boundaries |
| A02 | Staff roles and support RBAC | R | privacy | Least privilege and access audits |
| A03 | Operations dashboard and queue oversight | R/V | none | Capacity, wait and incident signals without excess PHI |
| A04 | Treatment catalog and questionnaire editor | R | clinical | Versioned publication with medical approval |
| A05 | Credential renewal and quality workflow | R | clinical | Expired credentials prevent new assignment |
| A06 | Patient support case handling | R | privacy | Redacted default views, scoped escalation |
| A07 | Finance and reconciliation | R | PAY,payer | Ledger, disputes, failed payment, invoice audit |
| A08 | Integration health/retry/clearing | R | PVS | Failed messages visible, safe retry and dedup |
| A09 | Partner/insurance policy administration | E S7/R | payer | Effective dated contract rules and audit |
| A10 | Audit, consent, data request workflows | R | privacy | Immutable audit events and legal retention |
| A11 | Incident and service status management | R | privacy | Alert, contain, communicate, recover |
| A12 | Analytics and service quality | R/V | privacy | Aggregated metrics; no patient advertising trackers |
| A13 | Public content and supported regions | R | clinical | Approved claims, language, availability disclaimers |
| X01 | Pharmacy-assisted telemedicine | E S13 | PARTNER,clinical | Separate consent, approved workflow, pharmacy settlement |
| X02 | Partner laboratory services | E S14 | PARTNER,payer | Contract eligibility, order/result and clinical follow-up |
| X03 | Selective contracts and enrollment | E S7,S14 | PAYER | Signed contract and tested claims route |
| X04 | Regional KV partnership offerings | E S15 | PARTNER,payer | Separately negotiated and approved service |
| X05 | 24/7 service coverage | E S11 | clinical | Staffed rota, escalation, measured SLA; no unsupported claim |
| X06 | Asynchronous questionnaire prescription offerings | E S2 | clinical,payer | Separate intended-purpose/legal assessment and physician decision; otherwise disabled |
| X07 | Pharmacy-assisted clinical initial assessment | E S13 | PARTNER,clinical | Approved assessment product/workflow; MDR determination |
| X08 | Additional PVS vendors and portability | R | PVS | Second adapter passes common contract tests |

## Scope verification
Inspect public treatment catalog, official help center, iOS/Android store flows, doctor/MVZ materials and partner offerings. Obtain authorized walkthroughs of authenticated patient/doctor/practice flows without real patient data. Record dated screenshots/observations privately; split confirmed versus inferred. No unauthorized reverse engineering, scraping private endpoints or reproducing protected assets. Validate edge cases, regional and insurance variations. Live parity requires services and contracts, not only UI. No claim of an exact exhaustive competitor inventory yet.


### Continuation scope note

P01 currently delivers a responsive German web application with a tested PWA shell and a synthetic registration flow. It does not claim native iOS or Android binaries. P30 covers responsive web accessibility and language behavior. Native application packaging, store review and platform-specific acceptance remain separate work.
