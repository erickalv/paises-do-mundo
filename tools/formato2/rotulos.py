"""Ficha de cada entidade do formato novo, para os nomes no mapa e o toque: onde escrever o nome em cada ano, área à vista, bandeira,
"pertence a", religião, governo e líder.
python3 rotulos.py FORMAS.json NOMES.json ATRIBUTOS.json SAIDA.json
Chave de cada ficha: a entidade, ou "m:Nome" nos territórios de dentro de um Estado maior (a mesma que pack-tri.mjs grava na forma).
O nome fica no ponto mais folgado da parte da entidade que nenhuma outra cobre, e só muda de lugar quando esse ponto deixa de servir."""
import collections, json, math, sys
from multiprocessing import Pool
import numpy as np
from rasterio.features import rasterize
from rasterio.transform import from_origin
from scipy import ndimage
from grid import ASSETS, hist, le_fil3
formas,nomes,atrib,saida=sys.argv[1:]
S=json.load(open(formas)); N=json.load(open(nomes)); A=json.load(open(atrib))
PASSO=0.1; OX,OY,LX,LY=-20.0,80.0,1400,680   # além da janela: emenda.py leva os Estados da beira até a fronteira deles
T=from_origin(OX,OY,PASSO,PASSO)
LAT=OY-(np.arange(LY)+.5)*PASSO; COS=np.cos(np.radians(LAT)); CEL=math.radians(PASSO)**2*COS
chave=lambda s: 'm:'+s['m'] if 'm' in s else s['e']
CH=sorted({chave(s) for s in S}); ID={c:i+1 for i,c in enumerate(CH)}
MAIOR={ID[chave(s)]:ID.get(s['d'],0) for s in S if 'm' in s}
CORTES=sorted({s['y0'] for s in S}|{s['y1']+1 for s in S}); SEG=[(a,b-1) for a,b in zip(CORTES,CORTES[1:])]
def quadro(seg):
    g=[({'type':'MultiPolygon','coordinates':[[[(x/100,y/100) for x,y in r] for r in p] for p in s['p']]},ID[chave(s)])
       for s in S if s['y0']<=seg[0]<=s['y1']]
    return rasterize(g,(LY,LX),transform=T,fill=0,dtype='uint16') if g else np.zeros((LY,LX),'uint16')
