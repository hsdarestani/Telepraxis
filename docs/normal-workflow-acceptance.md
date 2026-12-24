# Normal-product workflow acceptance

Scope: synthetic demonstration only. No real clinical service, insurance entitlement, qualified electronic signature, claims or certified provider is asserted. The presentation launcher is not a prerequisite for any entry below.

The table maps all 69 original inventory IDs to an ordinary user entry and regression evidence. A referenced test is coverage, not a claim that every criterion in the external production gates has been passed. CI reports the actual results for each run. Some capabilities remain synthetic presets as documented in [presentation coverage](presentation-coverage.md).

| ID | Capability | Normal product workflow | Regression evidence |
|---|---|---|---|
| P01 | Patient: web registration and mobile apps | Profil › Konto erstellen › Code prüfen › Testkonto verwalten | accounts.py |
| P02 | Login, recovery, session/device management | Profil › Anmeldung und Geräte / Testkonto verwalten | accounts.py |
| P03 | Patient profile and contact details | Profil › Kontaktdaten und Kennung / Wohnort | examples.py; lifecycle.py; normal_clinical.py |
| P04 | Identity and insurance evidence | Profil › Versicherung und Familie › Versicherung prüfen; Arzt › Übersicht › Anfrage zur Behandlung | normal_workflows.py; lifecycle.py |
| P05 | GKV, PKV, self-pay selection | Start › Termin buchen › Versicherung | workflows.py; normal_clinical.py |
| P06 | Dependent/child accounts | Profil › Versicherung und Familie › Sorgerecht; Verwaltung › Team; Profil › Familie | normal_workflows.py |
| P07 | Treatment catalog, search and information | Start › Leistungen suchen | normal_workflows.py |
| P08 | Request consultation, prescription, AU, referral | Start › Leistungsangebot › Termin buchen | normal_workflows.py; examples.py |
| P09 | Versioned structured intake/anamnesis | Start › Termin buchen › Anliegen / Angaben prüfen | normal_workflows.py; lifecycle.py |
| P10 | Upload images and documents | Start › Termin buchen › Anhang / Musterdatei; Arzt › Prüfen › Original speichern | examples.py; lifecycle.py; normal_clinical.py |
| P11 | Scheduled consultation selection | Start › Termin buchen › Termin wählen | normal_workflows.py; workflows.py |
| P12 | On-demand availability / queue | Start › Sofortsprechstunde | workflows.py; lifecycle.py; normal_clinical.py |
| P13 | Doctor matching and request acceptance | Arzt › Übersicht › Prüfen › Neu zuweisen / Annehmen; Patient › Termine | workflows.py |
| P14 | Reminder, join and technical precheck | Termine › Kalender herunterladen › Wartezimmer › Kamera und Mikrofon prüfen | browser_test.py; cases_browser.py |
| P15 | Certified video consultation | Termine › Wartezimmer / Raum öffnen › Video verbinden | browser_test.py |
| P16 | Audio/chat communication | Termine › Wartezimmer › Nachrichten / Nur Audio | browser_test.py |
| P17 | Appointment history, reschedule/cancel | Termine › Verschieben / Stornieren | presentation.py |
| P18 | Released clinical documents and history | Dokumente › Öffnen › Herunterladen | normal_workflows.py; browser_test.py |
| P19 | GKV electronic prescription | Dokumente › Kassenrezept › Öffnen | normal_workflows.py; clinical.py; normal_clinical.py |
| P20 | Private prescription | Dokumente › Privatrezept › Öffnen | examples.py; clinical.py; normal_clinical.py |
| P21 | AU/eAU | Dokumente › AU › Öffnen | examples.py; normal_clinical.py |
| P22 | Referral and follow-up | Dokumente › Überweisung › Öffnen / Folgetermin | examples.py; normal_clinical.py |
| P23 | Local pharmacy redemption | Dokumente › Rezept einlösen › Apotheke am Park | examples.py; lifecycle.py; normal_clinical.py |
| P24 | Mail-order pharmacy | Dokumente › Rezept einlösen › Versandapotheke | examples.py; lifecycle.py; normal_clinical.py |
| P25 | Invoice and payment methods | Dokumente › Rechnung › Mit Karte bezahlen | workflows.py; normal_clinical.py |
| P26 | Refund / canceled appointment | Dokumente › Rechnung › Erstattung anfordern; Verwaltung › Finanzen | workflows.py |
| P27 | Insurance partner benefits | Profil › Versicherung und Familie › Kassenvertrag; Verwaltung › Versicherungen | normal_workflows.py |
| P28 | Patient support and complaints | Profil › Support | workflows.py |
| P29 | Privacy rights and preferences | Profil › Datenschutz › Datenschutzanfrage / Datenauskunft | normal_workflows.py; normal_clinical.py |
| P30 | Accessibility, language, responsive UI | Profil › Größere Schrift; alle Hauptbereiche mit Tastatur und unterschiedlichen Breiten | layout.py; normal_workflows.py; normal_clinical.py |
| P31 | Specialty consultation | Start › Termin buchen › Fachgebiet | examples.py; lifecycle.py; normal_clinical.py |
| D01 | Doctor onboarding, professional credentials | Praxis › Praxis und Zulassung › Berufszulassung | normal_workflows.py |
| D02 | Practice association and approval | Praxis › Praxis und Zulassung › Praxiszuordnung; Verwaltung › Team | normal_workflows.py |
| D03 | Doctor MFA and permission scopes | Praxis › Sicherer Zugang | examples.py; server_acceptance.py; normal_clinical.py |
| D04 | Calendar, availability and shifts | Kalender › Sprechzeiten | cases_browser.py; decisions.py |
| D05 | Request review and acceptance | Übersicht › Prüfen / Annehmen / Ablehnen | normal_workflows.py; workflows.py |
| D06 | Patient identity/insurance confirmation | Übersicht › Behandlung starten › Identität prüfen | normal_workflows.py |
| D07 | Encounter workspace and certified room | Übersicht › Behandlung starten › Video verbinden | browser_test.py |
| D08 | Review intake, history and attachments | Patienten › Akte öffnen; Übersicht › Prüfen › Anhang | normal_workflows.py; examples.py; normal_clinical.py |
| D09 | Clinical notes, diagnoses, findings | Behandlungsraum › Dokumentation und Befund | browser_test.py; examples.py; normal_clinical.py |
| D10 | Prescription creation workflow | Behandlungsraum › Rezept als Muster › Freigabe | normal_workflows.py; normal_clinical.py |
| D11 | AU and referral workflow | Behandlungsraum › AU / Überweisung als Muster › Freigabe | examples.py; normal_clinical.py |
| D12 | Follow-up and in-person escalation | Behandlungsraum › Weiteres Vorgehen | examples.py; lifecycle.py; normal_clinical.py |
| D13 | Encounter completion and coding | Behandlungsraum › Abrechnung › Behandlung abschließen | normal_workflows.py; lifecycle.py; normal_clinical.py |
| D14 | Billing file / export to practice | Abschluss › An MEDICAL OFFICE senden; Patienten › Akte | normal_workflows.py; normal_clinical.py |
| D15 | Earnings and fee transparency | Praxis › Honorare und Abrechnung › CSV herunterladen | examples.py; finance.py; normal_clinical.py |
| D16 | Doctor workspace for own patients | Patienten › Patientenversorgung › Praxiseinladung | normal_workflows.py |
| D17 | Unavailability, logout, access revocation | Praxis › Pausieren / Abmelden; Geräte verbinden | browser_test.py; lifecycle.py; normal_clinical.py |
| A01 | Multi-practice/MVZ tenant onboarding | Team › Praxisorganisation › Praxiszuordnung | normal_workflows.py |
| A02 | Staff roles and support RBAC | Team › Mitarbeiterzugang › Einladen / Zugang entziehen | examples.py; lifecycle.py; normal_clinical.py |
| A03 | Operations dashboard and queue oversight | Übersicht › Terminübersicht / Filter | normal_workflows.py; workflows.py; normal_clinical.py |
| A04 | Treatment catalog and questionnaire editor | Team › Leistungen und Fragebogen / Praxisorganisation › Fragebogen veröffentlichen | normal_workflows.py; lifecycle.py; normal_clinical.py |
| A05 | Credential renewal and quality workflow | Team › Praxisorganisation › Berufszulassung | normal_workflows.py |
| A06 | Patient support case handling | Übersicht › Support | workflows.py |
| A07 | Finance and reconciliation | Finanzen › Abrechnung / Rechnungen / Abgleich | workflows.py; finance.py; normal_clinical.py |
| A08 | Integration health/retry/clearing | System › Schnittstellen und Datenschutz › Schnittstellenprüfung / Übertragungen | normal_workflows.py; clinical.py |
| A09 | Partner/insurance policy administration | Mehr › Versicherungen › Kassenverträge / Verträge und Versorgungsregionen | normal_workflows.py; finance.py |
| A10 | Audit, consent, data request workflows | System › Datenschutzanfrage / Aktivitäten exportieren | normal_workflows.py; server_acceptance.py; normal_clinical.py |
| A11 | Incident and service status management | Übersicht › Betrieb und Bereitschaft › Störungsmanagement | normal_workflows.py |
| A12 | Analytics and service quality | Übersicht › Termine der Woche / Auslastung / Stornoquote | normal_workflows.py |
| A13 | Public content and supported regions | Team › Leistungen und Fragebogen › Angebot; Übersicht › Inhalte veröffentlichen | examples.py; practice_org.py; normal_clinical.py |
| X01 | Pharmacy-assisted telemedicine | Start › Partnerangebote › Apothekensprechstunde; Arzt › Übersicht | normal_workflows.py |
| X02 | Partner laboratory services | Arzt › Patienten › Patientenversorgung › Laborauftrag; Patient › Termine | normal_workflows.py; clinical.py |
| X03 | Selective contracts and enrollment | Verwaltung › Versicherungen › Kassenvertrag; Patient › Profil | normal_workflows.py |
| X04 | Regional KV partnership offerings | Verwaltung › Versicherungen › Regionale Versorgung; Arzt › Kalender; Patient › Start | normal_workflows.py |
| X05 | 24/7 service coverage | Verwaltung › Übersicht › Bereitschaft; Arzt › Kalender | normal_workflows.py |
| X06 | Asynchronous questionnaire prescription offerings | Profil › Rezeptanfrage ohne Termin / Termine › Schriftliche Rezeptprüfung | workflows.py; normal_workflows.py |
| X07 | Pharmacy-assisted clinical initial assessment | Start › Partnerangebote › Ersteinschätzung; Arzt › Übersicht | normal_workflows.py |
| X08 | Additional PVS vendors and portability | Verwaltung › System › Weitere Praxissoftware / Schnittstellenprüfung | normal_workflows.py; clinical.py |

## UX benchmark extension

`tests/ux_normal_navigation.py` adds an individual reachability assertion for every P01–P31, D01–D17, A01–A13 and X01–X08 capability through ordinary role navigation at 390px, 768px and 1440px. It deliberately avoids direct demo URLs and the `Alle Funktionen` presentation launcher. Detailed transitions remain covered by the existing normal workflow, lifecycle, clinical, finance and practice-organization suites.
