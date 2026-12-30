# Alemanha, 1800-1814: em cada período, as formas do OpenHistoricalMap (Estados do Sacro Império um a um, depois os da Confederação do Reno)
# e, no que a fonte deixa sem dono, as cidades de cada Estado (linha solta). Quem está no fim da lista fica por cima.
from shapely.strtree import STRtree
def ach(x,cc,dom=None):
    """pontos possíveis de uma cidade: 'Nome' (GeoNames, com ü=ue) ou 'Nome@lat,lon'"""
    if '@' in x: a,b=x.split('@')[1].split(','); return [(float(a),float(b))]
    for v in (x,x.replace('ü','ue').replace('ö','oe').replace('ä','ae').replace('ß','ss')):
        q=cidade.acha(v,cc)
        if dom is not None: q=[p for p in q if dom.buffer(.02).contains(Point(p[1],p[0]))]
        if q: return [p[:2] for p in q]
    print('SEM CIDADE',x,cc); return []
def pontos_de(l,cc,dom):
    """as cidades de um Estado; entre homônimas fica a mais perto das outras"""
    q=[ach(x.strip(),cc,dom) for x in l.split(';')]; u=[p[0] for p in q if len(p)==1] or [p[0] for p in q if p]
    d=lambda p:sorted((p[0]-a)**2+((p[1]-b)*.65)**2 for a,b in u)[:4]
    return [min(p,key=lambda r:sum(d(r))) for p in q if p]
def grossa(g,r=.02): return make_valid(g.buffer(-r).buffer(r*1.3).intersection(g))   # sem as tiras ao longo da fronteira
def reparte(C,camadas,pontos=None,resto=None,cc='DE',minkm2=60,P=.02,viz=None):
    """C (país) repartido: camadas [(nome,forma)], a última por cima; o que sobra vai pelas cidades {nome:'a;b;c'}; lascas vão para o vizinho com mais contato"""
    peca=collections.defaultdict(list); sobra=C
    for n,g in reversed(camadas):
        g=make_valid(g); q=pol(sobra.intersection(g))
        if q.is_empty: print('fora do país:',n); continue
        sobra=pol(sobra.difference(g)); peca[n].append(q)
    if pontos:
        gd=unary_union([p for p in partes(sobra) if not p.buffer(-.012).is_empty and not (viz and viz(p))]); fi=pol(sobra.difference(gd)); pp=[]
        for n,l in pontos.items():
            pp+=[(*q,n) for q in pontos_de(l,cc,C)]
        Z_=zona(gd.buffer(.001),pp,minkm2=minkm2,suav=1,P=P); fica=gd
        for n,g in Z_.items():
            q=pol(fica.intersection(g)); fica=pol(fica.difference(g))
            if not q.is_empty: peca[n].append(q)
        sobra=pol(unary_union([fi,fica]))
    # lascas
    ps=[]; la=[]
    for n,l in peca.items():
        for g in l:
            for p in partes(g): (la if p.buffer(-.011).is_empty and p.area<.004 else ps).append((n,p))
    if viz: la+=[(None,p) for p in partes(sobra) if viz(p)]; sobra=pol(unary_union([p for p in partes(sobra) if not viz(p)]))
    for p in partes(sobra): (la if resto is None or p.buffer(-.011).is_empty else ps).append((resto,p))
    t=STRtree([p for _,p in ps]); mais=collections.defaultdict(list); solta=[]
    for n,p in la:
        b=p.buffer(.0015); m=(0,None)
        for i in t.query(b): 
            k=b.intersection(ps[i][1]).area
            if k>m[0]: m=(k,i)
        if m[1] is None: solta.append((n,p))
        else: mais[m[1]].append(p)
    o=collections.defaultdict(list)
    for i,(n,p) in enumerate(ps): o[n].append(unary_union([p,*[q.buffer(.0004) for q in mais[i]]]) if mais[i] else p)
    return [[n,pol(make_valid(unary_union(l))),'—'] for n,l in o.items() if n]
