"""Capture each normal section and each isolated capability for visual review."""
from pathlib import Path
import os,json,sys
from playwright.sync_api import sync_playwright
out=Path(os.environ.get('CAPTURE','screens/workflows'))
out.mkdir(exist_ok=True,parents=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox'])
 for width,height in [(390,844),(768,1024),(1440,960)]:
  p=b.new_page(viewport=dict(width=width,height=height),reduced_motion='reduce')
  p.set_default_timeout(15000)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.goto(sys.argv[1])
  p.wait_for_function('revision>=0&&!busy')
  def snap(k):
   p.wait_for_function('!busy')
   p.evaluate('document.fonts.ready')
   info=p.evaluate('''() => ({role,page, width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,overflow:[...document.querySelectorAll("main *")].filter(el=>el.clientWidth>0&&el.scrollWidth>el.clientWidth+3&&getComputedStyle(el).overflowX==='visible').map(el=>el.tagName+"."+el.className+" "+el.textContent.slice(0,20))})''')
   if info['width']>width or errors or info['overflow']:print(k,width,info,errors,flush=True)
   assert info['width']<=width and not errors and not info['overflow'],(k,width,errors)
   p.screenshot(path=str(out/f'{k}-{width}.jpg'),full_page=True,type='jpeg',quality=84,animations='disabled')
   (out/f'{k}-{width}.json').write_text(json.dumps(info))
  for r in range(3):
   p.locator('header select').select_option(str(r));p.wait_for_function(f'role==={r}&&!busy')
   names=p.locator('#nav .nav-item').all_text_contents()
   for n,name in enumerate(names):
    el=p.locator('#nav .nav-item').nth(n)
    if not el.is_visible():p.locator('.nav-more').click()
    el.click()
    snap(f'role{r}view{n}')
  for letter,num in [('P',31),('D',17),('A',13),('X',8)]:
   for i in range(1,num+1):
    k=f'{letter}{i:02}'
    p.goto(sys.argv[1]+'/?demo='+k);p.wait_for_selector('.exampleBar')
    assert p.evaluate('data.example')==k
    snap(k)
   print(width,letter,'done',flush=True)
  p.close()
 b.close()
