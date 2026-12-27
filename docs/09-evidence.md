# Evidence register
Public primary sources reviewed on 2026-12-16. Public descriptions are not proof of private APIs or internal implementation. Regulatory sources must be rechecked at launch. This is a functional benchmark, not an assertion of affiliation or access to proprietary software.

The provider handover was rechecked against official pages on 2026-12-27. The current review confirms that MEDICAL OFFICE publicly documents HL7 message exchange in its product material, gematik documents practice-side E-Rezept signing and TI storage, and KBV describes the need for a certified video service and practice notification. These sources still do not provide a Telepraxis contract, credentials, private API access or certification for this product.

| ID | Source | Supports |
|---|---|---|
| S1 | [TeleClinic patient journey](https://www.teleclinic.com/so-funktionierts/) | Registration, intake, mobile consultation, prescriptions, AU, referrals, cost routes |
| S2 | [TeleClinic pricing](https://www.teleclinic.com/preismodell/) | Coverage routes, partner benefits, questionnaire offerings |
| S3 | [TeleClinic children FAQ](https://support.teleclinic.com/hc/de/articles/16078298677916-K%C3%B6nnen-Kinder-auch-%C3%BCber-TeleClinic-behandelt-werden) | Dependent treatment |
| S4 | [Clinicians](https://praxis.teleclinic.com/) / [practice owners](https://praxis.teleclinic.com/informationen-praxisinhaber/) / [FAQ](https://praxis.teleclinic.com/fragen/) | Doctor workflows, external certified video, practice billing file and fee considerations |
| S5 | [Prescriptions](https://www.teleclinic.com/rezept/) | Prescription routes and redemption |
| S6 | [Refund FAQ](https://support.teleclinic.com/hc/de/articles/16078347338140-Wann-bekomme-ich-mein-Geld-zur%C3%BCck-wenn-der-Termin-nicht-stattgefunden-hat) | Payment/cancellation behavior |
| S7 | [Selective contracts](https://www.teleclinic.com/selektiv-info/) | Insurance partnership benefits |
| S8 | [KBV video](https://www.kbv.de/praxis/digitalisierung/anwendungen/videosprechstunde) / [eGK](https://www.kbv.de/praxis/praxisfuehrung/egk) | Certification, eligibility, known/unknown patient verification, settlement and follow-up |
| S9 | [gematik E-Rezept for practices](https://www.gematik.de/anwendungen/e-rezept/praxen) / [technical portal](https://fachportal.gematik.de/anwendungen/e-rezept) | PVS issue/sign, TI redemption |
| S10 | [KBV AU](https://www.kbv.de/praxis/verordnungen/arbeitsunfaehigkeit) / [gematik KIM](https://www.gematik.de/anwendungen/kim/faq) | AU restrictions and transmission |
| S11 | [TeleClinic specialist services](https://www.teleclinic.com/facharzt/) | Specialty and advertised availability |
| S12 | [TeleClinic Workspace](https://praxis.teleclinic.com/teleclinic-workspace/) / [Connect](https://connect.teleclinic.com/) | Practice-oriented offering; exact features to verify |
| S13 | [Pharmacy-assisted telemedicine](https://apotheke.teleclinic.com/landing-info) | Partner workflow and settlement |
| S14 | [TeleClinic privacy notice](https://www.teleclinic.com/datenschutz/) | Lab selective contracts, pharmacy services, roles/processing; not our legal basis |
| S15 | [KV Niedersachsen partnership](https://support.teleclinic.com/hc/de/articles/24821759037852-KVN-Kassen%C3%A4rztliche-Vereinigung-Niedersachsen-und-die-TeleClinic-Informationen-zur-Partnerschaft) | Regional collaboration |
| S16 | [INDAMED HL7](https://www.indamed.de/module/hl7-schnittstelle-mit-medical-office/) / [partners](https://www.indamed.de/medical-office-kooperationspartner/) / [contact](https://www.indamed.de/kontakt/) | Enterprise HL7 supported message domains and partnership inquiry; no proof of general REST/FHIR API |
| S17 | [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | Special-category data, lawful processing, DPIA, security and contracts |
| S18 | [BGB §630f](https://www.gesetze-im-internet.de/bgb/__630f.html) | Clinical documentation, corrections and retention |
| S19 | [SGB V §365](https://www.gesetze-im-internet.de/sgb_5/__365.html) / [§393](https://www.gesetze-im-internet.de/sgb_5/__393.html) | Video requirements and cloud provisions |
| S20 | [BfArM software classification](https://www.bfarm.de/DE/Medizinprodukte/Aufgaben/Feststellung-rechtlicher-Status-und-Klassifizierung/_artikel.html) | Intended purpose and medical device assessment |
| S21 | [KBV IT security](https://www.kbv.de/praxis/digitalisierung/it-sicherheit) | Practice security guidance |
| S22 | [KBV Nov 26 2026 authentication update](https://www.kbv.de/praxis/tools-und-services/praxisnachrichten/2026/11-26/zuschlag-fuer-authentifizierung-von-patienten-verlaengert) | Current unknown patient verification workflow |
| S23 | [INDAMED MEDICAL OFFICE performance description 2025](https://www.indamed.de/wp-content/uploads/2025/09/MEDICAL-OFFICE-Leistungsbeschreibung-2025.pdf) | Publicly described HL7 message domains and integration boundary |
| S24 | [KBV Videosprechstunde](https://www.kbv.de/praxis/digitalisierung/anwendungen/videosprechstunde) | Current certification, privacy and practice-notification requirements for video services |
| S25 | [gematik E-Rezept for practices](https://www.gematik.de/anwendungen/e-rezept/praxen) | Practice-side creation, signing and TI delivery model |

## Additional legal references for counsel verification
[SGB V §140a](https://www.gesetze-im-internet.de/sgb_5/__140a.html), [§129](https://www.gesetze-im-internet.de/sgb_5/__129.html), [§390](https://www.gesetze-im-internet.de/sgb_5/__390.html), [StGB §203](https://www.gesetze-im-internet.de/stgb/__203.html), [GOÄ](https://www.gesetze-im-internet.de/go__1982/), [MDR](https://eur-lex.europa.eu/eli/reg/2017/745/oj), [AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj). Applicability is not presumed.

## Unknowns / limitations
No authenticated competitor workspace, private API, source code, precise internal queue algorithm, partner contract, pricing schedule, actual commercial terms, INDAMED credentials, or verified practice authorization inspected. Proposed UI and architecture are independent engineering decisions. Estimates are scenarios, not quotes. Additional research and authorized demonstrations required before claiming complete one-to-one parity. No external outreach has been performed by this documentation change.
