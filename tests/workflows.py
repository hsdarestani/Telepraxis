from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('os').getenv('CHROME'),args=['--no-sandbox'])
 for width in [360,1024]:
  p=b.new_page(viewport={'width':width,'height':850})
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.emulate_media(reduced_motion="reduce");p.goto(sys.argv[1])
  p.set_default_timeout(1200)
  def check():
   p.wait_for_function('!busy')
   assert not errors,errors
   p.evaluate("""()=>{for(const element of document.querySelectorAll('[onclick],[onchange]'))for(const k of ['onclick','onchange']) if(element.hasAttribute(k)) new Function(element.getAttribute(k))}""")
   assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
  def click(t):
   locs=p.get_by_text(t,exact=True)
   target=next((locs.nth(i) for i in range(locs.count()) if locs.nth(i).is_visible()),locs.first)
   target.click();check()
  def role(i):p.locator('header select').select_option(str(i));check()
  def section(k):
   p.locator('details[data-key="'+k+'"] summary').click();check()
  for i in range(3):
   role(i)
   for n in range(4):
    p.locator('nav button').nth(n).click();check()
  role(0);click('Termin buchen');p.locator('.decision').nth(4).locator('button').nth(1).click();click('Weiter');click('09:00');click('Weiter');p.check('#agree');click('Termin anfragen')
  click('Dokumente');section('bill0');click('Mit Karte bezahlen');click('Termine');click('Stornieren');click('Absagen');click('Dokumente');section('bill0');click('Erstattung anfordern')
  role(2);click('Finanzen');section('bill0');click('Erstatten');assert p.get_by_text('Erstattet',exact=True).count()
  role(0);click('Profil');section('ticket');click('Anfrage senden');role(2);section('ticket');click('Übernehmen');click('Lösen')
  role(0);click('Sofortsprechstunde');click('Warteliste prüfen');click('Angaben bestätigen und einreihen')
  role(1);click('Prüfen');click('Neu zuweisen');click('Annehmen');role(0);click('Wartezimmer');click('Senden')
  role(1);click('Behandlung starten');click('Bestätigen und starten');click('Senden');click('Gespräch beenden');click('Gespräch öffnen')
  role(0);click('Profil');section('asyncRx');click('Fragebogen anfordern');click('Anfrage stellen');click('Weiter');p.check('#agree');click('Termin anfragen');role(1);click('Annehmen');click('Anfrage bearbeiten');click('Bestätigen und starten');click('Behandlung abschließen');click('Signieren und freigeben');click('An MEDICAL OFFICE senden')
  print(width,'extended OK')
