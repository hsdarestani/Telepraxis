"""Persistent organization controls and role boundaries."""
import tempfile,sqlite3
from contextlib import closing
import server as s
with tempfile.TemporaryDirectory() as t:
 s.DB=t+'/db';s.init()
 def tx(tok='',op='start',**m):
  with closing(sqlite3.connect(s.DB)) as c,c:
   c.execute('begin immediate'); return s.transact(c,tok,dict(op=op,**m))
 out,owner=tx()
 def cmd(tok,op,**m):
  nonlocal_out=tx(tok,'poll'); return tx(tok,op,rev=nonlocal_out[0]['rev'],rid=s.uid(),**m)
 admin_inv=tx(owner,'invite',role=2)[0]['invite']; _,admin=tx('', 'join', invite=admin_inv)
 def admin_cmd(op,**m):
  state=tx(admin,'poll')[0];return tx(admin,op,rev=state['rev'],rid=s.uid(),**m)[0]
 for action,args in [('tenant_verify',{}),('membership_grant',{'member':'doctor'}),('retention_policy',{'days':3650}),('incident',{'status':'contained'}),('rota',{'status':'covered'}),('metrics',{}),('audit_export',{})]:
  result=admin_cmd('org',action=action,**args)
  assert result['data']['org']
 denied=False
 try: cmd(owner,'org',action='retention_policy',days=3650)
 except s.Reject as e: denied=e.args[0]==403
 assert denied
 print('Persistent org controls, admin role boundary and retention policy passed')
