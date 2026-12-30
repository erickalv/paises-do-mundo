# Alemanha, 1763-1788: as formas do OpenHistoricalMap (Estados do Sacro Império um a um)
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

# --- margem esquerda do Reno até 1797 (formas do OpenHistoricalMap) e, no resto, as cidades de cada Estado
ESQ=dict([('Eleitorado de Tréveris','Trier@49.76,6.64;Koblenz Oeste@50.355,7.57;Wittlich@49.99,6.89;Mayen@50.33,7.22;Cochem@50.15,7.17;Bernkastel@49.92,7.07;Saarburg@49.61,6.55;Prüm@50.21,6.42;Daun@50.2,6.83;Zell@50.03,7.18;Merzig@49.44,6.64;Boppard@50.23,7.59;Schweich@49.82,6.75;Sankt Wendel@49.47,7.17;Hillesheim@50.29,6.67;Oberwesel@50.11,7.73;Hermeskeil@49.66,6.94;Münstermaifeld@50.25,7.36;Welschbillig@49.86,6.57;Kyllburg@50.04,6.59;Montabaur;Limburg@50.38,8.06;Ehrenbreitstein@50.365,7.62;Vallendar;Wellmich@50.17,7.69;Camberg@50.3,8.27;Oberbrechen@50.36,8.19'),
 ('Eleitorado da Baviera',COMUNS['bav']+';'+PALA+';Kaiserslautern@49.44,7.77;Neustadt an der Weinstraße@49.35,8.14;Frankenthal@49.53,8.35;Alzey@49.75,8.12;Bad Kreuznach@49.84,7.86;Oppenheim@49.86,8.36;Simmern@49.98,7.52;Oggersheim@49.49,8.38;Germersheim@49.22,8.37;Lauterecken@49.65,7.59;Bacharach@50.06,7.77;Wolfstein@49.58,7.6;Otterberg@49.5,7.77;Ingelheim@49.97,8.06;Kaisersesch Sul@50.02,7.4'),
 (JUL,'Jülich@50.92,6.36;Düren@50.8,6.48;Euskirchen@50.66,6.79;Heinsberg@51.06,6.1;Mönchengladbach@51.19,6.44;Geilenkirchen@50.96,6.12;Sinzig@50.55,7.25;Bad Münstereifel@50.55,6.76;Grevenbroich@51.09,6.59;Bergheim@50.96,6.64;Dülken@51.25,6.33;Monschau@50.55,6.24;Eschweiler@50.82,6.26;Remagen@50.58,7.23;Kaster@51.0,6.48;Wassenberg@51.1,6.16;Nideggen@50.69,6.48;Brüggen@51.24,6.18;Nörvenich@50.8,6.65;Kerpen Oeste@50.87,6.62'),
 ('Principados de Nassau','Saarbrücken@49.23,7.0;Ottweiler@49.4,7.16;Völklingen@49.25,6.86;Neunkirchen@49.35,7.18;Sankt Ingbert Oeste@49.29,7.05;Heusweiler@49.34,6.93'),
 (MEN,MENS+';Essen@51.45,7.01;Lippstadt;Ratzeburg Ilha@53.7,10.77;Gimborn@51.05,7.47;Neuwied;Dierdorf;Runkel;Blankenheim@50.44,6.65;Gerolstein@50.22,6.66;Kronenburg@50.36,6.48;Manderscheid@50.09,6.81;Virneburg@50.34,7.08;Rheinböllen Sul@49.9,7.6;Dagstuhl@49.53,6.87')])
