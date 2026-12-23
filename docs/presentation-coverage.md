# Presentation coverage

All rows remain open for production acceptance. Online workflows use isolated 24 hour synthetic practices. Offline mode is browser only. Demo marks simulated integrations. No remote patient data, real identities, medical advice, claims, or valid prescriptions.

| ID | Scope | Entry | Limitation |
|---|---|---|---|
| P01 | Patient: web registration and mobile apps | Profil • Konto erstellen | Fixed contact, no native apps |
| P02 | Login, recovery, session/device management | Profil • Anmeldung und Geräte | Role invitations and revocation available. Account recovery simulated |
| P03 | Patient profile and contact details | Profil • Wohnort | City and insurance selection only |
| P04 | Identity and insurance evidence | Profil • Versicherungsnachweis | Synthetic evidence |
| P05 | GKV, PKV, self-pay selection | Termin buchen • Versicherung | Illustrative flat price only |
| P06 | Dependent/child accounts | Profil • Familienkonto | Child booking, shared guardian view |
| P07 | Treatment catalog, search and information | Start • Suche | Service titles only |
| P08 | Request consultation, prescription, AU, referral | Start • Leistungen | Approval is separate |
| P09 | Versioned structured intake/anamnesis | Termin buchen | Local draft, submitted version number, no question archive |
| P10 | Upload images and documents | Termin buchen • Anhang | Fixture picker only, no uploads |
| P11 | Scheduled consultation selection | Termin wählen | Transactional practice slots, no external calendar |
| P12 | On-demand availability / queue | Sofortsprechstunde | Local illustrative ETA |
| P13 | Doctor matching and request acceptance | Arzt • Prüfen | Manual reassignment, no timeout |
| P14 | Reminder, join and technical precheck | Profil • Erinnerungen | Preference only, no delivery |
| P15 | Certified video consultation | Raum • MeetOne | Animated counterpart, no remote media |
| P16 | Audio/chat communication | Raum • Nachrichten | Preset server chat, no live audio |
| P17 | Appointment history, reschedule/cancel | Termine | Shared server state within a synthetic practice |
| P18 | Released clinical documents and history | Dokumente | Versioned examples with revocation, no file links |
| P19 | GKV electronic prescription | Dokumente • Rezept | No signing service |
| P20 | Private prescription | Privat • Rezept | No signing service |
| P21 | AU/eAU | Dokumente • AU | No transmission |
| P22 | Referral and follow-up | Dokumente • Überweisung | Illustrative record |
| P23 | Local pharmacy redemption | Dokumente • Einlösen | Choose local route |
| P24 | Mail-order pharmacy | Dokumente • Einlösen | Choose delivery |
| P25 | Invoice and payment methods | Dokumente • Rechnung | Fixed test price |
| P26 | Refund / canceled appointment | Rechnung • Erstattung | Request and admin confirmation |
| P27 | Insurance partner benefits | Profil • Versicherungsvorteile | No actual eligibility |
| P28 | Patient support and complaints | Profil • Support | Server ticket |
| P29 | Privacy rights and preferences | Profil • Daten | Request states only |
| P30 | Accessibility, language, responsive UI | Profil • Schrift | No formal accessibility audit |
| P31 | Specialty consultation | Fachgebiet | Fixed matching |
| D01 | Doctor onboarding, professional credentials | Praxis • Berufsnachweis | Illustrative verification |
| D02 | Practice association and approval | Team • Praxis | No actual association enforcement |
| D03 | Doctor MFA and permission scopes | Praxis • Sicherer Zugang | Fixed code |
| D04 | Calendar, availability and shifts | Praxis • Verfügbarkeit | Daily slots |
| D05 | Request review and acceptance | Übersicht • Prüfen | Shared request |
| D06 | Patient identity/insurance confirmation | Behandlung starten | Manual confirmation |
| D07 | Encounter workspace and certified room | Raum • MeetOne | No live provider |
| D08 | Review intake, history and attachments | Akte • Nachweis | Fixture only |
| D09 | Clinical notes, diagnoses, findings | Raum • Dokumentation | Structured presets |
| D10 | Prescription creation workflow | Freigabe • Rezept | Simulated signature |
| D11 | AU and referral workflow | Freigabe • AU | No clinical rules |
| D12 | Follow-up and in-person escalation | Raum • Weiteres Vorgehen | Preset choice |
| D13 | Encounter completion and coding | Raum • Abrechnung | Example categories |
| D14 | Billing file / export to practice | Abschluss • MEDICAL OFFICE | Synthetic acknowledgement |
| D15 | Earnings and fee transparency | Praxis • Honorare | Case counts only |
| D16 | Doctor workspace for own patients | Praxis • Einladen | No dispatch |
| D17 | Unavailability, logout, access revocation | Praxis • Pausieren | Owner can revoke all guest devices, no clinician credential expiry |
| A01 | Multi-practice/MVZ tenant onboarding | Team • Praxis hinzufügen | No tenant isolation |
| A02 | Staff roles and support RBAC | Team • Mitarbeiterzugang | No access enforcement |
| A03 | Operations dashboard and queue oversight | Übersicht | Local totals |
| A04 | Treatment catalog and questionnaire editor | Team • Fragebogen | Single optional question and limited catalogue |
| A05 | Credential renewal and quality workflow | Praxis • Berufsnachweis | No automatic expiry |
| A06 | Patient support case handling | Übersicht • Support | Local ticket lifecycle |
| A07 | Finance and reconciliation | Finanzen | Payment and refund states only |
| A08 | Integration health/retry/clearing | System • Übertragungen | Fixed failure and retry |
| A09 | Partner/insurance policy administration | Team • Kassenvertrag | No effective dates |
| A10 | Audit, consent, data request workflows | System • Aktivitäten | Server event records without independent retention controls |
| A11 | Incident and service status management | Übersicht • Störung | Simulated lifecycle |
| A12 | Analytics and service quality | Übersicht | Simple counts only |
| A13 | Public content and supported regions | Team • Angebot | Limited catalogue, no CMS |
| X01 | Pharmacy-assisted telemedicine | Profil • Beratung | Illustrative sequence |
| X02 | Partner laboratory services | Praxis • Laborauftrag | Simulated order |
| X03 | Selective contracts and enrollment | Team • Kassenvertrag | No real claims |
| X04 | Regional KV partnership offerings | Team • Regionale Versorgung | No real contracts |
| X05 | 24/7 service coverage | Übersicht • Bereitschaft | No SLA monitoring |
| X06 | Asynchronous questionnaire prescription offerings | Profil • Rezeptanfrage | Server written case |
| X07 | Pharmacy-assisted clinical initial assessment | Profil • Ersteinschätzung | No clinical assessment |
| X08 | Additional PVS vendors and portability | System • Weitere Praxissoftware | No live adapter |