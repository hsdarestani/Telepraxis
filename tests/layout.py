import os,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox'])
 for width in (360,390,768,1024,1440):
  p=b.new_page(viewport=dict(width=width,height=890),reduced_motion='reduce')
  p.goto(sys.argv[1]);p.wait_for_selector('nav')
  for role in range(3):
   p.locator('header select').select_option(str(role));p.wait_for_function("!busy && role==="+str(role))
   for i in range(4):
    p.locator('nav button').nth(i).click()
    print(width,role,i,p.locator('main').evaluate('m=>[m.scrollHeight,m.querySelectorAll("button").length,m.querySelectorAll("select").length]'))
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.close()