VIZ=lambda p:p.area<.06 and (p.centroid.y>50.3 and p.centroid.x>9.2 or p.centroid.y>51.2 and p.centroid.x>7.4)   # restos pequenos do norte e da Turíngia: vão para o vizinho
MEN='Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)'
AH,PRU_='Monarquia de Habsburgo','Reino da Prússia'
_d=lambda n:unary_union([g for a,g,_ in D35[1815]['DEU'] if a==n])
SAXD=['Ducado de Saxe-Meiningen','Ducado de Saxe-Hildburghausen','Ducado de Saxe-Coburgo-Saalfeld','Ducado de Saxe-Gota-Altemburgo','Principado de Reuss-Gera (linha mais nova)','Principado de Reuss-Greiz (linha mais velha)','Principado de Hohenzollern-Sigmaringen','Principado de Hohenzollern-Hechingen']
WEI='Ducado de Saxe-Weimar-Eisenach'; DUC=[(n,_d(n)) for n in SAXD]; WEIG=_d('Grão-Ducado de Saxe-Weimar-Eisenach'); HOL=[('Ducado de Holstein (Dinamarca)',_d('Ducado de Holstein (Dinamarca)')),('Ducado de Schleswig (Dinamarca)',_d('Ducado de Schleswig (Dinamarca)'))]
FRAC=_d('Cidade Livre de Frankfurt'); HAM=_d('Cidade Livre de Hamburgo').union(box(8.4,53.78,8.85,53.92)).union(Point(10.22,53.48).buffer(.07)).difference(h(2835470)); LUB,BRE=_d('Cidade Livre de Lübeck'),_d('Cidade Livre de Bremen')
def sch(k): return [('Principado de Schwarzburg-Rudolstadt',h(2693577 if k<6 else 2830673)),('Principado de Schwarzburg-Sondershausen',h(2693576 if k<6 else 2830676))]
ANH=lambda p:[(p+' de Anhalt-Bernburg',h(2809690)),(p+' de Anhalt-Dessau',h(2809688)),(p+' de Anhalt-Köthen',h(2809689))]
LIP=[('Principado de Lippe',h(2690431)),('Principado de Schaumburg-Lippe',h(2806793)),('Principado de Waldeck',h(2690423,2690421))]
CONDADOS=[('Principado de Hohenlohe',h(2832729)),('Condado de Erbach',h(2830665)),('Condado de Löwenstein-Wertheim',h(2830507)),('Condados de Sayn-Wittgenstein',h(2830563))]
# --- 1800-1801: antes da secularização. As linhas são as dos Estados no OpenHistoricalMap
COMUNS=dict(
 bav='München@48.137,11.575;Ingolstadt;Landshut;Straubing;Deggendorf;Amberg;Sulzbach-Rosenberg;Neumarkt in der Oberpfalz;Weiden@49.68,12.16;Cham;Burghausen;Wasserburg am Inn;Rosenheim;Traunstein;Altötting;Landsberg am Lech;Weilheim@47.84,11.14;Schongau;Bad Tölz;Donauwörth;Neuburg an der Donau;Lauingen;Höchstädt an der Donau;Rain@48.69,10.92;Aichach;Dachau;Pfaffenhofen an der Ilm;Kelheim;Regen;Zwiesel;Vilshofen;Simbach am Inn;Tirschenreuth;Vohenstrauß;Nabburg;Schwandorf@49.33,12.11;Erding;Miesbach;Mindelheim;Burglengenfeld;Hilpoltstein;Monheim@48.84,10.86;Riedenburg;Furth im Wald;Roding;Waldsassen;Schrobenhausen;Friedberg@48.36,10.98;Dingolfing;Eggenfelden;Pfarrkirchen;Reichenhall@47.73,12.88;Beilngries Sul@48.95,11.55;Parsberg;Peiting;Lenggries;Tegernsee;Ebersberg;Griesbach@48.45,13.19;Vilsbiburg;Abensberg;Eschenbach@49.75,11.83',
 wur='Stuttgart;Tübingen;Ludwigsburg;Heidenheim an der Brenz;Calw;Freudenstadt;Bad Urach;Göppingen;Schorndorf;Backnang;Tuttlingen;Balingen;Nagold;Kirchheim unter Teck;Münsingen;Böblingen;Vaihingen an der Enz;Marbach@48.94,9.26;Weinsberg;Neuenstadt@49.23,9.33;Blaubeuren;Hornberg@48.21,8.23;Sankt Georgen im Schwarzwald;Maulbronn;Nürtingen;Herrenberg;Sulz am Neckar;Albstadt;Winnenden;Waiblingen;Murrhardt;Alpirsbach;Leonberg;Laufen@49.08,9.15;Neuenbürg;Wildbad@48.75,8.55;Rosenfeld@48.29,8.72')
