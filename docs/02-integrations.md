# Integration matrix and acquisition plan
No API access or commercial contract is confirmed. Start with synthetic adapter contracts. Practice capabilities are a project assumption requiring written verification; do not expose practice credentials in the public repo.

| ID | Integration | Need / method | Acquisition and status | Evidence required |
|---|---|---|---|---|
| I01 | MEDICAL OFFICE PVS | Patient/encounter/document/billing sync | INDAMED partner inquiry; edition/version, licensed modules, local/cloud deployment; blocked | Signed permission, specs, test environment, mapping and written production acceptance |
| I02 | HL7 v2 | ADT, BAR, ORM/ORU, MDM, DFT, MFN, SIU | INDAMED advertises enterprise KIS integration; specific direction, versions and license unknown | Sample messages, ACK, TLS transport, field/trigger mapping and clearing |
| I03 | FHIR/REST | Optional vendor interface | Ask INDAMED; no confirmed public developer API | CapabilityStatement or official OpenAPI, auth/scopes, resource operations |
| I04 | E-Rezept | Practice PVS/TI signs and submits | Confirm licensed module, clinician access and approved status/document delivery; no direct TI integration assumed | Synthetic end-to-end test and actual vendor approval |
| I05 | eAU/KIM | PVS/TI transmission and feedback | Confirm KIM service, eAU workflows and status export | Successful ACK/error reconciliation, permitted patient copy |
| I06 | eGK / insurance | Known/unknown patient process | Practice/KV confirm evidence handling, eGK video/manual alternative and eEB route; no general payer API assumed | Approved procedure; audit and failed verification test |
| I07 | GKV billing | EBM / practice KV claim | Responsible KV confirms eligibility, video notification, rules and file acceptance; ask PVS vendor about export/import | Accepted representative test billing file, audit |
| I08 | PKV/self-pay | GOÄ clinician invoice and settlement | Determine billing responsibility and lawful fee model; optional PVS/payment/invoicing vendor | Correct invoice, settlement, cancellation |
| I09 | Certified video | Embedded SDK or authorized redirect/deep link | Shortlist currently KBV-listed offerings; get written certification scope including embedded product and renewals | Certificate, API/SDK, DPA, test account, production authorization |
| I10 | Identity vendor | Optional identity proofing; not automatic insurance verification | Define age/guardian requirements and retention; request EU hosting and DPA | Assurance evidence, failure/fallback paths |
| I11 | Payment provider | Hosted payment, refunds and reconciliation | Select PSP; clarify merchant, healthcare terms and fee flow | Sandbox and production approval, signed webhooks, PCI scope |
| I12 | Notifications | APNs/FCM, email/SMS | Select DPA-appropriate channels; use generic content only | Delivery/retry, opt-outs, no PHI |
| I13 | Pharmacy | Approved redemption and mail-order handoff | Negotiate with pharmacy partner; protect free patient choice | Contract, consent and redemption status |
| I14 | Selective insurance contracts | §140a SGB V if applicable | Business team approach insurers; eligibility/enrollment/settlement interface is contract-specific | Executed contract, test and reconciliation |
| I15 | Assisted telemedicine | Pharmacy partner and approved assessment | Confirm current legal and commercial pathway and product classification | Executed partnership, approved workflow and claim |
| I16 | Labs | Contract-specific orders and results | Select labs and clarify authority, assay, transport and follow-up | Signed contract, interoperable sample results |
| I17 | Regional partners | KV-specific service offerings | Separate business agreements, not assumed portable | Written scope and acceptance |
| I18 | Hosting & security | Germany/EU region, security attestations | Evaluate GDPR, §393 SGB V applicability, C5 scope and subprocessors | DPA, independent attestation scope, DR evidence |

## MEDICAL OFFICE decision
INDAMED publicly describes structured HL7 exchange for enterprise KIS/MVZ settings (S16). It does not establish a general internet-facing API or full bidirectional access for a standalone app. Do not query vendor databases directly, scrape its UI, share eHBA PINs, tunnel unrestricted TI traffic or bypass vendor support. Preferred pattern: vendor-approved local gateway outbound mTLS to integration service, or documented cloud API. Fallback: approved encrypted structured import/export with manual confirmation. Fallback may enable approved limited operation but is not full automated parity. PVS retains authoritative signed clinical record and regulated dispatch in initial production architecture.

## Common contract
PatientDirectory.find/upsert; InsuranceEvidence.submit/status; Encounter.create/update; Document.transfer/status; Prescription.requestHandoff/status; SicknessCertificate.requestHandoff/status; Billing.export/status; Video.create/join/end; Payment.authorize/refund/status. All names internal abstractions, not claims about vendor endpoints. Each adapter advertises supported capability/direction; unsupported fails explicitly. No simulated adapter in clinical production. Signed, replay-protected callbacks; idempotency key and correlation ID; reconciliation ledger; exponential retry only on safe operations; dead-letter queue, human clearing, duplicate patient prevention and version conflicts.

## Supplier procurement
Request development access, licenses, data flow, test account, supported versions, SLA, security evidence, DPA/subprocessors, pricing, support, lead time and termination/export. Compare certification scope, integration coverage, total cost and portability. No vendor selected until evidence is reviewed. See German questionnaire [07](07-indamed-discovery.md).
