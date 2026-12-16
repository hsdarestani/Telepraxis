# Technical architecture (proposed)
Independent, modular, multi-tenant telemedicine product; synthetic-only until release gates. Start with a modular monolith, extract services only for isolation/scaling needs. Avoid premature distributed transactions.

```mermaid
flowchart TD
  M[Patient iOS / Android] --> G[API gateway]
  W[Patient web] --> G
  D[Doctor portal] --> G
  A[Admin / practice portal] --> G
  G --> B[Domain application]
  B --> DB[(PostgreSQL)]
  B --> O[(Encrypted object store)]
  B --> Q[Redis / worker queue]
  B --> E[Audit events]
  B --> I[Integration boundary]
  I --> V[Certified video service]
  I --> P[Approved PVS adapter]
  P --> MO[MEDICAL OFFICE]
  MO --> TI[Existing authorized TI services]
  I --> F[Payment / payer / pharmacy / lab]
```

## Technology recommendation
- Mobile: React Native + TypeScript, Expo development builds where SDK permits; native modules for certified vendor integration if needed.
- Patient web, doctor, practice, admin: Next.js + TypeScript, shared design tokens and accessible UI; separate role-aware app surfaces.
- Backend: Python Django + DRF; OpenAPI generated and versioned; Django Channels / WebSockets for queue updates; Celery and Redis for jobs, durable state in PostgreSQL.
- PostgreSQL with tenant-scoped IDs and constraints; defense-in-depth row policies where appropriate. EU/Germany-hosted encrypted object store, KMS, secret manager. Redis must not be a persistent patient system of record.
- Infrastructure: containers, IaC, private networking, controlled deployments; production isolated from synthetic staging; no public database endpoints. Choose exact vendors after privacy and C5 assessment.
- CI: GitHub Actions for source and synthetic tests only; protected branches, reviewed dependency updates, SBOM, signed artifacts, SAST/DAST, secrets scan. No PHI in GitHub or external test services.

## Domain modules and entities
Identity (User, DeviceSession, Role, Membership, Consent, GuardianGrant); Practice (Tenant, Facility, Practitioner, Credential, Availability, Specialty); Patient (Patient, ExternalIdentity, InsuranceEvidence, CareRelationship); Intake (TreatmentType, QuestionnaireVersion, IntakeResponse, Attachment); Scheduling (Slot, Appointment, QueueEntry, Assignment); Encounter (Encounter, Disposition, ClinicalHandoff, ExternalRecordRef); Documents (ReleasedDocument, Version, AccessGrant); Finance (CoverageDecision, Charge, Invoice, Refund, Settlement, BillingBatch); Partners (PayerContract, Enrollment, PharmacyReferral, LabOrderRef); Integration (Capability, Outbox, DeliveryAttempt, Reconciliation); Governance (AuditEvent, PrivacyRequest, SupportCase, Incident). Each clinical link carries tenant, patient and provenance. Do not store raw card images unless justified and approved.

## Invariants
- Every object-level read/write authorized by tenant, role, care relationship and purpose; no trusting client tenant ID. Patient identifiers not globally exposed.
- Appointment transition: requested → queued/scheduled → offered → accepted → ready → in_consultation → completed; cancellation, expiry, failure and escalation are explicit. Atomic assignment with unique active assignment, transactional outbox.
- Medical document state: draft handoff → clinician action pending → verified external result → clinician release → patient visible; rejected/failed/revoked/corrected separate. Never fabricate signature, issue time or dispatch success.
- Coverage states: unverified, evidence_received, verified, ineligible, manual_review; do not promise coverage from a photo or payment token alone.
- Finance uses immutable transaction ledger; idempotent callbacks; separate clinical from financial data; never store full card details.
- Server UTC timestamps, Europe/Berlin display with DST tests; signed short-lived document links; quarantine uploaded files; no video/audio recording by default.
- Outbox and inbox deduplication; retries with bounded backoff; reconciliation for ambiguous writes; source-specific external IDs; no blind destructive overwrite of PVS.
- Clinical logic only clinician-approved; no autonomous diagnosis, prescription, AU, referral or unsupervised medical triage. Administrative routing based on availability and declared service criteria; potentially medical decision support isolated and gated.

## API surfaces
/v1/auth, /patients, /coverage, /intakes, /appointments, /queue, /encounters, /documents, /billing, /practices, /admin, /integrations/webhooks. Use typed schemas, pagination, optimistic versioning, structured errors, correlation IDs, rate limiting, idempotency, scoped service identities. Events include appointment.assigned, encounter.completed, handoff.status_changed, document.released, payment.updated. Event payloads use internal references, not clinical details. Provider callbacks signed and validated.

## Nonfunctional targets (proposed; validate with load profile)
99.9% application availability monthly after launch, excluding separately tracked provider dependencies; p95 standard API <500ms under agreed load, queue updates <3s; initial capacity test 1,000 concurrent patient sessions (not a capacity claim). Define SLOs for video join and external delivery. Proposed RPO 15min / RTO 4h; encrypted tested recovery and business continuity. Monitor error budget, integration lag, assignment latency, credential expiry, failed release and settlement mismatch without sensitive logging. Accessibility target WCAG 2.2 AA; verify applicable statutory obligations.

## ADRs
ADR-001 modular monolith; ADR-002 PVS authoritative for clinical signing and final records; ADR-003 certified video provider rather than custom medical video initially; ADR-004 adapter-based multi-PVS; ADR-005 separate synthetic environment and hard production gates; ADR-006 no medical inference until classification/approval; ADR-007 first-party design and no patient-data advertising analytics. Revisit only via reviewed decision record.
