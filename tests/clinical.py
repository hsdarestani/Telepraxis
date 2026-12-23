import server as s, time
def reject(fn, code=None):
 try: fn()
 except s.Reject as e:
  if code is not None: assert e.args[0]==code,e
 else: raise AssertionError('expected rejection')
def run():
 d=s.fixture('P19');v=d['visits'][0]
 s.apply(d,1,dict(op='clinical',action='review',uid=v['uid']))
 assert v['eligibility']['eligible'] and v['eligibility']['route']=='GKV'
 s.apply(d,1,dict(op='clinical',action='dispatch',uid=v['uid'],service=1,status='success',rid=s.uid()))
 assert v['sent'] and v['reconciliation']=='confirmed'
 reject(lambda:s.apply(d,0,dict(op='clinical',action='amend',uid=v['uid'],note=2)))
 s.apply(d,1,dict(op='clinical',action='amend',uid=v['uid'],note=2))
 assert v['version']==2 and v['history'][0]['version']==1
 reject(lambda:s.apply(d,1,dict(op='clinical',action='dispatch',uid=v['uid'],service=1,status='rejected',rid=s.uid())),424)
 assert v['reconciliation']=='action_required'
 d=s.fixture('P23');v=d['visits'][0]
 s.apply(d,0,dict(op='clinical',action='pharmacy',uid=v['uid'],route=0,consent=True))
 assert v['fulfillment']['route']==0
 d=s.fixture('X02');v=d['visits'][0]
 s.apply(d,1,dict(op='clinical',action='laboratory',uid=v['uid'],status='ordered',consent=True))
 s.apply(d,1,dict(op='clinical',action='laboratory',uid=v['uid'],status='received',result='synthetic'))
 assert len(v['laboratory'])==2
 d=s.fixture('X08')
 s.apply(d,2,dict(op='clinical',action='adapter',service=18,outcome='success',rid=s.uid()))
 assert d['jobs']['18']['status']=='success'
 print('clinical lifecycle, dispatch failures, pharmacy route, lab result and adapter passed')
if __name__=='__main__':run()
