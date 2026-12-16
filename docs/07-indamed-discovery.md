# INDAMED / Praxis — technische Anfrage (Entwurf)
Nicht versendet. Ziel: verbindliche Machbarkeitsprüfung, keine Annahme eines vorhandenen Entwicklerzugangs.

**Betreff: Technische Kooperation – Anbindung einer eigenständigen Telemedizin-Plattform an MEDICAL OFFICE**

Guten Tag,

wir entwickeln eine eigenständige Telemedizin-Plattform für Deutschland mit Patienten-App, Ärzteportal und Praxisverwaltung. Die medizinisch rechtsverbindliche Dokumentation, Signatur sowie der Versand von E-Rezepten und eAU sollen zunächst über das zugelassene Praxisverwaltungssystem erfolgen. Wir möchten MEDICAL OFFICE über eine von Ihnen unterstützte und freigegebene Schnittstelle anbinden.

Bitte teilen Sie uns mit:

1. Können externe Softwareanbieter einen Partner-/Entwicklerzugang erhalten? Welche Voraussetzungen, Verträge, Kosten und typischen Bearbeitungszeiten gelten?
2. Welche MEDICAL OFFICE Editionen, Versionen und Module unterstützen die Anbindung einer externen Telemedizin-Plattform? Ist Ihre HL7-Schnittstelle auch für eine einzelne Vertragsarztpraxis verfügbar oder nur Enterprise/KIS/MVZ?
3. Gibt es eine dokumentierte REST-, FHIR-, HL7- oder sonstige Schnittstelle? Bitte stellen Sie Spezifikation, Authentifizierung, Lese-/Schreibrechte, Nachrichtenbeispiele und Versionspolitik bereit.
4. Können wir Patientenstammdaten und Versicherungsinformationen suchen, anlegen, ändern und eindeutig zuordnen? Welche Duplikat- und Konfliktregeln gelten?
5. Können Anamnesebögen, Termine, Behandlungsfälle, Dokumente, ICD-/Leistungsdaten und Abrechnungsinformationen strukturiert übergeben und zurückgelesen werden?
6. Kann ein Arzt aus unserem Portal einen zulässigen Arbeitsablauf in MEDICAL OFFICE für E-Rezept, eAU und Überweisungen starten? Welche Rückmeldungen über Signatur, Versand, Fehler, Korrektur und Freigabe sind verfügbar? Die Signatur bleibt beim berechtigten Arzt im zugelassenen System.
7. Ist ein unterstützter lokaler Connector oder ein Cloud-Endpunkt möglich? Welche Netzwerk-, VPN/mTLS-, Firewall-, Betriebs- und Supportanforderungen gelten? Gibt es freigegebene Deep Links oder Kontextübergaben?
8. Gibt es eine Testinstanz mit ausschließlich synthetischen Daten, Testlizenzen, TI-Testanbindung und einem Ansprechpartner für Entwickler?
9. Welche Gebühren fallen einmalig, pro Praxis, pro Benutzer, pro Schnittstelle oder pro Transaktion an? Welche SLA, Datenschutzverträge, Subunternehmer, Sicherheitsnachweise und Freigabeprüfungen sind erforderlich?
10. Können wir nach erfolgreicher Anbindung weitere Praxen/MVZs separat hinzufügen? Welche Änderungen sind je Installation notwendig, welche Datenexport- und Kündigungsmöglichkeiten bestehen?

Wir freuen uns über einen technischen Termin und eine schriftliche Einschätzung, welche der genannten Operationen tatsächlich unterstützt werden, wie der Zugang beantragt wird und in welchem Zeitraum wir mit Test- und Produktivzugang rechnen können.

Mit freundlichen Grüßen
Telepraxis Projektteam

Kontakt: https://www.indamed.de/kontakt/ (Partnerinteressent)
HL7: https://www.indamed.de/module/hl7-schnittstelle-mit-medical-office/

## Parallel von Praxis / KV anzufragen
- PVS Edition, Version, Betriebsform, lizenzierte Schnittstellen, verantwortlicher Praxis-IT-Dienstleister und Freigabe zur Kontaktaufnahme; keine Zugangsdaten per E-Mail.
- Nachweis der vorhandenen TI-/eHBA-/SMC-B-/KIM-/eRezept-/eAU-Funktionen; zuständige KV und tatsächliche Abrechnungsberechtigung, Videosprechstundenanzeige, zulässige Fälle, verwendete Abrechnungsdateiformate.
- Können neue/unbekannte Patienten nach den aktuellen Regeln authentifiziert werden? Wie dokumentiert die Praxis Versicherungsdaten, eEB, fehlenden Nachweis und Rückfragen?
- Kann die Plattform in der Regelversorgung den Patienten zur Praxis vermitteln, ohne eigene Krankenkassen-API? Welche zusätzlichen Verträge braucht das geplante Vergütungsmodell?
- Für Selektivverträge: sind Partnerschaften und ein Zugang zu Eligibility-/Enrollment-/Abrechnungsdaten grundsätzlich möglich? Wer entscheidet, welche Unterlagen braucht man, welche Vorlaufzeit und Kosten sind zu erwarten?

## Certified video vendor RFI
Ask for currently valid KBV listing, scope for branded app/SDK vs external link, test credentials, native iOS/Android and web, participant auth, TURN/network hosting, no default recording, consent flow, accessibility, DPA/subprocessors, data retention, SLA, certification expiry/change notification, pricing and integration lead time. Confirm exact deployment is covered, not merely vendor brand.
