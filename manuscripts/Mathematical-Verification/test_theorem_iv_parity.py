import json
def run():
 n=0
 for a in (0,1):
  for b in (0,1):assert (a+b)%2==(b+a)%2 and (a+b)%2 in (0,1);n+=1
  assert (a+a)%2==0 and (a+0)%2==a;n+=2
 print(json.dumps({'suite':'IV Z2 parity','cases':n,'status':'PASS'}))
if __name__=='__main__':run()
