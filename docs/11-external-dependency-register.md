# External dependency register and activation checklists

Updated 2026-12-27. Telepraxis is synthetic-only. No provider is connected and no credential, certificate, contract or certification is stored in this repository. The registry below is the handover document for the owner and engineering team.

## Status vocabulary

- **Synthetic only** means the internal contract and failure simulator can be exercised with generated data.
- **Sandbox configured / Sandbox verified** may only be set after the provider's test account and connection test are recorded.
- **Live configured / Live verified** may only be set after a provider acceptance run, security review and the applicable business or clinical approval.
- A provider is never marked connected because a secret was entered. The connection test, callback verification and reconciliation evidence are required.

## Consolidated register

| ID | Intended provider or route | Purpose | Owner must supply | Engineering work already present | Provider-specific work remaining | Required external verification | Rollback | Estimate after prerequisites |
|---|---|---|---|---|---|---|---|---|
| I01 PVS | INDAMED MEDICAL OFFICE or an approved gateway | Patient, encounter, document and billing handoff | Contract, supported edition/version, gateway/API documentation, test tenant, DPA, field/status mapping owner | Local member, encounter, document and billing records with a synthetic PVS handoff | Implement verified transport and exact mapping after vendor review. Keep signed clinical record authoritative in PVS. | Synthetic contract tests, vendor test exchange, ACK/error reconciliation, practice acceptance | Disable adapter flag, stop outbound queue, retain outbox for reconciliation | 6–12 engineering days plus provider acceptance |
| I02 HL7 v2 | INDAMED or approved integration gateway | ADT, SIU, ORU, MDM, DFT and related messages | Message profiles, versions, transport/certificate requirements, sample messages and ACK rules | Typed internal message boundary, delivery ledger, retry and deduplication | Map only the message domains confirmed by vendor. No guessed trigger or field. | Round-trip ACK, duplicate replay, malformed payload and clearing test | Disable message route and replay from durable outbox | 5–10 engineering days plus profile acceptance |
| I03 FHIR / REST | Provider selected by owner | Optional structured resource exchange | CapabilityStatement/OpenAPI, version, auth/scopes, resource permissions, rate limits and sandbox | R4 capability discovery and synthetic resource mapping | Build adapter only against official documentation and approved resources | Read/write contract tests, scope denial, timeout, reconciliation | Disable provider adapter and preserve internal records | 5–10 engineering days plus resource approval |
| I04 E-Rezept | Approved PVS/TI route and gematik-compatible provider | Clinician-approved electronic prescription handoff | PVS module approval, TI access, signing authority, certificates, test account and release policy | Draft/review/release state machine, signed-status placeholder, idempotent delivery | Complete provider handoff and status callback after approved route is chosen | Signed synthetic test, provider task status, revoke/error reconciliation | Disable issuance action and leave request in clinician-review state | 7–14 engineering days plus TI/PVS acceptance |
| I05 eAU / KIM | Approved KIM mailbox and PVS/TI workflow | Signed eAU and document delivery | KIM address, provider contract, certificates, PVS workflow, ACK and failure semantics | Document contract, delivery ledger, retry/dead-letter model | Implement exact KIM envelope and status mapping | ACK, rejected recipient, timeout, duplicate and reconciliation tests | Stop dispatch, keep signed draft and queue state | 6–12 engineering days plus KIM acceptance |
| I06 eGK / insurance evidence | Practice and payer-approved process | Known/unknown patient and insurance evidence | Written evidence procedure, accepted alternatives, manual fallback, retention and payer rules | Consent, proof states, scoped role access and audit events | Provider or manual workflow integration after practice policy is approved | Accepted and rejected evidence, guardian case, retention and audit review | Disable automated verification and route to manual review | 3–7 engineering days plus policy approval |
| I07 GKV billing | Responsible KV and PVS export | EBM file, acceptance and reconciliation | KV eligibility, current format, notification requirements, test account and settlement owner | Immutable finance ledger, export boundary and reconciliation states | Implement exact file format and practice/PVS import path | Representative accepted test file, mismatch and resubmission | Stop export and retain immutable ledger | 6–12 engineering days plus KV/PVS acceptance |
| I08 PKV / self-pay | Billing or payment provider selected by owner | GOÄ invoice and settlement | Fee model, merchant/billing contract, invoice requirements, refund policy and tax review | Invoice, payment, refund and dispute state model | Provider adapter and invoice template only after contract review | Sandbox capture, refund, failure and settlement matching | Disable capture, allow clinician-approved manual invoice route | 6–12 engineering days plus billing acceptance |
| I09 Certified video | KBV-appropriate certified provider | Consultation room, join, preflight and technical fallback | Provider name, certification scope and expiry, SDK/redirect, DPA, sandbox, callback model and SLA | Local signaling plus guarded MeetOne room and appointment client | Integrate approved SDK or redirect. Confirm certification covers the exact operating model. | Doctor/patient end-to-end sandbox session, device denial, timeout, reconnect and audit | Disable new room creation and show safe unavailable state | 3–7 engineering days plus certified-provider acceptance |
| I10 Identity proofing | EU-hosted provider selected by owner | Optional identity, age or guardian proof | Assurance level, legal basis, EU hosting, retention, API docs, sandbox and fallback process | Proof state and role isolation, no secret or document exposure in logs | Provider adapter and evidence retention policy | Success, mismatch, expired proof, replay and manual fallback | Disable proofing and require approved manual path | 6–12 engineering days plus assurance review |
| I11 Payment | PSP selected by owner | Hosted payment, refund and settlement | Merchant account, sandbox, webhook secret/certificate, scopes, PCI responsibility and refund rules | Provider-neutral payment state machine, idempotency and ledger | Implement verified checkout and signed webhook adapter | Capture, decline, duplicate webhook, refund and reconciliation | Disable new payment attempts and preserve pending ledger entries | 5–10 engineering days plus PSP acceptance |
| I12 Notifications | APNs/FCM, email and/or SMS provider | Generic reminders and operational notices | DPA, sender identity, credentials, templates, opt-ins and delivery policy | Local reminders and consent-gated FCM validation | Provider adapter, token lifecycle and delivery callbacks | Opt-out, invalid token, rate limit, retry and no-PHI review | Disable channel, keep in-app notification state | 3–7 engineering days plus channel acceptance |
| I13 Pharmacy | Contracted pharmacy partner | Local redemption and mail-order handoff | Executed contract, patient-choice policy, consent text, callback/status format and support contacts | Consent-gated fulfillment state, cancellation window, synthetic pharmacy adapter | Partner-specific payload and status mapping | Consent, accepted, rejected, duplicate, cancellation and reconciliation | Stop new handoffs, keep signed document and pending status | 6–12 engineering days plus partner acceptance |
| I14 Selective insurance | Contracted payer under applicable route | Eligibility, enrollment and settlement | Executed contract, eligibility rules, effective dates, claims format, payer contacts | Effective-dated contract model, eligibility and reconciliation state | Contract adapter and exact settlement implementation | Eligibility mismatch, expired contract and reversal | Disable enrollment and route to self-pay/manual review | 7–14 engineering days plus payer acceptance |
| I15 Assisted telemedicine | Approved pharmacy/clinical partner | Assisted assessment and clinical handoff | Partner contract, clinical workflow, intended-purpose/legal assessment, staffing and settlement | Consent, assessment and handoff contract with safe failure states | Partner-specific workflow, clinical approval and monitoring | Assisted success, escalation, unavailable staff and follow-up | Disable assisted offer and show in-person/standard route | 7–14 engineering days plus clinical/partner acceptance |
| I16 Laboratory | Contracted laboratory | Orders, results and clinician follow-up | Lab contract, order/result schema, transport, turnaround and escalation contacts | Consent-gated lab order/result state and audit trail | Exact result mapping and callback security | Ordered, received, rejected, duplicate and follow-up test | Stop orders, preserve received results and manual follow-up | 6–12 engineering days plus laboratory acceptance |
| I17 Regional partners | KV or regional partner | Region-specific service offerings | Written regional scope, availability, rota, SLA and acceptance owner | Region and staffing workflow, no unsupported public claim | Partner-specific eligibility and regional configuration | Region restriction, rota gap, escalation and rollback test | Disable region flag and remove public availability claim | 3–7 engineering days plus regional acceptance |
| I18 Hosting and security | Germany/EU infrastructure provider | Residency, encryption, backup, recovery and security evidence | DPA, subprocessor list, region, C5/attestation scope, RPO/RTO and incident contacts | Environment separation, synthetic/live boundary, secure service unit, audit and recovery hooks | Complete infrastructure evidence, independent security review and recovery drill | Revert deployment, restore last verified revision, preserve audit trail | 3–8 engineering days plus independent review |