AUSB='Freiburg im Breisgau@47.995,7.85;Breisach@48.03,7.58;Waldkirch;Villingen@48.06,8.46;Triberg@48.13,8.23;Laufenburg;Bad Säckingen;Todtnau;Zell im Wiesental;Elzach;Neuenburg am Rhein;Staufen im Breisgau@47.88,7.73;Kenzingen;Endingen;Achern;Appenweier'
AUSS='Waldshut@47.62,8.21;Stockach;Konstanz;Radolfzell@47.74,8.97;Rottenburg am Neckar@48.48,8.93;Horb@48.44,8.69;Oberndorf@48.29,8.57;Schramberg;Spaichingen;Ehingen@48.28,9.73;Munderkingen;Riedlingen;Mengen;Saulgau@48.02,9.5;Bad Waldsee;Günzburg;Burgau;Krumbach;Tettnang;Langenargen;Weingarten;Altshausen Leste@47.93,9.6;Aach@47.84,8.85'
PALA='Heidelberg;Mannheim;Weinheim;Mosbach;Eppingen;Bretten;Schwetzingen;Neckargemünd;Eberbach@49.47,8.99;Wiesloch;Ladenburg;Boxberg@49.48,9.64;Kaub;Otzberg@49.82,8.91'
AUGB='Dillingen an der Donau;Füssen;Marktoberdorf;Nesselwang;Bobingen;Schwabmünchen;Sonthofen;Zusmarshausen;Oberstdorf;Pfronten;Buchloe;Westendorf@47.94,10.71;Wertingen@48.56,10.68'
MENS='Biberach@48.1,9.79;Ochsenhausen;Bad Buchau;Bad Wurzach;Leutkirch@47.83,10.02;Isny@47.69,10.04;Wangen im Allgäu;Lindau;Ravensburg;Überlingen;Pfullendorf;Salem@47.77,9.29;Memmingen;Babenhausen@48.15,10.25;Weißenhorn;Roggenburg;Scheinfeld;Zwiefalten;Wolfegg;Zeil@47.86,9.98;Marchtal@48.24,9.64;Gammertingen;Sinsheim;Buttenhausen@48.36,9.48;Alfdorf;Ebingen Sul@48.1,9.05;Gaildorf;Schwäbisch Hall;Heilbronn;Offenburg;Gengenbach;Leiningen'
def base(k):
    """nomes das cidades fora das formas da fonte, até 1801 (k=0) e depois da secularização (k=2)"""
    B_,W_,BD='Eleitorado da Baviera','Ducado de Württemberg' if k<3 else 'Eleitorado de Württemberg','Margraviato de Baden' if k<3 else 'Eleitorado de Baden'
    fur='Donaueschingen;Stühlingen;Hüfingen;Titisee-Neustadt;Meßkirch;Trochtelfingen;Wolfach;Haslach;Heiligenberg;Löffingen;Hayingen;Neufra@48.25,9.17;Möhringen@47.96,8.76;Engen'
    oet='Oettingen in Bayern;Wallerstein;Harburg;Neresheim'
    solm='Lich;Laubach;Braunfels;Hungen;Rödelheim@50.12,8.61;Grünberg Sul@50.5,8.95'; isen='Büdingen;Offenbach;Birstein;Wächtersbach;Dreieich'; wied='Neuwied;Dierdorf;Runkel'
    nas='Wiesbaden;Usingen;Idstein;Dillenburg;Siegen;Herborn;Hadamar@50.45,8.04;Diez;Nassau@50.31,7.8;Nastätten;Lahr@48.34,7.87;Haiger;Bad Ems;Westerburg;Hachenburg'
    o={AH:AUSS+(';'+AUSB if k<2 else ''),'Principado de Fürstenberg':fur,'Principados de Oettingen':oet,'Condados de Solms':solm,'Condados de Isenburg':isen}
    if k<2:
        o|={B_:COMUNS['bav']+';'+PALA,W_:COMUNS['wur'],MEN:MENS+';Essen@51.45,7.01;Lippstadt;Ratzeburg Ilha@53.7,10.77;Gimborn@51.05,7.47;Montjoie@50.0,9.0;'+wied,
         'Eleitorado de Mogúncia':'Aschaffenburg;Lohr am Main;Miltenberg;Tauberbischofsheim;Buchen;Walldürn;Amorbach@49.64,9.22;Höchst@50.1,8.55;Königstein im Taunus;Hofheim am Taunus;Bensheim;Heppenheim@49.64,8.64;Fritzlar;Amöneburg;Rüdesheim am Rhein;Eltville;Lahnstein;Obernburg@49.84,9.14;Dieburg;Seligenstadt;Krautheim;Lorch@50.04,7.8;Geisenheim;Kronberg;Neudenau;Külsheim;Orb@50.23,9.35;Neustadt HE@50.85,9.12;Osterburken',
         'Eleitorado de Tréveris':'Montabaur;Limburg@50.38,8.06;Ehrenbreitstein@50.365,7.62;Vallendar;Wellmich@50.17,7.69;Camberg@50.3,8.27;Oberbrechen@50.36,8.19',
         'Eleitorado de Colônia':'Linz am Rhein;Königswinter;Deutz@50.938,6.975;Unkel;Bad Honnef',
         'Principado-Bispado de Espira':'Bruchsal;Philippsburg;Waghäusel;Bad Schönborn@49.21,8.64;Waibstadt','Principado-Bispado de Estrasburgo':'Oberkirch;Ettenheim;Oppenau;Renchen',
         'Principado-Bispado de Constança':'Meersburg;Markdorf;Immenstaad@47.67,9.36;Reichenau@47.69,8.06;Owingen','Principado-Bispado de Augsburgo':AUGB,'Prebostado de Ellwangen':'Ellwangen;Wasseralfingen@48.86,10.11;Tannenburg@49.05,10.0',
         'Ordem Teutônica':'Bad Mergentheim;Ellingen;Neckarsulm;Gundelsheim;Lauchheim;Markelsheim@49.47,9.83','Principados de Nassau':nas,'Landgraviato de Hesse-Homburg':'Bad Homburg@50.23,8.61',
         'Ducado de Berg (Casa da Baviera)':'Düsseldorf;Mülheim@51.43,6.88'}
    else:
        o|={B_:COMUNS['bav']+';'+AUGB+';Würzburg;Bamberg;Schweinfurt;Kitzingen;Karlstadt;Bad Kissingen;Münnerstadt;Bad Neustadt@50.32,10.21;Haßfurt;Volkach;Gerolzhofen;Ochsenfurt;Forchheim;Kronach;Lichtenfels;Höchstadt an der Aisch;Bad Königshofen@50.3,10.47;Hammelburg Norte@50.2,9.95;Dettelbach;Pottenstein;Vilseck;Kempten@47.73,10.32;Memmingen;Kaufbeuren;Ottobeuren;Nördlingen;Dinkelsbühl;Rothenburg ob der Tauber;Weißenburg in Bayern;Bad Windsheim;Ulm;Leutkirch@47.83,10.02;Wangen im Allgäu;Ravensburg;Freising;Garmisch-Partenkirchen;Roggenburg;Bopfingen;Langenau;Geislingen an der Steige',
         W_:COMUNS['wur']+';Ellwangen;Schwäbisch Hall;Schwäbisch Gmünd;Heilbronn;Reutlingen;Esslingen;Rottweil;Aalen;Giengen an der Brenz;Weil der Stadt;Zwiefalten;Schöntal@49.33,9.5',
         BD:'Karlsruhe;Heidelberg;Mannheim;Weinheim;Eppingen;Bretten;Schwetzingen;Neckargemünd;Wiesloch;Ladenburg;Bruchsal;Philippsburg;Waghäusel;Bad Schönborn@49.21,8.64;Meersburg;Markdorf;Überlingen;Pfullendorf;Biberach@48.1,9.79;Offenburg;Gengenbach;Lahr@48.34,7.87;Oberkirch;Ettenheim;Oppenau;Kehl;Renchen;Rheinbischofsheim@48.66,7.92;Reichenau@47.69,8.06;Willstätt;Salem@47.77,9.29',
         MEN:'Ochsenhausen;Bad Buchau;Bad Wurzach;Isny@47.69,10.04;Lindau;Babenhausen@48.15,10.25;Weißenhorn;Scheinfeld;Wolfegg;Zeil@47.86,9.98;Marchtal@48.24,9.64;Buttenhausen@48.36,9.48;Alfdorf;Gaildorf;Krautheim;Weingarten;Gimborn@51.05,7.47;Lippstadt;Sinsheim',
         'Breisgau e Ortenau (Casa de Áustria-Este)':AUSB,'Principado de Leiningen':'Amorbach@49.64,9.22;Mosbach;Buchen;Walldürn;Tauberbischofsheim;Boxberg@49.48,9.64;Miltenberg;Eberbach@49.47,8.99;Osterburken;Neudenau;Lauda@49.57,9.7','Condados de Solms':solm,'Condados de Isenburg':isen,
         'Landgraviato de Hesse-Darmstadt':'Darmstadt;Bensheim;Heppenheim@49.64,8.64;Lampertheim;Friedberg@50.34,8.76;Seligenstadt;Dieburg;Bad Wimpfen;Gernsheim;Viernheim;Otzberg@49.82,8.91',
         'Principados de Nassau':nas.replace(';Lahr@48.34,7.87','')+';Rüdesheim am Rhein;Eltville;Höchst@50.1,8.55;Königstein im Taunus;Hofheim am Taunus;Limburg@50.38,8.06;Montabaur;Ehrenbreitstein@50.365,7.62;Vallendar;Linz am Rhein;Königswinter;Deutz@50.938,6.975;Unkel;Kaub;Lahnstein;Geisenheim;Lorch@50.04,7.8;Camberg@50.3,8.27;Altenkirchen@50.69,7.65;Kronberg;Neuwied;Dierdorf;Runkel',
         'Ordem Teutônica':'Bad Mergentheim;Ellingen;Neckarsulm;Gundelsheim;Lauchheim;Markelsheim@49.47,9.83','Landgraviato de Hesse-Homburg':'Bad Homburg@50.23,8.61',
         'Principado de Salm':'Ahaus;Bocholt;Borken;Vreden;Rhede;Raesfeld;Coesfeld;Horstmar;Ahlen Sul@51.95,7.05','Principado de Rheina-Wolbeck (Looz-Corswarem)':'Rheine Sul@52.2,7.35;Wettringen;Neuenkirchen@52.24,7.37',
         'Ducado de Berg (Casa da Baviera)':'Düsseldorf;Mülheim@51.43,6.88'}
    return o
