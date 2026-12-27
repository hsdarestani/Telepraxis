import os,tempfile,sqlite3,concurrent.futures,server as s
from contextlib import closing
def req(token='',op='start',**fields):
    with closing(sqlite3.connect(s.DB)) as c,c:
        c.execute('begin immediate')
        return s.transact(c,token,dict(op=op,**fields))
def denied(status,*args,**kwargs):
    try:req(*args,**kwargs)
    except s.Reject as ex:assert ex.args[0]==status,ex;return
    raise AssertionError('Access granted unexpectedly')
with tempfile.TemporaryDirectory() as tmp:
    s.DB=tmp+'/db';s.init()
    root,owner=req();other,alien=req()
    def join(role):
        key=req(owner,'invite',role=role)[0]['invite']
        guest=req(op='join',invite=key)[1]
        denied(403,op='join',invite=key)
        return guest
    patient,doctor,admin=map(join,range(3))
    assert 'sym' not in req(admin,role=1)[0]['data']['visits'][0]
    denied(403,doctor,'invite',role=0)
    v=root['data']['visits'][0]
    denied(404,alien,'transition',target=2,uid=v['uid'],rev=0,rid=s.uid())
    denied(403,patient,'release',role=1,docs=[3],uid=v['uid'],rev=0,rid=s.uid())
    denied(403,admin,'transition',target=2,uid=v['uid'],rev=0,rid=s.uid())
    b=dict(v,time='09:00',consent=True)
    denied(409,patient,'book',booking=dict(v,consent=True),rev=0,rid=s.uid())
    denied(422,patient,'book',booking=dict(b,consent=False),rev=0,rid=s.uid())
    denied(422,patient,'book',booking=dict(b,child=True),rev=0,rid=s.uid())
    def book(key):
        try:return req(patient,'book',booking=b,rev=0,rid=key)[0]['rev']
        except s.Reject as ex:return ex.args[0]
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        keys=[s.uid() for _ in range(8)]
        results=list(pool.map(book,keys))
    assert sorted(results)==[1]+[409]*7
    assert book(keys[results.index(1)])==1
    assert len(req(patient)[0]['data']['visits'])==3
    req(owner,'disconnect',rev=1,rid=s.uid())
    denied(401,doctor,'poll')
    assert req(doctor)[0]['data']['visits'][0]['uid'] != v['uid']
    print('Isolation, race, duplicate, consent, invite and revocation tests passed')
    challenge=req(owner,'code',purpose='account')[0]['example']
    assert not req(owner,'verifyCode',purpose='account',code='bad')[0]['valid']
    assert req(owner,'verifyCode',purpose='account',code=challenge)[0]['valid']
    assert not req(owner,'verifyCode',purpose='account',code=challenge)[0]['valid']
    doc=dict(uid=root['data']['visits'][1]['uid'],number=3,version=1)
    assert req(owner,'document',**doc)[0]['version']==1
    denied(404,alien,'document',**doc)
    denied(403,owner,'document',role=2,**doc)
    denied(404,owner,'document',**dict(doc,version=2))
    req(owner,'logout')
    denied(401,owner,'poll')
    print('OTP, logout and document access passed')

