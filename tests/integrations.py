"""Operational integration registry and privileged action checks."""
import tempfile
from contextlib import closing
import server as s

def reject(fn, code):
    try:
        fn()
    except s.Reject as exc:
        assert exc.args[0] == code, exc
    else:
        raise AssertionError(f'expected {code}')

def run():
    d=s.fresh()
    assert len(d['integrations'])==18
    assert all(item['mode']=='synthetic' and item['enabled'] is False for item in d['integrations'].values())
    reject(lambda:s.apply(d,0,dict(op='integration',integration='video',action='test')),403)
    s.apply(d,2,dict(op='integration',integration='video',action='test'))
    video=d['integrations']['video']
    assert video['status']=='Synthetic verified' and video['health']=='healthy' and video['lastCheck']
    s.apply(d,2,dict(op='integration',integration='video',action='enable'))
    assert video['enabled'] is True
    s.apply(d,2,dict(op='integration',integration='video',action='reconcile'))
    assert video['lastSync'] and video['lastResult']=='Synthetic reconciliation completed'
    s.apply(d,2,dict(op='integration',integration='video',action='disable'))
    assert video['enabled'] is False
    admin=s.project(d,2); patient=s.project(d,0); doctor=s.project(d,1)
    assert len(admin['integrations'])==18
    assert 'integrations' not in patient and 'integrations' not in doctor
    # Provider adapters share one contract and expose deterministic failure
    # scenarios for acceptance without any external request.
    adapter=s.adapters[0]; request_id=s.uid(); payload={adapter.field:adapter.values[0]}
    for outcome in ('pending','rejected','error','timeout','success'):
        event=adapter.execute(payload,outcome,{},request_id+outcome,int(__import__('time').time()))
        assert event['status']==outcome and event['response']
    success=adapter.execute(payload,'success',{},request_id,int(__import__('time').time()))
    assert adapter.execute(payload,'success',success,request_id,int(__import__('time').time()))==success
    reject(lambda:adapter.execute(payload,'error',success,request_id,int(__import__('time').time())),409)
    with tempfile.TemporaryDirectory() as t:
        old=s.DB;s.DB=t+'/db';s.init()
        try:
            with closing(__import__('sqlite3').connect(s.DB)) as c,c:
                c.execute('begin immediate')
                started,new=s.transact(c,'',{'op':'start'})
            with closing(__import__('sqlite3').connect(s.DB)) as c,c:
                c.execute('begin immediate')
                admin_inv,_=s.transact(c,new,{'op':'invite','role':2,'rev':started['rev'],'rid':s.uid()})
            with closing(__import__('sqlite3').connect(s.DB)) as c,c:
                c.execute('begin immediate')
                joined,admin_token=s.transact(c,'',{'op':'join','invite':admin_inv['invite']})
            with closing(__import__('sqlite3').connect(s.DB)) as c,c:
                c.execute('begin immediate')
                result,_=s.transact(c,admin_token,{'op':'integration','role':2,'integration':'payment','action':'test','rev':joined['rev'],'rid':s.uid()})
                assert result['data']['integrations']['payment']['status']=='Synthetic verified'
        finally:
            s.DB=old
    print('Integration registry, role isolation, persistence and simulator health actions passed')

if __name__=='__main__':
    run()
