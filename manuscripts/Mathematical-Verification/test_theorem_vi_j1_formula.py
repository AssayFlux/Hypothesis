import pathlib,subprocess,sys,json
root=pathlib.Path(__file__).resolve().parents[2];p=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(root/'tests'),'-p','test_theorem_vi_j1.py','-v'],cwd=root,text=True,capture_output=True)
if p.returncode:sys.stderr.write(p.stdout+p.stderr);raise SystemExit(p.returncode)
print(json.dumps({'suite':'VI synchronized hybrid J1','status':'PASS'}))
