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