FR0,FR2=h(2982827),h(2809393); HANL=h(2807242); POMS=h(2693977)
MENK=[('Principado de Reuss-Gera (linha mais nova)',_d('Principado de Reuss-Gera (linha mais nova)'))]
CID_=[('Cidade Livre de Hamburgo',HAM),('Cidade Livre de Frankfurt',FRAC)]
def antes(k):
    c=[(PRU_,h(2748626)),('Eleitorado da Saxônia',h(2806956)),*DUC,(WEI,WEIG.difference(h(2806956))),*sch(0),*ANH('Principado'),*LIP,*CONDADOS,
     ('Eleitorado de Hanôver',h(2807027,2896786).union(HANL)),('Principado de Brunsvique-Wolfenbüttel',h(2748631)),('Ducado de Mecklemburgo-Schwerin',h(2856449)),('Ducado de Mecklemburgo-Strelitz',h(2694809)),('Wismar (Suécia)',h(2809442)),('Pomerânia Sueca',POMS),
     ('Ducado de Oldemburgo',h(2807029)),('Jever (Império Russo)',h(2809702)),('Landgraviato de Hesse-Kassel',h(2806989)),('Landgraviato de Hesse-Darmstadt',h(2830885)),('Principados de Nassau',h(2832289)),('Ducado de Berg (Casa da Baviera)',h(2696468)),
     ('Eleitorado de Colônia',h(2806958,2831003)),('Eleitorado de Mogúncia',h(2830667,2831882,2830708,2830705)),('Condado de Bentheim (penhorado a Hanôver)',h(2807457)),
     ('Principado-Bispado de Münster',h(2807030)),('Principado-Bispado de Osnabrück',h(2748665)),('Principado-Bispado de Paderborn',h(2806963)),('Principado-Bispado de Hildesheim',h(2806976)),('Principado-Bispado de Fulda',h(2809680)),('Principado-Bispado de Lübeck',h(2835925)),
     ('Principado-Bispado de Würzburg',h(2830508)),('Principado-Bispado de Bamberg',h(2830379)),('Principado-Bispado de Eichstätt',h(2830374)),('Principado-Bispado de Freising',h(2695963)),('Principado-Bispado de Passau',h(2809505)),('Principado-Bispado de Ratisbona',h(2809511,2809510)),
     ('Principado-Arcebispado de Salzburgo',h(2806820)),('Prebostado de Berchtesgaden',h(2806819)),('Abadia Principesca de Kempten',h(2830571,2830576)),('Abadia de São Brás',h(2830454,2830453)),
     ('Cidade Livre Imperial de Nuremberg',h(2809503)),('Cidade Livre Imperial de Rothenburg',h(2830489)),('Cidade Livre Imperial de Ulm',h(2832689)),('Cidade Livre Imperial de Rottweil',h(2832827)),('Cidade Livre Imperial de Mühlhausen',h(2830659)),
     ('Margraviato de Baden',h(2830880)),(AH,h(2804285)),('Cidade Livre de Bremen',h(2695279)),('Cidade Livre de Lübeck',h(2856452)),*CID_,*HOL,('República Francesa (Consulado)',grossa(FR0))]
    return reparte(NE['DEU'],c,base(0),MEN)
