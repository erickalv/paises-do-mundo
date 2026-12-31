"""Tabela para povos1000.py (TABELA=povos_sobras): erros achados ao percorrer as listas das issues 46 (bordas em que duas fontes concordam e o
mapa não) e 45 (vazios, bolsões, piscadas e saltos), de 1000 em diante. Motivos, fontes e o que ficou como estava:
docs/decisoes/2026-12-31-oito-issues-da-revisao.md."""
import json,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../android/app/src/main/assets/')
U=json.load(open(A+'hist2.json'))['u']; BASE={u[0] for u in json.load(open(A+'history.json'))['U'] if u[0]}
cx=lambda o,s,l,n: [(o,s),(l,s),(l,n),(o,n)]
def r(k,a0,a1,sobre,pol,n=None,o=None,**kw):
    if n is None and k in U:      # sem nome novo: só nos anos em que a ficha já existe
        a0,a1=max(a0,min(q[0] for q in U[k]['n'])),min(a1,max(q[1] for q in U[k]['n']))
    return dict(k=k,a0=a0,a1=a1,n=n,sobre=sobre,pol=pol,o=o,**kw)
EGITO=['Califado Fatímida','Egito (Saladino, em nome de Nur al-Din)','Sultanato Aiúbida (Saladino)','Egito aiúbida (Al-Aziz Uthman)','Egito aiúbida (Al-Mansur Muhammad)',
       'Sultanato Aiúbida (Al-Adil)','Sultanato Aiúbida do Egito','Sultanato Mameluco']