## What runs today

The rows above retain the prior planning ranges. They are estimates after access is available. The verification and rollback columns describe work required for activation. The following table records executable evidence in this revision. None of the 18 routes has passed a provider sandbox or production acceptance test.

| Dependency | Implemented behavior | Reproducible checks | Still outside this release |
|---|---|---|---|
| I01 PVS | A signed encounter can be handed off once. Amendments invalidate the previous handoff. Failures are recorded separately from visit state. | `clinical.py`, `groups.py`, `examples.py` | INDAMED mapping, patient linking and authoritative ACK |
| I02 HL7 v2 | Typed message selection, request deduplication and simulated delivery status are shared with the adapter registry. | `groups.py`, `provider_sync.py` | Wire serialization, versioned profile, transport and ACK parser |
| I03 FHIR | The R4 client requests metadata and filters server interactions for Patient, Encounter, DocumentReference and Appointment. | `provider_sync.py` discovery | Resource profiles, SMART or other approved authorization, patient reads and writes |
| I04 E-Rezept | Draft, reviewed release, version checks, simulated dispatch and withdrawal are separate transitions. | `drafts_browser.py`, `lifecycle.py`, `normal_clinical.py` | TI and actual signing authority |
| I05 eAU and KIM | Synthetic eAU release records a delivery. Known failures have a retry schedule. Timeouts remain visible for review. | `groups.py`, `provider_sync.py`, `normal_clinical.py` | Mailbox, certificates and signed receipt matching |
| I06 eGK | Evidence is case-bound. Changing the insurance identifier clears prior proof. | `lifecycle.py` | Real card or approved substitute evidence |
| I07 GKV | Rejected claims can be corrected and resubmitted. State and claim history survive changes. | `decisions.py`, `normal_clinical.py` | Accepted KV format and clearing response |
| I08 Private billing | Integer-cent prices are recalculated on the server. Invoice review and payment approval are separate. | `persistence.py`, `normal_clinical.py` | Billing provider, final fee schedule and legal invoice |
| I09 Video and scheduling | MeetOne lookup, create, read, close, signed room events, cursor sync and appointment refresh run against injected transports. The local browser call is separate. | `provider_sync.py`, `runtime_contracts.py`, `browser_test.py` | Tenant, enabled product modules, approved join model and certification scope |
| I10 Identity | Scope-limited invitations, one-time challenges, recovery rotation, doctor revocation and dependent record filtering are exercised. | `accounts.py`, `persistence.py`, `lifecycle.py` | Independent proofing and second factor |
| I11 Payment | Capture, dispute and requested refund are represented separately. The ledger cross-checks references, net totals and duplicate entries. | `server_acceptance.py`, `persistence.py` | PSP checkout and signed settlement events |
| I12 Notifications | Local reminders and calendar alarms work. The consent-gated FCM v1 request is validation-only and never reports delivery. | `examples.py`, `provider_sync.py` | Authorized token issuer, device enrollment, APNs and delivery feedback |
| I13 Pharmacy | Consent applies to a particular signed version. The local state machine distinguishes delivery, withdrawal and reissue. | `lifecycle.py`, `normal_clinical.py` | Pharmacy order, live status and cancellation agreement |
| I14 Insurance | Payer decisions are effective dated and cannot be overwritten by patient checks. Contract ranges cannot overlap. | `finance.py`, `groups.py`, `persistence.py` | Payer-specific entitlements and settlement |
| I15 Assistance | Separate clinician response and patient decision, including refusal and assessment referral. | `decisions.py`, `normal_workflows.py` | Partner staffing, medical protocol and operational handoff |
| I16 Laboratory | An order precedes its matched result. Consent and review are tracked. | `clinical.py`, `normal_workflows.py` | Lab profile, signed observations and monitored escalation |
| I17 Regions | Regional service decisions and shift responses persist. Published test regions appear on the patient home page. | `normal_workflows.py`, `normal_clinical.py` | Partner approval, directory and measured availability |
| I18 Hosting | Isolated import, synthetic-only startup, SQLite backup integrity, scoped public cache and release asset checks are exercised. | `groups.py`, `pwa.py`, protected deployment | Independent security review, real disaster recovery exercise and hosting attestations |

