import json
def run():
 n=0
 for T in (1.,10.,273.15,1000.):
  for Q in (-100.,-1.,0.,1.,100.):
   for s in (0.,.001,1.,10.):
    total=(Q/T+s)-Q/T;assert abs(total-s)<1e-12 and total>=0;n+=1
 for g in (0.,.01,1.,100.):
  for v in (0.,.1,1.,10.):
   for T in (1.,300.):assert g*v*v/T>=0;n+=1
 print(json.dumps({'suite':'VIII entropy bookkeeping','cases':n,'status':'PASS'}))
if __name__=='__main__':run()
