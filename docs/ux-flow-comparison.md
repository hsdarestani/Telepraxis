# UX flow comparison

Dated 2026-12-24. This document compares public TeleClinic journeys with the implemented Telepraxis normal-product routes. It separates observations from independent design choices.

## Patient flow

| Stage | Public TeleClinic evidence | Telepraxis implementation | Parity decision |
|---|---|---|---|
| Discover | Public site and store listing present treatment discovery, search and short-wait indicators [S1][S23][S24][S28]. | Start exposes searchable service tiles, specialty selection and immediate care entry. | Evidence-supported. Search and contextual entry retained. |
| Intake | TeleClinic asks symptom and medication questions and checks whether the concern is suitable for video [S1][S5][S27]. | Three-step intake uses decision controls, optional attachment, insurance and explicit emergency notice. Draft is saved when users move back. | Evidence-supported after refinement. |
| Appointment | Public journey describes a desired time and an available doctor taking the request [S1][S5]. | Calendar step, availability, immediate queue and persistent visit timeline. | Evidence-supported for public behavior. |
| Consultation | App is the advertised consultation surface, with camera/microphone and stable connection prerequisites [S1][S23][S27]. | Waiting room, local device test, synthetic MeetOne room, reconnect state and chat/audio fallback. | Comparable interaction intent. Certification and private implementation remain unverified. |
| Outputs | Prescription, AU and referral are delivered in-app after clinician discretion [S1][S5][S23][S24]. | Documents are released, versioned, downloadable as explicitly invalid demo files and connected to pharmacy/payment actions. | Evidence-supported state sequence. No legal production claim. |
| Fulfillment | E-Rezept may be redeemed by eGK, app or paper code, with local or mail-order pharmacy options [S5]. | Local and mail-order choices, consent, delivery/withdrawal events and retry state are simulated. | Comparable public branch. TI certification is not asserted. |
| Support | Treatment support is reached from Documents/Behandlungen and returns by email or chat. There is no general hotline [S25]. | Profile support existed. This phase adds active-record proximity in the comparison and keeps ticket status persisted. | Public support pattern documented. |
| Dependents and cost | Children can be treated with guardian-related constraints [S3]. GKV, PKV and self-pay routes differ [S2][S1]. | Family workflow, insurance evidence and invoice/refund states are role-scoped. | Evidence-supported intent. Contract details remain synthetic. |

## Doctor flow

| Stage | Public TeleClinic evidence | Telepraxis implementation | Parity decision |
|---|---|---|---|
| Onboarding | Public practice materials describe a clinician/practice offering, external certified video and practice billing considerations [S4][S12]. | Credentials, practice association, MFA and scoped access are visible in Praxis and contextual cases. | Partially evidenced. Private queue details unavailable. |
| Work queue | Public material does not expose the authenticated request queue. | Übersicht is queue-first with patient review, acceptance/reassignment, identity check, record, room and handoff status. | Independent design under privacy and clinical safeguards. |
| Consultation | Public sources support video consultation and possible in-person escalation [S4][S27]. | Technical precheck, synthetic room, chat/audio fallback, clinical documentation and next-step disposition. | Comparable intent. Certified vendor behavior unverified. |
| Documents and billing | E-Rezept/AU/PVS/TI sources describe clinician sign/release and practice settlement requirements [S8][S9][S10][S16]. | Document selection, sign/release, MEDICAL OFFICE handoff, EBM/GOÄ-style synthetic settlement and CSV export. | Evidence-supported safeguards, synthetic integration. |

## Administration and supplementary flows

Authenticated TeleClinic administration, private workspace queues, partner contract editors and detailed reconciliation screens were not publicly accessible. Telepraxis therefore keeps these as professional independent operational designs. It exposes least privilege, effective dates, retries, audit, incidents and synthetic Demo indicators. Similarity scores are not assigned to those private workflows.

## Decision branches preserved

1. Video suitability can lead to appointment, immediate queue or an in-person recommendation.
2. Insurance route selects GKV, PKV or self-pay handling and affects the invoice path.
3. Clinical documents are released only after clinician completion and signature state.
4. Pharmacy fulfillment chooses local pickup or shipping and keeps transfer/withdrawal visible.
5. Connection failure leaves a reconnectable room and keeps text/audio fallback available.
6. Support and privacy requests are tracked rather than silently discarded.
