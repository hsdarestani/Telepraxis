# Telepraxis für die Präsentation

[Präsentationsumgebung öffnen](https://telepraxis.smarbiz.sbs/?presenter=1) und **Alle Funktionen** wählen. Die normale Startseite benötigt keine Szenarioauswahl. Im ersten Browser ist kein Passwort nötig. Unter **Ansicht** stehen Patientin, Arzt und Verwaltung zur Verfügung. Ein eingeladener Gast sieht nur seine Rolle. Für die Präsentation ein eigenes Browserprofil ohne Einladung verwenden.

Nur die vorgegebenen Testdaten verwenden. Zahlungen, medizinische Dokumente, Zustellung und externe Verbindungen sind simuliert. Die Kamera zeigt bei erteilter Berechtigung eine lokale Vorschau.

## Ablauf für die Besprechung

1. [Termin wählen](https://telepraxis.smarbiz.sbs/?demo=P11). Eine freie Uhrzeit wählen, Angaben bestätigen und Termin anfragen. In der Ansicht Arzt die Anfrage annehmen. Als Patientin das Wartezimmer öffnen.
2. [Behandlung](https://telepraxis.smarbiz.sbs/?demo=D07). Nachricht senden, Befund auswählen und Behandlung abschließen. Vor der Freigabe die Auswahl prüfen. In der Patientenansicht die Dokumente öffnen.
3. [Praxisübergabe](https://telepraxis.smarbiz.sbs/?demo=D14). Unter Schnittstellen zuerst Technischer Fehler wählen. Dialog schließen und an MEDICAL OFFICE senden. Danach Erfolgreich wählen und erneut senden. Erst dann bestätigt die Praxis den Empfang.
4. [Erstattung](https://telepraxis.smarbiz.sbs/?demo=P26). Erstattung anfordern, Erstattung prüfen und Erstatten wählen. Neu starten stellt die bezahlte, stornierte Buchung wieder her.
5. [Laborauftrag](https://telepraxis.smarbiz.sbs/?demo=X02). Auftrag einreichen, zur Patientin wechseln und einwilligen. Als Arzt den Befund und die weitere Entscheidung bestätigen.
6. [Abrechnung](https://telepraxis.smarbiz.sbs/?demo=A07). Einreichen, Ablehnen, erneut Einreichen, Anerkennen und Ausgleichen. CSV herunterladen.

**Neu starten** lädt ein frisches Beispiel. **Beenden** führt zur eigenen Praxis zurück. Auch ein Neuladen beginnt ein neues Beispiel. Ein Beispiel läuft nach einer Stunde ab. Eine Praxis läuft nach 24 Stunden ab. Einmalige Einladungen verfallen nach zehn Minuten.

Für [Befund beifügen](https://telepraxis.smarbiz.sbs/?demo=P10) unter Datei hinzufügen den Musterbefund speichern und genau diese Datei auswählen. Andere Inhalte werden abgewiesen.

[Alle Beispiele und Grenzen](acceptance.md)

## Zwei Browser

Im normalen Profil unter Geräte verbinden einen Arzt einladen. Den Einmallink in einem anderen Browserprofil öffnen. Als Patientin ins Wartezimmer gehen. Als Arzt die Behandlung starten und den Nachweis bestätigen. Beide Seiten wählen Video verbinden und erlauben die Geräte. Nur Testmaterial und fiktive Nachrichten verwenden. Die direkte WebRTC Verbindung benötigt einen erreichbaren Gegenpart. Es gibt keinen TURN Dienst. MeetOne bleibt simuliert.

## Testkonto

Im normalen Profil unter Konto erstellen den Beispielcode bestätigen. Unter Testkonto verwalten den Zugang erstellen. Kennung, Testpasswort und Ersatzcode werden einmal angezeigt. In einem zweiten Browser unter Profil und Testkonto verwalten anmelden. Eine Wiederherstellung ersetzt beide Codes und meldet bisherige Patienten ab. Die Praxis läuft nach 24 Stunden ab.

## Gemeinsame Vorstellung

Für die gemeinsame Sitzung die Einladungen der Praxis in getrennten Browserprofilen öffnen. Die Beispiele unter Alle Funktionen haben eigene Daten. Für den Dateitest nur die angebotenen Muster im Format PDF, PNG oder TXT verwenden.

Nach dem Gespräch die Dokumente prüfen und freigeben. Die Patientin kann die aktuelle Fassung öffnen und bei einem Rezept den gewünschten Apothekenweg bestätigen. Bei geöffnetem Portal erfolgt die erste Rückmeldung nach etwa zwölf Sekunden, die zweite nach etwa dreißig Sekunden. Bis zur ersten Rückmeldung kann die Patientin den Auftrag stornieren. Alle Vorgänge bleiben in der Testpraxis.

In der Verwaltung zeigt das Aktivitätsprotokoll die letzten Änderungen. Der JSON Export enthält zusätzlich die protokollierten Dokumentabrufe der laufenden Praxis.
