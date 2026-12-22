"""Lê entidades.txt e dá, para qualquer fonte, a entidade de um nome num ano.
Uso como programa: python3 entidades.py PASTA_PILOTO  -> confere a cobertura de todas as fontes e grava entidades.json"""
import json, os, re, sys
AQUI=os.path.dirname(os.path.abspath(__file__))
class Tabela:
    def __init__(s,arq=os.path.join(AQUI,'entidades.txt'),wd=None):
        s.e={}; s.clio={}; s.ohm={}; s.hb={}; s.app=[]
        for n,l in enumerate(open(arq,encoding='utf-8'),1):
            l=l.rstrip('\n')
            if not l or l[0]=='#': continue
            f=[x.strip() for x in l.split('|')]
            if len(f)!=7: raise SystemExit(f'linha {n}: {len(f)} campos')
            i,pt,pai,cl,oh,hb,ap=f
            if i in s.e: raise SystemExit(f'linha {n}: id repetido {i}')
            pais=[]
            for p in filter(None,pai.split(';')):
                if p=='*': continue
                m=re.fullmatch(r'([\w-]+)(?:@(\d+)-(\d+))?',p)
                pais.append((m[1],int(m[2] or -99999),int(m[3] or 99999)))
            ent=s.e[i]=dict(id=i,pt=pt,pais=pais,agregado='*' in pai.split(';'),qid=None)
            for c in filter(None,cl.split(';')):
                nome,_,q=c.partition('=')
                s._uniq(s.clio,nome,i,n)
                if not q and wd and nome in wd: q=wd[nome][0]
                if q and q!='-' and not ent['qid']: ent['qid']=q
            for q in filter(None,oh.split(';')):
                s._uniq(s.ohm,q,i,n)
                if q[0]=='Q' and q[1:].isdigit() and not ent['qid']: ent['qid']=q
            for h in filter(None,(x.strip() for x in hb.split(';'))):
                nome,_,sy=h.partition('@'); s._uniq(s.hb,(nome,int(sy) if sy else None),i,n)
            for a in filter(None,(x.strip() for x in ap.split(';'))): s.app.append((a,i))
        s.app.sort(key=lambda t:-len(t[0]))
        for i,e in s.e.items():
            for p,_,_ in e['pais']:
                if p not in s.e: raise SystemExit(f'{i}: pai inexistente {p}')
    def _uniq(s,d,k,i,n):
        if k in d: raise SystemExit(f'linha {n}: {k} já está em {d[k]}')
        d[k]=i
    def de_clio(s,nome): return s.clio.get(nome)
    def de_ohm(s,qid,nome): return s.ohm.get(qid) or s.ohm.get(nome)
    def de_hb(s,nome,snap): return s.hb.get((nome,snap)) or s.hb.get((nome,None))
    def de_app(s,nome): return next((i for a,i in s.app if nome and nome.startswith(a)),None)
    def acima(s,i,ano):
        """a entidade e tudo que está acima dela (suserano, agregado) no ano"""
        r=set(); f=[i]
        while f:
            x=f.pop()
            if x in r: continue
            r.add(x); f+=[p for p,a,b in s.e[x]['pais'] if a<=ano<=b]
        return r
    def concorda(s,a,b,ano):
        """mesma entidade, ou uma dentro da outra no ano"""
        return a in s.acima(b,ano) or b in s.acima(a,ano)
if __name__=='__main__':
    pasta=sys.argv[1]; wd=json.load(open(f'{pasta}/names-wd.json')); t=Tabela(wd=wd)
    falta=lambda rot,l: print(rot,'sem entidade:',len(l),'; '.join(l[:60]))
    falta('Cliopatria',sorted(n for n in wd if not t.de_clio(n)))
    falta('Cliopatria (nome na tabela que não existe na fonte)',sorted(n for n in t.clio if n not in wd))
    sec=open(f'{pasta}/lists.txt',encoding='utf-8').read().split('== HB\n'); miss=[]
    for l in sec[0].splitlines()[1:]:
        c=l.split(' | '); q=c[2].split()[-2]
        if not t.de_ohm(q,c[0].split(' ',1)[1]) and not t.de_ohm(q,c[1]): miss.append(l[:70]+' '+q)
    falta('OHM',miss); miss=[]
    for l in sec[1].strip().splitlines():
        sy,r=l.split(' ',1)
        for x in r.split('; '):
            n=re.sub(r'<.*?>','',x.rsplit(':',1)[0])
            if not t.de_hb(n,int(sy)): miss.append(f'{sy} {n}')
    falta('hb',miss); miss=[]; mapa={}
    from grid import atual, CELL
    import numpy as np
    visto={}
    for y in range(1000,1301):
        c,n=atual(y); km=np.bincount(c.ravel(),weights=CELL.ravel(),minlength=len(n)+1)
        for k in km[1:].nonzero()[0]:
            if n[k]: visto[n[k]]=max(visto.get(n[k],0),km[k+1]/1000)
    for n in sorted(visto,key=lambda n:-visto[n]):
        i=t.de_app(n)
        if i: mapa.setdefault(i,[]).append(n)
        else: miss.append(f'{visto[n]:.0f} mil km² {n}')
    falta('mapa atual',miss)
    json.dump([dict(e,app=mapa.get(i,[])) for i,e in t.e.items()],open(f'{pasta}/entidades.json','w'),ensure_ascii=False,indent=1)
    print('entidades',len(t.e),'com QID',sum(1 for e in t.e.values() if e['qid']))
