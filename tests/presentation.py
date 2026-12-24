from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('os').getenv('CHROME'),args=['--no-sandbox'])
 for width in [375,1280]:
  p=b.new_page(viewport={'width':width,'height':850})
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.goto(sys.argv[1])
  p.set_default_timeout(2200)
  def check():
   p.wait_for_function('!busy')
   assert not errors,errors
   assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"),p.locator('main').inner_text()[:70]
  def click(t):
   p.get_by_text(t,exact=True).first.click()
   check()
  def role(i):p.locator('header select').select_option(str(i));check()
  check()
  p.wait_for_timeout(400)
  p.screenshot(path="check"+str(width)+".png")
  click('Termin buchen');click('Weiter');click('09:00');click('Weiter');p.check('#agree');click('Termin anfragen')
  role(1);click('Annehmen');role(0);click('Wartezimmer');role(1);click('Behandlung starten');click('Bestätigen und starten')
  p.locator('input').first.check();click('Behandlung abschließen');click('Signieren und freigeben');role(0);click('Dokumente');click('Öffnen');click('Zurück')
  role(2)
  for t in ['Team','Finanzen','System']:click(t)
  p.goto(sys.argv[1]+'/?presenter=1');p.wait_for_selector('header select');p.wait_for_timeout(500);check()
  role(2);click('System')
  for t in ['Sitzung zurücksetzen','Zurücksetzen']:click(t)
  p.goto(sys.argv[1]);p.wait_for_selector('header select');p.wait_for_timeout(500);check()
  click('Verschieben');click('11:30');click('Weiter');p.check('#agree');click('Termin anfragen');click('Stornieren');click('Absagen')
  print(width,'OK')
