"""Prova do bloco 1500-1524: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades52.py [b52-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b52-formas.json')); S=[s for s in S if s['y0']<=1885]
for s in S: s['b']=[(min(q[0] for q in p[0])-20,min(q[1] for q in p[0])-20,max(q[0] for q in p[0])+20,max(q[1] for q in p[0])+20) for p in s['p']]
import pickle; E=pickle.load(open('bloco.pkl','rb'))[1]; V={}
def nome(s,y): return next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b)
def quem(lo,la,y):
    r=p_=None; x,z=lo*100,la*100
    for s in S:
        if s['y0']<=y<=s['y1'] and any(b[0]<x<b[2] and b[1]<z<b[3] for b in s['b']):
            d=min(shape({'type':'Polygon','coordinates':p}).buffer(0).distance(Point(x,z)) for p in s['p'])
            if d==0: r=nome(s,y)
            elif d<1.5: p_=nome(s,y)
    r=r or p_   # a forma que contém o ponto; na falta dela, uma a menos de 1,5 km (porto na linha da costa)
    if r: return r
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
# cidade lon lat | ano: começo do nome esperado (várias possibilidades com /)
T='''Smolensk 32.05 54.78|1500 Grão-Ducado da Lit;1513 Grão-Ducado da Lit;1514 Grão-Principado de Mos
Pskov 28.33 57.82|1500 República de Psk;1509 República de Psk;1510 Grão-Principado de Mos
Riazã 39.72 54.62|1500 Grão-Principado de Ria;1520 Grão-Principado de Ria;1521 Grão-Principado de Mos
Moscou 37.62 55.75|1500 Grão-Principado de Mos;1524 Grão-Principado de Mos
Königsberg 20.51 54.71|1500 Estado da Ordem;1524 Estado da Ordem
Belgrado 20.46 44.82|1500 Reino da Hun;1520 Reino da Hun;1521 Império Otomano
Knin 16.2 44.04|1521 Reino da Hun;1522 Império Otomano
Buda 19.04 47.5|1500 Reino da Hun;1524 Reino da Hun
Praga 14.42 50.09|1500 Reino da Boê;1524 Reino da Boê
Varsóvia 21.01 52.23|1500 Ducado da Mas;1524 Ducado da Mas
Rodes 28.22 36.43|1500 Rodes;1521 Rodes;1522 Império Otomano
Durazzo 19.46 41.33|1500 República de Ven;1501 Império Otomano
Milão 9.19 45.46|1500 Ducado de Milão (sob;1511 Ducado de Milão (sob;1512 Ducado de Milão (Sfo;1515 Ducado de Milão (sob;1521 Ducado de Milão (Sfo;1524 Ducado de Milão (sob
Cremona 10.02 45.13|1500 República de Ven;1508 República de Ven;1509 Ducado de Milão;1512 Ducado de Milão (Sfo;1524 Ducado de Milão (Sfo
Parma 10.33 44.8|1500 Ducado de Milão;1512 Estados Papais;1515 Ducado de Milão;1521 Estados Papais
Bréscia 10.22 45.54|1508 República de Ven;1509 Bérgamo;1512 Bréscia;1515 Bréscia;1516 República de Ven
Bérgamo 9.67 45.7|1508 República de Ven;1510 Bérgamo;1512 República de Ven;1514 República de Ven
Verona 10.99 45.44|1508 República de Ven;1509 Verona;1516 Verona;1517 República de Ven
Pádua 11.88 45.41|1500 República de Ven;1509 República de Ven;1524 República de Ven
Gênova 8.93 44.41|1500 Gênova;1512 República de Gên;1516 Gênova;1522 República de Gên
Pisa 10.4 43.72|1500 República de Pis;1508 República de Pis;1509 República de Flo
Forlì 12.04 44.22|1500 Ducado da Rom;1502 Ducado da Rom;1503 Estados Papais
Faenza 11.88 44.29|1500 Faenza;1501 Ducado da Rom;1503 República de Ven;1509 Estados Papais
Rimini 12.57 44.06|1500 Ducado da Rom;1505 República de Ven;1510 Estados Papais
Ravena 12.2 44.42|1500 República de Ven;1508 República de Ven;1509 Estados Papais
Bolonha 11.34 44.49|1500 Bolonha;1505 Bolonha;1506 Estados Papais;1511 Bolonha;1512 Estados Papais
Urbino 12.64 43.73|1501 Ducado de Urb;1502 Ducado da Rom;1503 Ducado de Urb;1516 Urbino;1521 Ducado de Urb
Módena 10.93 44.65|1500 Ducado de;1509 Ducado de;1510 Estados Papais;1524 Estados Papais
Nápoles 14.25 40.85|1500 Reino de Náp;1501 Reino de Náp;1503 Espanha;1524 Espanha
Brindisi 17.94 40.63|1500 República de Ven;1508 República de Ven;1509 Espanha
Pamplona -1.64 42.81|1500 Reino de Nav;1511 Reino de Nav;1512 Espanha
Fuenterrabía -1.81 43.34|1520 Espanha;1521 Fuenter;1523 Fuenter;1524 Espanha
Tournai 3.39 50.61|1500 Reino da França;1513 Tournai;1518 Tournai;1519 Reino da França;1521 Países Baixos dos
Leeuwarden 5.8 53.2|1500 Frísia (gov;1514 Frísia (gov;1516 Frísia (dis;1523 Países Baixos dos
Groninga 6.57 53.22|1500 Groninga e;1510 Groninga (Ed;1514 Ducado de Gue
Utrecht 5.12 52.09|1500 Principado-Bispado de Utr;1524 Principado-Bispado de Utr
Basileia 7.59 47.55|1500 Cidade Livre;1501 Antiga Conf
Lugano 8.95 46.01|1500 Ducado de Milão;1512 Antiga Conf
Stuttgart 9.18 48.78|1500 Ducado de Wür;1519 Württemberg;1520 Ducado de Württemberg (gov
Landshut 12.15 48.54|1500 Ducado da Baviera-Lan;1504 Ducado da Baviera-Lan;1505 Ducado da Baviera
Munique 11.58 48.14|1500 Ducado da Baviera-Mun;1505 Ducado da Baviera
Kufstein 12.17 47.58|1500 Ducado da Baviera-Lan;1504 Terras dos Hab
Cleves 6.14 51.79|1500 Ducado de Cle;1520 Ducado de Cle;1521 Ducados de Jül
Düsseldorf 6.78 51.23|1500 Ducados de Jülich e;1521 Ducados de Jül
Estocolmo 18.06 59.33|1500 Suécia (União de Kalmar, sob João;1510 Suécia (União;1520 Suécia (União de Kalmar, sob Cris;1522 Praças de Cris;1523 Suécia
Uppsala 17.64 59.86|1521 Suécia (dis;1523 Suécia
Marrakech -7.99 31.63|1500 Emirado de Mar;1524 Emirado de Mar
Fez -5.0 34.03|1500 Reino Oat;1524 Reino Oat
Taroudant -8.88 30.47|1509 Chefias do Sus;1510 Sultanato Saad;1524 Sultanato Saad
Safim -9.24 32.3|1507 Emirado de Mar;1508 Safim;1524 Safim
Azamor -8.34 33.29|1513 Safim;1524 Safim
Orã -0.64 35.7|1500 Reino Zia;1508 Reino Zia;1509 Orã;1524 Orã
Bugia 5.07 36.75|1500 Reino Haf;1509 Reino Haf;1510 Bugia;1524 Bugia
Trípoli 13.18 32.88|1509 Reino Haf;1510 Trípoli;1524 Trípoli
Argel 3.02 36.72|1500 Argel (Tha;1516 Argel (Ar;1519 Argel (Ar;1520 Reino de Cuco;1524 Reino de Cuco
Tlemcen -1.31 34.88|1500 Reino Zia;1524 Reino Zia
Constantina 6.61 36.36|1500 Reino Haf;1521 Reino Haf
Túnis 10.1 36.78|1500 Reino Haf;1524 Reino Haf
Cairo 31.24 30.04|1500 Sultanato Mam;1516 Sultanato Mam;1517 Egito/Império Otomano
Damasco 36.3 33.51|1500 Sultanato Mam;1515 Sultanato Mam;1516 Império Otomano
Jerusalém 35.23 31.78|1515 Sultanato Mam;1516 Império Otomano
Meca 39.83 21.42|1500 Xerifado de Meca (vas;1517 Xerifado de Meca (Imp
Alepo 37.16 36.2|1515 Sultanato Mam;1516 Império Otomano
Maraş 36.93 37.58|1500 Beilhique de Dul;1521 Beilhique de Dul;1522 Império Otomano
Adana 35.32 37.0|1500 Beilhique de Ram;1516 Império Otomano
Diyarbakır 40.24 37.91|1500 Confederação Aq;1507 Pérsia;1514 Pérsia;1515 Império Otomano
Erzincan 39.49 39.75|1502 Confederação Aq;1503 Pérsia;1514 Império Otomano
Van 43.38 38.5|1500 Confederação Aq;1510 Pérsia;1524 Pérsia
Tabriz 46.29 38.08|1500 Confederação Aq;1501 Pérsia;1524 Pérsia
Isfahan 51.67 32.65|1500 Confederação Aq;1502 Confederação Aq;1503 Pérsia
Yazd 54.36 31.9|1503 Confederação Aq;1504 Pérsia
Sari 53.06 36.57|1500 Principados do Cás;1504 Pérsia
Mashhad 59.6 36.3|1500 Sultanato Tim;1507 Coração;1510 Pérsia
Bagdá 44.37 33.31|1500 Confederação Aq;1507 Confederação Aq;1508 Pérsia;1524 Pérsia
Mossul 43.13 36.34|1507 Confederação Aq;1508 Pérsia;1517 Império Otomano
Erevan 44.51 40.18|1500 Confederação Aq;1501 Pérsia
Herat 62.2 34.35|1500 Sultanato Tim;1507 Coração;1510 Pérsia
Cabul 69.17 34.53|1500 Cabul;1502 Cabul e Kan;1504 Cabul (Bab;1524 Cabul (Bab
Kandahar 65.71 31.61|1500 Cabul e Kan;1521 Cabul e Kan;1522 Cabul (Bab
Balkh 66.9 36.76|1500 Sultanato Tim;1506 Canato de Buk;1510 Pérsia;1511 Transoxiana;1513 Canato de Buk
Samarkand 66.96 39.65|1500 Samarcanda;1501 Canato de Buk;1511 Transoxiana;1512 Canato de Buk
Bukhara 64.42 39.77|1500 Xaibânidas;1501 Canato de Buk;1524 Canato de Buk
Tasquente 69.28 41.31|1500 Tasquente;1503 Canato de Buk
Andijan 72.34 40.78|1500 Fergana;1504 Canato de Buk
Kashgar 75.99 39.47|1500 Kashgar;1513 Kashgar;1514 Canato de Yar
Turfan 89.18 42.95|1500 Mogulistão;1514 Canato de Yar
Hami 93.51 42.83|1500 Hami;1512 Hami;1513 Mogulistão
Astracã 48.03 46.35|1500 Grande Horda;1502 Canato de Astr
Délhi 77.21 28.61|1500 Sultanato de Dél;1524 Sultanato de Dél
Gwalior 78.18 26.22|1500 Reino de Gwa;1517 Reino de Gwa;1518 Sultanato de Dél
Chanderi 78.14 24.71|1500 Sultanato de Mal
Mandu 75.4 22.36|1500 Sultanato de Mal;1524 Sultanato de Mal
Thatta 67.92 24.75|1500 Sind (dinastia Sam;1521 Sind (dinastia Arg
Goa 73.9 15.49|1500 Sultanato de Bij;1509 Sultanato de Bij;1510 Goa;1524 Goa
Golconda 78.4 17.38|1500 Sultanato Bah;1518 Sultanato de Gol
Raichur 77.35 16.2|1519 Sultanato de Bij;1520 Império de Vij
Patna 85.14 25.59|1500 Sultanato de Dél;1522 Sultanato de Dél;1523 Bihar
Sadiya 95.67 27.83|1500 Reino Chu;1522 Reino Chu;1523 Reino Ahom
Guwahati 91.74 26.14|1500 Chefias Baro;1515 Reino Koch
Kandy 80.63 7.29|1500 Reino de Kan;1524 Reino de Kan
Kalutara 79.96 6.58|1500 Reino de Kotte;1520 Reino de Kotte
Ratnapura 80.4 6.68|1500 Reino de Kotte;1521 Reino de Sit
Toungoo 96.43 18.94|1500 Reino de Ava;1509 Reino de Ava;1510 Reino de Toun
Pegu 96.48 17.34|1500 Reino de Han;1524 Reino de Han
Malaca 102.25 2.2|1500 Sultanato de Mal;1510 Sultanato de Mal;1511 Malaca
Johor Bahru 103.74 1.5|1500 Sultanato de Mal;1511 Sultanato de Malaca (cor;1524 Sultanato de Malaca (cor
Pasai 97.15 5.1|1500 Reinos do nor;1523 Reinos do nor;1524 Sultanato de Ace
Hanói 105.85 21.03|1500 Đại Việt (dinastia Lê);1524 Đại Việt (dinastia Lê)
Muscat 58.55 23.55|1500 Reino de Orm;1514 Reino de Orm
Manama 50.55 26.15|1500 Bahrein (Sul;1520 Bahrein (Sul;1521 Bahrein (Rei
Áden 45.03 12.79|1500 Sultanato Taí;1516 Sultanato Taí;1517 Taíridas
Saná 44.2 15.35|1500 Imamato;1504 Sultanato Taí;1516 Sultanato Taí;1518 Imamato
Socotorá 54.0 12.5|1507 Socotorá;1510 Socotorá
Soba 32.68 15.52|1500 Reino de Aló;1503 Reino de Aló;1504 Sultanato Fun
Suaquém 37.33 19.1|1516 Sultanato Mam;1517 Império Otomano
Quíloa 39.05 -8.98|1504 Sultanato de Kil;1505 Quíloa;1511 Quíloa;1512 Sultanato de Kil
Tenochtitlan -99.13 19.43|1500 Império Ast;1520 Império Ast;1521 Nova Espanha
Tlaxcala -98.17 19.32|1500 Tlaxcala;1520 Tlaxcala;1521 Nova Espanha
Tzintzuntzan -101.58 19.63|1500 Reino Pur;1524 Reino Pur
Mérida (T'hó) -89.62 20.97|1500 Chakán;1524 Chakán
Chichén -88.57 20.68|1500 Cupul;1524 Cupul
Chetumal -88.3 18.5|1500 Chetumal;1524 Chetumal
Cusco -71.98 -13.53|1500 Império Inca;1524 Império Inca
Quito -78.51 -0.22|1500 Império Inca;1524 Império Inca
Lima -77.03 -12.05|1500 Império Inca;1524 Império Inca
Camerino 13.07 43.14|1500 Senhorio de Camerino;1512 Senhorio de Camerino;1524 Ducado de Cam
Baçorá 47.78 30.51|1500 Emirado de Baç;1512 Pérsia;1524 Emirado de Baç
Raigama 80.1 6.7|1500 Reino de Kotte;1512 Reino de Kotte;1524 Reino de Rai
Marraquexe -7.99 31.63|1500 Emirado de Marraquexe (Hintata);1512 Emirado de Marraquexe (Hintata);1524 Emirado de Marraquexe (Hintata)
Zabid 43.32 14.2|1500 Sultanato Taírida do Iêmen;1512 Sultanato Taírida do Iêmen;1524 Mamelucos
Cidade_do_México -99.13 19.43|1500 Império Asteca;1512 Império Asteca;1524 Nova Espanha
Guatemala -90.73 14.56|1500 América Central (estados maias e outros ;1512 América Central (estados maias e outros ;1524 Governações
Santa_Marta -74.2 11.23|1500 Kogui/Kaggabba;1512 Kogui/Kaggabba;1524 Kogui/Kaggabba
Panamá -79.52 8.98|1500 Povos indígenas;1512 Castela do Ouro;1524 Castela do Ouro
Taungu 96.43 18.94|1500 Reino de Ava;1512 Reino de Toungoo;1524 Reino de Toungoo
Agadir -9.55 30.42|1500 Chefias do Sus;1512 Safim, Azamor e Santa Cruz do Cabo de Gu;1524 Safim, Azamor e Santa Cruz do Cabo de Gu
Sana 44.21 15.35|1500 Imamato zaidita do Iêmen;1512 Sultanato Taírida do Iêmen;1524 Imamato zaidita do Iêmen
Providência -81.37 13.35|1500 Muíscas e outros povos indígenas;1512 Muíscas e outros povos indígenas;1524 Muíscas e outros povos indígenas
Aden 45.03 12.79|1500 Sultanato Taírida do Iêmen;1512 Sultanato Taírida do Iêmen;1524 Taíridas de Áden
Moca 43.25 13.32|1500 Sultanato Taírida do Iêmen;1512 Sultanato Taírida do Iêmen;1524 Mamelucos de Zabid
Kharkiv 36.23 49.99|1500 Campos Selvagens (estepe);1512 Campos Selvagens (estepe);1524 Campos Selvagens (estepe)
Mortara 8.74 45.25|1500 Ducado de Milão (sob a França);1512 Ducado de Milão (Sforza);1524 Ducado de Milão (sob a França)
Alessandria 8.61 44.91|1500 Ducado de Milão (sob a França);1512 Ducado de Milão (Sforza);1524 Ducado de Milão (Sforza)
Novara 8.62 45.45|1500 Ducado de Milão (sob a França);1512 Ducado de Milão (Sforza);1524 Ducado de Milão (sob a França)
Vigevano 8.86 45.32|1500 Ducado de Milão (sob a França);1512 Ducado de Milão (Sforza);1524 Ducado de Milão (sob a França)
Siak 102.05 0.8|1500 Sultanato de Malaca;1512 Sultanato de Malaca (corte exilada em Bi;1524 Sultanato de Malaca (corte exilada em Bi
Orenburg 55.1 51.77|1500 Grande Horda Nogai;1512 Grande Horda Nogai;1524 Grande Horda Nogai
Kirkuk 44.39 35.47|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Kuala_Selangor 101.28 3.33|1500 Sultanato de Malaca;1512 Sultanato de Malaca (corte exilada em Bi;1524 Sultanato de Malaca (corte exilada em Bi
Roatán -86.53 16.33|1500 América Central (estados maias e outros ;1512 América Central (estados maias e outros ;1524 Governações da Guatemala, Honduras e Nic
Bejaia 5.07 36.75|1500 Reino Haféssida de Túnis;1512 Bugia;1524 Bugia
Galle 80.22 6.06|1500 Reino de Kotte;1512 Reino de Kotte;1524 Reino de Kotte (aliado dos portugueses)
Hyderabad-Sind 68.37 25.39|1500 Sind (dinastia Samma);1512 Sind (dinastia Samma);1524 Sind (dinastia Arghun)
Tashkent 69.25 41.3|1500 Tasquente (cã Mahmud, mogóis);1512 Canato de Bukhara;1524 Canato de Bukhara
Erivã 44.51 40.18|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Kapan 46.41 39.2|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Cooch_Behar 89.45 26.32|1500 Chefias Baro-Bhuyan (Kamrup);1512 Chefias Baro-Bhuyan (Kamrup);1524 Reino Koch (Kamata)
Tóquio 139.69 35.69|1500 Outros domínios do Japão (período Sengok;1512 Outros domínios do Japão (período Sengok;1524 Clã Hōjō (Kantō)
Ardabil 48.29 38.25|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Ormuz 56.46 27.09|1500 Reino de Ormuz;1512 Reino de Ormuz;1524 Ormuz (P
Bidar 77.52 17.91|1500 Sultanato Bahmânida (nominal);1512 Sultanato Bahmânida (nominal);1524 Sultanato de Bidar
Mossuril 40.6 -14.95|1500 Povos bantos;1512 Moçambique;1524 Moçambique
Marraquexe_45 -7.99 31.63|1500 Emirado de Marraquexe (Hintata);1512 Emirado de Marraquexe (Hintata);1524 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1500 Ducado da Baviera-Landshut;1512 Ducado do Palatinado-Neuburgo;1524 Ducado do Palatinado-Neuburgo
Sondrio 9.87 46.17|1500 Ducado de Milão (sob a França);1512 Três Ligas (Grisões);1524 República das Três Ligas (Grisões)
Klaipėda 21.13 55.71|1500 Estado da Ordem Teutônica (vassalo da Po;1512 Estado da Ordem Teutônica (vassalo da Po;1524 Estado da Ordem Teutônica (vassalo da Po
Elista 44.27 46.31|1500 Grande Horda;1512 Grande Horda Nogai;1524 Grande Horda Nogai
Mascate 58.55 23.6|1500 Reino de Ormuz;1512 Reino de Ormuz;1524 Mascate e pra
Hyderabad 78.47 17.38|1500 Sultanato Bahmânida (nominal);1512 Sultanato Bahmânida (nominal);1524 Sultanato de Gol
Kingston_Jamaica -76.8 18.02|1500 Jamaica (taínos);1512 Jamaica (Es;1524 Jamaica (Es
Skradin 15.93 43.82|1500 Reino da Hungria;1512 Reino da Hungria;1524 Império Oto
Neuburg 11.18 48.73|1500 Ducado da Baviera-Landshut;1512 Ducado do Palatinado-Neu;1524 Ducado do Palatinado-Neu
Cochim 76.26 9.95|1500 Reino de Cochim;1512 Praças port;1524 Praças port
Quilon 76.6 8.9|1500 Principados do centro do Kerala (Kayamku;1512 Principados do centro do Kerala (Kayamku;1524 Praças port
Pungo_Andongo 15.58 -9.67|1500 Povos bantos;1512 Povos bantos;1524 Reino do Nd
São_Tomé_de_Meliapor 80.25 13.02|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 São Tomé de Meliapor (Portugal
Nojpetén -89.89 16.93|1500 América Central (estados maias e outros ;1512 América Central (estados maias e outros ;1524 Reino Itzá
Machilipatnam 81.14 16.19|1500 Reino de Orissa (Gajapati);1512 Reino de Orissa (Gajapati);1524 Reino de Orissa (Gajapati)
Hyderabad_Decão 78.47 17.38|1500 Sultanato Bahmânida (nominal);1512 Sultanato Bahmânida (nominal);1524 Sultanato de Gol
Kiel 10.13 54.32|1500 Schleswig e Holstein (parte de Frederico;1512 Schleswig e Holstein (parte de Frederico;1524 Ducado de Hol
Bari 16.87 41.1|1500 Reino de Nápoles (Frederico de Aragão);1512 Espanha;1524 Espanha
Corte 9.15 42.31|1500 Gênova (domínio francês);1512 República de Gên;1524 República de Gên
Rasht 49.58 37.28|1500 Principados do Cáspio (Gilan e Mazandara;1512 Pérsia;1524 Pérsia
Shiraz 52.54 29.6|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Teerã 51.40 35.69|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Kerman 57.08 30.28|1500 Confederação Aq Qoyunlu;1512 Pérsia;1524 Pérsia
Gorgan 54.44 36.84|1500 Sultanato Timúrida de Herat;1512 Pérsia;1524 Pérsia
Ouidah 2.09 6.4|1500 Chefias huedás (Savi);1512 Chefias huedás (Savi);1524 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1500 Sultanato Mameluco;1512 Sultanato Mameluco;1524 Império Oto
Acre 35.08 32.93|1500 Sultanato Mameluco;1512 Sultanato Mameluco;1524 Império Oto
Haifa 34.99 32.82|1500 Sultanato Mameluco;1512 Sultanato Mameluco;1524 Império Oto
Girga 31.89 26.34|1500 Sultanato Mameluco;1512 Sultanato Mameluco;1524 Egito/Império Oto
Bucara 64.42 39.77|1500 Xaibânidas (Muhammad Shaybani);1512 Canato de Buk;1524 Canato de Buk
Hetauda 85.03 27.43|1500 Reino dos Sen (Palpa e Makwanpur);1512 Reino dos Sen (Palpa e Makwanpur);1524 Reino dos Sen (Palpa e Makwanpur)
Mulhouse 7.34 47.75|1500 Cidade Livre Imperial de Mulhouse;1512 Cidade Livre Imperial de Mulhouse;1524 República de Mulhouse
Cetinje 18.92 42.39|1500 Império Otomano;1512 Império Otomano;1524 Príncipe-Bispado de Mon
El_Jadida -8.5 33.25|1500 Emirado de Marraquexe (Hintata);1512 Emirado de Marraquexe (Hintata);1524 Mazagão
Sennar 33.57 13.55|1500 Reino de Alódia (Soba);1512 Sultanato Funje;1524 Sultanato Funje
El_Obeid 30.22 13.18|1500 Reino de Alódia (Soba);1512 Sultanato Fun;1524 Sultanato Fun
Breslávia 17.03 51.11|1500 Reino da Boê;1512 Reino da Boê;1524 Reino da Boê
Bratislava 17.11 48.15|1500 Reino da Hun;1512 Reino da Hun;1524 Reino da Hun
Cluj 23.6 46.77|1500 Reino da Hun;1512 Reino da Hun;1524 Reino da Hun
Zagreb 15.98 45.81|1500 Reino da Hun;1512 Reino da Hun;1524 Reino da Hun
Bender 29.48 46.83|1500 Principado da Mol;1512 Principado da Mol;1524 Principado da Mol
Náuplia 22.8 37.57|1500 República de Ven;1512 República de Ven;1524 República de Ven
Naxos 25.45 37.07|1500 Ducado de Naxos;1512 Ducado de Naxos;1524 Ducado de Naxos
Florença 11.26 43.77|1500 República de Flo;1512 República de Flo;1524 República de Flo
Saluzzo 7.49 44.65|1500 Marquesado de Sal;1512 Marquesado de Sal;1524 Marquesado de Sal
Casale 8.45 45.13|1500 Marquesado de Mon;1512 Marquesado de Mon;1524 Marquesado de Mon
Mântua 10.79 45.16|1500 Marquesado de Mân;1512 Marquesado de Mân;1524 Marquesado de Mân
La_Valletta 14.43 35.89|1500 Espanha;1512 Espanha;1524 Espanha
Chambéry 5.92 45.57|1500 Ducado de Sab;1512 Ducado de Sab;1524 Ducado de Sab
Yverdon 6.64 46.78|1500 Ducado de Sab;1512 Ducado de Sab;1524 Ducado de Sab
Lausanne 6.63 46.52|1500 Principado-Bispado de Lau;1512 Principado-Bispado de Lau;1524 Principado-Bispado de Lau
Genebra 6.14 46.2|1500 Principado-Bispado de Gen;1512 Principado-Bispado de Gen;1524 Principado-Bispado de Gen
Nantes -1.55 47.22|1500 Ducado da Bre;1512 Ducado da Bre;1524 Ducado da Bre
Arnhem 5.91 51.98|1500 Ducado de Gue;1512 Ducado de Gue;1524 Ducado de Gue
Wittenberg 12.65 51.87|1500 Eleitorado da Saxônia (ramo;1512 Eleitorado da Saxônia (ramo;1524 Eleitorado da Saxônia (ramo
Dresden 13.74 51.05|1500 Ducado da Saxônia (ramo alb;1512 Ducado da Saxônia (ramo alb;1524 Ducado da Saxônia (ramo alb
Weimar 11.33 50.98|1500 Eleitorado da Saxônia (ramo;1512 Eleitorado da Saxônia (ramo;1524 Eleitorado da Saxônia (ramo
Constança 9.18 47.685|1500 Cidade Livre Imperial de Con;1512 Cidade Livre Imperial de Con;1524 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1500 Senhorio da Irl;1512 Senhorio da Irl;1524 Senhorio da Irl
Shamakhi 48.64 40.63|1500 Xirvan;1512 Xirvan;1524 Xirvan
Shaki 47.17 41.2|1500 Canato de Sha;1512 Canato de Sha;1524 Canato de Sha
Multan 71.47 30.2|1500 Sultanato de Mul;1512 Sultanato de Mul;1524 Sultanato de Mul
Gaur 88.13 24.87|1500 Sultanato de Bengala;1512 Sultanato de Bengala;1524 Sultanato de Bengala
Hampi 76.46 15.34|1500 Império de Vij;1512 Império de Vij;1524 Império de Vij
Ava 95.98 21.86|1500 Reino de Ava;1512 Reino de Ava;1524 Reino de Ava
Kediri 112.01 -7.82|1500 Majapahit;1512 Majapahit;1524 Majapahit
Arzila -6.03 35.46|1500 Arzila;1512 Arzila;1524 Arzila
Montevidéu -56.1 -34.7|1500 Charruas;1512 Charruas;1524 Charruas
Corrientes -58.7 -27.6|1500 Charruas;1512 Charruas;1524 Charruas
Salto -57.5 -31.4|1500 Charruas;1512 Charruas;1524 Charruas
Pinerolo 7.33 44.88|1500 Ducado de Saboia;1512 Ducado de Saboia;1524 Ducado de Saboia
Gex 6.06 46.33|1500 Ducado de Saboia;1512 Ducado de Saboia;1524 Ducado de Saboia
Thonon 6.48 46.37|1500 Ducado de Saboia;1512 Ducado de Saboia;1524 Ducado de Saboia
Szigetvár 17.8 46.05|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Lahore 74.34 31.55|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Dhaka 90.41 23.81|1500 Sultanato de Bengala (dinastia Hussain S;1512 Sultanato de Bengala (dinastia Hussain S;1524 Sultanato de Bengala (dinastia Hussain S
Bago 96.48 17.34|1500 Reino de Hanthawaddy (Pegu);1512 Reino de Hanthawaddy (Pegu);1524 Reino de Hanthawaddy (Pegu)
Gifu 136.76 35.42|1500 Outros domínios do Japão (período Sengok;1512 Outros domínios do Japão (período Sengok;1524 Outros domínios do Japão (período Sengok
La_Goleta 10.305 36.818|1500 Reino Haféssida de Túnis;1512 Reino Haféssida de Túnis;1524 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1500 Império Inca;1512 Império Inca;1524 Império Inca
Salvador -38.5 -12.97|1500 Povos indígenas;1512 Povos indígenas;1524 Povos indígenas
Bourg 5.23 46.2|1500 Ducado de Saboia;1512 Ducado de Saboia;1524 Ducado de Saboia
Fiľakovo 19.82 48.27|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Dhaka_Gaur 88.14 25.0|1500 Sultanato de Bengala (dinastia Hussain S;1512 Sultanato de Bengala (dinastia Hussain S;1524 Sultanato de Bengala (dinastia Hussain S
Bourg-en-Bresse 5.23 46.2|1500 Ducado de Saboia;1512 Ducado de Saboia;1524 Ducado de Saboia
Daca 90.41 23.81|1500 Sultanato de Bengala (dinastia Hussain S;1512 Sultanato de Bengala (dinastia Hussain S;1524 Sultanato de Bengala (dinastia Hussain S
Hooghly 88.39 22.9|1500 Sultanato de Bengala (dinastia Hussain S;1512 Sultanato de Bengala (dinastia Hussain S;1524 Sultanato de Bengala (dinastia Hussain S
Prome 95.22 18.82|1500 Reino de Prome;1512 Reino de Prome;1524 Reino de Prome
Brașov 25.6 45.65|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Yangon 96.15 16.8|1500 Reino de Hanthawaddy (Pegu);1512 Reino de Hanthawaddy (Pegu);1524 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Murshidabad 88.27 24.18|1500 Sultanato de Bengala (dinastia Hussain S;1512 Sultanato de Bengala (dinastia Hussain S;1524 Sultanato de Bengala (dinastia Hussain S
Midnapore 87.32 22.42|1500 Sultanato de Bengala (dinastia Hussain S;1512 Sultanato de Bengala (dinastia Hussain S;1524 Sultanato de Bengala (dinastia Hussain S
Košice 21.26 48.72|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Altenburg 12.43 50.99|1500 Eleitorado da Saxônia (ramo ernestino);1512 Eleitorado da Saxônia (ramo ernestino);1524 Eleitorado da Saxônia (ramo ernestino)
Palmares -36.05 -9.17|1500 Povos indígenas;1512 Povos indígenas;1524 Povos indígenas
Venlo 6.17 51.37|1500 Ducado de Gueldres;1512 Ducado de Gueldres;1524 Ducado de Gueldres
Jacarta 106.83 -6.18|1500 Reino da Sunda (Pajajaran);1512 Reino da Sunda (Pajajaran);1524 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1500 Margraviato de Baden;1512 Margraviato de Baden;1524 Margraviato de Baden
Kassa_Košice 21.26 48.72|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Satu_Mare 22.88 47.79|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Fenestrelle 7.05 45.04|1500 Ducado de Saboia;1512 Ducado de Saboia;1524 Ducado de Saboia
Gota 10.7 50.95|1500 Eleitorado da Saxônia (ramo ernestino);1512 Eleitorado da Saxônia (ramo ernestino);1524 Eleitorado da Saxônia (ramo ernestino)
Lugoj 21.9 45.69|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Debrecen 21.63 47.53|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Farrukhabad 79.58 27.40|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Lucknow 80.95 26.85|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Benares 82.97 25.32|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Bharatpur 77.49 27.22|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Varanasi 83.0 25.32|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Bahawalpur 71.68 29.4|1500 Sultanato de Multan (Langah);1512 Sultanato de Multan (Langah);1524 Sultanato de Multan (Langah)
Delhi 77.21 28.65|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Agra 78.02 27.18|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Ujjain 75.77 23.18|1500 Sultanato de Malwa;1512 Sultanato de Malwa;1524 Sultanato de Malwa
Bareilly 79.42 28.36|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Serang 106.15 -6.15|1500 Reino da Sunda (Pajajaran);1512 Reino da Sunda (Pajajaran);1524 Reino da Sunda (Pajajaran)
Rampur 79.03 28.81|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Patiala 76.39 30.34|1500 Sultanato de Délhi (dinastia Lodi);1512 Sultanato de Délhi (dinastia Lodi);1524 Sultanato de Délhi (dinastia Lodi)
Nagykanizsa 16.99 46.45|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Vác 19.13 47.78|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Şamaxı 48.64 40.63|1500 Xirvan (xirvanxás);1512 Xirvan (xirvanxás);1524 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1500 Margraviato de Baden;1512 Margraviato de Baden;1524 Margraviato de Baden
Cao_Bằng 106.26 22.67|1500 Đại Việt (dinastia Lê);1512 Đại Việt (dinastia Lê);1524 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1500 Đại Việt (dinastia Lê);1512 Đại Việt (dinastia Lê);1524 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1500 Senhorio da Irlanda (Inglaterra);1512 Senhorio da Irlanda (Inglaterra);1524 Senhorio da Irlanda (Inglaterra)
Brno 16.61 49.2|1500 Reino da Boêmia (Jagelões);1512 Reino da Boêmia (Jagelões);1524 Reino da Boêmia (Jagelões)
Viena 16.37 48.21|1500 Terras dos Habsburgo (Áustria);1512 Terras dos Habsburgo (Áustria);1524 Terras dos Habsburgo (Áustria)
Nijni_Novgorod 44.0 56.33|1500 Grão-Principado de Moscou;1512 Grão-Principado de Moscou;1524 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Székesfehérvár 18.41 47.19|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Surabaya 112.74 -7.26|1500 Majapahit (Daha);1512 Majapahit (Daha);1524 Majapahit (Daha)
Recife -34.93 -8.06|1500 Povos indígenas;1512 Povos indígenas;1524 Povos indígenas
Pilsen 13.38 49.75|1500 Reino da Boêmia (Jagelões);1512 Reino da Boêmia (Jagelões);1524 Reino da Boêmia (Jagelões)
Dorogobuzh 33.3 54.91|1500 Grão-Principado de Moscou;1512 Grão-Principado de Moscou;1524 Grão-Principado de Moscou
Starodub 32.77 52.59|1500 Grão-Principado de Moscou;1512 Grão-Principado de Moscou;1524 Grão-Principado de Moscou
Salé -6.8 34.04|1500 Reino Oatácida de Fez;1512 Reino Oatácida de Fez;1524 Reino Oatácida de Fez
Tétouan -5.4 35.55|1500 Reino Oatácida de Fez;1512 Reino Oatácida de Fez;1524 Reino Oatácida de Fez
Rabat -6.83 34.0|1500 Reino Oatácida de Fez;1512 Reino Oatácida de Fez;1524 Reino Oatácida de Fez
Baturyn 32.88 51.34|1500 Grão-Principado de Moscou;1512 Grão-Principado de Moscou;1524 Grão-Principado de Moscou
Hlukhiv 33.91 51.68|1500 Grão-Principado de Moscou;1512 Grão-Principado de Moscou;1524 Grão-Principado de Moscou
Mehdia -6.65 34.26|1500 Reino Oatácida de Fez;1512 Reino Oatácida de Fez;1524 Reino Oatácida de Fez
Malang 112.63 -7.98|1500 Majapahit (Daha);1512 Majapahit (Daha);1524 Majapahit (Daha)
São_Petersburgo 30.35 59.93|1500 Grão-Principado de Moscou;1512 Grão-Principado de Moscou;1524 Grão-Principado de Moscou
Bautzen 14.42 51.18|1500 Reino da Boêmia (Jagelões);1512 Reino da Boêmia (Jagelões);1524 Reino da Boêmia (Jagelões)
Linz 14.29 48.31|1500 Terras dos Habsburgo (Áustria);1512 Terras dos Habsburgo (Áustria);1524 Terras dos Habsburgo (Áustria)
Stralsund 13.08 54.31|1500 Ducado da Pomerânia;1512 Ducado da Pomerânia;1524 Ducado da Pomerânia
Szczecin 14.55 53.43|1500 Ducado da Pomerânia;1512 Ducado da Pomerânia;1524 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1500 Ducado da Pomerânia;1512 Ducado da Pomerânia;1524 Ducado da Pomerânia
Lębork 17.75 54.54|1500 Ducado da Pomerânia;1512 Ducado da Pomerânia;1524 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1500 Ducado da Pomerânia;1512 Ducado da Pomerânia;1524 Ducado da Pomerânia
Surabaia 112.7 -7.3|1500 Majapahit (Daha);1512 Majapahit (Daha);1524 Majapahit (Daha)
Sedan 4.94 49.7|1500 Senhorio de Sedan;1512 Senhorio de Sedan;1524 Senhorio de Sedan
Limerick -8.6 52.65|1500 Senhorio da Irlanda (Inglaterra);1512 Senhorio da Irlanda (Inglaterra);1524 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1500 Senhorio da Irlanda (Inglaterra);1512 Senhorio da Irlanda (Inglaterra);1524 Senhorio da Irlanda (Inglaterra)
Freiburg 7.85 48.0|1500 Terras dos Habsburgo (Áustria);1512 Terras dos Habsburgo (Áustria);1524 Terras dos Habsburgo (Áustria)
Belize -88.2 17.5|1500 Dzuluinicob (província maia);1512 Dzuluinicob (província maia);1524 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Bratislava_45 17.11 48.17|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Nagapattinam 79.83 10.77|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Philippeville 4.54 50.2|1500 Principado-Bispado de Liège;1512 Principado-Bispado de Liège;1524 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1500 Principado-Bispado de Liège;1512 Principado-Bispado de Liège;1524 Principado-Bispado de Liège
Budapeste 19.04 47.5|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Komárno 18.13 47.76|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Mumbai 72.88 19.07|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Padang 100.4 -0.93|1500 Reino de Pagaruyung (Minangkabau);1512 Reino de Pagaruyung (Minangkabau);1524 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1500 Charruas, chanás e guaranis;1512 Charruas, chanás e guaranis;1524 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Merano 11.16 46.67|1500 Terras dos Habsburgo (Áustria);1512 Terras dos Habsburgo (Áustria);1524 Terras dos Habsburgo (Áustria)
Neuchâtel 6.93 47.0|1500 Condado de Neuchâtel;1512 Condado de Neuchâtel;1524 Condado de Neuchâtel
Caracas -66.9 10.48|1500 Povos indígenas;1512 Povos indígenas;1524 Povos indígenas
Rosário -60.65 -32.95|1500 Puelmapu (mapuches, ranqueles e tehuelch;1512 Puelmapu (mapuches, ranqueles e tehuelch;1524 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1500 Reino da Hungria;1512 Reino da Hungria;1524 Reino da Hungria
Thane 72.97 19.2|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Bassein 72.83 19.37|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1500 Charruas, chanás e guaranis;1512 Charruas, chanás e guaranis;1524 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1500 Charruas, chanás e guaranis;1512 Charruas, chanás e guaranis;1524 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1500 Charruas, chanás e guaranis;1512 Charruas, chanás e guaranis;1524 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1500 Mbya;1512 Mbya;1524 Mbya
Gondar 37.46 12.6|1500 Abissínia;1512 Abissínia;1524 Abissínia
Quelimane 36.89 -17.88|1500 Povos bantos;1512 Povos bantos;1524 Povos bantos
Antananarivo 47.52 -18.91|1500 Chefias merinas;1512 Chefias merinas;1524 Chefias merinas
La_Paz -68.15 -16.5|1500 Império Inca;1512 Império Inca;1524 Império Inca
Tartu 26.72 58.38|1500 Bispado de Dor;1512 Bispado de Dor;1524 Bispado de Dor
Cēsis 25.27 57.31|1500 Livônia (Ordem;1512 Livônia (Ordem;1524 Livônia (Ordem
Riga 24.11 56.95|1500 Livônia (Ordem/Arcebispado de Riga;1512 Livônia (Ordem/Arcebispado de Riga;1524 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1500 Livônia (Ordem;1512 Livônia (Ordem;1524 Livônia (Ordem
Kuressaare 22.49 58.25|1500 Bispado de Ösel;1512 Bispado de Ösel;1524 Bispado de Ösel
Jelgava 23.72 56.65|1500 Livônia (Ordem;1512 Livônia (Ordem;1524 Livônia (Ordem
Vilnius 25.28 54.69|1500 Grão-Ducado da Lit;1512 Grão-Ducado da Lit;1524 Grão-Ducado da Lit
Kiev 30.52 50.45|1500 Grão-Ducado da Lit;1512 Grão-Ducado da Lit;1524 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1500 Reino da Pol;1512 Reino da Pol;1524 Reino da Pol
Lviv 24.03 49.84|1500 Reino da Pol;1512 Reino da Pol;1524 Reino da Pol
Polotsk 28.79 55.49|1500 Grão-Ducado da Lit;1512 Grão-Ducado da Lit;1524 Grão-Ducado da Lit
Kazan 49.12 55.79|1500 Canato de Caz;1512 Canato de Caz;1524 Canato de Caz
Ufa 55.97 54.74|1500 Bashk;1512 Bashk;1524 Bashk
Dithmarschen_Heide 9.1 54.2|1500 República de Dith;1512 República de Dith;1524 República de Dith
Kassel 9.48 51.31|1500 Landgraviato de Hesse;1512 Landgraviato de Hesse;1524 Landgraviato de Hesse
Kulmbach 11.45 50.11|1500 Margraviato de Brandemburgo-Kulm;1512 Margraviato de Brandemburgo-Kulm;1524 Margraviato de Brandemburgo-Kulm
Jever 7.9 53.57|1500 Senhorio de Jever;1512 Senhorio de Jever;1524 Senhorio de Jever
Schwerin 11.41 53.63|1500 Ducado de Mecklemburgo;1512 Ducado de Mecklemburgo;1524 Ducado de Mecklemburgo
Metz 6.18 49.12|1500 Bispados de Metz;1512 Bispados de Metz;1524 Bispados de Metz
Calais 1.86 50.95|1500 Pale de Cal;1512 Pale de Cal;1524 Pale de Cal
Bruxelas 4.35 50.85|1500 Países Baixos dos Hab;1512 Países Baixos dos Hab;1524 Países Baixos dos Hab
Siena 11.33 43.32|1500 República de Siena;1512 República de Siena;1524 República de Siena
Montalcino 11.49 43.06|1500 República de Siena;1512 República de Siena;1524 República de Siena
Nicósia 33.36 35.17|1500 Reino de Chipre;1512 Reino de Chipre;1524 Reino de Chipre
Quios 26.1 38.37|1500 Quios;1512 Quios;1524 Quios
Ulcinj 19.21 41.93|1500 República de Ven;1512 República de Ven;1524 República de Ven
Lisboa -9.14 38.71|1500 Reino de Portugal;1512 Reino de Portugal;1524 Reino de Portugal
Tbilisi 44.8 41.72|1500 Reinos de Kartli e Kakheti;1512 Reinos de Kartli e Kakheti;1524 Reinos de Kartli e Kakheti
Ahmedabad 72.58 23.02|1500 Sultanato de Guz;1512 Sultanato de Guz;1524 Sultanato de Guz
Cuttack 85.88 20.46|1500 Reino de Orissa;1512 Reino de Orissa;1524 Reino de Orissa
Madurai 78.12 9.93|1500 Império de Vij;1512 Império de Vij;1524 Império de Vij
Colombo 79.86 6.93|1500 Reino de Kotte/Ceilão;1512 Reino de Kotte/Ceilão;1524 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1500 Reino de Kotte;1512 Reino de Kotte;1524 Reino de Kotte
Jaffna 80.02 9.67|1500 Reino de Jaffna;1512 Reino de Jaffna;1524 Reino de Jaffna
Mrauk-U 93.19 20.59|1500 Reino de Mrauk;1512 Reino de Mrauk;1524 Reino de Mrauk
Chiang_Mai 98.98 18.79|1500 Reino de Lan Na;1512 Reino de Lan Na;1524 Reino de Lan Na
Ayutthaya 100.57 14.35|1500 Reino de Ayutthaya (Sião);1512 Reino de Ayutthaya (Sião);1524 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1500 Reino de Lan Xang;1512 Reino de Lan Xang;1524 Reino de Lan Xang
Demak 110.64 -6.89|1500 Sultanato de Dem;1512 Sultanato de Dem;1524 Sultanato de Dem
Pequim 116.4 39.9|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Kyoto 135.77 35.01|1500 Clã Miy/Outros;1512 Clã Miy/Outros;1524 Clã Miy/Outros
Yamaguchi 131.47 34.18|1500 Clã Ōuchi;1512 Clã Ōuchi;1524 Clã Ōuchi
Nagoya 136.9 35.18|1500 Clã Oda;1512 Clã Oda;1524 Clã Oda
Fukui 136.22 36.06|1500 Clã Asa;1512 Clã Asa;1524 Clã Asa
Shizuoka 138.38 34.98|1500 Clã Ima;1512 Clã Ima;1524 Clã Ima
Matsue 133.05 35.47|1500 Clã Ama;1512 Clã Ama;1524 Clã Ama
Mombaça 39.60 -3.95|1500 Sultanato de Mom;1512 Sultanato de Mom;1524 Sultanato de Mom
Harar 42.12 9.31|1500 Sultanato de Adal;1512 Sultanato de Adal;1524 Sultanato de Adal
Gao -0.04 16.27|1500 Império Songai;1512 Império Songai;1524 Império Songai
Temuco -72.6 -38.74|1500 Wallmapu;1512 Wallmapu;1524 Wallmapu
Moers 6.63 51.45|1500 Condado de Moers (N;1512 Condado de Moers (N;1524 Condado de Moers (N
Ehrenbreitstein 7.615 50.365|1500 Eleitorado de Tré;1512 Eleitorado de Tré;1524 Eleitorado de Tré
Antuérpia 4.4 51.22|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Cambrai 3.24 50.18|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Lille 3.06 50.63|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Reval 24.75 59.44|1500 Livônia (Ordem Teutônica);1512 Livônia (Ordem Teutônica);1524 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1500 Livônia (Ordem Teutônica);1512 Livônia (Ordem Teutônica);1524 Livônia (Ordem Teutônica)
Junagadh 70.46 21.52|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Udaipur 73.71 24.58|1500 Reinos rajputes (Mewar, Marwar, Amber e ;1512 Reinos rajputes (Mewar, Marwar, Amber e ;1524 Reinos rajputes (Mewar, Marwar, Amber e 
Quioto 135.77 35.01|1500 Outros domínios do Japão (período Sengok;1512 Outros domínios do Japão (período Sengok;1524 Outros domínios do Japão (período Sengok
Angol -72.7 -37.8|1500 Wallmapu (mapuches independentes);1512 Wallmapu (mapuches independentes);1524 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1500 Livônia (Ordem Teutônica);1512 Livônia (Ordem Teutônica);1524 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1500 Bispado de Ösel-Wiek;1512 Bispado de Ösel-Wiek;1524 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1500 Molucas (Ternate, Tidore e outros);1512 Molucas (Ternate, Tidore e outros);1524 Molucas (Ternate, Tidore e outros)
Breda_NL 4.78 51.59|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Amsterdã 4.9 52.37|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Semarang 110.42 -7.1|1500 Sultanato de Demak;1512 Sultanato de Demak;1524 Sultanato de Demak
Bergen_op_Zoom 4.29 51.49|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Yogyakarta 110.36 -7.8|1500 Sultanato de Demak;1512 Sultanato de Demak;1524 Sultanato de Demak
Mergui 98.6 12.44|1500 Reino de Ayutthaya (Sião);1512 Reino de Ayutthaya (Sião);1524 Reino de Ayutthaya (Sião)
Bayreuth 11.58 49.95|1500 Margraviato de Brandemburgo-Kulmbach;1512 Margraviato de Brandemburgo-Kulmbach;1524 Margraviato de Brandemburgo-Kulmbach
Bois-le-Duc 5.3 51.69|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Gdańsk 18.65 54.35|1500 Reino da Polônia;1512 Reino da Polônia;1524 Reino da Polônia
Osorno -73.14 -40.57|1500 Wallmapu (mapuches independentes);1512 Wallmapu (mapuches independentes);1524 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1500 Condado de Mirandola;1512 Condado de Mirandola;1524 Condado de Mirandola
Elbląg 19.4 54.15|1500 Reino da Polônia;1512 Reino da Polônia;1524 Reino da Polônia
Savanur 75.33 14.97|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Lassa 91.1 29.65|1500 Tibete (Rinpungpa);1512 Tibete (Rinpungpa);1524 Tibete (Rinpungpa)
Gingee 79.42 12.25|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Vellore 79.13 12.92|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Lhasa 91.1 29.65|1500 Tibete (Rinpungpa);1512 Tibete (Rinpungpa);1524 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Pereiaslav 31.45 50.07|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Madras 80.27 13.08|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Gurramkonda 78.58 13.78|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Kadapa 78.82 14.47|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Arcot 79.33 12.9|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Montmédy 5.37 49.52|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Ypres 2.88 50.85|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Mangalore 74.86 12.88|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Minsk 27.57 53.9|1500 Grão-Ducado da Lituânia;1512 Grão-Ducado da Lituânia;1524 Grão-Ducado da Lituânia
Besançon 6.02 47.24|1500 Franco-Condado (Habsburgo);1512 Franco-Condado (Habsburgo);1524 Franco-Condado (Habsburgo)
Thanjavur 79.13 10.79|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Hofuf 49.58 25.38|1500 Tribos árabes;1512 Tribos árabes;1524 Tribos árabes
Luxemburgo 6.13 49.61|1500 Países Baixos dos Habsburgo;1512 Países Baixos dos Habsburgo;1524 Países Baixos dos Habsburgo
Ramanathapuram 78.83 9.37|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Nikopol 34.4 47.57|1500 Campos Selvagens (estepe);1512 Campos Selvagens (estepe);1524 Campos Selvagens (estepe)
Surat 72.83 21.2|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Bharuch 72.99 21.7|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Savannah -81.09 32.08|1500 Chefias mississipianas (Coosa e outras);1512 Chefias mississipianas (Coosa e outras);1524 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1500 None;1512 None;1524 None
Rajpipla 73.5 21.87|1500 Sultanato de Guzerate;1512 Sultanato de Guzerate;1524 Sultanato de Guzerate
Jaipur 75.79 26.91|1500 Reinos rajputes (Mewar, Marwar, Amber e ;1512 Reinos rajputes (Mewar, Marwar, Amber e ;1524 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Karikal 79.83 10.92|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Mysore 76.64 12.3|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Bednur 75.03 13.82|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Gorkha 84.63 28.0|1500 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1512 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1524 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1500 Império de Vijayanagara;1512 Império de Vijayanagara;1524 Império de Vijayanagara
Montgomery -86.3 32.38|1500 Chefias mississipianas (Coosa e outras);1512 Chefias mississipianas (Coosa e outras);1524 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1500 Puelmapu (mapuches, ranqueles e tehuelch;1512 Puelmapu (mapuches, ranqueles e tehuelch;1524 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1500 Ducado de Ferrara;1512 Ducado de Ferrara;1524 Ducado de Ferrara
Tobolsk 68.25 58.2|1500 Canato de Sibir;1512 Canato de Sibir;1524 Canato de Sibir
Akhaltsikhe 42.98 41.64|1500 Atabegado;1512 Atabegado;1524 Atabegado
Burhanpur 76.23 21.31|1500 Sultanato de Kha;1512 Sultanato de Kha;1524 Sultanato de Kha
Huế 107.59 16.46|1500 Đại Việt (din;1512 Đại Việt (din;1524 Đại Việt (din
Odawara 139.15 35.26|1500 Clã Hōjō;1512 Clã Hōjō;1524 Clã Hōjō
Kagoshima 130.56 31.6|1500 Clã Shimazu;1512 Clã Shimazu;1524 Clã Shimazu
Timbuctu -3.0 16.77|1500 Império Songai;1512 Império Songai;1524 Império Songai
Luanda 13.24 -8.84|1500 Reino do Congo;1512 Reino do Congo;1524 Reino do Congo
San_Luis_Potosí -100.98 22.15|1500 Grande Chich;1512 Grande Chich;1524 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1500 Eleitorado de Col;1512 Eleitorado de Col;1524 Eleitorado de Col
Göttingen 9.93 51.53|1500 Principado de Cal;1512 Principado de Cal;1524 Principado de Cal
Osterode 10.25 51.73|1500 Principado de Gru;1512 Principado de Gru;1524 Principado de Gru
Rheinberg 6.6 51.55|1500 Eleitorado de Colônia;1512 Eleitorado de Colônia;1524 Eleitorado de Colônia
Ahmadnagar 74.74 19.1|1500 Sultanato de Ahmadnagar;1512 Sultanato de Ahmadnagar;1524 Sultanato de Ahmadnagar
Hetu_Ala 124.87 41.7|1500 Tribos jurchéns;1512 Tribos jurchéns;1524 Tribos jurchéns
Derbent 48.29 42.06|1500 Pérsia;1512 Pérsia;1524 Pérsia
Hanôver 9.73 52.37|1500 Principado de Calenberg-Göttingen;1512 Principado de Calenberg-Göttingen;1524 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1500 Reino da Sunda (Pajajaran);1512 Reino da Sunda (Pajajaran);1524 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1500 Reino de Portugal;1512 Reino de Portugal;1524 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1500 Povos e chefias de Madagascar;1512 Povos e chefias de Madagascar;1524 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1500 Pewa;1512 Pewa;1524 Pewa
Québec -71.21 46.81|1500 Caçadores-coletores da floresta subártic;1512 Caçadores-coletores da floresta subártic;1524 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1500 Estados acãs do interior;1512 Estados acãs do interior;1524 Estados acãs do interior
Kuwait 47.98 29.37|1500 Costa do Cuaite (tribo Bani Khalid);1512 Costa do Cuaite (tribo Bani Khalid);1524 Costa do Cuaite (tribo Bani Khalid)
El_Fasher 25.35 13.63|1500 Reino Tunjur (Darfur);1512 Reino Tunjur (Darfur);1524 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1500 Chefias do planalto de Abomé;1512 Chefias do planalto de Abomé;1524 Chefias do planalto de Abomé
Port_of_Spain -61.51 10.65|1500 Trinidad (povos indígenas;1512 Trinidad (povos indígenas;1524 Trinidad (povos indígenas
Edimburgo -3.19 55.95|1500 Reino da Esc;1512 Reino da Esc;1524 Reino da Esc
Londres -0.13 51.5|1500 Reino da Ing;1512 Reino da Ing;1524 Reino da Ing
Vercelli 8.42 45.32|1500 Ducado de Sab;1512 Ducado de Sab;1524 Ducado de Sab
Barcelona 2.15 41.4|1500 Espanha;1512 Espanha;1524 Espanha
Visby 18.3 57.63|1500 Dinamarca-N;1512 Dinamarca-N;1524 Dinamarca-N
Heidelberg 8.69 49.41|1500 Eleitorado do Pal;1512 Eleitorado do Pal;1524 Eleitorado do Pal
Donauwörth 10.78 48.72|1500 Cidade Livre de Don;1512 Cidade Livre de Don;1524 Cidade Livre de Don
Asirgarh 76.29 21.47|1500 Sultanato de Kha;1512 Sultanato de Kha;1524 Sultanato de Kha
Daulatabad 75.21 19.94|1500 Sultanato de Ahm;1512 Sultanato de Ahm;1524 Sultanato de Ahm
Agartala 91.28 23.83|1500 Reino de Trip;1512 Reino de Trip;1524 Reino de Trip
Shigatse 88.88 29.27|1500 Tibete;1512 Tibete;1524 Tibete
Shenyang 123.43 41.8|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Tainan 120.2 23.0|1500 Povos indígenas de T/Povos aborígenes;1512 Povos indígenas de T/Povos aborígenes;1524 Povos indígenas de T/Povos aborígenes
Cirebon 108.56 -6.71|1500 Sultanato de Cir;1512 Sultanato de Cir;1524 Sultanato de Cir
Benguela 13.4 -12.58|1500 Povos bantos;1512 Povos bantos;1524 Povos bantos
Arguim -16.45 20.6|1500 Arguim (P;1512 Arguim (P;1524 Arguim (P
Yeniseysk 92.17 58.45|1500 Povos da Sibéria (evenques, iacutos, sam;1512 Povos da Sibéria (evenques, iacutos, sam;1524 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1500 Mi'kma'ki (mi'kmaq);1512 Mi'kma'ki (mi'kmaq);1524 Mi'kma'ki (mi'kmaq)
Port-de-Paix -72.83 19.92|1500 Santo Domingo (Espanha);1512 Santo Domingo (Espanha);1524 Santo Domingo (Espanha)
Port_Royal_Acádia -65.5 44.75|1500 Mi'kma'ki (mi'kmaq);1512 Mi'kma'ki (mi'kmaq);1524 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1500 Mi'kma'ki (mi'kmaq);1512 Mi'kma'ki (mi'kmaq);1524 Mi'kma'ki (mi'kmaq)
Cap-Haïtien -72.2 19.76|1500 Santo Domingo (Espanha);1512 Santo Domingo (Espanha);1524 Santo Domingo (Espanha)
Porto_Príncipe -72.34 18.54|1500 Santo Domingo (Espanha);1512 Santo Domingo (Espanha);1524 Santo Domingo (Espanha)
Berlim 13.4 52.52|1500 Eleitorado de Brandemburgo;1512 Eleitorado de Brandemburgo;1524 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1500 Povos indígenas;1512 Povos indígenas;1524 Povos indígenas
Fushun 123.92 41.87|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Bone 120.25 -4.54|1500 Reino de Bone;1512 Reino de Bone;1524 Reino de Bone
Frankenthal 8.35 49.53|1500 Eleitorado do Pal;1512 Eleitorado do Pal;1524 Eleitorado do Pal
Amberg 11.86 49.44|1500 Eleitorado do Palatinado;1512 Eleitorado do Palatinado;1524 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1500 Eleitorado de Mog;1512 Eleitorado de Mog;1524 Eleitorado de Mog
Würzburg 9.93 49.79|1500 Principado-Bispado de W;1512 Principado-Bispado de W;1524 Principado-Bispado de W
Magdeburgo 11.63 52.13|1500 Arcebispado de Mag;1512 Arcebispado de Mag;1524 Arcebispado de Mag
Wismar 11.46 53.89|1500 Ducado de Meck;1512 Ducado de Meck;1524 Ducado de Meck
Güstrow 12.18 53.8|1500 Ducado de Meck;1512 Ducado de Meck;1524 Ducado de Meck
Bremervörde 9.14 53.48|1500 Príncipe-Arc;1512 Príncipe-Arc;1524 Príncipe-Arc
Aarhus 10.15 56.16|1500 Dinamarca-N;1512 Dinamarca-N;1524 Dinamarca-N
Nancy 6.18 48.69|1500 Ducado da Lorena;1512 Ducado da Lorena;1524 Ducado da Lorena
La_Rochelle -1.15 46.16|1500 Reino da França;1512 Reino da França;1524 Reino da França
Pune 73.86 18.52|1500 Sultanato de Ahm;1512 Sultanato de Ahm;1524 Sultanato de Ahm
Tsaparang 79.67 31.48|1500 Reino de Guge;1512 Reino de Guge;1524 Reino de Guge
Kaiyuan 124.04 42.54|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Jinzhou 121.13 41.1|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Keelung 121.74 25.13|1500 Povos indígenas de T/Povos aborígenes;1512 Povos indígenas de T/Povos aborígenes;1524 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1500 *;1512 *;1524 *
Plymouth_MA -70.67 41.96|1500 Povos algonquinos do litoral (powhatans,;1512 Povos algonquinos do litoral (powhatans,;1524 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1500 Povos algonquinos do litoral (powhatans,;1512 Povos algonquinos do litoral (powhatans,;1524 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1500 Lenapes;1512 Lenapes;1524 Lenapes
Yakutsk 129.73 62.03|1500 Povos da Sibéria (evenques, iacutos, sam;1512 Povos da Sibéria (evenques, iacutos, sam;1524 Povos da Sibéria (evenques, iacutos, sam
Azov 39.42 47.11|1500 Azov (fort;1512 Azov (fort;1524 Azov (fort
Landau 8.12 49.2|1500 Cidade Livre de Land;1512 Cidade Livre de Land;1524 Cidade Livre de Land
Quilengues 14.08 -14.08|1500 Povos bantos;1512 Povos bantos;1524 Povos bantos
Caconda 15.06 -13.74|1500 Povos bantos;1512 Povos bantos;1524 Povos bantos
Colmar 7.36 48.08|1500 Alsácia (bispado de Estrasburgo, Décapol;1512 Alsácia (bispado de Estrasburgo, Décapol;1524 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1500 Principado-Bispado de Esp;1512 Principado-Bispado de Esp;1524 Principado-Bispado de Esp
Tobago -60.7 11.23|1500 Tobago (caribes);1512 Tobago (caribes);1524 Tobago (caribes)
Erfurt 11.03 50.98|1500 Cidade de E;1512 Cidade de E;1524 Cidade de E
Mannheim 8.47 49.49|1500 Eleitorado do Palatinado;1512 Eleitorado do Palatinado;1524 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1500 Condados de Nassau;1512 Condados de Nassau;1524 Condados de Nassau
Nova_York -73.95 40.72|1500 Lenapes;1512 Lenapes;1524 Lenapes
Braunau 13.04 48.26|1500 Ducado da Baviera;1512 Ducado da Baviera;1524 Ducado da Baviera
Montreal_ -73.6 45.5|1500 Caçadores-coletores da floresta subártic;1512 Caçadores-coletores da floresta subártic;1524 Caçadores-coletores da floresta subártic
Yining 81.33 43.92|1500 Oirates (dörbetes, torgutes, khoshut e z;1512 Oirates (dörbetes, torgutes, khoshut e z;1524 Oirates (dörbetes, torgutes, khoshut e z
Emden 7.21 53.37|1500 Condado da Frísia Oriental;1512 Condado da Frísia Oriental;1524 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1500 Cidade Livre;1512 Cidade Livre;1524 Cidade Livre
Urumqi 87.6 43.8|1500 Oirates (dörbetes, torgutes, khoshut e z;1512 Oirates (dörbetes, torgutes, khoshut e z;1524 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1500 Caçadores-coletores da floresta subártic;1512 Caçadores-coletores da floresta subártic;1524 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1500 Caribes;1512 Caribes;1524 Caribes
Kinmen 118.37 24.45|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Hong_Kong 114.15 22.35|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Palembang 104.75 -2.98|1500 Reino de Palembang;1512 Reino de Palembang;1524 Reino de Palembang
Guastalla 10.65 44.92|1500 Condado de Gua;1512 Condado de Gua;1524 Condado de Gua
Halberstadt 11.05 51.9|1500 Principado-Bispado de Halb;1512 Principado-Bispado de Halb;1524 Principado-Bispado de Halb
Nashik 73.79 20.0|1500 Sultanato de Ahm;1512 Sultanato de Ahm;1524 Sultanato de Ahm
Granada -61.68 12.12|1500 Granada (car;1512 Granada (car;1524 Granada (car
Ceuta -5.32 35.888|1500 Ceuta (P;1512 Ceuta (P;1524 Ceuta (P
Dege 98.58 31.81|1500 Kham;1512 Kham;1524 Kham
Kunming 102.71 25.05|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Guiyang 106.7 26.6|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Guilin 110.28 25.28|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Zhoushan 122.1 30.05|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Xiamen_45 118.1 24.5|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1500 None;1512 None;1524 None
Xiamen 118.1 24.47|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Raigad 73.44 18.23|1500 Sultanato de Ahmadnaga;1512 Sultanato de Ahmadnaga;1524 Sultanato de Ahmadnaga
Santa_Cruz -64.75 17.73|1500 None;1512 None;1524 None
Tânger -5.81 35.78|1500 Tânger (Port;1512 Tânger (Port;1524 Tânger (Port
Porto_Longone 10.4 42.77|1500 Espanha;1512 Espanha;1524 Espanha
Bremen_Stade 9.47 53.6|1500 Príncipe-Arcebispado d;1512 Príncipe-Arcebispado d;1524 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1500 Povos da Sibéria (even;1512 Povos da Sibéria (even;1524 Povos da Sibéria (even
Xining 101.77 36.62|1500 Dinastia Ming;1512 Dinastia Ming;1524 Dinastia Ming
Golmud 94.9 36.4|1500 Kokonor (mongóis);1512 Kokonor (mongóis);1524 Kokonor (mongóis)
Castries -60.99 14.01|1500 Caribes;1512 Caribes;1524 Caribes
Richmond -77.44 37.54|1500 Povos algonquinos do l;1512 Povos algonquinos do l;1524 Povos algonquinos do l
Aberdeen -2.15 57.15|1500 Reino da Esc;1512 Reino da Esc;1524 Reino da Esc
Inverness -4.25 57.47|1500 Reino da Esc;1512 Reino da Esc;1524 Reino da Esc
Orange 4.81 44.14|1500 Principado de Or;1512 Principado de Or;1524 Principado de Or
Copenhague_45 12.53 55.67|1500 Dinamarca-N;1512 Dinamarca-N;1524 Dinamarca-N
Malmö 13.05 55.58|1500 Dinamarca-N;1512 Dinamarca-N;1524 Dinamarca-N
Trondheim 10.4 63.4|1500 Dinamarca-N;1512 Dinamarca-N;1524 Dinamarca-N
Chita 113.5 52.05|1500 Transba;1512 Transba;1524 Transba
Ha_Tinh 105.88 18.34|1500 Đại Việt (d;1512 Đại Việt (d;1524 Đại Việt (d
Nha_Trang 109.17 12.25|1500 Champa (K;1512 Champa (K;1524 Champa (K
Cidade_do_Cabo 18.45 -33.95|1500 Povos cois;1512 Povos cois;1524 Povos cois
Paramaribo -55.2 5.82|1500 Povos da Gui;1512 Povos da Gui;1524 Povos da Gui
Erie_PA -80.08 42.1|1500 Eries;1512 Eries;1524 Eries
Melilla -2.945 35.285|1500 Espanha;1512 Espanha;1524 Espanha
Nerchinsk 116.55 51.98|1500 Transbai;1512 Transbai;1524 Transbai
Caiena -52.33 4.92|1500 Povos da Gui;1512 Povos da Gui;1524 Povos da Gui
Perth -3.43 56.4|1500 Reino da Esc;1512 Reino da Esc;1524 Reino da Esc
Saint-Louis -16.5 16.03|1500 Povos e che;1512 Povos e che;1524 Povos e che
Zadar 15.23 44.12|1500 República de V;1512 República de V;1524 República de V
Heraclião 25.13 35.33|1500 República de V;1512 República de V;1524 República de V
Chania 24.02 35.5|1500 Império Oto;1512 Império Oto;1524 Império Oto
Dinant 4.92 50.255|1500 Principado-Bispado de L;1512 Principado-Bispado de L;1524 Principado-Bispado de L
Estrasburgo 7.75 48.58|1500 Cidade Livre;1512 Cidade Livre;1524 Cidade Livre
Zweibrücken 7.36 49.25|1500 Ducado do Pal;1512 Ducado do Pal;1524 Ducado do Pal
Halle 11.97 51.48|1500 Arcebispado;1512 Arcebispado;1524 Arcebispado
Brunsvique 10.52 52.27|1500 Cidade de B;1512 Cidade de B;1524 Cidade de B
Oldenburg 8.21 53.14|1500 Condado de Old;1512 Condado de Old;1524 Condado de Old
Khotyn 26.49 48.51|1500 Principado da Mol;1512 Principado da Mol;1524 Principado da Mol
Hualien 121.55 23.98|1500 Povos indígenas de T;1512 Povos indígenas de T;1524 Povos indígenas de T
Chittagong 91.83 22.35|1500 Reino de Mrauk;1512 Reino de Mrauk;1524 Reino de Mrauk
Guam 144.79 13.45|1500 Guam (c;1512 Guam (c;1524 Guam (c
Filadélfia -75.17 39.98|1500 Lenapes;1512 Lenapes;1524 Lenapes
Cafayate -65.98 -26.07|1500 Vales;1512 Vales;1524 Vales
Ayawaso -0.28 5.68|1500 Reino de Acra;1512 Reino de Acra;1524 Reino de Acra
Bulawayo 28.58 -20.15|1500 Reino de Butua;1512 Reino de Butua;1524 Reino de Butua
Pristina 21.17 42.66|1500 Império Otomano;1512 Império Otomano;1524 Império Otomano
Podgorica 19.26 42.44|1500 Império Otomano;1512 Império Otomano;1524 Império Otomano
Sarajevo 18.41 43.86|1500 Império Oto;1512 Império Oto;1524 Império Oto
Mostar 17.81 43.34|1500 Império Oto;1512 Império Oto;1524 Império Oto
Split 16.45 43.52|1500 República de Ven;1512 República de Ven;1524 República de Ven
Dubrovnik 18.1 42.65|1500 República de Rag;1512 República de Rag;1524 República de Rag
Lefkada 20.7 38.75|1500 Império Oto;1512 Império Oto;1524 Império Oto
Corfu 19.9 39.6|1500 República de Ven;1512 República de Ven;1524 República de Ven
Tessalônica 22.95 40.65|1500 Império Oto;1512 Império Oto;1524 Império Oto
Iași 27.59 47.16|1500 Principado da Mol;1512 Principado da Mol;1524 Principado da Mol
Bucareste 26.1 44.43|1500 Principado da Val;1512 Principado da Val;1524 Principado da Val
Abakan 91.4 53.7|1500 Quirguizes;1512 Quirguizes;1524 Quirguizes
Urga 106.9 47.92|1500 Mongóis;1512 Mongóis;1524 Mongóis
Madri -3.7 40.42|1500 Espanha;1512 Espanha;1524 Espanha
Saigon 106.7 10.78|1500 Reino do Camb;1512 Reino do Camb;1524 Reino do Camb
Havana -82.38 23.13|1500 Cuba/Capitania;1512 Cuba/Capitania;1524 Cuba/Capitania
Hotin 26.49 48.51|1500 Principado da Moldávia;1512 Principado da Moldávia;1524 Principado da Moldávia
Lêucade 20.7 38.83|1500 Império Oto;1512 Império Oto;1524 Império Oto
Petropavlovsk-Kamchatski 158.65 53.02|1500 Itelmenes;1512 Itelmenes;1524 Itelmenes
Bencoolen 102.26 -3.8|1500 Sumatra;1512 Sumatra;1524 Sumatra
Lexington -84.5 38.04|1500 Vale do Ohio;1512 Vale do Ohio;1524 Vale do Ohio
Columbus -83.0 39.96|1500 Vale do Ohio;1512 Vale do Ohio;1524 Vale do Ohio
Barcelonnette 6.65 44.39|1500 Ducado de Sab;1512 Ducado de Sab;1524 Ducado de Sab
Finale 8.34 44.17|1500 Espanha;1512 Espanha;1524 Espanha
Cagliari 9.11 39.22|1500 Espanha;1512 Espanha;1524 Espanha
Palermo 13.36 38.12|1500 Espanha;1512 Espanha;1524 Espanha
Liège 5.57 50.64|1500 Principado-Bispado de Liège;1512 Principado-Bispado de Liège;1524 Principado-Bispado de Liège
Celle 10.08 52.62|1500 Principado de Lun;1512 Principado de Lun;1524 Principado de Lun
Quedlinburg 11.15 51.79|1500 Estados men;1512 Estados men;1524 Estados men
Nordhausen 10.79 51.5|1500 Estados men;1512 Estados men;1524 Estados men
Mahón 4.26 39.88|1500 Espanha;1512 Espanha;1524 Espanha
Vyborg 28.73 60.71|1500 Suécia;1512 Suécia;1524 Suécia
Turku 22.27 60.45|1500 Suécia;1512 Suécia;1524 Suécia
Luang_Prabang 102.14 19.89|1500 Reino de Lan;1512 Reino de Lan;1524 Reino de Lan
Paramushir 155.8 50.35|1500 Ainus;1512 Ainus;1524 Ainus
Simushir 152.0 47.0|1500 Ainus;1512 Ainus;1524 Ainus
Kunashir 145.9 44.15|1500 Ainus;1512 Ainus;1524 Ainus
Sassari 8.56 40.73|1500 Espanha;1512 Espanha;1524 Espanha
Orbetello 11.21 42.46|1500 Espanha;1512 Espanha;1524 Espanha
Helsinque 24.94 60.17|1500 Suécia;1512 Suécia;1524 Suécia
Savonlinna 28.88 61.87|1500 Suécia;1512 Suécia;1524 Suécia
Kythira 23.0 36.2|1500 República de Ven;1512 República de Ven;1524 República de Ven
Nassau -77.35 25.06|1500 Bahamas;1512 Bahamas;1524 Bahamas
Ha_Tien 104.49 10.38|1500 Reino do Cam;1512 Reino do Cam;1524 Reino do Cam
Champasak 105.87 14.89|1500 Reino de Lan;1512 Reino de Lan;1524 Reino de Lan
Anadyr 177.0 64.8|1500 Chukotka;1512 Chukotka;1524 Chukotka
Barnaul 83.77 53.35|1500 Altai;1512 Altai;1524 Altai
Iqaluit -68.52 63.75|1500 Inuítes;1512 Inuítes;1524 Inuítes
Kuujjuaq -68.4 58.1|1500 Innus;1512 Innus;1524 Innus
Hanau 8.92 50.13|1500 Condado de Han;1512 Condado de Han;1524 Condado de Han
Kragujevac 20.92 44.02|1500 Império Oto;1512 Império Oto;1524 Império Oto
Craiova 23.8 44.32|1500 Principado da Val;1512 Principado da Val;1524 Principado da Val
Imotski 17.21 43.45|1500 Império Oto;1512 Império Oto;1524 Império Oto
San_Sebastián -1.98 43.32|1500 Reino da Esp/Espanha;1512 Reino da Esp/Espanha;1524 Reino da Esp/Espanha
Trivandrum 76.94 8.52|1500 Reino de Ven;1512 Reino de Ven;1524 Reino de Ven
Sambalpur 83.97 21.47|1500 Reino de Sam;1512 Reino de Sam;1524 Reino de Sam
Balangir 83.49 20.72|1500 Reino de Sam;1512 Reino de Sam;1524 Reino de Sam
Bhawanipatna 83.16 19.91|1500 Reino de Kal;1512 Reino de Kal;1524 Reino de Kal
Petropavl 69.15 54.0|1500 Canato Caz/Czar;1512 Canato Caz/Czar;1524 Canato Caz/Czar
Aktobe 57.2 50.28|1500 Canato Caz;1512 Canato Caz;1524 Canato Caz
Vĩnh_Long 105.97 10.25|1500 Reino do Cam;1512 Reino do Cam;1524 Reino do Cam
Cần_Thơ 105.78 10.04|1500 Reino do Cam;1512 Reino do Cam;1524 Reino do Cam
Allada 2.15 6.66|1500 Reino de All;1512 Reino de All;1524 Reino de All
Nsawam -0.35 5.81|1500 Reino de Akw;1512 Reino de Akw;1524 Reino de Akw
Labé -12.28 11.32|1500 Povos;1512 Povos;1524 Povos
Riad 46.72 24.63|1500 Tribos;1512 Tribos;1524 Tribos
Natchez -91.4 31.56|1500 Natchez;1512 Natchez;1524 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1500 Povos;1512 Povos;1524 Povos
Nuuk -51.74 64.18|1500 Groenlândia (in;1512 Groenlândia (in;1524 Groenlândia (in
Swellendam 20.44 -34.02|1500 Povos coi;1512 Povos coi;1524 Povos coi
Bakhchysarai 33.86 44.75|1500 Canato da Crim;1512 Canato da Crim;1524 Canato da Crim
Merv 61.83 37.6|1500 Pérsia/Tribos;1512 Pérsia/Tribos;1524 Pérsia/Tribos
Nagpur 79.09 21.15|1500 Reino de Deo;1512 Reino de Deo;1524 Reino de Deo
Kottayam 76.52 9.59|1500 Principados do c;1512 Principados do c;1524 Principados do c
Katmandu 85.32 27.71|1500 Reinos Malla;1512 Reinos Malla;1524 Reinos Malla
Ras_al-Khaimah 55.96 25.78|1500 Xeicados;1512 Xeicados;1524 Xeicados
Kyzylorda 65.5 44.85|1500 Baixo Syr;1512 Baixo Syr;1524 Baixo Syr
Kyebi -0.55 6.17|1500 Estados ak;1512 Estados ak;1524 Estados ak
Rio_Grande -52.1 -32.03|1500 Povos/Charrua/Minuano;1512 Povos/Charrua/Minuano;1524 Povos/Charrua/Minuano
Nioro -9.59 15.23|1500 Povos/Tribos;1512 Povos/Tribos;1524 Povos/Tribos
Porto_Alegre -51.23 -30.03|1500 Povos;1512 Povos;1524 Povos
Baikonur 63.38 45.98|1500 Baixo Syr;1512 Baixo Syr;1524 Baixo Syr
Syracuse -76.15 43.05|1500 Confederação Haud;1512 Confederação Haud;1524 Confederação Haud
Echota -84.2 35.5|1500 Nação Cher;1512 Nação Cher;1524 Nação Cher
Victoria_SC 55.45 -4.62|1500 */-;1512 */-;1524 */-
Port_Stanley -59.79 -51.52|1500 */-/Ilhas Mal;1512 */-/Ilhas Mal;1524 */-/Ilhas Mal
Veneza 12.33 45.44|1500 República de Ven;1512 República de Ven;1524 República de Ven
Lucca 10.5 43.84|1500 República de Luc;1512 República de Luc;1524 República de Luc
Roma 12.48 41.89|1500 Estados Papais;1512 Estados Papais;1524 Estados Papais
Berna 7.45 46.95|1500 Antiga Conf;1512 Antiga Conf;1524 Antiga Conf
Salzburgo 13.04 47.8|1500 Principado-Arce;1512 Principado-Arce;1524 Principado-Arce
Nuremberg 11.08 49.45|1500 Cidade Livre Imperial de Nur;1512 Cidade Livre Imperial de Nur;1524 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1500 Cidade Livre;1512 Cidade Livre;1524 Cidade Livre
Douglas -4.48 54.15|1500 Senhorio de Man;1512 Senhorio de Man;1524 Senhorio de Man
Kherson 32.61 46.64|1500 Canato da Cri/Sich/Império Oto;1512 Canato da Cri/Sich/Império Oto;1524 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1500 Império Oto;1512 Império Oto;1524 Império Oto
Melitopol 35.37 46.85|1500 Canato da Cri;1512 Canato da Cri;1524 Canato da Cri
Kutaisi 42.7 42.25|1500 Reino de Ime;1512 Reino de Ime;1524 Reino de Ime
Leh 77.58 34.16|1500 Reino de Lad;1512 Reino de Lad;1524 Reino de Lad
Bhuj 69.67 23.25|1500 Reino de Kut;1512 Reino de Kut;1524 Reino de Kut
Ranchi 85.33 23.36|1500 Chefias;1512 Chefias;1524 Chefias
Jabalpur 79.95 23.17|1500 Reino de Gar;1512 Reino de Gar;1524 Reino de Gar
Jagdalpur 82.02 19.08|1500 Reino de Bas;1512 Reino de Bas;1524 Reino de Bas
Jumla 82.18 29.27|1500 Reinos Bai;1512 Reinos Bai;1524 Reinos Bai
Almora 79.66 29.6|1500 Reino de Kum;1512 Reino de Kum;1524 Reino de Kum
Imphal 93.94 24.81|1500 Reino de Man;1512 Reino de Man;1524 Reino de Man
Bangcoc 100.5 13.75|1500 Reino de Ayu;1512 Reino de Ayu;1524 Reino de Ayu
Patani 101.27 6.87|1500 Reino de Ayu/Sultanato de Pat;1512 Reino de Ayu/Sultanato de Pat;1524 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1500 Reino do Cam;1512 Reino do Cam;1524 Reino do Cam
Penang 100.33 5.41|1500 Kedah;1512 Kedah;1524 Kedah
Banyuwangi 114.37 -8.22|1500 Reino de Bla;1512 Reino de Bla;1524 Reino de Bla
Jolo 121.0 6.05|1500 Sultanato de Sulu;1512 Sultanato de Sulu;1524 Sultanato de Sulu
Naha 127.68 26.21|1500 Reino de Ry/Reino das Ry/Ryukyu;1512 Reino de Ry/Reino das Ry/Ryukyu;1524 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1500 Fezzan;1512 Fezzan;1524 Fezzan
Kilwa 39.51 -8.96|1500 Sultanato de Kil;1512 Sultanato de Kil;1524 Sultanato de Kil
Oió 3.93 7.85|1500 Império de Oió;1512 Império de Oió;1524 Império de Oió
Kano 8.52 12.0|1500 Estados hau;1512 Estados hau;1524 Estados hau
Graaff-Reinet 24.53 -32.25|1500 Povos/Khoi/San;1512 Povos/Khoi/San;1524 Povos/Khoi/San
Chattanooga -85.31 35.05|1500 Reserva/Nação Che;1512 Reserva/Nação Che;1524 Reserva/Nação Che
San_Francisco -122.42 37.77|1500 */-;1512 */-;1524 */-
San_Diego -117.16 32.72|1500 */-;1512 */-;1524 */-
Kingston -76.79 17.97|1500 Jamaica/Índias Ocid;1512 Jamaica/Índias Ocid;1524 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1500 Santo Domingo (E;1512 Santo Domingo (E;1524 Santo Domingo (E
Sydney 151.21 -33.87|1500 Povos;1512 Povos;1524 Povos
Alice_Springs 133.88 -23.7|1500 Arrernte;1512 Arrernte;1524 Arrernte
Auckland 174.76 -36.85|1500 Nova Zel;1512 Nova Zel;1524 Nova Zel
Honolulu -157.86 21.31|1500 Reino/Reinos/Ilhas Hav;1512 Reino/Reinos/Ilhas Hav;1524 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1500 Taiti/Reino/Povos;1512 Taiti/Reino/Povos;1524 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
