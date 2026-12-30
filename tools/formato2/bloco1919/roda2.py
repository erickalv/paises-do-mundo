exec(open('bloco31.py').read()); exec(open('zonas31.py').read())
pickle.dump((D,Z),open('dz.pkl','wb'))
v=dict(D); v['Z']=[(n,a,b,g) for n,a,b,g,_,_ in Z]; pickle.dump(v,open('d2.pkl','wb'))
