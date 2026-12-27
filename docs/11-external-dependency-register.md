# External dependency register and activation checklists

Updated 2026-12-27. Telepraxis is synthetic-only. No provider is connected and no credential, certificate, contract or certification is stored in this repository. The registry below is the handover document for the owner and engineering team.

## Status vocabulary

- **Synthetic only** means the internal contract and failure simulator can be exercised with generated data.
- **Sandbox configured / Sandbox verified** may only be set after the provider's test account and connection test are recorded.
- **Live configured / Live verified** may only be set after a provider acceptance run, security review and the applicable business or clinical approval.
- A provider is never marked connected because a secret was entered. The connection test, callback verification and reconciliation evidence are required.

## Consolidated register

| ID | Intended provider or route | Purpose | Owner must supply | Engineering work already present | Provider-specific work remaining | Verification evidence | Rollback | Estimate after prerequisites |
|---|---|---|---|---|---|---|---|---|
| I01 PVS | INDAMED MEDICAL OFFICE or an approved gateway | Patient, encounter, document and billing handoff | Contract, supported edition/version, gateway/API documentation, test tenant, DPA, field/status mapping owner | Domain-neutral `PatientDirectory`, `Encounter`, `Document`, `Billing` boundary, idempotency and audit model, synthetic adapter | Implement verified transport and exact mapping after vendor review. Keep signed clinical record authoritative in PVS. | Synthetic contract tests, vendor test exchange, ACK/error reconciliation, practice acceptance | Disable adapter flag, stop outbound queue, retain outbox for reconciliation | 6–12 engineering days plus provider acceptance |
| I02 HL7 v2 | INDAMED or approved integration gateway | ADT, SIU, ORU, MDM, DFT and related messages | Message profiles, versions, transport/certificate requirements, sample messages and ACK rules | Typed internal message boundary, delivery ledger, retry and deduplication | Map only the message domains confirmed by vendor. No guessed trigger or field. | Round-trip ACK, duplicate replay, malformed payload and clearing test | Disable message route and replay from durable outbox | 5–10 engineering days plus profile acceptance |
| I03 FHIR / REST | Provider selected by owner | Optional structured resource exchange | CapabilityStatement/OpenAPI, version, auth/scopes, resource permissions, rate limits and sandbox | Provider-neutral resource boundary and normalization location | Build adapter only against official documentation and approved resources | Read/write contract tests, scope denial, timeout, reconciliation | Disable provider adapter and preserve internal records | 5–10 engineering days plus resource approval |
| I04 E-Rezept | Approved PVS/TI route and gematik-compatible provider | Clinician-approved electronic prescription handoff | PVS module approval, TI access, signing authority, certificates, test account and release policy | Draft/review/release state machine, signed-status placeholder, idempotent delivery | Complete provider handoff and status callback after approved route is chosen | Signed synthetic test, provider task status, revoke/error reconciliation | Disable issuance action and leave request in clinician-review state | 7–14 engineering days plus TI/PVS acceptance |
| I05 eAU / KIM | Approved KIM mailbox and PVS/TI workflow | Signed eAU and document delivery | KIM address, provider contract, certificates, PVS workflow, ACK and failure semantics | Document contract, delivery ledger, retry/dead-letter model | Implement exact KIM envelope and status mapping | ACK, rejected recipient, timeout, duplicate and reconciliation tests | Stop dispatch, keep signed draft and queue state | 6–12 engineering days plus KIM acceptance |
| I06 eGK / insurance evidence | Practice and payer-approved process | Known/unknown patient and insurance evidence | Written evidence procedure, accepted alternatives, manual fallback, retention and payer rules | Consent, proof states, scoped role access and audit events | Provider or manual workflow integration after practice policy is approved | Accepted and rejected evidence, guardian case, retention and audit review | Disable automated verification and route to manual review | 3–7 engineering days plus policy approval |
| I07 GKV billing | Responsible KV and PVS export | EBM file, acceptance and reconciliation | KV eligibility, current format, notification requirements, test account and settlement owner | Immutable finance ledger, export boundary and reconciliation states | Implement exact file format and practice/PVS import path | Representative accepted test file, mismatch and resubmission | Stop export and retain immutable ledger | 6–12 engineering days plus KV/PVS acceptance |
| I08 PKV / self-pay | Billing or payment provider selected by owner | GOÄ invoice and settlement | Fee model, merchant/billing contract, invoice requirements, refund policy and tax review | Invoice, payment, refund and dispute state model | Provider adapter and invoice template only after contract review | Sandbox capture, refund, failure and settlement matching | Disable capture, allow clinician-approved manual invoice route | 6–12 engineering days plus billing acceptance |
| I09 Certified video | KBV-appropriate certified provider | Consultation room, join, preflight and technical fallback | Provider name, certification scope and expiry, SDK/redirect, DPA, sandbox, callback model and SLA | Internal `Video.create/join/end` contract, room state, timeout and failure UI | Integrate approved SDK or redirect. Confirm certification covers the exact operating model. | Doctor/patient end-to-end sandbox session, device denial, timeout, reconnect and audit | Disable new room creation and show safe unavailable state | 3–7 engineering days plus certified-provider acceptance |
| I10 Identity proofing | EU-hosted provider selected by owner | Optional identity, age or guardian proof | Assurance level, legal basis, EU hosting, retention, API docs, sandbox and fallback process | Proof state and role isolation, no secret or document exposure in logs | Provider adapter and evidence retention policy | Success, mismatch, expired proof, replay and manual fallback | Disable proofing and require approved manual path | 6–12 engineering days plus assurance review |
| I11 Payment | PSP selected by owner | Hosted payment, refund and settlement | Merchant account, sandbox, webhook secret/certificate, scopes, PCI responsibility and refund rules | Provider-neutral payment state machine, idempotency and ledger | Implement verified checkout and signed webhook adapter | Capture, decline, duplicate webhook, refund and reconciliation | Disable new payment attempts and preserve pending ledger entries | 5–10 engineering days plus PSP acceptance |
| I12 Notifications | APNs/FCM, email and/or SMS provider | Generic reminders and operational notices | DPA, sender identity, credentials, templates, opt-ins and delivery policy | Notification boundary, generic message policy, retry/error state | Provider adapter, token lifecycle and delivery callbacks | Opt-out, invalid token, rate limit, retry and no-PHI review | Disable channel, keep in-app notification state | 3–7 engineering days plus channel acceptance |
| I13 Pharmacy | Contracted pharmacy partner | Local redemption and mail-order handoff | Executed contract, patient-choice policy, consent text, callback/status format and support contacts | Consent-gated fulfillment state, cancellation window, synthetic pharmacy adapter | Partner-specific payload and status mapping | Consent, accepted, rejected, duplicate, cancellation and reconciliation | Stop new handoffs, keep signed document and pending status | 6–12 engineering days plus partner acceptance |
| I14 Selective insurance | Contracted payer under applicable route | Eligibility, enrollment and settlement | Executed contract, eligibility rules, effective dates, claims format, payer contacts | Effective-dated contract model, eligibility and reconciliation state | Contract adapter and exact settlement implementation | Eligibility mismatch, expired contract and reversal | Disable enrollment and route to self-pay/manual review | 7–14 engineering days plus payer acceptance |
| I15 Assisted telemedicine | Approved pharmacy/clinical partner | Assisted assessment and clinical handoff | Partner contract, clinical workflow, intended-purpose/legal assessment, staffing and settlement | Consent, assessment and handoff contract with safe failure states | Partner-specific workflow, clinical approval and monitoring | Assisted success, escalation, unavailable staff and follow-up | Disable assisted offer and show in-person/standard route | 7–14 engineering days plus clinical/partner acceptance |
| I16 Laboratory | Contracted laboratory | Orders, results and clinician follow-up | Lab contract, order/result schema, transport, turnaround and escalation contacts | Consent-gated lab order/result state and audit trail | Exact result mapping and callback security | Ordered, received, rejected, duplicate and follow-up test | Stop orders, preserve received results and manual follow-up | 6–12 engineering days plus laboratory acceptance |
| I17 Regional partners | KV or regional partner | Region-specific service offerings | Written regional scope, availability, rota, SLA and acceptance owner | Region and staffing workflow, no unsupported public claim | Partner-specific eligibility and regional configuration | Region restriction, rota gap, escalation and rollback test | Disable region flag and remove public availability claim | 3–7 engineering days plus regional acceptance |
| I18 Hosting and security | Germany/EU infrastructure provider | Residency, encryption, backup, recovery and security evidence | DPA, subprocessor list, region, C5/attestation scope, RPO/RTO and incident contacts | Environment separation, synthetic/live boundary, secure service unit, audit and recovery hooks | Complete infrastructure evidence, independent security review and recovery drill | Revert deployment, restore last verified revision, preserve audit trail | 3–8 engineering days plus independent review |


