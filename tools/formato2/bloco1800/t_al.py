import time; t0=time.time()
s=open('bloco36.py').read(); exec(s[:s.index("_antes=set(globals())")]); print(round(time.time()-t0),flush=True)
exec(open('alemanha36.py').read()); alemanha(); print(round(time.time()-t0),flush=True)
pickle.dump({y:D[y]['DEU'] for y in ANOS},open('al.pkl','wb'))