def folga(m,l0):
    """distância (graus de latitude) até a borda, dentro da máscara, cuja primeira linha é a l0 da grade"""
    l,c=np.where(m); a,b,x,y=l.min(),l.max()+1,c.min(),c.max()+1
    d=ndimage.distance_transform_edt(np.pad(m[a:b,x:y],1),sampling=(PASSO,PASSO*COS[l0+(a+b)//2]))[1:-1,1:-1]
    return d,a,x
def medida(q):
    """área à vista de cada entidade (esterradianos) e a caixa em que ela está"""
    return np.bincount(q.ravel(),weights=np.repeat(CEL,LX),minlength=len(CH)+1),ndimage.find_objects(q,max_label=len(CH))
def pontos(i):
    out=[]; antes=None
    for (y0,y1),q,(km,cx) in zip(SEG,Q,M):
        c=cx[i-1]
        if c is None: antes=None; continue
        area=float(km[i]+sum(km[k] for k,v in MAIOR.items() if v==i))
        d,a,x=folga(q[c]==i,c[0].start); a+=c[0].start; x+=c[1].start
        if antes and 0<=antes[0]-a<d.shape[0] and 0<=antes[1]-x<d.shape[1] and d[antes[0]-a,antes[1]-x]>=.6*d.max(): p=antes
        else: k=np.unravel_index(d.argmax(),d.shape); p=(int(k[0]+a),int(k[1]+x))
        antes=p; reg=[round((OX+(p[1]+.5)*PASSO)*100),round((OY-(p[0]+.5)*PASSO)*100),float(f'{area:.3g}')]
        if out and out[-1][1]==y0-1 and out[-1][2:]==reg: out[-1][1]=y1
        else: out.append([y0,y1,*reg])
    return CH[i-1],out
def do_atual():
    """unidade+1 do mapa atual (1900) em cada célula"""
    g=[({'type':'Polygon','coordinates':[[*map(tuple,x),tuple(x[0])]]},u+1) for u,t in le_fil3(f'{ASSETS}/hist/f1900.bin')
       for x in t[(t[:,:,0].max(1)>OX)&(t[:,:,0].min(1)<OX+LX*PASSO)&(t[:,:,1].max(1)>OY-LY*PASSO)].tolist()]
    return rasterize(g,(LY,LX),transform=T,fill=0,dtype='uint16')
# lugar conferido à mão: pelo mapa de 1900 o Egito inteiro cai no nome do Sinai e o ponto ia para o deserto do oeste
FIXO={'Sinai (ocupação israelense)':(3440,2940,0.00055)}
def mudou(k):
    """nomes do mapa atual cujo lugar uma forma nova cobriu, mas que ainda têm bastante chão à vista (1° de folga): lugar novo"""
    (y0,y1),q=SEG[k],Q[k]; out=[]
    for e in hist()['eras']:
        a,b=max(y0,e['y0']),min(y1,e['y1'])
        if a>b: continue
        lut=np.zeros(len(e['m'])+1,'int32'); lut[1:]=np.array(e['m'])+1; m=np.where(q==0,lut[U],0)
        km=np.bincount(m.ravel(),weights=np.repeat(CEL,LX),minlength=len(e['u'])+1); cx=ndimage.find_objects(m,max_label=len(e['u']))
        for i,u in enumerate(e['u']):
            if not u[0] or km[i+1]<3e-4: continue
            l,c=int((OY-u[3])/PASSO),int((u[2]-OX)/PASSO)
            if not(0<=l<LY and 0<=c<LX and q[l,c]): continue
            r=cx[i]; d,p,x=folga(m[r]==i+1,r[0].start)
            if d.max()<1: continue
            if u[0] in FIXO: out.append((u[0],a,b,*FIXO[u[0]])); continue
            z=np.unravel_index(d.argmax(),d.shape); out.append((u[0],a,b,round((OX+(z[1]+x+r[1].start+.5)*PASSO)*100),round((OY-(z[0]+p+r[0].start+.5)*PASSO)*100),float(f'{km[i+1]:.3g}')))
    return out
def junta(anos):
    out=[]
    for y,v in sorted(anos.items()):
        if v is None: continue
        if out and out[-1][1]==y-1 and out[-1][2]==v: out[-1][1]=y
        else: out.append([y,y,v])
    return out
nome=lambda e,y: next((n for a,b,n in N[e]['nomes'] if a<=y<=b),N[e]['pt'])
if __name__=='__main__':
    with Pool(4) as p: Q=p.map(quadro,SEG); M=p.map(medida,Q)
    with Pool(4) as p: P=dict(p.imap_unordered(pontos,range(1,len(CH)+1),4))
    U=do_atual(); hist(); mv=collections.defaultdict(list)
    with Pool(4) as p:
        for n,a,b,*r in (x for l in p.imap(mudou,range(len(SEG)),4) for x in l):
            t=mv[n]
            if t and t[-1][1]==a-1 and t[-1][2:]==r: t[-1][1]=b
            else: t.append([a,b,*r])
    viva=collections.defaultdict(set); maior={}
    for s in S:
        viva[chave(s)].update(range(s['y0'],s['y1']+1))
        if 'm' in s:
            for y in range(s['y0'],s['y1']+1): maior[chave(s),y]=s['d']
    band=collections.defaultdict(dict)
    for e in hist()['eras']:
        for u in e['u']:
            if u[0] and u[1]!='blank':
                for y in range(max(1000,e['y0']),min(1300,e['y1'])+1): band[u[0]][y]=u[1]
    out={}; escondidas=[]
    for c in CH:
        if not P[c]: escondidas.append(c); continue
        m=c.startswith('m:'); f={'p':P[c]}
        f['n']=[[-9999,9999,c[2:]]] if m else junta({y:nome(c,y) for y in viva[c]})
        dono={}
        for y in viva[c]:
            d=maior.get((c,y)) if m else next((d for d,a,b in N[c]['pais'] if a<=y<=b),None)
            if d and viva.get(d) and y in viva[d]: dono[y]=nome(d,y)
        a={} if m else A.get(c,{})
        at=lambda k,y: next((v for y0,y1,v in a.get(k,()) if y0<=y<=y1),None)
        campos={'o':dono,'f':{y:at('bandeira',y) or band.get(c[2:] if m else nome(c,y),{}).get(y) for y in viva[c]}}
        for k,v in (('r','religiao'),('t','forma'),('l','lider'),('c','titulo'),('lp','foto')): campos[k]={y:at(v,y) for y in viva[c]}
        f.update({k:j for k,v in campos.items() if (j:=junta(v))}); out[c]=f
    json.dump({'anos':[1000,1300],'u':out,'v':mv},open(saida,'w'),ensure_ascii=False,separators=(',',':'))
    print(len(out),'fichas;',sum(len(f['p']) for f in out.values()),'posições; sempre cobertas por outra:',escondidas)
    print('nomes do mapa atual com lugar novo:',len(mv),sorted(mv,key=lambda n:-mv[n][0][4])[:12])
    print('com dono:',sum('o' in f for f in out.values()),'com bandeira:',sum('f' in f for f in out.values()))
