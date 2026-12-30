exec(open("bloco32.py").read()); exec(open("zonas32.py").read())
pickle.dump((D,Z),open("dz.pkl","wb"))
v=dict(D); v["Z"]=[(n,a,b,g) for n,a,b,g,_,_ in Z]; pickle.dump(v,open("d2.pkl","wb")); print(len(Z),"zonas")