def recesso(y):
    HN='Eleitorado de Hanôver (ocupação francesa)' if y in(1803,1804) else 'Eleitorado de Hanôver'; F_='Império Francês' if y>1803 else 'República Francesa (Consulado)'
    HK='Eleitorado de Hesse' if y>1802 else 'Landgraviato de Hesse-Kassel'; AU=AH if y<1804 else 'Império Austríaco'
    c=[(PRU_,h(2748627)),('Eleitorado da Saxônia',h(2806956)),*DUC,(WEI,WEIG.difference(h(2806956))),*sch(0),*ANH('Principado'),*LIP,*CONDADOS,
     (HN,h(2807026,2961226).union(HANL)),('Principado de Brunsvique-Wolfenbüttel',h(2748631)),('Ducado de Mecklemburgo-Schwerin',h(2856451 if y>1802 else 2856449)),('Ducado de Mecklemburgo-Strelitz',h(2694809)),*([('Wismar (Suécia)',h(2809442))] if y<1803 else []),('Pomerânia Sueca',POMS),
     ('Ducado de Oldemburgo',h(2851708)),('Jever (Império Russo)',h(2809702)),(HK,h(2806987)),('Landgraviato de Hesse-Darmstadt',h(2830885).difference(box(7.5,48.2,8.4,49.05)).union(h(2806958))),('Principados de Nassau',h(2832289,2830462)),('Ducado de Berg (Casa da Baviera)',h(2696468)),
     ('Condado de Bentheim (penhorado a Hanôver)' if y<1804 else 'Condado de Bentheim',h(2807457,2840436)),('Ducado de Arenberg-Meppen',h(2807438).union(h(2831003))),('Ducado de Croÿ',h(2961781)),('Principado de Nassau-Orange-Fulda',h(2830567)),
     ('Principado de Aschaffenburg e Ratisbona (arquichanceler Dalberg)',h(2835311,2835309)),*([('Eleitorado de Salzburgo',h(2809504))] if y>1802 else [('Eleitorado da Baviera',h(2830374)),('Principado-Bispado de Passau',h(2809505)),('Principado-Arcebispado de Salzburgo',h(2806820)),('Prebostado de Berchtesgaden',h(2806819))]),
     *([('Abadia de São Brás',h(2830454,2830453))] if 1 else []),('Cidade Livre Imperial de Nuremberg',h(2809503)),('Margraviato de Baden' if y<1803 else 'Eleitorado de Baden',h(2830880)),(AU,h(2809507)),('Cidade Livre de Bremen',BRE),('Cidade Livre de Lübeck',h(2835927)),*CID_,*HOL,(F_,grossa(FR2))]
    b={ {'Monarquia de Habsburgo':AU}.get(n,n):v for n,v in base(2 if y<1803 else 3).items()}
    return reparte(NE['DEU'],c,b,MEN)
