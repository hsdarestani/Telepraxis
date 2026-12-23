# Presentation coverage

All rows remain open for production acceptance. Online workflows use isolated 24 hour synthetic practices. Offline mode is browser only. Demo marks simulated integrations. No remote patient data, real identities, medical advice, claims, or valid prescriptions.

| ID | Scope | Entry | Limitation |
|---|---|---|---|
| P01 | Patient: web registration and mobile apps | Profil • Konto erstellen | Fixed example contact and simulated delivery, one use code, PWA manifest only |
| P02 | Login, recovery, session/device management | Profil • Anmeldung und Geräte | Expiring practice sessions and guest revocation. No account directory |
| P03 | Patient profile and contact details | Profil • Wohnort | City and insurance selection only |
| P04 | Identity and insurance evidence | Vorgänge • Versicherung prüfen | Structured evidence decision, no card reader |
| P05 | GKV, PKV, self-pay selection | Termin buchen • Versicherung | Illustrative flat price only |
| P06 | Dependent/child accounts | Vorgänge • Sorgerecht | Reviewed synthetic guardian request. No separate child login |
| P07 | Treatment catalog, search and information | Start • Suche | Service titles only |
| P08 | Request consultation, prescription, AU, referral | Start • Leistungen | Approval is separate |
| P09 | Versioned structured intake/anamnesis | Termin buchen | Local draft, submitted version number, no question archive |
| P10 | Upload images and documents | Termin buchen • Anhang | Fixture picker only, no uploads |
| P11 | Scheduled consultation selection | Termin wählen | Transactional practice slots, no external calendar |
| P12 | On-demand availability / queue | Sofortsprechstunde | Local illustrative ETA |
| P13 | Doctor matching and request acceptance | Arzt • Prüfen | Manual reassignment, no timeout |
| P14 | Reminder, join and technical precheck | Termine • Kalender herunterladen | Calendar alarm, no push delivery |
| P15 | Certified video consultation | Raum • MeetOne | Animated counterpart, no remote media |
| P16 | Audio/chat communication | Raum • Nachrichten | Preset server chat, no live audio |
| P17 | Appointment history, reschedule/cancel | Termine | Shared server state within a synthetic practice |
| P18 | Released clinical documents and history | Dokumente | Version checked text downloads and withdrawal. Synthetic documents |
| P19 | GKV electronic prescription | Dokumente • Rezept | No signing service |
| P20 | Private prescription | Privat • Rezept | No signing service |
| P21 | AU/eAU | Dokumente • AU | No transmission |
| P22 | Referral and follow-up | Dokumente • Überweisung | Illustrative record |
| P23 | Local pharmacy redemption | Dokumente • Einlösen | Choose local route |
| P24 | Mail-order pharmacy | Dokumente • Einlösen | Choose delivery |
| P25 | Invoice and payment methods | Dokumente • Rechnung | Fixed test price |
| P26 | Refund / canceled appointment | Rechnung • Erstattung | Request and admin confirmation |
| P27 | Insurance partner benefits | Verwaltung • Vorgänge • Kassenvertrag | Example enrolment only |
| P28 | Patient support and complaints | Profil • Support | Server ticket |
| P29 | Privacy rights and preferences | Profil • Datenauskunft und Vorgänge | JSON export and request review. No legal retention engine |
| P30 | Accessibility, language, responsive UI | Profil • Schrift | No formal accessibility audit |
| P31 | Specialty consultation | Fachgebiet | Fixed matching |
| D01 | Doctor onboarding, professional credentials | Vorgänge • Berufszulassung | Synthetic review with role decisions |
| D02 | Practice association and approval | Verwaltung • Vorgänge • Praxiszuordnung | Association example, no legal membership |
| D03 | Doctor MFA and permission scopes | Praxis • Sicherer Zugang | Challenge verified by server, no independent factor delivery |
| D04 | Calendar, availability and shifts | Kalender • Sprechzeiten | Seven day window, 15 minute intervals |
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
| D15 | Earnings and fee transparency | Praxis • Abrechnung | Synthetic settlement states. No vendor statements |
| D16 | Doctor workspace for own patients | Vorgänge • Praxiseinladung | Invite shared patient only |
| D17 | Unavailability, logout, access revocation | Praxis • Pausieren | Owner can revoke all guest devices, no clinician credential expiry |
| A01 | Multi-practice/MVZ tenant onboarding | Vorgänge • Praxiszuordnung | Isolated practice sessions, no real MVZ provisioning |
| A02 | Staff roles and support RBAC | Team • Mitarbeiterzugang | No access enforcement |
| A03 | Operations dashboard and queue oversight | Übersicht | Aggregates from the current practice session |
| A04 | Treatment catalog and questionnaire editor | Vorgänge • Fragebogen veröffentlichen | Restricted preset templates |
| A05 | Credential renewal and quality workflow | Arzt • Vorgänge • Berufszulassung | Synthetic expiry only |
| A06 | Patient support case handling | Übersicht • Support | Local ticket lifecycle |
| A07 | Finance and reconciliation | Finanzen | Claims, rejections, retries, payments, CSV and example settlement |
| A08 | Integration health/retry/clearing | Vorgänge • Schnittstellenprüfung | Synthetic adapter state and retry |
| A09 | Partner/insurance policy administration | Vorgänge • Kassenvertrag | No external effective date checks |
| A10 | Audit, consent, data request workflows | System • Aktivitäten | Bounded export and server events, no independently immutable audit storage |
| A11 | Incident and service status management | Vorgänge • Störungsmanagement | Service interruption and recovery simulation |
| A12 | Analytics and service quality | Übersicht | Session booking volumes and cancellations |
| A13 | Public content and supported regions | Team • Angebot | Limited catalogue, no CMS |
| X01 | Pharmacy-assisted telemedicine | Vorgänge • Apothekensprechstunde | Partner referral simulation |
| X02 | Partner laboratory services | Arzt • Vorgänge • Laborauftrag | Consent and synthetic result follow up |
| X03 | Selective contracts and enrollment | Vorgänge • Kassenvertrag | Demonstration only |
| X04 | Regional KV partnership offerings | Vorgänge • Regionale Versorgung | No partner agreement |
| X05 | 24/7 service coverage | Vorgänge • Bereitschaft | Rota decisions, no real staff or service level guarantee |
| X06 | Asynchronous questionnaire prescription offerings | Profil • Rezeptanfrage | Written case, no real prescribing |
| X07 | Pharmacy-assisted clinical initial assessment | Vorgänge • Ersteinschätzung | Manual synthetic handoff only |
| X08 | Additional PVS vendors and portability | Vorgänge • Schnittstellenprüfung | Example connection only |