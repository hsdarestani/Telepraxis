import server as s
def denied(action):
    try:action()
    except s.Reject:return
    raise AssertionError('Expected rejection')
for k,steps in s.routes.items():
    d=s.fresh()
    cid=None
    for actor,n in steps:
        m=dict(op='case',kind=k,choice=0,case=cid)
        denied(lambda:s.apply(d,(actor+1)%3,m))
        denied(lambda:s.apply(d,actor,dict(m,choice=n)))
        cid=s.apply(d,actor,m)
        for r in range(3):assert bool(s.project(d,r)['cases'])==any(role==r for role,_ in steps)
    assert d['cases'][0]['closed']
    denied(lambda:s.apply(d,actor,dict(m,case=cid)))
d=s.fresh()
shift=dict(op='schedule',day=s.day(1),start=12,end=16,mode='open')
s.apply(d,1,shift)
assert '09:15' in d['schedule'][s.day(1)]
denied(lambda:s.apply(d,0,shift))
denied(lambda:s.apply(d,1,dict(shift,mode='close',end=19)))
v=d['visits'][1]
s.apply(d,1,dict(op='handoff',uid=v['uid']))
for stage in [1,3,1,2,4]:
    m=dict(op='claim',uid=v['uid'],stage=stage)
    denied(lambda:s.apply(d,0,m))
    s.apply(d,2,m)
    denied(lambda:s.apply(d,2,m))
assert v['claim']==4
print('All 16 case chains, schedules and claim transitions passed')