# --- 1806-1809: Confederação do Reno; o Hanôver, a Prússia do oeste, Hesse, Brunsvique, Fulda, Hanau, Bayreuth e as cidades hanseáticas sob ocupação francesa
OCF=' (ocupação francesa)'
BAVK=COMUNS['bav']+';'+AUGB+';Bamberg;Forchheim;Kronach;Lichtenfels;Höchstadt an der Aisch;Pottenstein;Vilseck;Kempten@47.73,10.32;Memmingen;Kaufbeuren;Ottobeuren;Nördlingen;Dinkelsbühl;Rothenburg ob der Tauber;Weißenburg in Bayern;Bad Windsheim;Freising;Garmisch-Partenkirchen;Roggenburg;Nürnberg;Ansbach;Fürth;Gunzenhausen;Schwabach;Feuchtwangen;Günzburg;Burgau;Krumbach;Lindau;Isny Leste@47.65,10.2;Babenhausen@48.15,10.25;Weißenhorn;Eichstätt;Passau;Oettingen in Bayern;Harburg;Ellingen;Scheinfeld;Uffenheim;Immenstadt im Allgäu;Neu-Ulm;Waldkirchen;Hersbruck;Lauf an der Pegnitz'
# Bayreuth e Ansbach (Prússia até 1806) separados pelas cidades
FRK=h(2748627).intersection(box(9.6,48.7,12.6,50.6)); BAYR=zona(pol(FRK),[(*q,f) for f,l in (('b','Bayreuth;Hof;Kulmbach;Wunsiedel;Erlangen;Neustadt an der Aisch@49.58,10.61;Emskirchen;Burgbernheim;Baiersdorf;Pegnitz;Münchberg;Ipsheim'),('a','Ansbach;Uffenheim;Leutershausen;Schwabach;Cadolzburg;Langenzenn;Crailsheim;Gunzenhausen;Feuchtwangen;Wassertrüdingen;Heilsbronn;Roth@49.25,11.09')) for q in pontos_de(l,'DE',NE['DEU'])],minkm2=60,suav=1)['b'].buffer(.01).intersection(FRK)
def confed(y):
    WUX='Ulm;Ravensburg;Tettnang;Leutkirch@47.83,10.02;Wangen im Allgäu;Crailsheim;Langenau;Geislingen an der Steige;Friedrichshafen;Gerabronn;Bopfingen'   # bávaras até a troca de 1810
    p={'Reino da Baviera':BAVK+';'+WUX+';Schweinfurt',
     'Reino de Württemberg':COMUNS['wur'].replace('Hornberg@48.21,8.23;Sankt Georgen im Schwarzwald;','')+';Ellwangen;Schwäbisch Hall;Schwäbisch Gmünd;Heilbronn;Reutlingen;Esslingen;Rottweil;Aalen;Giengen an der Brenz;Weil der Stadt;Zwiefalten;Schöntal@49.33,9.5;Ehingen@48.28,9.73;Munderkingen;Riedlingen;Mengen;Saulgau@48.02,9.5;Bad Waldsee;Rottenburg am Neckar@48.48,8.93;Horb@48.44,8.69;Oberndorf@48.29,8.57;Schramberg;Spaichingen;Biberach@48.1,9.79;Ochsenhausen;Bad Buchau;Bad Wurzach;Weingarten;Öhringen;Künzelsau;Neresheim;Gaildorf;Isny@47.69,10.04;Stockach;Hornberg@48.21,8.23;Neckarsulm;Langenburg;Bad Mergentheim',
     'Grão-Ducado de Baden':'Karlsruhe;Heidelberg;Mannheim;Weinheim;Eppingen;Bretten;Schwetzingen;Neckargemünd;Wiesloch;Ladenburg;Bruchsal;Philippsburg;Meersburg;Markdorf;Überlingen;Pfullendorf;Offenburg;Gengenbach;Lahr@48.34,7.87;Oberkirch;Ettenheim;Kehl;Rastatt;Pforzheim;Waldshut@47.62,8.21;Konstanz;Radolfzell@47.74,8.97;Donaueschingen;Stühlingen;Hüfingen;Titisee-Neustadt;Meßkirch;Wolfach;Engen;Mosbach;Buchen;Walldürn;Tauberbischofsheim;Wertheim;Boxberg@49.48,9.64;Miltenberg;Amorbach@49.64,9.22;Sinsheim;Lörrach;Emmendingen;Salem@47.77,9.29;'+AUSB,
     'Ducado de Nassau':'Wiesbaden;Usingen;Idstein;Diez;Nastätten;Rüdesheim am Rhein;Eltville;Höchst@50.1,8.55;Königstein im Taunus;Limburg@50.38,8.06;Montabaur;Ehrenbreitstein@50.365,7.62;Vallendar;Linz am Rhein;Königswinter Sul@50.63,7.25;Unkel;Kaub;Lahnstein;Altenkirchen@50.69,7.65;Neuwied;Dierdorf;Runkel;Weilburg;Hachenburg;Braunfels;Camberg@50.3,8.27',
     'Grão-Ducado de Würzburg':'Würzburg;Kitzingen;Karlstadt;Bad Kissingen;Münnerstadt;Bad Neustadt@50.32,10.21;Haßfurt;Volkach;Gerolzhofen;Ochsenfurt;Bad Königshofen@50.3,10.47;Dettelbach;Arnstein;Ebern@50.09,10.8;Mellrichstadt',
     'Principado de Salm':'Ahaus;Bocholt;Borken;Vreden;Rhede;Raesfeld'}
    CSX='Reino da Saxônia'; SX=h({1806:2808061,1807:2808060,1808:2808060,1809:2808059}[y]); VDP='Estados do príncipe-primaz Dalberg (Frankfurt, Aschaffenburg e Ratisbona)'
    c=[(CSX,SX),*DUC,(WEI,WEIG.difference(SX)),*sch(6),*ANH('Ducado'),*LIP,('Ducado de Mecklemburgo-Schwerin'+(OCF if y==1806 else ''),h(2856448)),('Ducado de Mecklemburgo-Strelitz',h(2856450)),('Pomerânia Sueca'+(OCF if y>1806 else ''),POMS),
     ('Ducado de Oldemburgo'+(' (ocupação holandesa)' if y==1806 else ''),h(2851709)),('Ducado de Arenberg-Meppen',h(2832643)),('Principado de Isenburg',h(2661274)),(VDP,h(2835310,2835308))]
    if y==1806:
        p['Grão-Ducado de Berg']='Coesfeld;Horstmar;Rheine Sul@52.2,7.35;Steinfurt'
        c+=[('Prússia'+OCF,h(2748627).difference(box(9.6,48.7,12.6,50.6))),('Hanôver'+OCF,h(2807026,2961226).union(HANL)),('Ducado de Brunsvique'+OCF,h(2748631)),('Eleitorado de Hesse'+OCF,h(2806986)),('Grão-Ducado de Berg',h(2835443)),('Jever (Império Russo)',h(2809702)),('Prússia'+OCF,h(2695999))]
    else:
        c+=[(PRU_ if y>1807 else 'Prússia'+OCF,h(2693944)),('Hanôver'+OCF,h(2835470)),('Reino da Vestfália',h(2693695)),('Grão-Ducado de Berg',h(2960342)),('Reino da Holanda',grossa(h(2959056)))]
    c+=[('Grão-Ducado de Hesse',h(2830562)),('Bayreuth'+OCF,BAYR),('Fulda'+OCF,h(2830567).intersection(box(9.2,50.1,10.4,50.95))),('Hanau'+OCF,h(2830564)),
     (VDP,FRAC),('Hamburgo'+OCF,HAM),('Bremen'+OCF,BRE),('Lübeck'+OCF,h(2835927)),*HOL,('Império Francês',grossa(h({1806:2696591,1807:2913631,1808:2696590,1809:2696589}[y]),.012)),('Erfurt'+OCF if y==1806 else 'Erfurt (domínio direto de Napoleão)',h(2810163)),('Baixo Katzenelnbogen (administração francesa)',h(2809682))]
    return reparte(NE['DEU'],c,p,None,viz=VIZ)
