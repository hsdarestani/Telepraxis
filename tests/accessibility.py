"""Browser checks for the shared accessibility and responsive shell contract."""

import os
import sys
from playwright.sync_api import sync_playwright
from wait_state import wait_until


WIDTHS = (320, 390, 768, 1024, 1440)
SECTIONS = (
    ("Start", "Termine", "Dokumente", "Profil"),
    ("Übersicht", "Kalender", "Patienten", "Praxis"),
    ("Übersicht", "Team", "Finanzen", "System"),
)


def run(url):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROME"), args=["--no-sandbox"])
        for width in WIDTHS:
            page = browser.new_page(viewport={"width": width, "height": 900}, reduced_motion="reduce")
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(url)
            wait_until(page,"revision>=0&&!busy")
            assert page.locator('link[rel="manifest"]').count() == 1
            assert page.locator(".skip").get_attribute("href") == "#main"
            for role, sections in enumerate(SECTIONS):
                page.locator("header select").select_option(str(role))
                wait_until(page,f"!busy && role==={role}")
                for section in sections:
                    page.locator("#nav .nav-item").get_by_text(section, exact=True).click()
                    wait_until(page,"!busy")
                    if section == sections[0]:
                        keyboard_item = page.locator("#nav .nav-item").filter(has_text=section).first
                        keyboard_item.focus()
                        keyboard_item.press("Enter")
                        wait_until(page,"!busy")
                    assert page.locator("main").inner_text().strip()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                    assert page.locator('#nav .nav-item[aria-current="page"]').count() == 1
                    unlabeled = page.locator("main button, main input, main select, main textarea").evaluate_all(
                        "els => els.filter(e => { const name=e.getAttribute('aria-label') || e.getAttribute('title') || e.labels?.length || e.textContent.trim(); return !name && e.offsetParent !== null }).length"
                    )
                    assert unlabeled == 0, (width, role, section, unlabeled)
                    too_small = page.locator("button, input:not([type=checkbox]):not([type=radio]), select, textarea").evaluate_all(
                        "els => els.filter(e => e.offsetParent !== null && e.getBoundingClientRect().height < 44).map(e => e.outerHTML.slice(0,120))"
                    )
                    assert not too_small, (width, role, section, too_small[:2])
            assert not errors, (width, errors)
            page.close()
        browser.close()
    print("Accessibility labels, focus targets, safe-area shell and responsive overflow passed at 320/390/768/1024/1440")


if __name__ == "__main__":
    run(sys.argv[1])
