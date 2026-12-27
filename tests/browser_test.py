import os,server,tempfile,threading,sys,runpy
from pathlib import Path
from playwright.sync_api import sync_playwright
class Local(server.Handler):
 def do_GET(self):
  resource=self.path.split('?')[0].lstrip('/')
  static={'sw.js':'application/javascript','manifest.webmanifest':'application/manifest+json',
          'icon.svg':'image/svg+xml','icon-192.png':'image/png','icon-512.png':'image/png','manrope.woff2':'font/woff2'}
  name=resource if resource in static else 'index.html'
  self.send_response(200)
  if os.getenv('TP_CHECK_CSP'):
   self.send_header('Content-Security-Policy', "default-src 'none'; connect-src 'self'; manifest-src 'self'; img-src 'self'; font-src 'self'; worker-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; media-src blob:; frame-ancestors 'none'; base-uri 'none'")
  self.send_header('Content-type',static.get(name,'text/html'));self.end_headers();self.wfile.write(Path(name).read_bytes())
with tempfile.TemporaryDirectory() as tmp:
 server.DB=tmp+'/test.db';server.init()
 http=server.ThreadingHTTPServer(('127.0.0.1',0),Local)
 url=os.environ['TP_ORIGIN']='http://localhost:'+str(http.server_port)
 threading.Thread(target=http.serve_forever,daemon=True).start()
 if len(sys.argv)>1:
  script=sys.argv[1];sys.argv=[script,url];runpy.run_path(script,run_name="__main__");sys.exit()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream','--autoplay-policy=no-user-gesture-required'])
  errors=[]
  def open_page(link):
   p=b.new_page(reduced_motion='reduce')
   p.set_default_timeout(6000)
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.on('response',lambda r:print('http',r.status) if r.status>=400 else None)
   p.goto(link);p.locator('nav').wait_for();return p
  def click(p,t):
   p.get_by_text(t,exact=True).first.click()
   p.wait_for_function('!busy')
   assert not errors,errors
  a=open_page(url)
  click(a,'Profil');click(a,'Geräte verbinden')
  a.locator('details[data-key=devices] button').nth(1).click()
  link=a.locator('#invite input').input_value()
  d=open_page(link)
  assert d.locator('header select').count()==0
  click(a,'Start');click(a,'Termin buchen');click(a,'Weiter');click(a,'09:00');click(a,'Weiter');a.check('#agree');click(a,'Termin anfragen')
  click(d,'Annehmen');a.wait_for_function('data.visits[0].state===1');click(a,'Wartezimmer');click(a,'Senden')
  click(d,'Behandlung starten');click(d,'Bestätigen und starten')
  a.wait_for_function('data.visits[0].state===3')
  for page in [a,d]:
   click(page,'Video verbinden')
  for page in [a,d]:
   page.wait_for_function("document.querySelector('#remote').videoWidth>0",timeout=17000)
   assert page.evaluate("document.querySelector('#remote').srcObject.getAudioTracks()[0].readyState==='live'")
  for sender,receiver in [(a,d),(d,a)]:
   sender.locator('#chatText').fill('Test <b> Text')
   click(sender,'Senden')
   receiver.locator('#messages .bubble:not(.mine)').filter(has_text='Test <b> Text').wait_for()
   assert not receiver.locator('#messages b').count()
  for page in [a,d]:
   page.wait_for_function("async()=>[...await rtc.pc.getStats()].some(([_,s])=>s.type==='inbound-rtp' && s.kind==='audio' && s.bytesReceived>0)",timeout=12000)
   click(page,'Audio aus')
   assert page.evaluate('!stream.getAudioTracks()[0].enabled')
   click(page,'Audio an')
  click(a,'Trennen')
  d.wait_for_function('!rtc',timeout=8000)
  for page in (d,a):click(page,'Nur Audio')
  for page in (a,d):
   page.wait_for_function("rtc?.pc.connectionState==='connected'",timeout=15000)
   assert page.evaluate("!stream.getVideoTracks().length")
   page.wait_for_function("async()=>[...await rtc.pc.getStats()].some(([_,s])=>s.type==='inbound-rtp' && s.kind==='audio' && s.bytesReceived>0)",timeout=12000)
  print('Bidirectional media, audio bytes, mute, audio fallback and escaped chat passed')
  d.locator('input').first.check();click(d,'Behandlung abschließen');click(d,'Signieren und freigeben')
  a.wait_for_function('data.visits[0].state===4')
  click(a,'Dokumente');click(a,'Öffnen')
  assert a.get_by_text('Rezept',exact=True).count()
  d.on('dialog',lambda dialog:dialog.accept());click(d,'Widerrufen')
  a.wait_for_function('data.visits[0].revoked')
  assert not errors,errors
  print('two browser workflow OK')
