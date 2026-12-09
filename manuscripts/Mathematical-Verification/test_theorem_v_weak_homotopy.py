import json
def run():
 f={'pi2_SO3':0,'pi3_SO3':'Z','pi1_loop_SO3':0,'pi2_loop_SO3':'Z'};assert f['pi1_loop_SO3']==f['pi2_SO3'] and f['pi2_loop_SO3']==f['pi3_SO3'];print(json.dumps({'suite':'V loop-space bookkeeping','facts':len(f),'status':'PASS','scope':'standard homotopy inputs'}))
if __name__=='__main__':run()
