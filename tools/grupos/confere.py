"""Cruza regras.txt com as formas dos impérios na Cliopatria e no OpenHistoricalMap, de 10 em 10 anos.
Uso: python3 tools/grupos/confere.py PASTA_DAS_FONTES [grupo]   (~30 s; fontes: tools/fontes.sh)
Lista quem está no grupo sem apoio em nenhuma das duas, e quem está fora mas aparece dentro da forma numa delas."""
import json,os,sys,numpy as np
from collections import defaultdict
from multiprocessing import Pool
import gera,raster
FONTE=dict(sacro=['(Holy Roman Empire)'],franca=['(Kingdom of France)'],polonia=['(Duchies of Poland)','(Kingdom of Poland)'],rus=["Kievan Rus'"],japao=['Warring States Japan','Ashikaga Shogunate'],
    livonia=['Livonian Conference'],aiubida=['Ayyubid Sultanate','(Ayyubid Sultanate nominally subject to Abbasid Caliphate)'],papal=['Papal States'],mogol=['Mughal Empire'],otomano=['Ottoman Empire'],
    leao=['Kingdom of León','Kingdom of Leon','Kingdom of Castile'],seljucida=['Great Seljuk Empire'],mongol=['Mongol Empire'])
def fontes(pasta):
    global CL,OH
    CL=[f for f in json.load(open(pasta+'/cliopatria.geojson'))['features'] if any(f['properties']['Name'] in v for v in FONTE.values())]
    OH=[json.loads(l) for l in open(pasta+'/ohm-polys.jsonl') if 'Romanum' in l[:600] and 'Orient' not in l[:600]]
def um(a):
    g,n,_=raster.ano(a); tot=np.bincount(g.ravel(),minlength=len(n)); out={}
    for r in R:
        if not r['y'][0]<=a<=r['y'][1]: continue
        fs=[('C',f['geometry']) for f in CL if f['properties']['Name'] in FONTE.get(r['id'],[]) and f['properties']['FromYear']<=a<=f['properties']['ToYear']]
        if r['id']=='sacro': fs+=[('O',o['g']) for o in OH if (o['s'] or '0')[:4]<=str(a)<=(o['e'] or '9999')[:4]]
        for q,geo in fs:
            s=np.bincount(g[raster.forma(geo)],minlength=len(n))
            for i in range(1,len(n)):
                if tot[i]: k=(r['id'],n[i]); out.setdefault(k,{}); out[k][q]=max(out[k].get(q,0),float(s[i]/tot[i]))
    return a,out
def junta(l): return ' '.join(f'{a}:{v}' for a,v in l)
if __name__=='__main__':
    fontes(sys.argv[1]); R,_,_=gera.resolve(gera.le(),gera.anos_do_mapa()); so=sys.argv[2] if len(sys.argv)>2 else None
    if so: R=[r for r in R if r['id']==so]
    with Pool() as p: T=dict(p.imap_unordered(um,range(1005,1886,10)))
    for r in R:
        sem=defaultdict(list); fora=defaultdict(list)
        for a in sorted(T):
            for (g,n),v in T[a].items():
                if g!=r['id']: continue
                m=a in r['dentro'].get(n,()) or a in r['principal'].get(n,()); c=a in r['corte'].get(n,())
                t='/'.join(f'{k}{x:.1f}' for k,x in v.items())
                if m and max(v.values())<.3: sem[n].append((a,t))
                if not m and not c and max(v.values())>=.75: fora[n].append((a,t))
        print(f'\n== {r["id"]}: {len(sem)} dentro sem apoio nas formas'); [print('  ',n,junta(l)[:220]) for n,l in sorted(sem.items())]
        print(f'== {r["id"]}: {len(fora)} fora mas dentro da forma'); [print('  ',n,junta(l)[:220]) for n,l in sorted(fora.items())]