with tempfile.TemporaryDirectory() as tmp:
    s.DB=tmp+'/test.db';s.init()
    root,owner=req()
    patient,doctor,admin=map(join,range(3))
    def change(actor,op,**params):
        return req(actor,op,rid=s.uid(),rev=req(actor)[0]['rev'],**params)[0]
    visit=change(patient,'book',booking=dict(day=s.day(2),time='09:00',consent=True,ins=1))['data']['visits'][0]
    vid=visit['uid']
    change(patient,'payment',uid=vid,value=1)
    denied(403,patient,'payment',uid=vid,value=2,rev=2,rid=s.uid())
    change(patient,'transition',uid=vid,target=5)
    change(patient,'payment',uid=vid,value=2)
    assert req(admin)[0]['data']['visits'][0]['pay']==2
    for actor in (patient,doctor):
        denied(403,actor,'payment',role=2,uid=vid,value=3,rev=4,rid=s.uid())
    denied(422,admin,'payment',uid=vid,value=4,rev=4,rid=s.uid())
    receipt=s.uid()
    for _ in range(2):
        assert req(admin,'payment',uid=vid,value=3,rev=4,rid=receipt)[0]['rev']==5
    denied(403,admin,'payment',uid=vid,value=3,rev=5,rid=s.uid())
    assert req(patient)[0]['data']['visits'][0]['pay']==3
    denied(403,admin,'signal',role=1,uid=vid,action='poll')
    denied(403,patient,'signal',uid=vid,action='poll')
    print('Scoped refund, replay, stale transition and signal restrictions passed')
    from unittest.mock import patch
    now=int(s.time.time())
    change(patient,'book',booking=dict(instant=True,consent=True))
    with patch.object(s.time,'time',return_value=now+125):
        assert req(doctor)[0]['data']['visits'][0]['rerouted']
    with patch.object(s.time,'time',return_value=now+605):
        assert req(patient)[0]['data']['visits'][0]['timedOut']
    denied(403,patient,'register')
    code=req(owner,'code',purpose='account')[0]['example']
    req(owner,'verifyCode',purpose='account',code=code)
    account=req(owner,'register')[0]
    name=account['name']
    persisted=req(owner)[0]
    assert account['data']==persisted['data'] and account['rev']==persisted['rev']
    assert persisted['data']['account']['identifier']==name
    assert all(value not in str(persisted) for value in (account['password'],account['recovery']))
    for actor in (doctor,admin,alien):
        assert 'account' not in req(actor)[0]['data']
    denied(409,owner,'register')
    denied(403,op='login',name=name,secret='incorrect')
    guest=req(op='login',name=name,secret=account['password'])[1]
    assert req(guest,role=2)[0]['role']==0
    req(owner,'removeDevice',device=s.digest(guest)[:16])
    denied(401,guest,'poll')
    renewed=req(op='recover',name=name,secret=account['recovery'])[0]
    denied(403,op='recover',name=name,secret=account['recovery'])
    denied(403,op='login',name=name,secret=account['password'])
    assert req(op='login',name=name,secret=renewed['password'])[1]
    print('Account registration, session scope, revocation and single-use recovery passed')
    denied(401,patient,'poll')
    patient=join(0)
    def setting(actor,value,topic=0):
        return change(actor,'setting',key='ticket',value=value,topic=topic)
    setting(patient,1,2)
    assert req(admin)[0]['data']['tickets'][0]['topic']==2
    assert 'tickets' not in req(doctor)[0]['data']
    denied(403,doctor,'setting',role=2,key='ticket',value=2,rev=req(doctor)[0]['rev'],rid=s.uid())
    denied(403,admin,'setting',key='ticket',value=3,rev=req(admin)[0]['rev'],rid=s.uid())
    setting(admin,2);setting(admin,3);setting(patient,0)
    denied(422,patient,'setting',key='ticket',value=1,topic=9,rev=req(patient)[0]['rev'],rid=s.uid())
    tickets=setting(patient,1,1)['data']['tickets']
    assert [t['topic'] for t in tickets]==[1,2]
    assert [e['status'] for e in tickets[1]['steps']]==[1,2,3,0]
    print('Ticket history, scope, recovery and repeat requests passed')
    shift=dict(day=s.day(1),start=12,end=16,mode='open')
    change(doctor,'schedule',**shift)
    change(doctor,'schedule',**shift)
    slots=req(patient)[0]['data']['schedule'][s.day(1)]
    assert slots.count('09:15')==1
    denied(403,patient,'schedule',role=1,rev=req(patient)[0]['rev'],rid=s.uid(),**shift)
    denied(422,doctor,'schedule',rev=req(doctor)[0]['rev'],rid=s.uid(),**dict(shift,end=10))
    denied(409,doctor,'schedule',rev=req(doctor)[0]['rev'],rid=s.uid(),**dict(shift,mode='close',end=19))
    change(doctor,'schedule',**dict(shift,mode='close'))
    assert '09:15' not in req(patient)[0]['data']['schedule'][s.day(1)]
    with patch.object(s.time,'time',return_value=now+86460):
        denied(401,patient,'poll')
    print('Schedule conflict, deduplication, publish, expiry and recovery passed')
