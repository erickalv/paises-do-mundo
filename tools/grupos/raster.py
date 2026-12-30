"""Mapa de quem governa cada ponto (0,1 grau) num ano, e as formas das fontes no mesmo quadro."""
import numpy as np, sys
from PIL import Image, ImageDraw
import mapa as M
W,Hh=3600,1800
def px(lon,lat): return (lon+180)*10,(90-lat)*10
def ano(a,cortes=False):
    """matriz com o número do nome + lista de nomes"""
    im=Image.new('I',(W,Hh),0); d=ImageDraw.Draw(im); nomes=[None]; cartas=[None]; idx={}
    for f in range(M.nf):
        if not(M.y0[f]<=a<=M.y1[f]): continue
        k=M.K[M.key[f]]; c=M.carta(k,a) if k in M.U else None
        if not c: continue
        g=M.KC[M.key[f]] if cortes else ''
        if g: k+='#'+g
        if k not in idx: idx[k]=len(nomes); nomes.append(c['n']+('#'+g if g else '')); cartas.append(c)
        v=idx[k]
        for p in M.R[M.F[f]:M.F[f+1]]:
            t=M.T[M.I[p]:M.I[p+1]]+M.V[p]
            X=((M.col[p]*M.G+M.O+M.x[t])/100+180)*10; Y=(90-(M.row[p]*M.G+M.O+M.y[t])/100)*10
            for i in range(0,len(t),3): d.polygon([(X[i],Y[i]),(X[i+1],Y[i+1]),(X[i+2],Y[i+2])],fill=v)
    return np.array(im),nomes,cartas
def forma(geo):
    im=Image.new('1',(W,Hh),0); d=ImageDraw.Draw(im)
    ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    for p in ps:
        for j,r in enumerate(p):
            if len(r)>2: d.polygon([px(*q[:2]) for q in r],fill=0 if j else 1)
    return np.array(im)
