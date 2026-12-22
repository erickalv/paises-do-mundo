"""Correções à Cliopatria no piloto (Europa 1000-1300). Cada uma só entra quando duas outras fontes a apoiam
(motivos e números em docs/decisoes/2026-12-22-correcoes-cliopatria.md).
corrige(formas) recebe e devolve [dict(e=entidade, n=nome na fonte, y0, y1, g=geometria, f=fonte, r=regra ou None)]"""
from shapely.geometry import box
# Começo e fim conhecidos (situação em 31/dez), onde o retrato da fonte passa da data: de quem era, anos, de quem fica sendo.
# Conferência: python3 vida.py; fontes em docs/decisoes/2026-12-22-duracoes.md
TROCA=[('kiev',1000,1053,'rus'),('chernigov',1000,1023,'rus'),('rostov',1000,1053,'rus'),('vladimir',1000,1156,'rostov'),
 ('plantageneta',1000,1153,'anjou'),('portugal-condado',1139,1300,'portugal'),('barcelona',1164,1168,'aragao-coroa'),
 ('mamelucos',1000,1249,'aiubidas'),('danismendidas',1178,1200,'rum'),('espada',1237,1240,'teutonicos'),('tessalonica-imperio',1246,1249,'niceia'),
 ('sicilia-emirado',1091,1093,'normandos-italia'),('salerno',1077,1084,'normandos-italia'),('hohenstaufen',1268,1300,'sri'),
 # primeiras taifas: a data é a da conquista
 ('t-toledo',1085,1093,'leao-castela'),('t-saragoca',1110,1117,'almoravidas'),('t-sevilha',1091,1093,'almoravidas'),('t-almeria',1091,1093,'almoravidas'),
 ('t-cordova',1070,1071,'t-sevilha'),('t-denia',1076,1091,'t-saragoca'),('t-denia',1092,1125,'almoravidas'),('t-tortosa',1099,1110,'almoravidas'),
 ('t-albarracin',1104,1109,'almoravidas'),('t-alpuente',1106,1110,'almoravidas'),('t-faro',1051,1055,'t-sevilha'),('t-huelva',1052,1055,'t-sevilha'),
 ('t-niebla',1053,1055,'t-sevilha'),('t-algeciras',1055,1065,'t-sevilha'),('t-silves',1063,1065,'t-sevilha'),('t-arcos',1069,1071,'t-sevilha'),('t-carmona',1067,1071,'t-sevilha')]
# aqui a área volta para o preenchimento, que escolhe pelas outras fontes
FIM={'antioquia':1267,'tripoli':1288,'edessa':1149,'hamdanidas':1003,'cordova':1030}
def troca(L):
    out=[]
    for s in L:
        cortes=[(max(a,s['y0']),min(b,s['y1']),n) for e,a,b,n in TROCA if e==s['e'] and a<=s['y1'] and b>=s['y0']]; y=s['y0']
        for a,b,n in sorted(cortes):
            if a>y: out.append(dict(s,y0=y,y1=a-1))
            out.append(dict(s,e=n,y0=a,y1=b,r='duracao')); y=b+1
        if y<=s['y1']: out.append(dict(s,y0=y))
    return out
from shapely.ops import unary_union
def corrige(S):
    def de(n,ano=None): return [s for s in S if s['n']==n and (ano is None or s['y0']<=ano<=s['y1'])]
    def g(n,ano): return unary_union([s['g'] for s in de(n,ano)])
    def novo(s,**k): d=dict(s); d.update(k); return d
    out=[]
    nor=g('Old Kingdom of Norway',1040); vol=g('Principality of Volhynia',1192); rib=g('County of Ribagorza',1040)
    eng=unary_union([s['g'] for s in S if s['e']=='inglaterra' and s['y0']<=1010<=s['y1']]); ilc=g('Ilkhanate',1294); rum=g('Sultanate of Rum',1259)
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
        elif s['e'] in FIM and b>FIM[s['e']]:
            if a>FIM[s['e']]: continue
            s=novo(s,y1=FIM[s['e']],r='duracao')
        elif s['e'] in('mar-do-norte','dinamarca-inglaterra'):   # Canuto morre em 12/nov/1035; Hardacanuto reina nos dois de 1040 a 1042
            fim=1034 if s['e']=='mar-do-norte' else 1041
            if a<=fim: out.append(novo(s,y1=min(b,fim)))
            if b>fim:
                m=max(a,fim+1); nr=nor.buffer(.05); out.append(novo(s,e='inglaterra',y0=m,g=s['g'].intersection(eng.buffer(.05)),r='canuto'))
                out.append(novo(s,e='noruega',y0=m,g=s['g'].intersection(nr),r='canuto')); s=novo(s,e='dinamarca',y0=m,g=s['g'].difference(eng.buffer(.05)).difference(nr),r='canuto')
            else: continue
        elif n=='Halych-Volhynia occupation': s=novo(s,r='volinia-estepe')
        elif n=="Kievan Rus'" and a>=1139: continue    # resto de Tmutarakan, já cumana
        elif n=='Latin Empire' and b>=1261:
            if a>1260: continue
            s=novo(s,y1=1260)
        elif n=='Great Seljuk Empire' and a==1085:   # o oeste da Anatólia já é o Sultanato de Rum (Niceia, 1077), como no mapa atual
            o=box(25,36.3,36.5,43); out.append(novo(s,e='rum',g=s['g'].intersection(o),r='rum-1077')); s=novo(s,g=s['g'].difference(o),r='rum-1077')
        elif n=='Great Seljuk Empire' and a>=1152:
            s=novo(s,e='emirados-anatolia',r='seljucidas-anatolia')
        elif n=='Mongol Empire' and a==1241:   # corredores da campanha de 1241-1242 na Polônia e na Hungria: passagem, não domínio
            oeste=s['g'].intersection(box(10,44,23.2,54)); gv=g('Principality of Galicia-Volhynia',1240)
            for t in S:
                if t['y0']<=1240<=t['y1'] and t['e'] in('polonia','hungria','silesia','sandomierz','cracovia','opole','masovia','grande-polonia','cujavia'):
                    q=t['g'].intersection(oeste).difference(gv)
                    if q.area>.005: out.append(novo(t,y0=1241,y1=b,g=q,r='campanha-1241'))
            s=novo(s,g=s['g'].difference(oeste.difference(gv)),r='campanha-1241')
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
    for e,y in(('georgia',1300),):   # a Geórgia seguiu como reino vassalo
        s=max((s for s in S if s['e']==e and s['y0']<=1240),key=lambda s:s['y1']); depois=[x['y0'] for x in S if x['e']==e and x['y0']>s['y1']]
        out.append(novo(s,y0=s['y1']+1,y1=min([y+1]+depois)-1,r='mongois-vassalos'))
    for s in de('Ilkhanate',1294): out.append(novo(s,e='rum',g=rum.intersection(s['g']),r='rum-vassalo'))
    # depois de 1157 o nome do principado do nordeste é Vladimir-Suzdal
    fim=[]
    for s in out:
        if s['n']=='Principality of Rostov-Suzdal' and s['y0']<1157<=s['y1']: fim+=[novo(s,y1=1156),novo(s,y0=1157,e='vladimir',r='vladimir')]
        elif s['n']=='Principality of Rostov-Suzdal' and s['y0']>=1157: fim.append(novo(s,e='vladimir',r=s['r'] or 'vladimir'))
        else: fim.append(s)
    return [s for s in fim if s['y0']<=s['y1'] and not s['g'].is_empty]
