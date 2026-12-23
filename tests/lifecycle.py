"""Cross-role regression checks on isolated SQLite installations."""
import os,tempfile,sqlite3
from contextlib import closing
from unittest.mock import patch
import server as s

def send(token='',op='start',**m):
    with closing(sqlite3.connect(s.DB)) as c,c:
        c.execute('begin immediate')
        return s.transact(c,token,dict(m,op=op))

def denied(code,fn):
    try:fn()
    except s.Reject as ex:assert ex.args[0]==code,ex
    else:raise AssertionError('Expected denial')

with tempfile.TemporaryDirectory() as tmp:
    s.DB=tmp+'/db';s.init()
    _,owner=send()
    _,other=send()
    def guest(r):
        return send(op='join',invite=send(owner,'invite',role=r)[0]['invite'])[1]
    patient,doctor,admin=map(guest,range(3))
    def data(t):return send(t)[0]['data']
    def write(t,op,**args):
        return send(t,op,rev=send(t)[0]['rev'],rid=s.uid(),**args)[0]['data']
    def step(actor,kind,choice,cid=None):
        return write(actor,'case',kind=kind,choice=choice,case=cid)['cases'][0]
    for k in ('pdf','png','txt'):
        blob=send(patient,'sample',kind=k)[0]['content']
        denied(403,lambda:write(admin,'attachment',kind=k,content=blob))
        denied(422,lambda:write(patient,'attachment',kind=k,content=blob[:-1]+'!'))
        d=write(patient,'attachment',kind=k,content=blob)
        b=dict(file=2 if k=='png' else 1,consent=True,instant=True,receipt=d['flow']['attachment'])
        denied(409,lambda:write(other,'book',booking=b))
        v=write(patient,'book',booking=b)['visits'][0]
        assert 'upload' not in v
        denied(409,lambda:write(patient,'book',booking=b))
        for t in (doctor,patient):assert send(t,'readFile',uid=v['uid'])[0]['content']==blob
        denied(404,lambda:send(other,'readFile',uid=v['uid']))
        denied(403,lambda:send(admin,'readFile',uid=v['uid']))
        write(patient,'transition',target=5,uid=v['uid'])
        denied(404,lambda:send(doctor,'readFile',uid=v['uid']))
    print('P10 synthetic quarantine, approved types, replay, download scope and cancellation passed')
    denied(403,lambda:write(admin,'setting',key='question',value=2))
    case=step(admin,'catalogue',2)['id']
    denied(403,lambda:step(admin,'catalogue',0,case))
    step(doctor,'catalogue',1,case)
    assert 'versions' not in data(admin)
    case=step(admin,'catalogue',1)['id']
    step(doctor,'catalogue',0,case)
    assert 'versions' not in data(admin)
    step(admin,'catalogue',0,case)
    denied(409,lambda:step(admin,'catalogue',0,case))
    assert data(patient)['flow']['qversion']==2
    b=dict(day=s.day(2),time='09:00',consent=True,question=1,answer=2,qversion=2)
    denied(409,lambda:write(patient,'book',booking=dict(b,qversion=1)))
    denied(409,lambda:write(patient,'book',booking=dict(b,answer=0)))
    denied(422,lambda:write(patient,'book',booking=dict(b,consent=False)))
    v=write(patient,'book',booking=b)['visits'][0];vid=v['uid']
    assert data(doctor)['visits'][0]['answer']==2
    print('A04 P09 review, rejection, consent and stale submissions passed')
    case=step(doctor,'accessReview',0)['id']
    step(admin,'accessReview',0,case);step(admin,'accessReview',0,case)
    snapshot=data(doctor)
    with patch.object(s.time,'time',return_value=data(doctor)['flow']['licence']+1):
        denied(403,lambda:s.apply(snapshot,1,dict(op='transition',uid=vid,target=1)))
    case=step(doctor,'accessReview',0)['id']
    step(admin,'accessReview',1,case)
    denied(403,lambda:write(doctor,'transition',uid=vid,target=1))
    denied(409,lambda:write(patient,'book',booking=dict(b,time='11:30')))
    case=step(doctor,'accessReview',0)['id']
    step(admin,'accessReview',0,case);step(admin,'accessReview',0,case)
    for t,target in [(doctor,1),(patient,2),(doctor,3)]:
        write(t,'transition',uid=vid,target=target,verified=True)
    denied(403,lambda:write(patient,'release',uid=vid,docs=[0,3]))
    write(doctor,'release',uid=vid,docs=[0,1,2,3])
    rec=send(admin,'deliveries')[0]['records']
    assert {1,3,4,5}.issubset({r['service'] for r in rec if r['op']=='release'})
    denied(403,lambda:send(patient,'deliveries'))
    for i in range(4):
        assert send(patient,'document',uid=vid,version=1,number=i)[0]['number']==i
    denied(404,lambda:send(other,'document',uid=vid,version=1,number=0))
    write(doctor,'correct',uid=vid,note=2)
    denied(404,lambda:send(patient,'document',uid=vid,version=1,number=0))
    assert send(patient,'document',uid=vid,version=2,number=0)[0]['version']==2
    write(doctor,'revoke',uid=vid)
    denied(404,lambda:send(patient,'document',uid=vid,version=2,number=0))
    print('Credential withdrawal, renewal, clinical sign-off, adapter responses and version controls passed')
    denied(403,lambda:send(owner,'staffLink',role=2))
    def grant(n):write(admin,'setting',key='staff',value=n)
    grant(1);grant(2)
    invite=send(owner,'staffLink',role=2)[0]['invite']
    _,staff=send(op='join',invite=invite)
    listing=data(staff)
    assert listing['visits'] and all(set(v)=={'state','day','time'} for v in listing['visits'])
    for op in ('deliveries','document','invite','setting','claim','book','readFile'):
        denied(403,lambda:send(staff,op,role=2))
    unused=send(owner,'staffLink',role=2)[0]['invite']
    grant(3)
    denied(401,lambda:send(staff,'poll'))
    denied(403,lambda:send(op='join',invite=unused))
    grant(1);grant(2)
    denied(401,lambda:send(staff,'poll'))
    print('Reception isolation, revocation, expired invites and regrant passed')
    # A message arriving during the clinician's verification may advance the
    # practice revision. Non-chat changes must still block stale approvals.
    visit=write(patient,'book',booking=dict(b,time='11:30'))['visits'][0]['uid']
    write(doctor,'transition',target=1,uid=visit)
    write(patient,'transition',target=2,uid=visit)
    rev=send(doctor)[0]['rev']
    write(patient,'message',phrase=1,uid=visit)
    result=send(doctor,'transition',target=3,verified=True,uid=visit,rid=s.uid(),rev=rev)[0]
    assert result['data']['visits'][0]['chat']==[[0,1]]
    denied(409,lambda:send(doctor,'release',docs=[3],uid=visit,rid=s.uid(),rev=rev))
    # Membership visibility is computed on every projection, including old visits.
    fam=step(patient,'family',0)['id']
    denied(422,lambda:write(patient,'book',booking=dict(b,child=True,time='16:00')))
    step(admin,'family',0,fam)
    child=write(patient,'book',booking=dict(b,child=True,time='16:00'))['visits'][0]
    assert child['member']==data(patient)['dependent']
    fam=step(patient,'family',1)['id']
    step(admin,'family',1,fam)
    assert not any(v.get('child') for v in data(patient)['visits'])
    denied(403,lambda:write(patient,'transition',target=5,uid=child['uid']))
    fam=step(patient,'family',0)['id'];step(admin,'family',0,fam)
    assert data(patient)['dependent']==child['member']
    for ins in [0,1,2]:
        booked=write(patient,'book',booking=dict(b,instant=True,ins=ins,type=1,amount=1))['visits'][0]
        assert booked['amount']==(2400 if ins else 0)
        if not ins:
            denied(403,lambda:write(patient,'payment',uid=booked['uid'],value=1))
            continue
        def pay(actor,value):return write(actor,'payment',uid=booked['uid'],value=value)['visits'][0]
        pay(patient,1)
        write(patient,'transition',uid=booked['uid'],target=5)
        pay(patient,2);settled=pay(admin,3)
        assert [x['cents'] for x in settled['entries']]==[2400,0,-2400]
        assert data(patient)['visits'][0]['entries']==settled['entries']
        assert 'entries' not in data(doctor)['visits'][0]
    print('Member isolation, identity reuse, amount integrity and financial reconciliation passed')
    queue=s.fresh()
    with patch.object(s.time,'time',return_value=1600000000):
        for i in range(8):s.apply(queue,0,dict(op='book',booking=dict(instant=True,consent=True)))
    assert [v['position'] for v in s.project(queue,0)['visits'][:8]]==list(range(8,0,-1))
    denied(409,lambda:s.apply(queue,0,dict(op='book',booking=dict(instant=True,consent=True))))
    denied(409,lambda:s.apply(queue,1,dict(op='transition',uid=queue['visits'][0]['uid'],target=1)))
    s.apply(queue,0,dict(op='transition',uid=queue['visits'][7]['uid'],target=5))
    assert s.project(queue,0)['visits'][6]['position']==1
    s.apply(queue,1,dict(op='transition',uid=queue['visits'][6]['uid'],target=1))
    for day,utc_hour in [('2027-03-28',7),('2027-10-31',8)]:
        queue['visits']=[dict(day=day,time='09:00',state=1)]
        stamp=s.project(queue,0)['visits'][0]['startsAt']
        assert s.dt.datetime.fromtimestamp(stamp,s.dt.timezone.utc).hour==utc_hour
    print('Same-second FIFO, capacity, recovery and Berlin time boundaries passed')
    for route in [0,1]:
        d=s.fixture('P24' if route else 'P23')
        v=d['visits'][0]
        msg=dict(op='redeem',route=route,uid=v['uid'],version=1,consent=True)
        denied(403,lambda:s.apply(d,2,msg))
        denied(409,lambda:s.apply(d,0,dict(msg,consent=False)))
        denied(409,lambda:s.apply(d,0,dict(msg,version=2)))
        s.apply(d,0,msg)
        assert v['fulfillment']['state']==0 and v['route']==route
        denied(422,lambda:s.apply(d,0,msg))
        s.apply(d,0,dict(op='cancelRoute',uid=v['uid'],ref=v['fulfillment']['ref']))
        assert not v['redeemed']
        s.apply(d,0,msg)
        assert v['fulfillment']['ref']!=v['pastOrders'][0]['ref']
        s.apply(d,1,dict(op='revoke',uid=v['uid']))
        assert v['fulfillment']['state']==3
    print('Pharmacy consent, expiry version, reissue and withdrawal passed')
    offer=write(patient,'book',booking=dict(b,time='13:00'))['visits'][0]
    denied(422,lambda:write(doctor,'transition',target=5,uid=offer['uid']))
    denied(403,lambda:write(admin,'transition',target=5,uid=offer['uid'],decline=1))
    write(doctor,'transition',target=5,uid=offer['uid'],decline=2)
    assert data(patient)['visits'][0]['decline']==2
    assert [s for s,_ in data(patient)['visits'][0]['timeline']]==[0,5]
    for route in [0,1]:
        v=write(patient,'book',booking=dict(b,time=['14:30','16:00'][route],day=s.day(3)))['visits'][0]
        visit=v['uid']
        for who,target in [(doctor,1),(patient,2),(doctor,3)]:
            write(who,'transition',uid=visit,target=target,verified=True)
        write(doctor,'release',uid=visit,docs=[0,3],plan=1)
        released=data(patient)['visits'][0]
        assert released['plan']==1 and released['signature']['version']==1
        assert [x[0] for x in released['timeline']]==[0,1,2,3,4]
        order=write(patient,'redeem',uid=visit,route=route,version=1,consent=True)['visits'][0]['fulfillment']
        for delay,state in [(14,1),(34,2),(47,2)]:
            with patch.object(s.time,'time',return_value=order['accepted']+delay):
                actual=data(patient)['visits'][0]['fulfillment']
                assert actual['state']==state and len(actual['events'])==state+1
        denied(409,lambda:write(patient,'cancelRoute',uid=visit,ref=order['ref']))
    print('Decline reasons, disposition, authorization and pharmacy callbacks passed')
    for token in (patient,doctor):
        denied(403,lambda:send(token,'audit',role=2))
    records=send(admin,'audit')[0]['records']
    assert any(r['action']=='download' and r['document']==0 for r in records)
    assert any(r['action']=='release' for r in records)
    assert not send(other,'audit',role=2)[0]['records']
    denied(403,lambda:write(admin,'profile',ins=1,identifier=1))
    denied(422,lambda:write(patient,'profile',ins=1,identifier=2))
    for ident in (1,0,1):
        person=write(patient,'profile',ins=1,contact=1,identifier=ident)
        assert len(set(person['aliases'].values()))==1
        assert {v['member'] for v in person['visits'] if not v.get('child')}=={person['primaryId']}
        assert data(patient)['contact']==1 and 'contact' not in data(doctor)
    for route in range(3):
        case=step(patient,'coverage',route)['id']
        denied(409,lambda:write(patient,'profile',ins=0))
        denied(403,lambda:step(patient,'coverage',0,case))
        step(doctor,'coverage',1,case)
        assert data(patient)['flow']['evidence']['state']=='review'
        case=step(patient,'coverage',route)['id']
        step(doctor,'coverage',0,case)
        assert data(patient)['flow']['evidence']==dict(state='confirmed',route=route,case=case)
        assert 'evidence' not in data(admin)['flow']
    assert 'evidence' not in write(patient,'profile',ins=0)['flow']
    print('Profile aliases, contact isolation and clinician evidence review passed')
