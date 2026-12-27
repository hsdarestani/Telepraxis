"""Cross-connection transactions, financial integrity and authority boundaries."""
import sqlite3
import tempfile
from contextlib import closing
import server as s

def run():
    with tempfile.TemporaryDirectory() as tmp:
        s.DB=tmp+'/state.db'
        s.init()
        def tx(token='',op='start',**fields):
            with closing(sqlite3.connect(s.DB)) as db,db:
                db.execute('begin immediate')
                return s.transact(db,token,dict(op=op,**fields))
        _,owner=tx()
        def invite(role):
            return tx(owner,'invite',role=role)[0]['invite']
        def session(role):
            return tx('', 'join', invite=invite(role))[1]
        patient,doctor,admin=map(session,range(3))
        def view(token):
            return tx(token)[0]['data']
        def write(token,op,**args):
            rev=tx(token)[0]['rev']
            return tx(token,op,rid=s.uid(),rev=rev,**args)[0]['data']
        def denied(code,fn):
            try:fn()
            except s.Reject as ex:
                assert ex.args[0]==code,ex
                return
            raise AssertionError('unexpected authorization')
        intake=dict(type=1,ins=1,qversion=1,sym=1)
        write(patient,'intakeDraft',booking=intake)
        assert view(patient)['intakeDraft']['sym']==1
        for actor in doctor,admin:
            assert 'intakeDraft' not in view(actor)
            denied(403,lambda:write(actor,'discardIntake'))
        visit=write(patient,'book',booking=dict(intake,day=s.day(1),time='09:00',consent=True))['visits'][0]
        key=visit['uid']
        assert 'intakeDraft' not in view(patient)
        for actor,target in ((doctor,1),(patient,2),(doctor,3)):
            write(actor,'transition',target=target,uid=key,verified=True)
        args=dict(uid=key,docs=[0,2],note=2,plan=1,code=1,referral=1)
        write(doctor,'encounterDraft',**args)
        assert view(doctor)['visits'][0]['note']==2
        for actor in patient,admin:
            v=view(actor)['visits'][0]
            assert not set(v).intersection({'note','draft','draftAt','draftVersion','referral'})
            denied(403,lambda:write(actor,'encounterDraft',**args))
        denied(409,lambda:write(doctor,'encounterDraft',**args))
        denied(409,lambda:write(doctor,'release',uid=key,docs=[3]))
        write(doctor,'release',**dict(args,draftVersion=1,docs=[0,2,3]))
        assert view(patient)['visits'][0]['note']==2
        assert 'draftAt' not in view(doctor)['visits'][0]
        write(patient,'payment',uid=key,value=1)
        for _ in range(2):write(admin,'finance',action='settlement')
        fin=view(admin)['finance']
        assert len(fin['settlements'])==1 and fin['settlements'][0]['total']==2400
        assert fin['ledger'][0]['cents']==2400 and 'ledger' not in view(patient)['finance']
        write(patient,'book',booking=dict(intake,day=s.day(2),time='09:00',consent=True))
        second=view(patient)['visits'][0]['uid']
        write(patient,'payment',uid=second,value=1)
        write(patient,'transition',uid=second,target=5)
        write(patient,'payment',uid=second,value=2)
        write(admin,'payment',uid=second,value=3)
        fin=write(admin,'finance',action='settlement')['finance']
        assert fin['settlements'][-1]['total']==2400 and fin['settlements'][-1]['entries']==4
        corrupted=view(admin)
        corrupted['visits'][0]['entries'][0]['cents']+=1
        s.apply(corrupted,2,dict(op='finance',action='settlement'))
        assert corrupted['finance']['settlements'][-1]['status']=='mismatch'
        denied(422,lambda:write(admin,'finance',action='contract',validFrom='2026-02-31'))
        denied(403,lambda:write(doctor,'org',action='credential_review'))
        denied(403,lambda:write(doctor,'org',action='mfa_enroll'))
        pending=invite(1)
        write(admin,'org',action='membership_revoke')
        denied(401,lambda:tx(doctor,'poll'))
        denied(403,lambda:tx('', 'join',invite=pending))
        denied(403,lambda:invite(1))
        assert 'org' not in view(patient)
        write(admin,'org',action='membership_grant')
        assert session(1)
        denied(401,lambda:tx(doctor,'poll'))
        # Request identity survives reconnects. A key cannot authorize another intent.
        nonce=s.uid()
        def setting(value):
            return tx(patient,'setting',key='reminder',value=value,rid=nonce,rev=tx(patient)[0]['rev'])[0]
        assert setting(1)['rev']==setting(1)['rev']
        denied(409,lambda:setting(0))
        denied(409,lambda:tx(admin,'org',action='metrics',rid=nonce,rev=tx(admin)[0]['rev']))
        write(admin,'org',action='content',regions=['BB'])
        assert view(patient)['notice']['regions']==['BB'] and 'org' not in view(patient)
        denied(422,lambda:write(admin,'org',action='content',regions=['unknown']))
        write(admin,'org',action='content',published=False)
        assert 'notice' not in view(patient)
        write(admin,'org',action='incident',status='contained')
        write(admin,'org',action='incident',status='communicated')
        assert view(patient)['flow']['incidentNotice']==1
        write(admin,'org',action='incident',status='recovered')
        assert not view(patient)['flow']['incidentNotice']
        write(admin,'org',action='credential_review',scope='Dermatologie')
        booking=dict(intake,day=s.day(3),time='09:00',consent=True)
        denied(409,lambda:write(patient,'book',booking=booking))
        write(admin,'finance',action='eligibility',route=1,eligible=False)
        write(patient,'finance',action='eligibility',route=1,eligible=True)
        assert not view(patient)['finance']['eligibility']['1']['eligible']
        denied(409,lambda:write(patient,'book',booking=dict(booking,spec=1)))
        write(admin,'finance',action='eligibility',route=1,eligible=True)
        visit=write(patient,'book',booking=dict(booking,spec=1))['visits'][0]
        key=visit['uid']
        write(patient,'payment',uid=key,value=1)
        dispute=write(patient,'finance',action='dispute',uid=key)['finance']['disputes'][0]
        denied(409,lambda:write(patient,'finance',action='dispute',uid=key))
        args=dict(action='resolve',uid=key,dispute=dispute['id'],decision='refund_requested')
        denied(403,lambda:write(patient,'finance',**args))
        denied(409,lambda:write(admin,'finance',**args))
        write(patient,'transition',target=5,uid=key)
        write(admin,'finance',**args)
        denied(409,lambda:write(admin,'finance',**args))
        assert view(patient)['visits'][0]['pay']==2
        write(admin,'payment',uid=key,value=3)
        fin=write(admin,'finance',action='settlement')['finance']
        assert fin['settlements'][-1]['total']==2400 and fin['settlements'][-1]['entries']==7
        assert 'disputes' not in view(session(1))['finance']
        print('Payload-bound replays, publication, incident updates, scope, coverage, dispute and refund separation passed')
        print('Scoped drafts, stale release, net settlement, ledger mismatch and durable revocation passed')

if __name__=='__main__':run()