SIB=[n[2] for n in U['c-povos-da-siberia-evenques-iacutos-samoiedos-e-outros']['n']]
URAL=[(59.8,64),(60.3,64.6),(61,65.2),(62.3,65.9),(63.8,66.5),(65.5,67.1),(66.3,67.9),(65.6,68.5),(64.8,69.3),(60,70.6),(59.8,70.6)]
CHILE=['Capitania-Geral do Chile (Espanha)','Chile (Pátria Velha)','Chile (governo patriota)','Chile']
NG='c-vice-reino-de-nova-granada-espanha'
MAYNAS=[(-79.5,-3.9),(-79.35,-4.75),(-79.1,-5.9),(-78.3,-6),(-77.6,-5),(-76.2,-5.3),(-75.2,-5.4),(-74.5,-5.6),(-73.5,-5.2),(-72.5,-4.5),(-70,-4.4),(-69,-2),(-74,1),(-79,0)]
V=['(vazio)']
REGIOES=[
 # Núbia: até 1274 o reino cristão ia até a primeira catarata (Assuã, 24° N), não até a fronteira de hoje (22° N); a leste do Nilo, os bejas
 r('c-makuria-dongola',1000,1274,EGITO,[(31.1,21.5),(31.1,22.9),(32.2,23.6),(32.55,24.02),(33.4,24.02),(34.1,23.2),(34.1,21.5)]),
 r('c-bejas-hadendoas-beni-amer-e-outros',1000,1263,EGITO,[(33.4,24.02),(35.1,24.02),(35.25,23.6),(35.7,22.9),(36.15,22.3),(36.5,21.5),(34.1,21.5),(34.1,23.2)]),
 # a bacia do Pechora, até a serra dos Urais, passou de Novgorod a Moscou em 1478
 r('c-grao-principado-de-moscou',1478,1546,SIB,URAL), r('c-czarado-da-russia',1547,1594,SIB,URAL),
 # Maynas e Jaén: da Real Audiência de Quito (Nova Granada) até a real cédula de 1802
 r(NG,1718,1723,['Vice-Reino do Peru (Espanha)'],MAYNAS), r(NG,1739,1801,['Vice-Reino do Peru (Espanha)'],MAYNAS),
 # 1220: a Bashkíria ia, por um ano só, do Volga ao Aral
 r('c-cumania-confederacao-cumana',1220,1220,['Bashkíria (tribos bashkires)'],[cx(44,43,52.6,59),cx(52.6,43,66,51.35),cx(60.35,51.3,66,59)]),
 # Patagônia e Terra do Fogo: sem governo espanhol nem chileno até 1843
 r('c-povos-fueguinos-selknam-yamana-e-outros',1541,1842,CHILE,cx(-76,-56.5,-65,-52.3)),
 r('c-chonos-kawesqares-e-tehuelches',1541,1842,CHILE,cx(-77,-52.3,-71.5,-46.6)),
 # Ngami: os batauanas (tsuanas) chegaram por volta de 1795
 r('c-povos-coissas',1000,1794,['Reinos tswanas'],cx(21.9,-21.3,25.3,-18.4)),
 # beirada do litoral do oeste da Austrália, longe da colônia (o norte só foi ocupado a partir de 1863)
 r('c-povos-aborigenes',1829,1862,['Colônia do Rio Swan (britânica)','Austrália Ocidental (britânica)'],cx(112,-26,129.1,-13)),
 r('c-povos-aborigenes',1829,1862,['Colônia do Rio Swan (britânica)','Austrália Ocidental (britânica)'],cx(119,-36,129.1,-31)),
 # Groenlândia do norte: beiradas com o nome das colônias nórdicas do sul
 r('c-groenlandia-inuites-reivindicada-pela-dinamarca-noruega',1000,1407,[n for n in BASE if n.startswith('Groenlândia (') and 'nórdicas' in n],cx(-74,66.5,-10,84)),
 # costas e ilhas habitadas que estavam sem nome
 r('c-tlingits-e-haidas',1000,1899,V,[(-139,51.8),(-130.75,51.8),(-130.4,54.6),(-129.9,55.6),(-131.8,57.4),(-133.6,59),(-137,60.2),(-139,60)],'Tlingits e haidas'),
 r('c-povos-atabascanos',1000,1869,V,cx(-133,57.3,-128.7,60.1)),
 r('c-povos-da-costa-noroeste',1000,1899,V,[(-130.75,51.8),(-128.5,49.5),(-125.9,48.2),(-122.7,47.8),(-122.7,49.8),(-127,54),(-129.9,55.6),(-130.4,54.6)],'Povos da costa noroeste (tsimshians, heiltsuks, nootkas e outros)'),
 r('c-aleutas',1000,1899,V,[cx(-180,51,-159.7,55.95),cx(172,51,180,53.5)],'Aleutas (unangans)'),
 r('c-yupiks-e-cupiks',1000,1899,V,[(-168,59),(-162.5,58.4),(-159.9,58.3),(-157.2,58.2),(-157,59.2),(-160,62.8),(-168,62.8)],'Yupiks e cupiks'),
 r('c-alutiiqs',1000,1899,V,cx(-159.9,55.4,-144.2,61.3),'Alutiiqs (sugpiaqs)'),
 r('c-inupiats',1000,1899,V,cx(-170,63,-141,71.6),'Inupiat'),
 r('c-povos-do-noroeste-da-california',1000,1899,V,cx(-124.7,39.5,-120.1,42.2),'Povos do noroeste da Califórnia (yuroks, karuks, hupas, shastas e outros)'),
 r('c-mojaves-e-chemehuevis',1000,1899,V,cx(-116.75,32.8,-114.2,36.5),'Mojaves e chemehuevis'),
 r('c-povos-da-california',1000,1899,V,cx(-123.8,32.5,-116.75,40),'Povos da Califórnia (tongvas, washoes, monos e outros)'),
 r('c-acoma-laguna-e-outros-pueblos',1300,1599,V,cx(-108.6,34.4,-105.2,36.5),'Acoma, Laguna e outros pueblos'),
 r('c-karankawas-e-coahuiltecas',1000,1899,V,cx(-97.9,25.7,-94.4,29.8),'Karankawas e coahuiltecas'),
 r('c-povos-do-litoral-do-golfo',1000,1899,V,cx(-91.2,24.3,-80.1,30.6),'Povos do litoral do Golfo (biloxis, apalaches, calusas e outros)'),
 r('c-mi-kma-ki-mi-kmaq',1000,1603,V,cx(-67.5,43.2,-59.5,48),"Mi'kma'ki (mi'kmaq)"),
 r('c-povos-algonquinos-do-litoral-powhatans-narragansetts-abenakis-e-outros',1000,1649,V,[cx(-77,35.8,-75.05,38.75),cx(-73.9,40.4,-69.4,43)]),
 r('c-lenapes',1000,1682,V,cx(-75.6,38.75,-73.9,40.4)),
 r('c-bahamas',1000,1512,V,cx(-79.5,20.8,-71,27.5)),
 r('c-dzuluinicob-provincia-maia',1000,1543,V,cx(-89.3,15.8,-87.4,18.2)),
 r('c-inuites',1000,1879,V,[cx(-126.5,66.5,-93,73.6),cx(-93,62.5,-61,73.9),cx(-81,55.5,-76,63.5)]),
 r('c-chukotka-tchuktchis-independentes',1000,1777,V,[cx(162,64.5,180,70.5),cx(-180,64,-169.9,68.5)]),
 r('c-itelmenes',1000,1696,V,[cx(155,51,164.5,61.6),cx(164.5,54.4,168.5,55.6)]),
 r('c-ainus',1000,1854,V,cx(141.8,45.3,157,54.6)),
 r('c-povos-do-amur-daures-solons-e-jurchens-do-leste',1000,1634,V,cx(135.5,53.2,141.7,55.3)),
 r('c-povos-da-siberia-evenques-iacutos-samoiedos-e-outros',1000,1649,V,cx(141.7,56,163.5,62.5)),
 r('c-povos-papuas',1000,1883,V,cx(129.5,-12,154.6,0.2)),
 r('c-povos-e-chefias-da-africa-ocidental',1000,1899,V,cx(-17.5,4,3,14.3)),
 r('c-povos-bantos',1000,1504,V,[cx(34,-25,41,-10.3)]),
 r('c-tribos-turcomanas',1225,1883,V,cx(52.4,37.5,54.6,42)),
 # Alasca e noroeste: o povo da beirada também para dentro, no lugar do nome do mapa de base (o "Eyaq" do mapa de base descia até Ketchikan)
 r('c-aleutas',1000,1804,['Suspiaq'],cx(-180,51,-159.7,55.95)),
 r('c-alutiiqs',1000,1804,['Suspiaq'],cx(-159.7,55.4,-144.2,61.3)),
 r('c-yupiks-e-cupiks',1000,1804,V+['Yupiks e cupiks'],[cx(-172.5,62.8,-168,64),cx(-168,58,-150,64.5)]),
 r('c-inupiats',1000,1804,['Inupiat'],cx(-169,62,-139,72)),
 r('c-eyaq',1000,1804,V+['Eyaq'],cx(-149,59.4,-138.6,62.5)),
 r('c-tlingits-e-haidas',1000,1804,['Eyaq','Povos indígenas'],[(-138.6,58.5),(-138.6,60.2),(-135.5,59.9),(-133.4,58.6),(-131.8,56.9),(-130,56),(-129.9,55.2),(-130.75,54.5),(-130.75,51.8),(-134,51.8)]),
 r('c-povos-da-costa-noroeste',1000,1804,['Povos indígenas'],[(-130.75,51.8),(-128.5,49.5),(-125.9,48.2),(-122.7,47.8),(-121.9,49.4),(-124.6,51.4),(-126.8,53.6),(-128.3,55.2),(-129.9,55.8),(-130.4,54.6)]),
 r('c-povos-atabascanos',1000,1804,['Eyaq'],cx(-138.6,55.6,-128,62.5)),
 r('c-eyaq',1000,1804,['Eyaq'],cx(-141,58.8,-138.5,60.3)),
 r('c-yupiks-e-cupiks',1000,1804,['Inupiat'],cx(-172.5,62.8,-168,64)),
 r('c-alutiiqs',1000,1804,V+['Suspiaq'],cx(-161.2,54.9,-159.4,57.2)),
 r('c-calusas',1000,1649,['Povos do litoral do Golfo (biloxis, apalaches, calusas e outros)','Calusas']+V,cx(-83,24.2,-79.9,28.1),'Calusas'),
 r('c-timucuas',1000,1649,['Povos do litoral do Golfo (biloxis, apalaches, calusas e outros)','Timucua']+V,cx(-83.3,28.1,-80.2,31),'Timucuas'),
 r('c-mi-kma-ki-mi-kmaq',1000,1603,["Mi'kma'ki (mi'kmaq)"],cx(-68,43,-59,49.5),"Mi'kma'ki (mi'kmaq)"),
]
FICHAS=[]
def fora(E,k,a0,a1,b):
    """tira a forma k de dentro da caixa (e as linhas da caixa) nesses anos: aparece o que está por baixo"""
    from shapely.geometry import box
    M=E.M; B=box(*[v*100 for v in b]); F=[]; n=0
    for f in M.formas:
        if f['k']!=k or f['y1']<a0 or f['y0']>a1: F.append(f); continue
        qs=[]
        for q in f['q']:
            p=M.pol(q)
            if not p.intersects(B): qs.append(q); continue
            n+=1; z=E.peca(E.cel(q),p.difference(B))[0]
            if z is not None: qs.append(z)
        if f['y0']<a0: F.append(dict(f,y1=a0-1))
        if qs: F.append(dict(f,y0=max(f['y0'],a0),y1=min(f['y1'],a1),q=sorted(qs)))
        if f['y1']>a1: F.append(dict(f,y0=a1+1))
    M.formas[:]=F
    for l in M.linhas:
        X,Y=l[0]*M.G+M.O,l[1]*M.G+M.O
        if any(p<=a1 and q>=a0 for p,q in l[4]) and all(B.bounds[0]<=X+x<=B.bounds[2] and B.bounds[1]<=Y+y<=B.bounds[3] for x,y,_ in l[3]):
            l[4]=[[p,q] for a,b_ in l[4] for p,q in ((a,min(b_,a0-1)),(max(a,a1+1),b_)) if p<=q]
    M.linhas[:]=[l for l in M.linhas if l[4]]; E.indice(); print('fora',k,a0,a1,n,'peças')