# --- 1810-1812: as trocas de 1810 e a anexação do noroeste à França (senátus-consulto de 13/12/1810)
SUL10=[('Reino da Baviera',h(2835381)),('Reino de Württemberg',ohm('Württemberg',1810,'DEU')),('Grão-Ducado de Baden',ohm('Baden',1810,'DEU'))]
P10={'Ducado de Nassau':'Wiesbaden;Usingen;Idstein;Diez;Nastätten;Rüdesheim am Rhein;Eltville;Höchst@50.1,8.55;Königstein im Taunus;Limburg@50.38,8.06;Montabaur;Ehrenbreitstein@50.365,7.62;Vallendar;Linz am Rhein;Königswinter Sul@50.63,7.25;Unkel;Kaub;Lahnstein;Altenkirchen@50.69,7.65;Neuwied;Dierdorf;Runkel;Weilburg;Hachenburg;Braunfels;Camberg@50.3,8.27',
     'Grão-Ducado de Würzburg':'Würzburg;Kitzingen;Karlstadt;Bad Kissingen;Münnerstadt;Bad Neustadt@50.32,10.21;Haßfurt;Volkach;Gerolzhofen;Ochsenfurt;Bad Königshofen@50.3,10.47;Dettelbach;Arnstein;Ebern@50.09,10.8;Mellrichstadt;Schweinfurt'}
