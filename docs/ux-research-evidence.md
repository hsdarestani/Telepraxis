# UX research evidence

Research snapshot date: 2026-12-24. German-language public sources were preferred. No authentication bypass, false medical request or private API inspection was used.

## Dated source register

- **S1 · TeleClinic patient journey** — https://www.teleclinic.com/so-funktionierts/
- **S2 · TeleClinic pricing and coverage** — https://www.teleclinic.com/preismodell/
- **S3 · TeleClinic dependent treatment FAQ** — https://support.teleclinic.com/hc/de/articles/16078298677916-K%C3%B6nnen-Kinder-auch-%C3%BCber-TeleClinic-behandelt-werden
- **S4 · TeleClinic clinician and practice information** — https://praxis.teleclinic.com/
- **S5 · TeleClinic prescriptions** — https://www.teleclinic.com/rezept/
- **S6 · TeleClinic refund FAQ** — https://support.teleclinic.com/hc/de/articles/16078347338140-Wann-bekomme-ich-mein-Geld-zur%C3%BCck-wenn-der-Termin-nicht-stattgefunden-hat
- **S7 · TeleClinic selective contracts** — https://www.teleclinic.com/selektiv-info/
- **S8 · KBV video and eGK guidance** — https://www.kbv.de/praxis/digitalisierung/anwendungen/videosprechstunde
- **S9 · gematik E-Rezept for practices** — https://www.gematik.de/anwendungen/e-rezept/praxen
- **S10 · KBV AU and gematik KIM** — https://www.kbv.de/praxis/verordnungen/arbeitsunfaehigkeit
- **S11 · TeleClinic specialties** — https://www.teleclinic.com/facharzt/
- **S12 · TeleClinic Workspace and Connect** — https://praxis.teleclinic.com/teleclinic-workspace/
- **S13 · TeleClinic assisted pharmacy care** — https://apotheke.teleclinic.com/landing-info
- **S14 · TeleClinic privacy notice** — https://www.teleclinic.com/datenschutz/
- **S15 · KV Niedersachsen partnership** — https://support.teleclinic.com/hc/de/articles/24821759037852-KVN-Kassen%C3%A4rztliche-Vereinigung-Niedersachsen-und-die-TeleClinic-Informationen-zur-Partnerschaft
- **S16 · INDAMED HL7 information** — https://www.indamed.de/module/hl7-schnittstelle-mit-medical-office/
- **S17 · GDPR** — https://eur-lex.europa.eu/eli/reg/2016/679/oj
- **S18 · BGB clinical documentation** — https://www.gesetze-im-internet.de/bgb/__630f.html
- **S19 · SGB V video and cloud provisions** — https://www.gesetze-im-internet.de/sgb_5/__365.html
- **S20 · BfArM software classification** — https://www.bfarm.de/DE/Medizinprodukte/Aufgaben/Feststellung-rechtlicher-Status-und-Klassifizierung/_artikel.html
- **S21 · KBV IT security** — https://www.kbv.de/praxis/digitalisierung/it-sicherheit
- **S22 · KBV authentication update** — https://www.kbv.de/praxis/tools-und-services/praxisnachrichten/2026/11-26/zuschlag-fuer-authentifizierung-von-patienten-verlaengert
- **S23 · Apple App Store listing** — https://apps.apple.com/de/app/teleclinic-online-arzt/id1094776229
- **S24 · Google Play listing** — https://play.google.com/store/apps/details?id=com.teleClinic.teleClinic&hl=de
- **S25 · TeleClinic support contact flow** — https://support.teleclinic.com/hc/de/articles/16078322974492-Gibt-es-eine-Support-Hotline-bzw-Telefonnummer
- **S26 · TeleClinic assisted telemedicine sequence** — https://support.teleclinic.com/hc/de/articles/28816687475612-Wie-l%C3%A4uft-eine-Sitzung-bei-assistierter-Telemedizin-aTM-Schritt-f%C3%BCr-Schritt-ab
- **S27 · TeleClinic video consultation limits** — https://www.teleclinic.com/wiki/videosprechstunde/
- **S28 · TeleClinic public product screenshots and IA summary** — https://ir-corporate.docmorris.com/media/document/463c1668-e77f-4673-b6d5-034c6e821ec5/assets/Company_Presentation_2606.pdf#page=37

## Verified observations

- TeleClinic public patient guidance describes registration, symptom questionnaire, a scheduled video consultation and digital documents. Prescription and sick-note issuance remain subject to clinician discretion [S1][S5][S27].
- Public product copy describes local and mail-order prescription fulfillment, GKV/PKV cost paths and app-based document management [S1][S2][S5][S23][S24].
- Public support guidance routes treatment-specific questions through the app’s Documents/Behandlungen context and states that there is no general support hotline [S25].
- The public dependent-treatment FAQ supports a family/child branch [S3].
- Public clinician/practice pages support onboarding, practice association, certified video and practice-oriented billing themes but do not reveal authenticated screens [S4][S12].
- Public assisted-telemedicine guidance exposes a pharmacy-supported sequence with identity/insurance capture, on-device triage, available-doctor handoff and e-prescription routing [S13][S26].
- Public store entries and product screenshots show a treatment-first mobile information architecture with search, short-wait signals, appointment, eAU and E-Rezept entry points [S23][S24][S28].

## Evidence classifications

- **Directly observed** means a public page, store listing or openly accessible journey exposes the relevant interaction or sequence.
- **Officially documented** means TeleClinic or a regulatory/partner source documents the behavior without exposing the private implementation.
- **Partially evidenced** means the outcome or role is public while queue, validation or internal sequencing remains private.
- **Inferred** means the design is a reasoned workflow choice based on the public product model and standard clinical operations.
- **Unverified** means no meaningful public evidence was found and no similarity claim is made.

## Limitations

- The authenticated TeleClinic patient account, clinician workspace, TeleClinic Workspace, Connect and administration surfaces were not inspected.
- No private API, source code, partner contract, clinician credential system or internal queue algorithm was accessed.
- App Store and Google Play descriptions are product claims and screenshots, not proof of all runtime behavior.
- Regulatory sources provide constraints and safeguards, not TeleClinic implementation proof.
- Telepraxis integrations remain synthetic. Demo documents, signatures, claims, payments and video services are not legally valid production services.

## Research-to-implementation decisions

- Keep treatment discovery and short paths visible at Start.
- Make suitability, emergency limits and clinician discretion explicit before submission.
- Keep questionnaire drafts and selection decisions when users navigate back.
- Place status, recovery and support near active records.
- Keep private administrative mechanics clearly independent and evidence-labeled.
