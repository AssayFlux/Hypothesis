import json,math
def run():
 e=0.
 for k in (1,3):
  for j in range(1001):
   t=j/1000;q=(math.cos(math.pi*k*t),0.,0.,math.sin(math.pi*k*t));e=max(e,abs(sum(x*x for x in q)-1));assert abs(sum(x*x for x in q)-1)<2e-15
  assert abs(math.cos(math.pi*k)+1)<1e-14 and abs(math.sin(math.pi*k))<1e-14
 print(json.dumps({'suite':'III spin-cover lift','samples':2002,'max_norm_error':e,'status':'PASS'}))
if __name__=='__main__':run()
