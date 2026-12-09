import json,math
H=1.054571817e-34;C=299792458.;G=6.67430e-11
def run():
 n=0
 for m in (1e-9,1e-3,1.,1e6):
  for L in (1e-12,1e-6,1.,1e6):
   chi=H/(m*L*L);rs=2*G*m/C**2;assert chi>0 and math.isfinite(chi) and rs>0;n+=1
 for M in (1e6,1e20,1e30):
  for r in (1e4,1e8,1e12):
   L=2.;a=2*G*M*L/r**3;assert a>=0 and abs(2*a-2*G*M*(2*L)/r**3)<1e-12*max(1.,a);n+=1
 print(json.dumps({'suite':'X scale estimates','cases':n,'status':'PASS'}))
if __name__=='__main__':run()