PALT='Eleitorado do Palatinado'; JULP,BERP='Ducado de Jülich (Palatinado)','Ducado de Berg (Palatinado)'; BAB,BAD_='Margraviato de Baden-Baden','Margraviato de Baden-Durlach'
# Palatinado-Neuburg e Sulzbach: do eleitor palatino até a herança da Baviera (30/dez/1777)
PFN='Neuburg an der Donau;Lauingen;Höchstädt an der Donau;Sulzbach-Rosenberg;Burglengenfeld;Hilpoltstein;Monheim@48.84,10.86;Weiden@49.68,12.16;Vohenstrauß;Schwandorf@49.33,12.11;Parsberg;Regenstauf@49.12,12.13;Beratzhausen@49.09,11.81;Allersberg@49.25,11.24;Eschenbach@49.75,11.83'
GOT='Kiel@54.32,10.13;Neumünster@54.07,9.99;Bordesholm@54.17,10.03;Oldenburg in Holstein@54.29,10.88;Neustadt in Holstein Oeste@54.11,10.7;Heide@54.2,9.1;Lunden@54.33,9.02;Trittau@53.61,10.4;Reinbek@53.52,10.25;Cismar@54.19,10.98'
REAL='Rendsburg@54.3,9.66;Segeberg@53.94,10.31;Itzehoe@53.92,9.52;Glückstadt@53.79,9.42;Meldorf@54.09,9.07;Plön@54.16,10.42;Pinneberg@53.66,9.79;Altona@53.55,9.94;Heiligenhafen@54.37,10.98;Lütjenburg@54.29,10.59;Oldesloe@53.81,10.37;Preetz@54.24,10.28;Kellinghusen@53.95,9.72;Bramstedt@53.92,9.88;Ratzeburg Oeste@53.7,10.6;Wilster@53.92,9.37;Brunsbüttel@53.9,9.14;Elmshorn@53.75,9.65'
def reich(y):
    """y: ano em 31/dez, 1763-1788, com os Estados da margem esquerda do Reno"""
    pal=y<1777; pr=2748498 if y<1772 else 2748497; FK=ohm('Kingdom of France',y,'DEU').buffer(.002)
    c=[*([('Eleitorado da Baviera',h(2830593))] if pal else []),(PRU_,h(pr)),('Eleitorado da Saxônia',h(2806956)),*DUC,(WEI,WEIG.difference(h(2806956))),*sch(0),
     ('Principado de Anhalt-Bernburg',h(2809685)),('Principado de Anhalt-Dessau',h(2809698)),('Principado de Anhalt-Köthen',h(2809686)),('Principado de Anhalt-Zerbst',h(2809683)),*LIP,*CONDADOS,
     ('Eleitorado de Hanôver',h(2807027,2896786).union(HANL)),('Principado de Brunsvique-Wolfenbüttel',h(2748631)),('Ducado de Mecklemburgo-Schwerin',h(2856449)),('Ducado de Mecklemburgo-Strelitz',h(2694809)),('Wismar (Suécia)',h(2809442)),('Pomerânia Sueca',POMS),
     ('Ducado de Oldemburgo' if y>1772 else 'Condados de Oldemburgo e Delmenhorst (Dinamarca)',h(2807029)),('Landgraviato de Hesse-Kassel',h(2806988,2830970)),('Landgraviato de Hesse-Darmstadt',h(2830709)),('Principados de Nassau',h(2832290 if y>1782 else 2830775)),('Principados de Nassau',h(2832289)),(BERP if pal else 'Ducado de Berg (Casa da Baviera)',h(2696468)),
     ('Eleitorado de Colônia',h(2831106,2806958,2831003)),('Eleitorado de Mogúncia',h(2830667,2831882,2830708,2830705,2830738)),('Condado de Bentheim (penhorado a Hanôver)',h(2807457)),
     ('Principado-Bispado de Münster',h(2807030)),('Principado-Bispado de Osnabrück',h(2748665)),('Principado-Bispado de Paderborn',h(2806963)),('Principado-Bispado de Hildesheim',h(2806976)),('Principado-Bispado de Fulda',h(2809680)),('Principado-Bispado de Lübeck',h(2835925)),
     ('Principado-Bispado de Würzburg',h(2830508)),('Principado-Bispado de Bamberg',h(2830379)),('Principado-Bispado de Eichstätt',h(2830374)),('Principado-Bispado de Freising',h(2695963)),('Principado-Bispado de Passau',h(2809505)),('Principado-Bispado de Ratisbona',h(2809511,2809510)),
     ('Principado-Arcebispado de Salzburgo',h(2806820)),('Prebostado de Berchtesgaden',h(2806819)),('Abadia Principesca de Kempten',h(2830571,2830576)),('Abadia de São Brás',h(2830454,2830453)),
     ('Cidade Livre Imperial de Nuremberg',h(2809503)),('Cidade Livre Imperial de Rothenburg',h(2830489)),('Cidade Livre Imperial de Ulm',h(2832689)),('Cidade Livre Imperial de Rottweil',h(2832827)),('Cidade Livre Imperial de Mühlhausen',h(2830659)),
     *([(BAB,h(2834739)),(BAD_,h(2834738))] if y<1771 else [('Margraviato de Baden',h(2683539))]),(AH,h(2804285)),('Cidade Livre de Bremen',h(2695279)),('Cidade Livre de Lübeck',h(2856452)),*CID_,*HOL,
     ('Margraviato de Brandemburgo-Ansbach',h(2830464)),('Margraviato de Brandemburgo-Bayreuth',h(2830378))]
    if y<1773: c.append(('Ducado de Holstein-Gottorp',GOTT))
    b=dict(base(0)); E=dict(ESQ)
    for n,l in E.items(): b[n]=(b.get(n,'')+';'+l).strip(';') if n in(JUL,'Principados de Nassau') else l
    if pal:
        b[JULP]=b.pop(JUL); b[BERP]=b.pop('Ducado de Berg (Casa da Baviera)'); fora_={x.split('@')[0].strip() for x in PFN.split(';')}
        b['Eleitorado da Baviera']=';'.join(x for x in COMUNS['bav'].split(';') if x.split('@')[0] not in fora_); b[PALT]=PFN+';'+E['Eleitorado da Baviera'][len(COMUNS['bav'])+1:]
    c+=[('Ducado do Palatinado-Zweibrücken',h(2833523 if y>1786 else 2833826)),('Principado de Leiningen',h(2830777)),(MEN,h(2832841,2832842,2833825,2748538)),(AH,h(2830881,2748501 if y>1768 else 2815497,2810096,2830916)),('Abadia Principesca de Stavelot-Malmedy',h(2810078)),
        ('Principado-Bispado de Espira',h(2832737)),('Principado-Bispado de Worms',h(2830736)),('Cidade Livre Imperial de Aachen',h(2852002)),('Cidade Livre Imperial de Colônia',Point(6.95,50.94).buffer(.03)),(RFE,FK)]
    return reparte(NE['DEU'],c,b,MEN)
_ho=_d('Ducado de Holstein (Dinamarca)'); _lp=lambda t,f:[(float(x.split('@')[1].split(',')[0]),float(x.split('@')[1].split(',')[1]),f) for x in t.split(';')]
GOTT=pol(zona(pol(_ho),_lp(GOT,'g')+_lp(REAL,'r'),P=.015,minkm2=60)['g'].intersection(_ho))
def _al1(y): return reich(y)
def alemanha():
    from multiprocessing import get_context
    reps=[1763,1766,1769,1771,1772,1773,1777,1781,1783,1787]
    with get_context('fork').Pool(4) as P_: r=dict(zip(reps,P_.map(_al1,reps,chunksize=1)))
    for y in ANOS:
        k=max(v for v in reps if v<=y); D[y]['DEU']=[list(x) for x in r[k]]
