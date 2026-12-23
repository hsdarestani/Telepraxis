"""Stateful synthetic finance contract checks."""
import server as s

def run():
 d=s.fresh()
 s.apply(d,0,dict(op='finance',action='price',route=1))
 s.apply(d,0,dict(op='finance',action='eligibility',route=1,eligible=True,effective=s.day()))
 s.apply(d,2,dict(op='finance',action='contract',name='Selektivvertrag Demo',validFrom=s.day(),validUntil=s.day(30)))
 assert d['finance']['eligibility']['1']['eligible']
 assert d['finance']['contracts'][0]['status']=='approved'
 s.apply(d,2,dict(op='finance',action='settlement'))
 assert d['finance']['settlements'][-1]['status']=='reconciled'
 print('Stateful finance eligibility, contracts and settlement passed')
if __name__=='__main__': run()