## Continuation engineering completed

The continuation branch removes generic provider work from every estimate through executable server-side components. `integration_runtime.py` now provides environment-scoped provider configuration, HTTPS and tenant validation for live mode, bearer transport, response validation, bounded retry classification, stable idempotency keys, MeetOne room response filtering and exact MeetOne-compatible webhook HMAC verification with timestamp replay protection. `server.py` now persists an outbox and webhook receipt store, queues every synthetic adapter delivery with an opaque idempotency key, records the terminal result, schedules bounded retries and moves exhausted deliveries to `dead_letter`, and exposes a reusable `process_integration_webhook(...)` path for the protected tenant endpoint. `tests/runtime_contracts.py` exercises secret redaction, retry behavior, duplicate webhook rejection, malformed payload handling and durable receipt/outbox creation.

These changes are deliberately provider-neutral. They reduce the estimates in the table to the provider-specific work and acceptance that still cannot be completed without an owner-selected provider, official contract artifacts, credentials or regulated approval. The Integration Center remains synthetic-only and no provider secret is read by the browser or written to the repository.

## MeetOne provider evidence and missing inputs

The public MeetOne developer documentation confirms REST/JSON room and scheduling APIs, bearer authorization, downloadable OpenAPI descriptions, server-side token handling, asynchronous webhook acknowledgement, stable request IDs and HMAC-SHA256 signatures over `<timestamp>.<raw-body>`. The repository implements the generic portions of those requirements. Before activation, the owner must supply the exact tenant subdomain, organization token and scope, current OpenAPI files for the purchased product, room and scheduling lifecycle rules, webhook URL and signing secret, sandbox account, DPA, certification scope and expiry, and an acceptance owner. The room adapter still requires a provider-specific request/response mapping and certification review.

