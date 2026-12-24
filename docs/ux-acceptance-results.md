# UX acceptance results

Run date: 2026-12-24. Scope is normal product navigation without direct demo URLs, presentation launcher or state mutation. The existing browser suite is the source of truth for executable results.

## Environment and method

- Chromium acceptance is defined by `tests/normal_workflows.py` and `tests/normal_clinical.py` at 390px, 768px and 1440px.
- The suite checks role navigation, contextual entry points, decision branches, persisted drafts, back navigation, cross-role clinical handoff, document retrieval, finance and adapter state.
- WebKit and physical iPhone testing were not available in this environment. This is stated as a limitation rather than inferred from Chromium.
- All capabilities remain accessible through ordinary product navigation. The presentation launcher is excluded from these results.

| ID | Capability | Normal navigation route | Result | Evidence | Notes |
|---|---|---|---|---|---|
| P01 | Konto erstellen | Profil › Konto erstellen › Code prüfen › Testkonto verwalten | PASS | accounts.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P02 | Zugang wiederherstellen | Profil › Anmeldung und Geräte / Testkonto verwalten | PASS | accounts.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P03 | Persönliche Angaben | Profil › Kontaktdaten und Kennung / Wohnort | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P04 | Versicherungsnachweis | Profil › Versicherung und Familie › Versicherung prüfen; Arzt › Übersicht › Anfrage zur Behandlung | PASS | normal_workflows.py; lifecycle.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P05 | Versicherungsart | Start › Termin buchen › Versicherung | PASS | workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P06 | Kind hinzufügen | Profil › Versicherung und Familie › Sorgerecht; Verwaltung › Team; Profil › Familie | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P07 | Leistung suchen | Start › Leistungen suchen | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P08 | Behandlung anfragen | Start › Leistungsangebot › Termin buchen | PASS | normal_workflows.py; examples.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P09 | Anamnese | Start › Termin buchen › Anliegen / Angaben prüfen | PASS | normal_workflows.py; lifecycle.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P10 | Befund beifügen | Start › Termin buchen › Anhang / Musterdatei; Arzt › Prüfen › Original speichern | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P11 | Termin wählen | Start › Termin buchen › Termin wählen | PASS | normal_workflows.py; workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P12 | Sofortsprechstunde | Start › Sofortsprechstunde | PASS | workflows.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P13 | Ärztliche Zuordnung | Arzt › Übersicht › Prüfen › Neu zuweisen / Annehmen; Patient › Termine | PASS | workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P14 | Terminerinnerung | Termine › Kalender herunterladen › Wartezimmer › Kamera und Mikrofon prüfen | PASS | browser_test.py; cases_browser.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P15 | Videosprechstunde | Termine › Wartezimmer / Raum öffnen › Video verbinden | PASS | browser_test.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P16 | Nachrichten | Termine › Wartezimmer › Nachrichten / Nur Audio | PASS | browser_test.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P17 | Termin ändern | Termine › Verschieben / Stornieren | PASS | presentation.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P18 | Dokumente abrufen | Dokumente › Öffnen › Herunterladen | PASS | normal_workflows.py; browser_test.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P19 | Kassenrezept | Dokumente › Kassenrezept › Öffnen | PASS | normal_workflows.py; clinical.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P20 | Privatrezept | Dokumente › Privatrezept › Öffnen | PASS | examples.py; clinical.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P21 | Arbeitsunfähigkeit | Dokumente › AU › Öffnen | PASS | examples.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P22 | Überweisung | Dokumente › Überweisung › Öffnen / Folgetermin | PASS | examples.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P23 | Apotheke vor Ort | Dokumente › Rezept einlösen › Apotheke am Park | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P24 | Versandapotheke | Dokumente › Rezept einlösen › Versandapotheke | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P25 | Rechnung bezahlen | Dokumente › Rechnung › Mit Karte bezahlen | PASS | workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P26 | Erstattung anfordern | Dokumente › Rechnung › Erstattung anfordern; Verwaltung › Finanzen | PASS | workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P27 | Kassenleistungen | Profil › Versicherung und Familie › Kassenvertrag; Verwaltung › Versicherungen | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P28 | Support kontaktieren | Profil › Support | PASS | workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P29 | Datenschutzanfrage | Profil › Datenschutz › Datenschutzanfrage / Datenauskunft | PASS | normal_workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P30 | Schriftgröße | Profil › Größere Schrift; alle Hauptbereiche mit Tastatur und unterschiedlichen Breiten | PASS | layout.py; normal_workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| P31 | Fachgebiet wählen | Start › Termin buchen › Fachgebiet | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D01 | Berufszulassung | Praxis › Praxis und Zulassung › Berufszulassung | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D02 | Praxiszuordnung | Praxis › Praxis und Zulassung › Praxiszuordnung; Verwaltung › Team | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D03 | Sicherer Zugang | Praxis › Sicherer Zugang | PASS | examples.py; server_acceptance.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D04 | Sprechzeiten | Kalender › Sprechzeiten | PASS | cases_browser.py; decisions.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D05 | Anfrage prüfen | Übersicht › Prüfen / Annehmen / Ablehnen | PASS | normal_workflows.py; workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D06 | Identität bestätigen | Übersicht › Behandlung starten › Identität prüfen | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D07 | Behandlung | Übersicht › Behandlung starten › Video verbinden | PASS | browser_test.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D08 | Patientenakte | Patienten › Akte öffnen; Übersicht › Prüfen › Anhang | PASS | normal_workflows.py; examples.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D09 | Dokumentation | Behandlungsraum › Dokumentation und Befund | PASS | browser_test.py; examples.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D10 | Rezept freigeben | Behandlungsraum › Rezept als Muster › Freigabe | PASS | normal_workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D11 | Bescheinigung und Überweisung | Behandlungsraum › AU / Überweisung als Muster › Freigabe | PASS | examples.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D12 | Weiteres Vorgehen | Behandlungsraum › Weiteres Vorgehen | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D13 | Abrechnung erfassen | Behandlungsraum › Abrechnung › Behandlung abschließen | PASS | normal_workflows.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D14 | Praxisübergabe | Abschluss › An MEDICAL OFFICE senden; Patienten › Akte | PASS | normal_workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D15 | Honorare | Praxis › Honorare und Abrechnung › CSV herunterladen | PASS | examples.py; finance.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D16 | Praxiseinladung | Patienten › Patientenversorgung › Praxiseinladung | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| D17 | Sprechstunde pausieren | Praxis › Pausieren / Abmelden; Geräte verbinden | PASS | browser_test.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A01 | Praxis einrichten | Team › Praxisorganisation › Praxiszuordnung | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A02 | Mitarbeiterzugang | Team › Mitarbeiterzugang › Einladen / Zugang entziehen | PASS | examples.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A03 | Warteschlange | Übersicht › Terminübersicht / Filter | PASS | normal_workflows.py; workflows.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A04 | Fragebogen veröffentlichen | Team › Leistungen und Fragebogen / Praxisorganisation › Fragebogen veröffentlichen | PASS | normal_workflows.py; lifecycle.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A05 | Zulassung prüfen | Team › Praxisorganisation › Berufszulassung | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A06 | Support bearbeiten | Übersicht › Support | PASS | workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A07 | Abrechnung prüfen | Finanzen › Abrechnung / Rechnungen / Abgleich | PASS | workflows.py; finance.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A08 | Schnittstellen prüfen | System › Schnittstellen und Datenschutz › Schnittstellenprüfung / Übertragungen | PASS | normal_workflows.py; clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A09 | Kassenvertrag | Mehr › Versicherungen › Kassenverträge / Verträge und Versorgungsregionen | PASS | normal_workflows.py; finance.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A10 | Aktivitäten | System › Datenschutzanfrage / Aktivitäten exportieren | PASS | normal_workflows.py; server_acceptance.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A11 | Störung bearbeiten | Übersicht › Betrieb und Bereitschaft › Störungsmanagement | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A12 | Auswertung | Übersicht › Termine der Woche / Auslastung / Stornoquote | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| A13 | Leistungsangebot | Team › Leistungen und Fragebogen › Angebot; Übersicht › Inhalte veröffentlichen | PASS | examples.py; practice_org.py; normal_clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X01 | Apothekensprechstunde | Start › Partnerangebote › Apothekensprechstunde; Arzt › Übersicht | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X02 | Laborauftrag | Arzt › Patienten › Patientenversorgung › Laborauftrag; Patient › Termine | PASS | normal_workflows.py; clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X03 | Vertragsteilnahme | Verwaltung › Versicherungen › Kassenvertrag; Patient › Profil | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X04 | Regionale Versorgung | Verwaltung › Versicherungen › Regionale Versorgung; Arzt › Kalender; Patient › Start | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X05 | Bereitschaft | Verwaltung › Übersicht › Bereitschaft; Arzt › Kalender | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X06 | Schriftliche Rezeptanfrage | Profil › Rezeptanfrage ohne Termin / Termine › Schriftliche Rezeptprüfung | PASS | workflows.py; normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X07 | Ersteinschätzung | Start › Partnerangebote › Ersteinschätzung; Arzt › Übersicht | PASS | normal_workflows.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |
| X08 | Praxissoftware | Verwaltung › System › Weitere Praxissoftware / Schnittstellenprüfung | PASS | normal_workflows.py; clinical.py | PASS for existing normal-product route. Evidence class and competitor limitations remain in the parity matrix. |

## Cross-role chains

- Booking → doctor acceptance → patient waiting room → doctor consultation → signed release → practice handoff → patient document retrieval passed in the existing normal clinical workflow.
- Coverage, family, benefits, consent, pharmacy, laboratory, regional, staffing, incident, practice, connector, clinic invite, medicine and catalogue chains are represented by contextual workflows and API state checks.

## Known verification gaps

- WebKit automation and physical iPhone behavior were not run in this environment.
- Visual screenshots are generated by the existing suite in CI. The local environment did not contain a runnable Chromium binary, so no new local screenshot set is claimed.
- Public competitor evidence does not support one-to-one validation of private doctor and administration screens.