## Transport and synchronization

[Runtime](../integration_runtime.py), [provider contracts](../provider_contracts.py), [server storage](../server.py) and [fixture tests](../tests/provider_sync.py) implement the following boundaries.

* Browser actions only run the synthetic adapters. A registered configuration can be displayed without exposing tokens. A simulator probe and an outstanding delivery have separate states. A recovered transport does not commit a previously rejected business change.
* The network transport needs sandbox mode, a sandbox environment, a matching tenant and HTTPS base, a server-supplied unexpired operation grant and a documented approval reference. The grant is a launcher input, not an approval service. No launcher or grant is installed in the public application. Short-lived bearer tokens can be supplied by a server callback. Token issuance and key storage remain deployment responsibilities.
* A real worker needs its own isolated store per environment. Initialize the transaction tables with the same schema as the service and keep them separate from ephemeral demonstration practices. Derive scope from the trusted tenant and practice. Never derive it from a webhook body. Verify the raw bytes and headers via `receive_meetone_event` within an immediate transaction. Acknowledge only after commit. Repeats with the same delivery ID and digest are safe. Changed bodies with that ID fail.
* Process room changes with `consume_room_events`. Newer timestamps win, earlier events are ignored and equal-time disagreements need review. Scheduling callbacks enqueue a UUID and timestamp only. `sync_appointment_event` reads current state outside the transaction and checks the attempt again before committing. A scheduling module is required for appointment events.
* `MeetOne.sync` reads incremental pages with the inclusive update time, validates the next link against the tenant, and commits shadow rows with their watermark as one batch. Unknown shapes and conflicting versions fail closed. No webhook or shadow record releases a document, captures payment or assigns a patient. A provider ID mapping, staffed clearing process and approved worker schedule remain necessary.
* The operation safety checks, HTTP timeouts, redirection policy, retry budget and payload limits apply below the adapters. MeetOne room creation reconciles by the practice-scoped external ID after an ambiguous result. The public server never receives host or guest URLs from this client.

## Official contract references

Reviewed on 27 December 2026. These sources identify the mapped public interfaces. Provider-specific availability and entitlement require tenant confirmation.

* MeetOne [API overview](https://help.meetone.io/developers/getting-started/api-overview), [room endpoints](https://help.meetone.io/developers/video-api/rooms-endpoints) and [room lifecycle](https://help.meetone.io/developers/video-api/room-lifecycle)
* MeetOne [appointments](https://help.meetone.io/developers/scheduling-api/appointments-endpoints) and [pagination](https://help.meetone.io/developers/getting-started/errors-and-pagination)
* MeetOne [signature verification](https://help.meetone.io/developers/webhooks/verifying-webhook-signatures), [event reference](https://help.meetone.io/developers/webhooks/webhook-events-reference) and [delivery retries](https://help.meetone.io/developers/webhooks/webhook-retries-idempotency)
* HL7 FHIR R4 [REST capabilities](https://hl7.org/fhir/R4/http.html) and [CapabilityStatement](https://hl7.org/fhir/R4/capabilitystatement.html)
* Firebase [HTTP v1 authorization](https://firebase.google.com/docs/cloud-messaging/send/v1-api) and [message validation](https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages/send)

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
