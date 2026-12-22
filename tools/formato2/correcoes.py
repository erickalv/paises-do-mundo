"""Correções à Cliopatria no piloto (Europa 1000-1300). Cada uma só entra quando duas outras fontes a apoiam
(motivos e números em docs/decisoes/2026-12-22-correcoes-cliopatria.md).
corrige(formas) recebe e devolve [dict(e=entidade, n=nome na fonte, y0, y1, g=geometria, f=fonte, r=regra ou None)]"""
from shapely.geometry import box
from shapely.ops import unary_union
def corrige(S):
    def de(n,ano=None): return [s for s in S if s['n']==n and (ano is None or s['y0']<=ano<=s['y1'])]
    def g(n,ano): return unary_union([s['g'] for s in de(n,ano)])
    def novo(s,**k): d=dict(s); d.update(k); return d
    out=[]
    nor=g('Old Kingdom of Norway',1040); vol=g('Principality of Volhynia',1192); rib=g('County of Ribagorza',1040)
    ilc=g('Ilkhanate',1294); rum=g('Sultanate of Rum',1259)
    for s in S:
        n,a,b=s['n'],s['y0'],s['y1']
        # agregados: em todos os anos os membros cobrem 100% da forma, então ela não traz nada além do rótulo (vai no `dono`)
        if n[0]=='(': continue
        if n=='Viking settlements':
            resto=s['g']
            if a==1046:
                out.append(novo(s,e='noruega',g=nor,r='vikings-noruega')); din=g('Kingdom of Denmark',1056)
                out.append(novo(s,e='dinamarca',g=din,r='vikings-noruega')); resto=resto.difference(nor.buffer(.05)).difference(din.buffer(.05))
            por={}
            for p in getattr(resto,'geoms',[resto]):
                if p.geom_type!='Polygon' or p.area<.002: continue
                c=p.representative_point()
                e='feroe' if c.y>61 and c.x<-5 else 'noruega' if c.x>4 else 'ilhas' if c.y>54.6 else 'vikings'
                if e=='vikings' and a>=1171: continue   # Dublin, Waterford e Wexford caem em 1170-1171
                por.setdefault(e,[]).append(p)
            for e,ps in por.items(): out.append(novo(s,e=e,g=unary_union(ps),r='vikings-lugar',y1=min(b,1170) if e=='vikings' else b))
            continue
        if n=='County of Ribagorza':    # a forma é a de Pamplona/Navarra; Sancho III morre em 1035
            if a==1034:
                out+=[novo(s,e='navarra',y1=1034,r='ribagorca-navarra'),novo(s,e='navarra',y0=1035,g=rib,r='ribagorca-navarra')]; continue
            s=novo(s,e='navarra',r='ribagorca-navarra')
        elif n=='Nicaean Empire' and b>=1261:   # Constantinopla retomada em 25/jul/1261
            if a<1261: out.append(novo(s,y1=1260))
            s=novo(s,e='bizancio',y0=max(a,1261),r='niceia-bizancio')
        elif n=='Principality of Volhynia' and a<1192:   # a estepe até o mar Negro é dos cumanos em hb e no mapa atual
            out.append(novo(s,e='cumanos' if a>=1055 else 'pechenegues',g=s['g'].difference(vol),r='volinia-estepe'))
            s=novo(s,g=s['g'].intersection(vol),r='volinia-estepe')
        elif n in('Kingdom of Castile','Kingdom of León') and a<=1156 and b>=1037:   # um rei só: Fernando I (1037-1065) e Afonso VI a Afonso VII (1072-1157)
            for x,y,e in((a,1036,s['e']),(1037,1064,'leao-castela'),(1065,1071,s['e']),(1072,1156,'leao-castela'),(1157,b,s['e'])):
                x,y=max(a,x),min(b,y)
                if x<=y: out.append(novo(s,y0=x,y1=y,e=e,r='leao-castela' if e=='leao-castela' else None))
            continue
        elif n=='Halych-Volhynia occupation': s=novo(s,r='volinia-estepe')
        elif n=="Kievan Rus'" and a>=1139: continue    # resto de Tmutarakan, já cumana
        elif n=='Latin Empire' and b>=1261:
            if a>1260: continue
            s=novo(s,y1=1260)
        elif n=='Great Seljuk Empire' and a>=1152:
            s=novo(s,e='emirados-anatolia',r='seljucidas-anatolia')
        elif n=='Mongol Empire' and b>=1260:   # divisão do império em 1259-1260
            out.append(novo(s,e='ilcanato',g=s['g'].intersection(ilc),r='mongois-divisao'))
            out.append(novo(s,e='rum',g=rum.intersection(s['g']),r='rum-vassalo'))
            s=novo(s,e='horda-ouro',g=s['g'].difference(ilc),r='mongois-divisao')
        out.append(s)
    # principados russos vassalos, que a Cliopatria funde no Império Mongol de 1241 a 1293
    for n,e in (('Principality of Smolensk','smolensk'),('Principality of Ryazan','riaza'),('Principality of Chernigov','chernigov'),
                ('Principality of Kiev','kiev'),('Principality of Rostov-Suzdal','vladimir')):
        s=de(n,1240)[0]; tem=[x['y0'] for x in S if x['e']==e and x['y0']>1240]
        out.append(novo(s,e=e,y0=1241,y1=min(tem+[1294])-1,r='rus-vassalos'))
    s=de('Principality of Galicia-Volhynia',1240)[0]; out.append(novo(s,y0=1241,y1=1293,r='rus-vassalos'))
    s=de('Novgorod Republic',1240)[0]; out.append(novo(s,y0=1241,y1=1284,r='rus-vassalos'))
    for s in de('Ilkhanate',1294): out.append(novo(s,e='rum',g=rum.intersection(s['g']),r='rum-vassalo'))
    # depois de 1157 o nome do principado do nordeste é Vladimir-Suzdal
    fim=[]
    for s in out:
        if s['n']=='Principality of Rostov-Suzdal' and s['y0']<1157<=s['y1']: fim+=[novo(s,y1=1156),novo(s,y0=1157,e='vladimir',r='vladimir')]
        elif s['n']=='Principality of Rostov-Suzdal' and s['y0']>=1157: fim.append(novo(s,e='vladimir',r=s['r'] or 'vladimir'))
        else: fim.append(s)
    return [s for s in fim if s['y0']<=s['y1'] and not s['g'].is_empty]
