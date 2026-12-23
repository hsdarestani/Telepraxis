"""One reproducible synthetic slice per group. No certification or clinical review."""
import os,sqlite3,subprocess,sys,tempfile,time,uuid
import server as s

def reject(action):
    try:action()
    except s.Reject:return
    raise AssertionError('Expected rejection')

def done(n):print('T%02d synthetic slice passed'%n)

def command(d,role,op,**kw):
    return s.apply(d,role,dict(uid=None if op=='book' else d['visits'][0]['uid'],op=op,**kw))

def chain(d,kind,choices):
    cid=None
    for (actor,_),choice in zip(s.routes[kind],choices):
        cid=command(d,actor,'case',kind=kind,case=cid,choice=choice)
    return d['cases'][0]

with tempfile.TemporaryDirectory() as tmp:
    s.DB=tmp+'/test.db';s.init()
    with sqlite3.connect(s.DB) as c:
        _,owner=s.transact(c,'',dict(op='start'))
        _,other=s.transact(c,'',dict(op='start'))
        code,_=s.transact(c,owner,dict(op='code',purpose='account'))
        verify=dict(op='verifyCode',purpose='account',code=code['example'])
        assert s.transact(c,owner,verify)[0]['valid']
        assert not s.transact(c,owner,verify)[0]['valid']
        done(1)
        nonce=str(uuid.uuid4())
        m=dict(op='example',feature='P26',exampleToken=nonce)
        result,_=s.example_session(c,owner,m)
        reject(lambda:s.example_session(c,other,dict(m,op='poll')))
        assert not s.transact(c,owner,dict(op='start'))[0]['data']['visits'][0].get('pay')
        done(2)
        d=s.fresh()
        assert chain(d,'coverage',[1,1])['denied'] and not d['flow']['proof']
        done(3)
        booking=dict(instant=True,consent=True,child=True)
        reject(lambda:command(d,0,'book',booking=booking))
        chain(d,'family',[0,0]);command(d,0,'book',booking=booking)
        assert d['visits'][0]['child'];done(4)
        chain(d,'catalogue',[1,0,0])
        reject(lambda:command(d,0,'book',booking=booking))
        reject(lambda:command(d,0,'book',booking=dict(booking,qversion=2,question=1,answer=1,file=3)))
        done(5)
        d=s.fresh()
        reject(lambda:command(d,0,'book',booking=dict(day=s.day(1),time='10:15',consent=True)))
        done(6)
        d=s.fixture('P15')
        reject(lambda:command(d,2,'message',phrase=1))
        command(d,0,'message',phrase=1);assert d['visits'][0]['chat'][-1]==[0,1];done(7)
        command(d,1,'release',docs=[3],plan=1)
        assert d['visits'][0]['state']==4;done(8)
        for service in range(1,19):
            for outcome in ['pending','rejected','error','success']:
                command(d,2,'provider',service=service,outcome=outcome)
                assert d['jobs'][str(service)]['status']==outcome
                if service==1 and outcome!='success':reject(lambda:command(d,1,'handoff'))
        command(d,1,'handoff');reject(lambda:command(d,1,'handoff'));done(9)
        command(d,1,'correct',note=1);assert d['visits'][0]['version']==2
        command(d,1,'revoke');assert not d['visits'][0]['docs'];done(10)
        m.update(feature='P21',exampleToken=str(uuid.uuid4()))
        v=s.example_session(c,owner,m)[0]['data']['visits'][0]
        request=dict(m,op='document',uid=v['uid'],version=1,number=1)
        s.example_session(c,owner,request)
        reject(lambda:s.example_session(c,owner,dict(request,version=2)))
        assert c.execute('select count(*) from downloads').fetchone()[0]==1;done(11)
        d=s.fixture('A07')
        for stage in [1,3,1,2,4]:command(d,2,'claim',stage=stage)
        reject(lambda:command(d,2,'claim',stage=4));done(12)
        d=s.fixture('P26');command(d,0,'payment',value=2);command(d,2,'payment',value=3)
        reject(lambda:command(d,2,'payment',value=3));done(13)
        assert chain(d,'benefits',[0,0,1])['denied'] and not d['flow']['enrolled'];done(14)
        d=s.fixture('D05');d['flow']['licence']=int(time.time())-1
        reject(lambda:command(d,1,'transition',target=1));done(15)
        assert 'docs' not in s.project(d,2)['visits'][0]
        assert chain(d,'consent',[2,2,0])['closed'];done(16)
        c.commit()
        with sqlite3.connect(':memory:') as backup:
            c.backup(backup)
            assert backup.execute('pragma integrity_check').fetchone()==('ok',)
            assert s.transact(backup,owner,dict(op='start'))[0]['owner']
        done(17)
        assert s.zone.key=='Europe/Berlin' and len(s.day())==10
        print('T18 date only here. Viewport assertions in examples.py')
        reject(lambda:command(d,0,'book',booking=dict(instant=True,consent=True,file='remote')))
        done(19)
        p=subprocess.run([sys.executable,'server.py'],env=dict(os.environ,TP_MODE='production'),capture_output=True,timeout=4)
        assert p.returncode and b'Synthetic environment only' in p.stderr;done(20)
        d=s.fixture('D10');reject(lambda:command(d,0,'release',docs=[0,3]))
        assert not d['visits'][0].get('signed');done(21)
        assert chain(d,'staffing',[2,0,0])['closed']
        chain(d,'incidentCase',[1,0,0]);assert d['flow']['interrupted']==0;done(22)

for adapter in s.adapters:
    payload={adapter.field:adapter.values[1]}
    reject(lambda:adapter.execute({},'success',{},'invalid',0))
    job={}
    for i,state in enumerate(('pending','timeout','error','rejected','success')):
        job=adapter.execute(payload,state,job,str(i),i)
        assert adapter.execute(payload,state,job,str(i),i)==job
        assert job['attempt']==i+1 and job['status']==state
    assert job['response']==adapter.reply
d=s.fresh()
reject(lambda:command(d,2,'setting',key='question',value=1))
chain(d,'catalogue',[2,1])
assert 'versions' not in d
for q in (1,2,1):chain(d,'catalogue',[q,0,0])
assert [v['question'] for v in d['versions']]==[0,1,2,1]
assert 'versions' not in s.project(d,0)
reject(lambda:command(d,1,'setting',key='question',value=2))
print('18 adapter contracts, replay and questionnaire versions passed')
d=s.fresh()
reject(lambda:command(d,2,'case',kind='benefits',choice=0,validFrom=s.day(5),validUntil=s.day(1)))
cid=command(d,2,'case',kind='benefits',choice=0,validFrom=s.day(1),validUntil=s.day(4))
for actor in (0,2):command(d,actor,'case',kind='benefits',choice=0,case=cid)
assert not s.project(d,0)['flow']['enrolled']
from unittest.mock import patch
with patch.object(s,'day',return_value=s.day(2)):assert s.project(d,0)['flow']['enrolled']==1
with patch.object(s,'day',return_value=s.day(5)):assert s.project(d,0)['flow']['enrolled']==0
