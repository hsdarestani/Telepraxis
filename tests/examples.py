import sys,os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox'])
 p=b.new_page(reduced_motion='reduce',viewport={'width':375,'height':800})
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(3000)
 def launch(k):
  p.goto(sys.argv[1]+'/?demo='+k)
  p.wait_for_selector('.exampleBar')
  assert p.evaluate('data.example')==k
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),k
  assert not errors,(k,errors)
 p.goto(sys.argv[1]);p.wait_for_selector('nav')
 original=p.evaluate('data.visits[0].uid')
 p.get_by_text('Alle Funktionen').click()
 keys=p.locator('.examples small').all_text_contents()
 assert len(set(keys))==69
 for k in keys:launch(k)
 print('69 isolated launches')
 launch('P26')
 def click(t):
  p.get_by_text(t,exact=True).first.click()
  p.wait_for_function('!busy')
 click('Erstattung anfordern')
 p.locator('header select').select_option('2');p.wait_for_function('role===2')
 click('Finanzen');p.locator('[data-key=bill0] summary').click();click('Erstatten')
 assert p.evaluate('data.visits[0].pay')==3
 click('Neu starten');p.wait_for_selector('.exampleBar')
 assert p.evaluate('data.visits[0].pay')==1
 click('Beenden');p.wait_for_selector('nav')
 assert p.evaluate('data.visits[0].uid')==original
 print('Refund, reset and restoration passed')
