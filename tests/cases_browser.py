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
   p.get_by_text(t,exact=True).first.click();check()
  def role(i):p.locator('header select').select_option(str(i));check()
  p.set_default_timeout(4000)
  p.wait_for_selector('nav')
  role(1);click('Kalender');click('Zeiten öffnen')
  assert '09:15' in p.locator('main').inner_text()
  for k,actors in p.evaluate("Object.entries(workflows).map(([k,a])=>[k,a[1]])"):
   for index,actor in enumerate(actors):
    role(int(actor))
    more=p.locator('.nav-more')
    if more.is_visible():more.click()
    p.locator('nav').get_by_text('Vorgänge',exact=True).click();check()
    target=p.locator('main button[onclick*="openTask(\''+k+'\'"]').first
    target.click();check()
    p.locator('main button.primary').click();check()
   assert p.evaluate("entries()[0].closed"),k
  role(0);click('Termine')
  with p.expect_download() as save:click('Kalender herunterladen')
  assert 'BEGIN:VEVENT' in save.value.path().read_text()
  print(width,'16 cases and export passed')
