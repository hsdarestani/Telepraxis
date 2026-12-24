"""Reach every capability through normal role navigation without the presenter."""
import os, sys
from playwright.sync_api import sync_playwright

patient = {f"P{i:02d}": s for i,s in enumerate((
    ["Profil"]*4 + ["Start"] + ["Profil"] + ["Start"]*6 + ["Termine"]*5 + ["Dokumente"]*14), 1)}
doctor = {f"D{i:02d}": s for i,s in enumerate((
    ["Praxis"]*3 + ["Kalender"] + ["Übersicht"]*10 + ["Praxis"]*3), 1)}
admin = {f"A{i:02d}": s for i,s in enumerate((
    ["Team"]*2 + ["Übersicht"]*2 + ["Team"]*3 + ["System"]*2 + ["Übersicht"]*2 + ["Team"]*2), 1)}
supp = {"X01":"Start","X02":"Patienten","X03":"Versicherungen","X04":"Versicherungen","X05":"Übersicht","X06":"Profil","X07":"Start","X08":"System"}
entries = {**patient, **doctor, **admin, **supp}
assert len(entries) == 69
roles = {"P": 0, "D": 1, "A": 2, "X": 0}
x_roles = {"X02": 1, "X03": 2, "X04": 2, "X05": 2, "X08": 2}

def run(browser, width):
    page = browser.new_page(viewport={"width": width, "height": 920}, reduced_motion="reduce")
    page.set_default_timeout(10000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(sys.argv[1])
    page.wait_for_function("revision>=0&&!busy")
    for key, section in entries.items():
        role = x_roles.get(key, roles[key[0]])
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
        assert page.locator("main").inner_text().strip(), (key, section)
    page.close()
    print(f"{width} individual normal-navigation capabilities passed: {len(entries)}")

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"), args=["--no-sandbox"])
    for width in (390, 768, 1440):
        run(browser, width)
    browser.close()
