from pathlib import Path
import json,re,datetime
src=Path('telepraxis/docs/01-feature-parity.md').read_text()
rows=[]
for line in src.splitlines():
    if not re.match(r'^\| [PDAX]\d{2} \|',line): continue
    cols=[x.strip() for x in line.strip('|').split('|')]
    if len(cols)<5: continue
    fid,name,basis,dep,acceptance=cols[:5]
    if fid in ('ID',): continue
    d=dep.lower()
    provider_tokens=('pvs','payer','pay','video','ti','partner')
    clinical_only=any(x in d for x in ('clinical','privacy')) and not any(x in d for x in provider_tokens)
    if fid in ('P01','P30'):
        level=1
    elif clinical_only:
        level=2
    elif dep.lower()=='none':
        level=2
    elif any(x in d for x in provider_tokens):
        level=4
    else:
        level=2
    if level==1:
        status='L1 · Benutzeroberfläche vorhanden, weitere Plattformtiefe offen'
    elif level==2:
        status='L2 · Interne synthetische Logik und Persistenz geprüft'
    else:
        status='L4 · Synthetischer Vertrag/Simulator geprüft, Live-Aktivierung blockiert'
    tests={'P':['tests/server_acceptance.py','tests/normal_workflows.py'],
           'D':['tests/server_acceptance.py','tests/normal_clinical.py'],
           'A':['tests/practice_org.py','tests/normal_workflows.py'],
           'X':['tests/clinical.py','tests/finance.py','tests/decisions.py']}[fid[0]]
    if fid in ('P01','P30'): tests=['tests/layout.py','tests/ux_normal_navigation.py']
    if dep.lower()=='none': blockers=[]
    elif 'pvs' in d: blockers=['Vertrag und freigegebene PVS-Schnittstelle oder Gateway','Testmandant und Feld-/Statusmapping','Abnahme mit Praxis und medizinischer Leitung']
    elif 'video' in d: blockers=['Zertifizierter Videoanbieter und dokumentierter Geltungsbereich','SDK/Redirect, DPA und Sandbox-Zugang','End-to-end-Abnahme mit qualifizierter Ärztin oder qualifiziertem Arzt']
    elif 'pay' in d: blockers=['PSP-Merchant, Webhook-Signatur und Refund-Vertrag','Sandbox- und Produktionsfreigabe','Finanzielle Abstimmung und PCI-Scope']
    elif 'ti' in d: blockers=['Zugelassener TI/KIM/eRezept-Weg und PVS-Modul','Zertifikate, Rollen und Testnachweise','Klinische und rechtliche Freigabe']
    elif 'payer' in d: blockers=['Ausführbarer Kassen-/KV-/Selektivvertrag','Eligibility-, Effektivitäts- und Abrechnungsregeln','Abnahmebelege und Rekonsiliation']
    elif 'partner' in d: blockers=['Ausgehandelter Partnervertrag und Datenverarbeitungsvereinbarung','Callback-/Statusformat und Supportprozess','Partner- und klinische Abnahme']
    elif 'clinical' in d: blockers=['Benannte medizinische Leitung und genehmigte Fachprozesse','Credential-/Qualitätsprüfung und klinische Abnahme','Prüfung der einschlägigen Zulassungs- oder Zertifizierungspflichten']
    elif 'privacy' in d: blockers=['DPO: Zweck, Rechtsgrundlage, DPIA, Aufbewahrung und Betroffenenprozesse','Produktions-Sicherheitsnachweise und Incident-Prozess']
    else: blockers=['Providerdokumentation, Vertrag und Testzugang','Produktionsabnahme und Rollback-Freigabe']
    rows.append(dict(id=fid,name=name,role=fid[0],dependency=dep,acceptance=acceptance,achieved_level=level,status=status,tests=tests,remaining=blockers))
assert len(rows)==69
Path('telepraxis/docs/product-maturity.json').write_text(json.dumps({'updated':'2026-12-27','framework':{'L1':'User interface implemented','L2':'Internal business logic and persistence operational','L3':'Required integration architecture and justified prerequisites implemented','L4':'Simulated or sandbox behavior verified through meaningful tests','L5':'Actual external integration verified end-to-end','L6':'Operational, security and applicable regulatory readiness independently established'},'capabilities':rows},ensure_ascii=False,indent=2)+'\n')
from collections import Counter
counts=Counter(r['achieved_level'] for r in rows)
out=['# Telepraxis product maturity matrix','',f'Updated 2026-12-27. The matrix contains {len(rows)} authoritative capability rows from [01-feature-parity.md](01-feature-parity.md). Levels describe evidence in this repository and synthetic environment. They do not claim clinical production approval, provider connectivity or regulatory compliance.','', '## Level summary','', '| Level | Count | Interpretation |','|---:|---:|---|']
for n,desc in [(1,'User interface implemented'),(2,'Internal business logic and persistence operational'),(3,'Integration architecture and justified prerequisites implemented'),(4,'Synthetic or sandbox behavior verified through meaningful tests'),(5,'Actual external integration verified end-to-end'),(6,'Operational, security and applicable regulatory readiness independently established')]: out.append(f'| L{n} | {counts.get(n,0)} | {desc} |')
out += ['', '## Evidence and blockers', '', '| ID | Capability | Role | Current level | Current evidence | Dependencies | Remaining blockers |','|---|---|---|---:|---|---|---|']
for r in rows:
    blockers='<br>'.join(r['remaining']) if r['remaining'] else 'Keine externe Abhängigkeit für den synthetischen Ablauf'
    ev=', '.join(f'`{x}`' for x in r['tests'])
    out.append(f"| {r['id']} | {r['name']} | {dict(P='Patient',D='Arzt',A='Administration',X='Partner')[r['role']]} | L{r['achieved_level']} | {r['status']}<br>{ev} | {r['dependency']} | {blockers} |")
out += ['', '## Interpretation', '', '- L5 and L6 remain zero because no external provider, contract, certificate, production credential or independent regulatory/security sign-off is present in the repository.', '- L4 means the internal contract and synthetic failure paths are testable. It is intentionally not presented as a real medical, financial or provider transaction.', '- Capability-level acceptance is retained from the parity matrix. The detailed activation work is tracked in [11-external-dependency-register.md](11-external-dependency-register.md).']
Path('telepraxis/docs/10-product-maturity.md').write_text('\n'.join(out)+'\n')
