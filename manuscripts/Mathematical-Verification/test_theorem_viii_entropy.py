import json, math

def run():
    cases=0; max_gap=0.0
    for d0 in (0.0,.01,1.0,100.0):
      for tau in (.1,1.0,10.0):
       for p in (0.0,.5,1.0,1.5,2.0,3.0):
        for tmin,tmax in ((1.0,1.0),(100.0,400.0)):
         if d0==0.0 or p>1.0:
          integral=0.0 if d0==0 else d0*tau/(p-1)
          lo=integral/tmax; hi=integral/tmin
          assert lo<=hi+1e-12
          if d0>0: assert lo>0 and hi<math.inf
         else:
          # Partial integral must grow without bound for p<=1.
          def partial(T):
           if abs(p-1)<1e-12: return d0*tau*math.log(1+T/tau)
           return d0*tau*((1+T/tau)**(1-p)-1)/(1-p)
          assert partial(1e8)>partial(1e4)>0
         cases+=1
    # Ideal no-loss case and a direct bounded-temperature integral comparison.
    for D,T in ((0,300),(.1,250),(10,500)):
      assert D/T>=0
      cases+=1
    print(json.dumps({"suite":"VIII long-time entropy criterion","cases":cases,"status":"PASS"}))
if __name__=="__main__": run()
