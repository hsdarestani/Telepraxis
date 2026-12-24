import sys,os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox'])
 p=b.new_page(reduced_motion='reduce',viewport={'width':375,'height':800})
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(6000)
 def launch(k):
  p.goto(sys.argv[1]+'/?demo='+k)
  p.wait_for_selector('.exampleBar')
  assert p.evaluate('data.example')==k
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),k
  assert not errors,(k,errors)
 p.goto(sys.argv[1]+'/?presenter=1');p.wait_for_selector('nav')
 original=p.evaluate('data.visits[0].uid')
 p.get_by_text('Alle Funktionen').click()
 keys=p.locator('.examples small').all_text_contents()
 assert len(set(keys))==69
 def wait():p.wait_for_function('!busy')
 def click(t):
  locs=p.get_by_text(t,exact=True)
  target=next((locs.nth(i) for i in range(locs.count()) if locs.nth(i).is_visible()),locs.first)
  target.click();wait()
 def choose(label):
  p.locator("label").filter(has_text=label).locator("select").first.select_option('1');wait()
 def verify(k):
  if p.evaluate('!!casesById[data.example]'):
   for _ in range(8):
    if p.evaluate('entries()[0]?.closed'):break
    p.locator('main .panel button.primary, main .panel button[onclick*="nextActor"]').first.click();wait()
   assert p.evaluate('entries()[0].closed && !entries()[0].denied')
  elif k in ['P01','P02','D03']:
   click('Zugang wiederherstellen' if k=='P02' else 'Code anfordern')
   panel=p.locator('details[open] .inside')
   panel.locator('input').fill(panel.locator('div[id^=code_] p').inner_text()[-6:])
   click('Code prüfen');p.wait_for_function('Object.values(data.flow).includes(2)')
  elif k=='P03':
   choose('Wohnort');assert p.evaluate('data.flow.city')==1
   click('Kontaktdaten und Kennung')
   choose('Kontaktadresse');assert p.evaluate('data.contact')==1
   choose('Versichertenkennung')
   assert p.evaluate('data.identifier===1 && data.aliases[0]===data.aliases[1] && !!data.primaryId')
  elif k=='P07':
   p.get_by_label('Leistungen suchen').fill('Rezept');assert p.locator('.tile:visible').count()==1
  elif k in ('P05','P08','P09','P10','P11','P31','X06'):
   if k=='X06':click('Fragebogen anfordern');click('Anfrage stellen')
   if k=='P09':p.locator('.decision').nth(5).locator('button').nth(1).click()
   if k in ('P05','P08','P10','P31'):p.locator('.decision').nth(dict(P05=4,P08=0,P10=5,P31=1)[k]).locator('button').nth(1).click()
   if k!='P11':click('Weiter')
   if k!='X06':click('09:00');click('Weiter')
   p.check('#agree');click('Termin anfragen');assert p.evaluate('data.visits[0].state')==0
  elif k=='P12':click('Angaben bestätigen und einreihen');assert p.evaluate('data.visits[0].instant')
  elif k in ('P13','D05'):click('Annehmen');assert p.evaluate('data.visits[0].state')==1
  elif k=='P14':
   with p.expect_download() as save:click('Kalender herunterladen')
   assert 'VALARM' in save.value.path().read_text()
  elif k in ('P15','D07'):click('Gespräch beenden');click('Gespräch öffnen');assert p.locator('.stage').count()
  elif k=='P16':click('Senden');assert p.evaluate('data.visits[0].chat.length')==2
  elif k=='P17':click('Stornieren');click('Absagen');assert p.evaluate('data.visits[0].state')==5
  elif k in ('P18','P19','P20','P21','P22'):
   click('Öffnen')
   with p.expect_download() as doc:click('Herunterladen')
   assert 'UNGÜLTIG' in doc.value.path().read_text(encoding='utf-8')
  elif k in ('P23','P24'):click('Übermittlung erlauben');assert p.evaluate('data.visits[0].redeemed')
  elif k=='P25':click('Mit Karte bezahlen');assert p.evaluate('data.visits[0].pay')==1
  elif k=='P28':click('Anfrage senden');assert p.evaluate('data.flow.ticket')==1
  elif k=='P30':click('Größere Schrift');assert p.evaluate('data.large')
  elif k=='D04':click('Zeiten öffnen');assert '09:15' in p.locator('main').inner_text()
  elif k=='D06':click('Bestätigen und starten');assert p.evaluate('data.visits[0].checked')
  elif k=='D08':click('Ansehen');assert p.locator('dialog[open]').count()
  elif k in ('D09','D10','D11','D12','D13'):
   if k not in ('D10','D11'):
    p.locator({'D09':'select[onchange*=".note"]','D12':'#plan','D13':'select[onchange*=".code"]'}[k]).select_option('1')
    click('Behandlung abschließen')
   click('Signieren und freigeben');assert p.evaluate('data.visits[0].signed')
  elif k=='D14':click('An MEDICAL OFFICE senden');assert p.evaluate('data.visits[0].sent')
  elif k in ('D15','A10'):
   with p.expect_download() as save:click('CSV herunterladen' if k=='D15' else 'Aktivitäten exportieren')
   assert save.value.path().stat().st_size>10
   if k=='A10':
    import json
    records=json.loads(save.value.path().read_text())
    assert [x['action'] for x in records]==['release','book']
    assert records[0]['visit']==records[1]['visit']
  elif k=='D17':click('Pausieren');assert not p.evaluate('data.open')
  elif k=='A02':click('Einladen');click('Termine freigeben');click('Zugang entziehen');assert p.evaluate('data.flow.staff')==3
  elif k in ('A03','A12'):
   p.locator('header select').select_option('0');wait();click('Sofortsprechstunde');click('Warteliste prüfen');click('Angaben bestätigen und einreihen')
   p.locator('header select').select_option('2');wait();assert 'Warteliste · 1' in p.locator('main').inner_text()
  elif k=='A06':click('Übernehmen');click('Lösen');assert p.evaluate('data.flow.ticket')==3
  elif k=='A07':click('Einreichen');click('Anerkennen');click('Ausgleichen');assert p.evaluate('data.visits[0].claim')==4
  elif k=='A13':choose('Angebot');assert p.evaluate('data.flow.catalog')==1
  else:assert k=='P26'
 failures=[]
 for k in keys:
  try:launch(k);verify(k)
  except Exception as e:
   failures.append(k);print('FAIL',k,str(e)[:230],flush=True)
 assert not failures,failures

 print('69 isolated launches')
 launch('P26')
 def click(t):
  p.get_by_text(t,exact=True).first.click()
  p.wait_for_function('!busy')
 click('Erstattung anfordern')
 click('Erstattung prüfen');click('Erstatten')
 assert p.get_by_text('Erstattet',exact=True).is_visible()
 assert p.evaluate('data.visits[0].pay')==3
 click('Neu starten');p.wait_for_selector('.exampleBar')
 assert p.evaluate('data.visits[0].pay')==1
 click('Beenden');p.wait_for_selector('nav')
 assert p.evaluate('data.visits[0].uid')==original
 print('Refund, reset and restoration passed')
 launch('D14')
 for choice,status in [('Technischer Fehler','error'),('Erfolgreich','success')]:
  click('Schnittstellen')
  p.locator('dialog').get_by_role('button',name=choice,exact=True).click();wait()
  assert p.evaluate('data.jobs[1].status')==status
  click('Schließen');click('An MEDICAL OFFICE senden')
  assert p.evaluate('!!data.visits[0].sent')==(status=='success')
 assert not errors,errors
 print('Provider failure and retry passed')
 launch('P10')
 p.locator('[data-key=sampleFile] summary').click()
 f=p.locator('input[type=file]')
 f.set_input_files(dict(name='invalid.txt',mimeType='text/plain',buffer=b'bad'))
 p.get_by_text('Nur der unveränderte Musterbefund ist zulässig').wait_for()
 with p.expect_download() as save:click('Musterbefund speichern')
 f.set_input_files(dict(name='Musterbefund.txt',mimeType='text/plain',buffer=save.value.path().read_bytes()))
 p.get_by_text('Musterbefund geprüft').wait_for()
 click('Weiter');click('09:00');click('Weiter');p.check('#agree');click('Termin anfragen')
 assert p.evaluate('!!data.visits[0].receipt && !data.flow.attachment')
 print('Restricted sample upload passed')
 for kind,action in [('pdf','PDF speichern'),('png','Bild speichern')]:
  launch('P10')
  p.locator('[data-key=sampleFile] summary').click()
  with p.expect_download() as save:click(action)
  payload=save.value.path().read_bytes()
  p.locator('input[type=file]').set_input_files(dict(name='Musterbefund.'+kind,mimeType='application/pdf' if kind=='pdf' else 'image/png',buffer=payload))
  p.get_by_text('Musterbefund geprüft').wait_for()
  click('Weiter');click('09:00');click('Weiter');p.check('#agree');click('Termin anfragen')
  p.locator('header select').select_option('1');wait();click('Prüfen')
  with p.expect_download() as received:click('Original speichern')
  assert received.value.path().read_bytes()==payload
 print('PDF and PNG upload, booking and clinician download passed')
 launch('P07')
 search=p.get_by_label('Leistungen suchen')
 search.fill('zzzz');p.get_by_text('Keine passende Leistung').wait_for()
 search.fill('Husten');assert p.locator('.tile:visible').count()==1
 p.locator('.tile:visible').click()
 assert '112' in p.locator('main').inner_text()
 for i in range(4):
  p.locator('.decision').first.locator('button').nth(i).click()
  assert p.evaluate('draft.type')==i
 assert 'Überweisung' in p.locator('#serviceInfo').inner_text()
 launch('P09')
 click('Weiter')
 assert p.evaluate('page')==4
 p.locator('.decision').nth(5).locator('button').nth(1).click()
 click('Start');click('Anfrage fortsetzen')
 assert p.evaluate('draft.answer')==1
 click('Weiter');click('09:00');click('Weiter')
 assert p.locator('#next').is_disabled()
 print('Service search, empty state, intake persistence and explicit consent passed')
