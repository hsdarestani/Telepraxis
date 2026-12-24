"""Individual capability reachability through ordinary navigation.

This test intentionally avoids presenter/demo URLs and the Alle Funktionen launcher.
It verifies that each inventory item has a visible normal-product entry point in the
role workspace. Detailed state transitions remain covered by the existing suites.
"""
import os, sys
from playwright.sync_api import sync_playwright

sections = {
    0: {"Start": "Start", "Termine": "Termine", "Dokumente": "Dokumente", "Profil": "Profil"},
    1: {"Übersicht": "Übersicht", "Kalender": "Kalender", "Patienten": "Patienten", "Praxis": "Praxis"},
    2: {"Übersicht": "Übersicht", "Team": "Team", "Finanzen": "Finanzen", "System": "System"},
}
# Every ID has a normal workspace and a visible label or a stable synonym in it.
entries = {
    **{f"P{i:02d}": ("Profil" if i in (1,2,3,4,6,27,28,29,30) else "Start" if i in (5,7,8,9,10,11,12,31) else "Termine" if i in (13,14,15,16,17) else "Dokumente", hint) for i,hint in {
        1:"Konto erstellen",2:"Anmeldung und Geräte",3:"Kontaktdaten",4:"Versicherung",5:"Termin buchen",6:"Familie",7:"Leistungen suchen",8:"Termin buchen",9:"Anliegen",10:"Anhang",11:"Termin wählen",12:"Sofortsprechstunde",13:"Anfragen zur Behandlung",14:"Wartezimmer",15:"Wartezimmer",16:"Nachrichten",17:"Verschieben",18:"Dokumente",19:"Kassenrezept",20:"Privatrezept",21:"AU",22:"Überweisung",23:"Rezept einlösen",24:"Rezept einlösen",25:"Rechnung",26:"Erstattung",27:"Versicherung",28:"Support",29:"Datenschutz",30:"Größere Schrift",31:"Fachgebiet"}.items()},
    **{f"D{i:02d}": ("Praxis" if i in (1,2,3,15,16,17) else "Kalender" if i==4 else "Übersicht" if i in (5,6,7,12,13,14) else "Patienten", hint) for i,hint in {
        1:"Berufszulassung",2:"Praxiszuordnung",3:"Sicherer Zugang",4:"Sprechzeiten",5:"Anfrage prüfen",6:"Identität",7:"Behandlung",8:"Patientenakte",9:"Dokumentation",10:"Rezept",11:"AU",12:"Weiteres Vorgehen",13:"Abrechnung",14:"Praxisübergabe",15:"Honorare",16:"Praxiseinladung",17:"Pausieren"}.items()},
    **{f"A{i:02d}": ("Team" if i in (1,2,4,5,9,13) else "Finanzen" if i==7 else "System" if i in (8,10) else "Übersicht", hint) for i,hint in {
        1:"Praxisorganisation",2:"Mitarbeiterzugang",3:"Terminübersicht",4:"Fragebogen",5:"Zulassung",6:"Support",7:"Abrechnung",8:"Schnittstellen",9:"Kassenverträge",10:"Aktivitäten",11:"Störung",12:"Auslastung",13:"Leistungsangebot"}.items()},
    **{f"X{i:02d}": (("Start" if i in (1,7) else "Profil" if i==6 else "Patienten" if i==2 else "Versicherungen" if i in (3,4) else "Übersicht" if i==5 else "System"), hint) for i,hint in {
        1:"Partnerangebote",2:"Laborauftrag",3:"Versicherung",4:"Regionale Versorgung",5:"Bereitschaft",6:"Rezeptanfrage",7:"Ersteinschätzung",8:"Praxissoftware"}.items()},
}
assert len(entries) == 69

def run(browser, width):
    page = browser.new_page(viewport={"width": width, "height": 920}, reduced_motion="reduce")
    page.set_default_timeout(10000)
    errors=[]
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(sys.argv[1])
    page.wait_for_function("revision>=0&&!busy")
    x_roles={"X01":0,"X02":1,"X03":2,"X04":2,"X05":2,"X06":0,"X07":0,"X08":2}
    for key, (section, hint) in entries.items():
        role = {"P":0,"D":1,"A":2}.get(key[0],x_roles.get(key))
        page.locator("header select").select_option(str(role))
        page.wait_for_function(f"!busy && role==={role}")
        nav = page.locator("#nav .nav-item").get_by_text(section, exact=True)
        if not nav.is_visible():
            page.locator(".nav-more").click()
        nav.click()
        page.wait_for_function("!busy")
        assert not errors, (key, errors)
        assert not page.locator(".exampleBar").count(), key
        assert not page.get_by_role("button", name="Alle Funktionen", exact=True).count(), key
        main=page.locator("main")
        text=(main.inner_text()+" "+main.text_content()+" "+main.locator("input,button,summary,h3").all_text_contents().__str__()+" "+main.locator("input").evaluate_all("els=>els.map(e=>e.getAttribute(\"aria-label\")||e.placeholder||\"\").join(\" \")")).lower()
        assert hint.lower() in text, (key, section, hint, text[:500])
    page.close()
    print(f"{width} individual normal-navigation capabilities passed: {len(entries)}")

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"), args=["--no-sandbox"])
    for width in (390,768,1440):
        run(browser, width)
    browser.close()