def rio_swan(E):
    """1829-1831: a colônia era Perth e arredores (a forma de 1832), não todo o oeste da Austrália; o resto segue dos povos aborígenes"""
    from shapely.geometry import box
    M=E.M; S='c-colonia-do-rio-swan-britanica'; W='c-australia-ocidental-britanica'; lim=(12910-M.O)//M.G; F=[]; novas=[]; ks=set()
    cel={M.col[q] for f in M.formas if f['k']==S for q in f['q']},{M.row[q] for f in M.formas if f['k']==S for q in f['q']}
    for f in M.formas:
        if f['k']==S: continue
        F.append(f)
        if f['y0']==1832:
            qs=[q for q in f['q'] if M.col[q] in cel[0] and M.row[q] in cel[1] and M.col[q]<=lim]
            if qs: k=S if f['k']==W else f['k']; ks.add(k); novas.append(dict(f,y0=1829,y1=1831,k=k,q=qs,**({'rgb':next(g['rgb'] for g in M.formas if g['k']==S)} if k==S else {})))
    M.formas[:]=F+novas
    for l in M.linhas:
        if l[0] in cel[0] and l[1] in cel[1] and l[0]<=lim:
            v=[[p,q] for p,q in l[4] if not(p>=1829 and q<=1831)]; l[4]=[[1829 if p==1832 else p,q] for p,q in v]
    M.linhas[:]=[l for l in M.linhas if l[4]]
    for k in ks-{S}:
        for c,v in E.U[k].items():
            for q in v:
                if q[0]==1832: q[0]=1829
    q=next(q for q in E.U[W]['p'] if q[0]<=1832<=q[1]); E.U[S]['p']=[[1829,1831,*q[2:]]]
    E.indice(); print('rio swan',len(novas),'formas',len(ks),'fichas')
def prepara(E):
    # Kumamoto (Kyushu): forma de Goryeo e do xogunato por engano; por baixo está o Japão
    fora(E,'c-reino-de-goryeo',1000,1184,(129.5,31.8,132,33.6)); fora(E,'c-xogunato-kamakura',1185,1332,(129.5,31.8,132,33.6)); rio_swan(E)