def comum(sx): return [*DUC,(WEI,WEIG.difference(sx)),*sch(9),*ANH('Ducado'),*LIP,('Ducado de Mecklemburgo-Schwerin',h(2856448)),('Ducado de Mecklemburgo-Strelitz',h(2856450)),('Principado de Isenburg',h(2661274)),('Grão-Ducado de Hesse',h(2830562))]
def auge(y):
    SX=h(2808059); GF='Grão-Ducado de Frankfurt'; FL=h(2830567).intersection(box(9.2,50.1,10.4,50.95))
    c=[('Reino da Saxônia',SX),*comum(SX),*SUL10,('Pomerânia Sueca'+(OCF if y==1812 else ''),POMS),(PRU_,h(2693944)),('Reino da Vestfália',h(2750711)),('Grão-Ducado de Berg',h(2835455)),
     (GF,h(2835310,2830564).union(FL).union(FRAC)),*HOL,('Império Francês',grossa(h(2914131))),('Erfurt (domínio direto de Napoleão)',h(2810163)),('Baixo Katzenelnbogen (administração francesa)',h(2809682))]
    return reparte(NE['DEU'],c,P10,None,viz=VIZ)
# --- 1813-1814: queda do domínio francês; governos restaurados e administrações provisórias dos aliados
def fim(y):
    SX=h(2808059); FL=h(2830567).intersection(box(9.2,50.1,10.4,50.95)); GB='Berg (governo-geral aliado)'; GFR='Frankfurt (governo-geral aliado)'; GMP='Vestfália (governo militar prussiano)'
    P05=h(2748627).difference(box(9.6,48.7,12.6,50.6)); HE=h(2806986,2830564); ORA='Orange-Nassau (restaurado)'
    SXN='Saxônia (administração russa)' if y==1813 else 'Saxônia (administração prussiana)'
    c=[(GMP,h(2914131).intersection(box(6.0,51.4,8.6,53.3))),(SXN,SX),*comum(SX),*SUL10,('Pomerânia Sueca',POMS),(GB,h(2835455)),(GMP,h(2807457,2840436)),(PRU_,P05.union(h(2695999))),(PRU_,h(2693944)),
     ('Eleitorado de Hanôver (restaurado)' if y==1813 else 'Reino de Hanôver',h(2835470).union(h(2809746))),('Ducado de Brunsvique',h(2748631)),('Ducado de Oldemburgo (restaurado)',h(2851709)),('Eleitorado de Hesse',HE),(ORA,h(2835455).difference(h(2696468,2806961,2809747,2830463,2830563).buffer(.01)).intersection(box(7.6,50.3,8.7,51.1))),
     ('Cidade Livre de Bremen',BRE),('Cidade Livre de Lübeck',LUB),*([('Hamburgo (guarnição francesa)',HAM),('Magdeburgo (guarnição francesa)',Point(11.63,52.13).buffer(.07)),('Erfurt (domínio direto de Napoleão)',h(2810163))] if y==1813 else [('Cidade Livre de Hamburgo',HAM),(PRU_,h(2810163))]),*HOL]
    p=dict(P10)
    if y==1814:   # 3/jun/1814: Würzburg e Aschaffenburg à Baviera
        p['Reino da Baviera']=p.pop('Grão-Ducado de Würzburg'); c+=[('Reino da Baviera',h(2835310)),(GFR,FL.union(FRAC))]
        LB=NE['DEU'].intersection(h(2809393)); c+=[('Baixo e Médio Reno (administração prussiana)',LB),('Palatinado e Hesse renano (administração austro-bávara)',LB.intersection(faixa((6.0,48.9),(6.3,49.75),(6.75,49.95),(7.2,50.12),(7.6,50.36),(8.6,50.1),(8.8,48.8))))]
        fr=h(2913635); c+=[('Reino da França (Restauração)',fr)]
    else: c+=[(GFR,h(2835310).union(FL).union(FRAC)),('Império Francês',h(2809393).union(Point(6.62,51.66).buffer(.05)).union(Point(8.27,50.0).buffer(.03)))]
    return reparte(NE['DEU'],c,p,None,viz=VIZ)
_AL={(1800,1801):lambda y:antes(0),(1802,):recesso,(1803,):recesso,(1804,):recesso,(1805,):recesso,(1806,):confed,(1807,):confed,(1808,):confed,(1809,):confed,(1810,1811):auge,(1812,):auge,(1813,):fim,(1814,):fim}
def _al1(k): return _AL[k](k[0])
def alemanha():
    from multiprocessing import get_context
    with get_context('fork').Pool(4) as P_: r=P_.map(_al1,list(_AL),chunksize=1)
    for ks,l in zip(_AL,r):
        for y in ks: D[y]['DEU']=l