Official references reviewed on 2026-12-27

- [MeetOne API overview](https://help.meetone.io/developers/getting-started/api-overview)
- [MeetOne room quickstart](https://help.meetone.io/developers/getting-started/quickstart)
- [MeetOne webhook security](https://help.meetone.io/developers/webhooks/security)
- [MeetOne webhook retries and idempotency](https://help.meetone.io/developers/webhooks/retries-idempotency)

## Activation procedure for every provider

1. **Owner supplies** the contract, named provider, current official documentation, sandbox access, DPA and the business or clinical owner for the capability.
2. **Engineering reviews** the documentation against the internal contract. Any unsupported operation remains explicitly unsupported. No endpoint, scope, status or certificate is inferred.
3. **Configuration is isolated** by environment. Secrets go to the approved secret manager. They are never committed, logged or shown in the Integration Center.
4. **Adapter is enabled in sandbox** with a feature flag. Request and response schemas are validated, correlation IDs and idempotency keys are recorded, and signed callbacks are checked.
5. **Failure tests run** for invalid authentication, timeout, rate limit, duplicate callback, malformed payload, partial failure, provider outage and recovery. Ambiguous writes go to reconciliation instead of being silently retried.
6. **Acceptance is recorded** with provider evidence, screenshots or logs that contain no health data, and an owner sign-off. The Integration Center may then show `Sandbox verified`.
7. **Production activation** requires the applicable security, DPO, clinical, legal and operational gates. A live provider is enabled only after a production connection test and an end-to-end acceptance record. The Integration Center may then show `Live verified`.

## Rollback procedure

- Turn off the provider feature flag and stop new outbound work.
- Keep the durable outbox, delivery attempts and reconciliation records.
- Do not delete clinical or financial records to hide a failed delivery.
- Route affected work to the approved manual or alternate provider path.
- Reconcile ambiguous provider writes with the provider before retrying.
- Restore the previous application revision through the protected deployment workflow if the adapter causes a regression.
- Record the incident, decision, affected capability and recovery evidence in the audit trail.

## Current handover state

All 18 entries are currently `Synthetic only`. The administration Integration Center exposes the same registry, supports simulator health checks, activation/deactivation of the simulator only, reconciliation and recent status history. These actions do not create external medical, financial or identity transactions.

## Simulator contract scenarios

The shared adapter contract accepts deterministic `success`, `pending`, `rejected`, `error` and `timeout` outcomes. Adapter tests also cover duplicate event replay, an event with a conflicting outcome, malformed payload validation, bounded history and safe recovery by retrying a new request. The browser-facing provider dialog uses the same internal provider boundary, so presentation flows cannot silently bypass the contract.
