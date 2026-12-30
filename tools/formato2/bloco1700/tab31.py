"""Peça (país de hoje, forma do OHM) x nome do mapa atual do app, por ano -> tab.pkl {(país,ano):{ohm:(km2,[(nome,%)])}} e eras.pkl {ano:{nome:(bandeira,dono)}}"""
import pickle
from quadro_ import *
T={}; C={}
for a,(o,f) in B.items():
    for y in range(1700,1750):
        k=(a,o[y],id(A[y][1]))
        if k not in C: C[k]={i:(round(km2(g)),rot(g,y)) for i,g in f[o[y]].items()}
        T[a,y]=C[k]
pickle.dump(T,open('tab.pkl','wb')); pickle.dump({y:{x[0]:(x[1],x[5]) for x in A[y][1] if x[0]} for y in A},open('eras.pkl','wb')); print(len(T))
