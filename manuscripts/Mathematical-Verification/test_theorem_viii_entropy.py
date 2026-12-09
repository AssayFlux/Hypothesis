import json, math, random

def run():
    rng=random.Random(20261209); cases=0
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
          def partial(T):
           if abs(p-1)<1e-12: return d0*tau*math.log(1+T/tau)
           return d0*tau*((1+T/tau)**(1-p)-1)/(1-p)
          assert partial(1e8)>partial(1e4)>0
         cases+=1
    # Direct piecewise-constant Riemann-sum checks of the two-sided estimate.
    for _ in range(500):
      tmin=100.0; tmax=450.0; energy=0.0; entropy=0.0
      for _ in range(40):
        dt=rng.uniform(.001,.5); D=rng.uniform(0,100); T=rng.uniform(tmin,tmax)
        energy+=D*dt; entropy+=D*dt/T
      assert energy/tmax-1e-10<=entropy<=energy/tmin+1e-10
      cases+=1
    for D,T in ((0,300),(.1,250),(10,500)):
      assert D/T>=0; cases+=1
    print(json.dumps({"suite":"VIII long-time entropy criterion and bounded-temperature integral bounds","cases":cases,"status":"PASS"}))
if __name__=="__main__": run()
